#!/usr/bin/env python3
"""Run the repo's checks in one command: links/anchors, inventory, and drift.

    python scripts/check.py
    python scripts/check.py --json
    python scripts/check.py --update [--dry-run]

1. Validate every relative Markdown link and anchor.
2. Scan the repo (excluding `maps/`) for the current inventory.
3. Compare each `maps/<repo>/<date>/INVENTORY.md` against that scan and fail on
   drift, so documented counts cannot silently go stale.

`--update` rewrites the documented tables and snapshots from the scan.
`--update --dry-run` prints the unified diff and writes nothing.

Exit code 0 only when links resolve, the scan succeeds, and every documented
inventory matches the fresh scan.
"""

from __future__ import annotations

import argparse
import difflib
import glob
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SCAN_DIR = os.path.join(ROOT, ".agents", "skills", "repo-animation", "scripts")

sys.path.insert(0, HERE)
sys.path.insert(0, SCAN_DIR)

import check_links  # noqa: E402
import scan_repo  # noqa: E402

TOTAL_FIELDS = {
    "Files": "files",
    "Text lines": "text_lines",
    "Bytes": "bytes",
    "Directories with files": "directories",
}
TABLE_HEADERS = {"Metric", "Area", "Extension", "File", "ID", "#", "Level"}


def first_int(cell: str) -> int | None:
    match = re.search(r"\d[\d,]*", cell)
    return int(match.group(0).replace(",", "")) if match else None


def parse_inventory_doc(path: str) -> dict:
    """Read the totals, per-area, and per-extension tables from an INVENTORY.md."""
    parsed: dict = {"totals": {}, "areas": {}, "extensions": {}}
    section = None
    for line in open(path, encoding="utf-8", errors="replace"):
        stripped = line.strip()
        if stripped.startswith("## "):
            section = stripped[3:].strip().lower()
            continue
        if not stripped.startswith("|"):
            continue
        cells = [cell.strip() for cell in stripped.strip("|").split("|")]
        if len(cells) < 2 or all(set(cell) <= set("-: ") for cell in cells):
            continue
        if cells[0] in TABLE_HEADERS:
            continue
        if section == "totals" and cells[0] in TOTAL_FIELDS:
            parsed["totals"][TOTAL_FIELDS[cells[0]]] = first_int(cells[1])
        elif section == "by top-level area" and len(cells) >= 3:
            match = re.search(r"`([^`]+)`", cells[0])
            area = (match.group(1) if match else cells[0]).rstrip("/")
            parsed["areas"][area] = (first_int(cells[1]), first_int(cells[2]))
        elif section == "by extension":
            match = re.search(r"`([^`]+)`", cells[0])
            ext = (match.group(1) if match else cells[0]).strip()
            parsed["extensions"][ext] = first_int(cells[1])
    return parsed


def inventory_drift(root: str, inventory: dict) -> tuple[list[str], list[dict]]:
    docs = sorted(glob.glob(os.path.join(root, "maps", "*", "*", "INVENTORY.md")))
    checked, issues = [], []
    scan_areas = {area["area"]: area for area in inventory["areas"]}
    scan_exts = {item["ext"]: item["files"] for item in inventory["by_extension"]}

    for path in docs:
        rel = os.path.relpath(path, root).replace(os.sep, "/")
        if rel.startswith(".."):
            continue
        checked.append(rel)
        parsed = parse_inventory_doc(path)
        if not parsed["totals"]:
            issues.append({"doc": rel, "field": "totals", "documented": "none", "scanned": "table missing"})
            continue

        for key, value in parsed["totals"].items():
            actual = inventory["totals"][key]
            if value is not None and value != actual:
                issues.append({"doc": rel, "field": key, "documented": value, "scanned": actual})

        for area, (files, lines) in parsed["areas"].items():
            actual = scan_areas.get(area)
            if actual is None:
                issues.append({"doc": rel, "field": f"area {area}", "documented": files, "scanned": "absent"})
                continue
            if files is not None and files != actual["files"]:
                issues.append({"doc": rel, "field": f"area {area} files", "documented": files, "scanned": actual["files"]})
            if lines is not None and lines != actual["lines"]:
                issues.append({"doc": rel, "field": f"area {area} lines", "documented": lines, "scanned": actual["lines"]})
        for area in scan_areas:
            if area not in parsed["areas"]:
                issues.append({"doc": rel, "field": f"area {area}", "documented": "missing", "scanned": "present"})

        for ext, files in parsed["extensions"].items():
            actual = scan_exts.get(ext)
            if actual is None:
                issues.append({"doc": rel, "field": f"extension {ext}", "documented": files, "scanned": "absent"})
            elif files is not None and files != actual:
                issues.append({"doc": rel, "field": f"extension {ext}", "documented": files, "scanned": actual})
        for ext in scan_exts:
            if ext not in parsed["extensions"]:
                issues.append({"doc": rel, "field": f"extension {ext}", "documented": "missing", "scanned": "present"})

    return checked, issues


