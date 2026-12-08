#!/usr/bin/env python3
"""Check every relative link and anchor in the repo's Markdown files.

Standard library only. Follows GitHub's anchor rules closely enough for this
repo: heading slugs, explicit `<a id="...">` / `<a name="...">` anchors, and
`-1`, `-2` suffixes for duplicate headings.

    python scripts/check_links.py
    python scripts/check_links.py --root . --json

Exit code 0 when every relative target and anchor resolves, 1 otherwise.
External links are counted and skipped; validating them would need the network.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from urllib.parse import unquote, urlsplit

SKIP_DIRS = {
    ".git", ".hg", ".svn", ".venv", "venv", "env", "node_modules", "__pycache__",
    ".runtime", ".next", ".nuxt", "dist", "build", "out", "target", "coverage",
    ".pytest_cache", ".mypy_cache", ".ruff_cache", ".idea", ".vscode",
}
MD_EXT = {".md", ".markdown"}
EXTERNAL_SCHEMES = {"http", "https", "mailto", "tel", "data", "ftp", "ssh", "irc", "news"}

FENCE = re.compile(r"^[ \t]{0,3}(`{3,}|~{3,})")
LINK = re.compile(r"!?\[[^\]]*\]\(\s*(<[^>\n]*>|[^\s()]+)(?:\s+[\"'(][^\n]*)?\)")
REF_DEF = re.compile(r"^[ \t]{0,3}\[[^\]]+\]:\s*(\S+)")
HTML_ANCHOR = re.compile(r"<a\s+[^>]*(?:id|name)\s*=\s*[\"']([^\"']+)[\"']", re.I)
HEADING = re.compile(r"^[ \t]{0,3}(#{1,6})[ \t]+(.+?)[ \t]*#*[ \t]*$", re.M)
INLINE_CODE = re.compile(r"(`+)(.+?)\1")
HTML_COMMENT = re.compile(r"<!--.*?-->", re.S)


def strip_fences(text: str) -> str:
    out, fence = [], None
    for line in text.splitlines():
        match = FENCE.match(line)
        if fence is None and match:
            fence = match.group(1)
            continue
        if fence is not None:
            if line.strip().startswith(fence):
                fence = None
            continue
        out.append(line)
    return "\n".join(out)


def slugify(text: str) -> str:
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"`([^`]*)`", r"\1", text)
    text = text.strip().lower()
    text = re.sub(r"[^\w\- ]", "", text, flags=re.UNICODE)
    return text.strip().replace(" ", "-")


def anchors_for(path: str) -> set[str]:
    text = strip_fences(open(path, encoding="utf-8", errors="replace").read())
    text = HTML_COMMENT.sub("", text)
    anchors = {a.lower() for a in HTML_ANCHOR.findall(text)}
    seen: dict[str, int] = {}
    for match in HEADING.finditer(text):
        slug = slugify(match.group(2))
        if not slug:
            continue
        count = seen.get(slug, 0)
        anchors.add(slug if count == 0 else f"{slug}-{count}")
        seen[slug] = count + 1
    return anchors


def collect_targets(path: str) -> list[tuple[int, str]]:
    """Return (line number, raw target) for every link and reference definition."""
    targets: list[tuple[int, str]] = []
    fence = None
    for number, line in enumerate(open(path, encoding="utf-8", errors="replace"), 1):
        match = FENCE.match(line)
        if fence is None and match:
            fence = match.group(1)
            continue
        if fence is not None:
            if line.strip().startswith(fence):
                fence = None
            continue
        line = INLINE_CODE.sub("", line)
        for hit in LINK.finditer(line):
            targets.append((number, hit.group(1).strip("<>")))
        ref = REF_DEF.match(line)
        if ref:
            targets.append((number, ref.group(1).strip("<>")))
    return targets


def is_external(target: str) -> bool:
    if target.startswith(("//", "#")):
        return False
    scheme = urlsplit(target).scheme.lower()
    return scheme in EXTERNAL_SCHEMES


def build_result(root: str, docs: list[str]) -> dict:
    failures = []
    external = 0
    checked = 0
    with_anchor = 0
    unchecked_anchor = 0
    anchor_cache: dict[str, set[str]] = {}

    for doc in docs:
        rel_doc = os.path.relpath(doc, root).replace(os.sep, "/")
        for line, raw in collect_targets(doc):
            if not raw or raw.startswith("#"):
                target_path, fragment = "", raw[1:] if raw.startswith("#") else ""
            else:
                parts = urlsplit(raw)
                if raw.startswith("//") or is_external(raw):
                    external += 1
                    continue
                if parts.scheme and parts.scheme.lower() != "file":
                    failures.append({"file": rel_doc, "line": line, "target": raw,
                                     "reason": f"unsupported scheme '{parts.scheme}'"})
                    continue
                target_path = unquote(parts.path)
                fragment = unquote(parts.fragment)
            checked += 1
            if fragment:
                with_anchor += 1

            resolved = doc if not target_path else (
                os.path.join(root, target_path.lstrip("/")) if target_path.startswith("/")
                else os.path.join(os.path.dirname(doc), target_path)
            )
            resolved = os.path.normpath(resolved)
            if not os.path.exists(resolved):
                failures.append({"file": rel_doc, "line": line, "target": raw,
                                 "reason": "missing file or directory"})
                continue
            if not fragment:
                continue
            if os.path.splitext(resolved)[1].lower() not in MD_EXT:
                unchecked_anchor += 1
                continue
            if resolved not in anchor_cache:
                anchor_cache[resolved] = anchors_for(resolved)
            if fragment.lower() not in anchor_cache[resolved]:
                failures.append({"file": rel_doc, "line": line, "target": raw,
                                 "reason": f"missing anchor '#{fragment}'"})

    return {
        "root": os.path.abspath(root).replace(os.sep, "/"),
        "markdown_files": len(docs),
        "relative_links": checked,
        "links_with_anchors": with_anchor,
        "external_skipped": external,
        "anchors_on_non_markdown": unchecked_anchor,
        "failures": failures,
        "ok": not failures,
    }


def find_docs(root: str) -> list[str]:
    docs = []
    for current, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
        for name in sorted(filenames):
            if os.path.splitext(name)[1].lower() in MD_EXT:
                docs.append(os.path.join(current, name))
    return docs


def main() -> int:
    parser = argparse.ArgumentParser(description="Check relative Markdown links and anchors.")
    parser.add_argument("--root", default=".", help="repository root (default: .)")
    parser.add_argument("--json", action="store_true", help="print the report as JSON")
    args = parser.parse_args()

    if not os.path.isdir(args.root):
        print(f"not a directory: {args.root}", file=sys.stderr)
        return 2

    docs = find_docs(args.root)
    result = build_result(args.root, docs)

    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=True))
        return 0 if result["ok"] else 1

    print(f"Checked {result['markdown_files']} Markdown files under {result['root']}")
    print(f"  relative links: {result['relative_links']} "
          f"({result['links_with_anchors']} with anchors)")
    print(f"  external links skipped: {result['external_skipped']}")
    if result["anchors_on_non_markdown"]:
        print(f"  anchors on non-Markdown targets not checked: {result['anchors_on_non_markdown']}")

    if result["ok"]:
        print("OK: every relative link and anchor resolves")
        return 0

    print(f"FAIL: {len(result['failures'])} broken")
    for item in result["failures"]:
        print(f"  {item['file']}:{item['line']} -> {item['target']} ({item['reason']})")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
