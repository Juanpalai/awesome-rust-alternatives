#!/usr/bin/env python3
"""Whole-catalog checker for RustAlternatives.

Usage: python3 tools/check_catalog.py .   (from the repository root)

Checks every categories/*.md page: 10-cell table rows, alphabetical order,
description/bullet word limits, duplicate project names across pages, and that
the README table lists every page with the right count.
"""
import os
import re
import sys

MAX_DESC = 25
MAX_REASON = 12
CAT_RE = re.compile(r"^\| [A-Za-z0-9]")


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def words(text):
    plain = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    return len(plain.split())


def main(root):
    cat_dir = os.path.join(root, "categories")
    problems = []
    totals = {}
    seen = {}

    for name in sorted(os.listdir(cat_dir)):
        if not name.endswith(".md"):
            continue
        path = os.path.join(cat_dir, name)
        rows = []
        in_table = False
        for lineno, line in enumerate(open(path, encoding="utf-8"), 1):
            line = line.rstrip("\n")
            if line.startswith("| Project") or line.startswith("| Rust alternative"):
                in_table = True
                continue
            if in_table and line.startswith("|---"):
                continue
            if in_table and line.startswith("|") and not line.startswith("| "):
                in_table = False
                continue
            if in_table and line.startswith("| ") and "|" in line[2:]:
                c = cells(line)
                if len(c) != 10:
                    problems.append(f"{name}:{lineno}: {len(c)} cells")
                    continue
                rows.append((lineno, c))
            elif in_table and not line.startswith("|"):
                in_table = False

        prev = None
        for lineno, c in rows:
            pname = c[0]
            key = pname.lower()
            if key in seen:
                problems.append(f"{name}:{lineno}: duplicate '{pname}' (also {seen[key]})")
            seen[key] = f"{name}:{lineno}"
            if words(c[2]) > MAX_DESC:
                problems.append(f"{name}:{lineno}: description {words(c[2])} words")
            if not c[3] or not c[4] or not c[5] or not c[6] or not c[7]:
                problems.append(f"{name}:{lineno}: empty column")
            if prev and pname.lower() < prev.lower():
                problems.append(f"{name}:{lineno}: order, '{pname}' after '{prev}'")
            prev = pname

        text = open(path, encoding="utf-8").read()
        for match in re.finditer(r"^- \*\*(.+?)\*\* — (.+)$", text, re.M):
            if words(match.group(2)) > MAX_REASON:
                problems.append(f"{name}: bullet '{match.group(1)}' {words(match.group(2))} words")
        if "Data checked:" not in text:
            problems.append(f"{name}: missing 'Data checked' line")
        if not text.rstrip().endswith("[Back to the catalog](../README.md)"):
            problems.append(f"{name}: missing back link")
        totals[name] = len(rows)

    readme = open(os.path.join(root, "README.md"), encoding="utf-8").read()
    for link, count in re.findall(r"\| .*?\[.*?\]\(categories/([a-z0-9-]+\.md)\) \| (\d+) \|", readme):
        if link not in totals:
            problems.append(f"README: link to missing {link}")
        elif totals[link] != int(count):
            problems.append(f"README: {link} says {count}, page has {totals[link]}")
    for name in totals:
        if f"categories/{name}" not in readme:
            problems.append(f"README: no link to {name}")

    grand = sum(totals.values())
    declared = re.search(r"All (\d+) entries", readme)
    if declared and int(declared.group(1)) != grand:
        problems.append(f"README: says {declared.group(1)} entries, catalog has {grand}")

    print(f"{len(totals)} pages, {grand} entries")
    for name, n in sorted(totals.items()):
        print(f"  {n:3d}  {name}")
    print("PASS" if not problems else f"FAIL ({len(problems)})")
    for p in problems:
        print("  " + p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