SECTIONS = {
    "## Totals": "totals",
    "## By top-level area": "areas",
    "## By extension": "extensions",
    "## Largest text files": "largest",
}


def label_key(cell: str) -> str:
    match = re.search(r"`([^`]+)`", cell)
    return (match.group(1) if match else cell).rstrip("/").strip()


def rebuild_table(kind: str, table: list[str], inventory: dict) -> list[str]:
    """Rebuild one table's body from the scan, preserving header and labels."""
    if len(table) < 2:
        return table
    header, separator, rows = table[0], table[1], table[2:]
    columns = header.count("|") - 1
    if kind == "totals":
        totals = inventory["totals"]
        body = [
            f"| Files | {totals['files']} ({totals['files']} text) |",
            f"| Text lines | {totals['text_lines']:,} |",
            f"| Bytes | {totals['bytes']:,} |",
            f"| Directories with files | {totals['directories']} |",
        ]
    elif kind == "areas":
        labels = {label_key(row.strip("|").split("|")[0]): row.strip("|").split("|")[0].strip() for row in rows}
        total = inventory["totals"]["text_lines"] or 1
        body = []
        for area in inventory["areas"]:
            key = area["area"]
            label = labels.get(key) or ("`(root)`" if key == "(root)" else f"`{key}/`")
            share = area["lines"] / total * 100
            if columns >= 4:
                body.append(f"| {label} | {area['files']} | {area['lines']:,} | {share:.1f}% |")
            else:
                body.append(f"| {label} | {area['files']} | {area['lines']:,} |")
    elif kind == "extensions":
        descriptions = {}
        for row in rows:
            cells = [cell.strip() for cell in row.strip("|").split("|")]
            descriptions[label_key(cells[0])] = cells[2] if len(cells) >= 3 else ""
        body = []
        for item in inventory["by_extension"]:
            ext = item["ext"]
            note = descriptions.get(ext) or "—"
            if columns >= 3:
                body.append(f"| `{ext}` | {item['files']} | {note} |")
            else:
                body.append(f"| `{ext}` | {item['files']} |")
    elif kind == "largest":
        body = [f"| `{item['path']}` | {item['lines']} |" for item in inventory["largest_text_files"]]
    else:
        return table
    return [header, separator] + body


def rewrite_inventory_text(text: str, inventory: dict) -> str:
    """Return INVENTORY.md content with its tables and snapshot refreshed."""
    lines = text.splitlines()
    out: list[str] = []
    index = 0
    while index < len(lines):
        line = lines[index]
        if line.startswith("Snapshot:"):
            line = re.sub(r"`[^`]+`", f"`{inventory['generated_at_utc']}`", line, count=1)
        out.append(line)
        kind = SECTIONS.get(line.strip())
        index += 1
        if kind is None:
            continue
        while index < len(lines) and not lines[index].lstrip().startswith("|"):
            out.append(lines[index])
            index += 1
        table = []
        while index < len(lines) and lines[index].lstrip().startswith("|"):
            table.append(lines[index])
            index += 1
        out.extend(rebuild_table(kind, table, inventory))
    return "\n".join(out) + "\n"


def inventory_update_plan(root: str, inventory: dict) -> list[dict]:
    """Compute what --update would write, without touching disk."""
    plan = []
    for path in sorted(glob.glob(os.path.join(root, "maps", "*", "*", "INVENTORY.md"))):
        rel = os.path.relpath(path, root).replace(os.sep, "/")
        if rel.startswith(".."):
            continue
        old = open(path, encoding="utf-8", errors="replace").read()
        new = rewrite_inventory_text(old, inventory)
        data_dir = os.path.join(os.path.dirname(path), "data")
        snapshot = os.path.join(data_dir, "inventory.json") if os.path.isdir(data_dir) else None
        plan.append({
            "rel": rel,
            "path": path,
            "old": old,
            "new": new,
            "changed": new != old,
            "snapshot": snapshot,
            "snapshot_rel": os.path.relpath(snapshot, root).replace(os.sep, "/") if snapshot else None,
        })
    return plan


def apply_inventory_updates(plan: list[dict], inventory: dict) -> list[str]:
    """Write the planned table changes and refresh each JSON snapshot."""
    written = []
    for item in plan:
        if item["changed"]:
            with open(item["path"], "w", encoding="utf-8", newline="\n") as handle:
                handle.write(item["new"])
            written.append(item["rel"])
        if item["snapshot"]:
            with open(item["snapshot"], "w", encoding="utf-8", newline="\n") as handle:
                json.dump(inventory, handle, indent=2, ensure_ascii=True)
                handle.write("\n")
            written.append(item["snapshot_rel"])
    return written


