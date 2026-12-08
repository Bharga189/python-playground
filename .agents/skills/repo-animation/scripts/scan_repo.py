#!/usr/bin/env python3
"""Measure a repository so a repo-animation map is built on facts, not guesses.

Standard library only. Prints ASCII-safe JSON or a Markdown summary.

    python .agents/skills/repo-animation/scripts/scan_repo.py .
    python .agents/skills/repo-animation/scripts/scan_repo.py . --out maps/<slug>/<date>/data/inventory.json
    python .agents/skills/repo-animation/scripts/scan_repo.py . --markdown

Vendored and generated directories are skipped by default; pass --include to count one.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import sys
from collections import Counter

SKIP_DIRS = {
    ".git", ".hg", ".svn", ".venv", "venv", "env", "node_modules", "__pycache__",
    ".runtime", ".next", ".nuxt", "dist", "build", "out", "target", "bin", "obj",
    "coverage", ".pytest_cache", ".mypy_cache", ".ruff_cache", ".idea", ".vscode",
}
TEXT_EXT = {
    ".md", ".txt", ".rst", ".py", ".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx",
    ".go", ".rs", ".java", ".kt", ".cs", ".rb", ".php", ".swift", ".c", ".h",
    ".cpp", ".hpp", ".html", ".css", ".scss", ".json", ".yml", ".yaml", ".toml",
    ".ini", ".cfg", ".mmd", ".sql", ".sh", ".ps1", ".bat", ".dockerfile",
}
ENTRY_MARKERS = (
    "README.md", "package.json", "pyproject.toml", "setup.py", "setup.cfg",
    "requirements.txt", "Cargo.toml", "go.mod", "Makefile", "justfile",
    "Dockerfile", "docker-compose.yml", "index.html",
)


def is_text(path: str) -> bool:
    name = os.path.basename(path)
    if name.lower() in {"dockerfile", "makefile", "justfile", "procfile"}:
        return True
    return os.path.splitext(name)[1].lower() in TEXT_EXT


def count_lines(path: str) -> int | None:
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as handle:
            return sum(1 for _ in handle)
    except OSError:
        return None


def walk(root: str, include: set[str], exclude: set[str]) -> tuple[list[dict], list[str]]:
    files: list[dict] = []
    skipped: list[str] = []
    for current, dirnames, filenames in os.walk(root):
        keep = []
        for name in sorted(dirnames):
            rel = os.path.relpath(os.path.join(current, name), root).replace(os.sep, "/")
            if name in exclude or rel in exclude:
                skipped.append(rel)
            elif name in SKIP_DIRS and name not in include:
                skipped.append(rel)
            else:
                keep.append(name)
        dirnames[:] = keep
        for name in sorted(filenames):
            full = os.path.join(current, name)
            rel = os.path.relpath(full, root).replace(os.sep, "/")
            try:
                size = os.path.getsize(full)
            except OSError:
                size = 0
            entry = {
                "path": rel,
                "ext": os.path.splitext(name)[1].lower() or "(none)",
                "bytes": size,
                "lines": count_lines(full) if is_text(full) and size < 2_000_000 else None,
            }
            files.append(entry)
    return files, skipped


def top_level(rel: str) -> str:
    return rel.split("/", 1)[0] if "/" in rel else "(root)"


def summarize(root: str, files: list[dict], skipped: list[str]) -> dict:
    by_ext = Counter(f["ext"] for f in files)
    by_bytes = Counter()
    by_lines = Counter()
    by_files = Counter()
    for f in files:
        area = top_level(f["path"])
        by_files[area] += 1
        by_bytes[area] += f["bytes"]
        if f["lines"]:
            by_lines[area] += f["lines"]

    areas = []
    for area in sorted(by_files, key=lambda a: (-by_files[a], a)):
        areas.append({
            "area": area,
            "files": by_files[area],
            "lines": by_lines[area],
            "bytes": by_bytes[area],
        })

    entrypoints = []
    for marker in ENTRY_MARKERS:
        if os.path.isfile(os.path.join(root, marker)):
            entrypoints.append(marker)
    for pattern, label in (
        ((".github/workflows",), "CI workflows"),
        ((".agents/skills",), "agent skills"),
        (("docs",), "docs folder"),
        (("tests", "test"), "test folder"),
    ):
        for candidate in pattern:
            if os.path.isdir(os.path.join(root, candidate)):
                entrypoints.append(f"{candidate}/ ({label})")
                break

    skills = sorted(
        f["path"] for f in files
        if f["path"].startswith(".agents/skills/") and f["path"].endswith("SKILL.md")
    )
    diagrams = sorted(
        f["path"] for f in files
        if f["path"].endswith((".html", ".mmd", ".svg")) and "diagram" in f["path"].lower()
    )
    largest = sorted(
        ({"path": f["path"], "lines": f["lines"], "bytes": f["bytes"]} for f in files if f["lines"]),
        key=lambda f: (-f["lines"], f["path"]),
    )[:10]

    total_lines = sum(by_lines.values())
    text_files = sum(1 for f in files if f["lines"] is not None)
    return {
        "root": os.path.abspath(root).replace(os.sep, "/"),
        "generated_at_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "totals": {
            "files": len(files),
            "text_files": text_files,
            "text_lines": total_lines,
            "bytes": sum(f["bytes"] for f in files),
            "directories": len({os.path.dirname(f["path"]) for f in files} - {""}),
        },
        "by_extension": [{"ext": e, "files": n} for e, n in by_ext.most_common()],
        "areas": areas,
        "entrypoints_found": entrypoints,
        "skills": skills,
        "diagrams": diagrams,
        "largest_text_files": largest,
        "skipped_directories": sorted(skipped),
        "files": files,
    }


def markdown(data: dict) -> str:
    t = data["totals"]
    out = [
        f"# Inventory: {data['root'].rstrip('/').split('/')[-1]}",
        "",
        f"Scanned at `{data['generated_at_utc']}`.",
        "",
        f"- Files: **{t['files']}** ({t['text_files']} text)",
        f"- Text lines: **{t['text_lines']}**",
        f"- Bytes: **{t['bytes']}**",
        f"- Directories with files: **{t['directories']}**",
        "",
        "## By extension",
        "",
        "| Extension | Files |",
        "|---|---|",
    ]
    for row in data["by_extension"][:12]:
        out.append(f"| `{row['ext']}` | {row['files']} |")
    out += ["", "## By top-level area", "", "| Area | Files | Lines |", "|---|---|---|"]
    for row in data["areas"]:
        out.append(f"| `{row['area']}` | {row['files']} | {row['lines']} |")
    out += ["", "## Entry points found", ""]
    out += [f"- `{e}`" for e in data["entrypoints_found"]] or ["- none detected"]
    out += ["", "## Agent skills", ""]
    out += [f"- `{s}`" for s in data["skills"]] or ["- none"]
    out += ["", "## Largest text files", "", "| File | Lines |", "|---|---|"]
    for row in data["largest_text_files"]:
        out.append(f"| `{row['path']}` | {row['lines']} |")
    if data["skipped_directories"]:
        out += ["", "## Skipped (vendored/generated)", ""]
        out += [f"- `{d}`" for d in data["skipped_directories"]]
    return "\n".join(out) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Inventory a repository for repo-animation.")
    parser.add_argument("root", nargs="?", default=".", help="repository root (default: .)")
    parser.add_argument("--out", help="write JSON here (parent folders are created)")
    parser.add_argument("--markdown", action="store_true", help="print Markdown instead of JSON")
    parser.add_argument("--include", action="append", default=[],
                        help="count a normally skipped directory, e.g. --include .venv")
    parser.add_argument("--exclude-dir", action="append", default=[], dest="exclude",
                        help="leave a directory out entirely, e.g. --exclude-dir maps")
    args = parser.parse_args()

    if not os.path.isdir(args.root):
        print(f"not a directory: {args.root}", file=sys.stderr)
        return 2

    files, skipped = walk(args.root, set(args.include), set(args.exclude))
    data = summarize(args.root, files, skipped)

    if args.out:
        parent = os.path.dirname(os.path.abspath(args.out))
        os.makedirs(parent, exist_ok=True)
        with open(args.out, "w", encoding="utf-8") as handle:
            json.dump(data, handle, indent=2, ensure_ascii=True)
            handle.write("\n")

    if args.markdown:
        print(markdown(data))
    elif not args.out:
        print(json.dumps(data, indent=2, ensure_ascii=True))
    elif args.out:
        print(f"wrote {args.out}: {len(files)} files, {data['totals']['text_lines']} text lines")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