def main() -> int:
    parser = argparse.ArgumentParser(description="Run the repository checks.")
    parser.add_argument("--root", default=ROOT, help="repository root (default: repo containing this script)")
    parser.add_argument("--json", action="store_true", help="print the combined report as JSON")
    parser.add_argument("--update", action="store_true",
                        help="rewrite INVENTORY.md tables and snapshots from the scan, then check")
    parser.add_argument("--dry-run", action="store_true",
                        help="with --update: print the table diff without writing anything")
    args = parser.parse_args()
    if args.dry_run and not args.update:
        parser.error("--dry-run requires --update")

    root = os.path.abspath(args.root)
    if not os.path.isdir(root):
        print(f"not a directory: {root}", file=sys.stderr)
        return 2

    docs = check_links.find_docs(root)
    links = check_links.build_result(root, docs)

    scan_error = None
    inventory = None
    summary = None
    try:
        files, skipped = scan_repo.walk(root, set(), {"maps"})
        inventory = scan_repo.summarize(root, files, skipped)
        summary = {
            "files": inventory["totals"]["files"],
            "text_lines": inventory["totals"]["text_lines"],
            "bytes": inventory["totals"]["bytes"],
            "directories": inventory["totals"]["directories"],
            "areas": [{"area": a["area"], "files": a["files"], "lines": a["lines"]} for a in inventory["areas"]],
            "excluded": ["maps"],
        }
    except OSError as exc:
        scan_error = str(exc)

    updated: list[str] = []
    would_update: list[str] = []
    if args.update and inventory is not None:
        plan = inventory_update_plan(root, inventory)
        changed = [item for item in plan if item["changed"]]
        if args.dry_run:
            for item in changed:
                if not args.json:
                    diff = difflib.unified_diff(
                        item["old"].splitlines(), item["new"].splitlines(),
                        fromfile=f"{item['rel']} (documented)",
                        tofile=f"{item['rel']} (scan)", lineterm="",
                    )
                    print("\n".join(diff).encode("ascii", "backslashreplace").decode("ascii"))
                    print()
            would_update = [item["rel"] for item in changed]
            would_update += [item["snapshot_rel"] for item in plan if item["snapshot"]]
            if not args.json:
                print(f"Dry run: {len(changed)} table file(s), "
                      f"{sum(1 for item in plan if item['snapshot'])} snapshot(s) would change; nothing written")
        else:
            updated = apply_inventory_updates(plan, inventory)
            if not args.json:
                if updated:
                    print("Updated from scan: " + ", ".join(updated))
                else:
                    print("Update: documented inventories already match the scan")

    drift_docs: list[str] = []
    drift: list[dict] = []
    if inventory is not None:
        drift_docs, drift = inventory_drift(root, inventory)

    ok = links["ok"] and scan_error is None and not drift

    if args.json:
        print(json.dumps({"root": root, "links": links, "inventory": summary,
                          "inventory_error": scan_error, "updated": updated,
                          "would_update": would_update, "dry_run": args.dry_run,
                          "drift_docs": drift_docs, "drift": drift, "ok": ok},
                         indent=2, ensure_ascii=True))
        return 0 if ok else 1

    print(f"Repo check: {root.replace(os.sep, '/')}")
    print(f"  Markdown: {links['markdown_files']} files, {links['relative_links']} relative links "
          f"({links['links_with_anchors']} with anchors), {links['external_skipped']} external skipped")
    if summary is None:
        print(f"  Inventory: FAILED ({scan_error})")
    else:
        areas = ", ".join(f"{a['area']} {a['files']}" for a in summary["areas"])
        print(f"  Inventory: {summary['files']} files, {summary['text_lines']:,} text lines, "
              f"{summary['directories']} dirs (maps/ excluded)")
        print(f"  Areas: {areas}")
        if drift_docs:
            print(f"  Documented: {', '.join(drift_docs)}")
        else:
            print("  Documented: no INVENTORY.md under maps/<repo>/<date>/")

    if links["failures"]:
        print(f"FAIL: {len(links['failures'])} broken link(s)")
        for item in links["failures"]:
            print(f"  {item['file']}:{item['line']} -> {item['target']} ({item['reason']})")
    if drift:
        print(f"FAIL: {len(drift)} documented number(s) drifted from the scan")
        for item in drift:
            print(f"  {item['doc']}: {item['field']} documented {item['documented']}, scanned {item['scanned']}")
    if ok:
        print("OK: links resolve, inventory scanned, documented numbers match")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
