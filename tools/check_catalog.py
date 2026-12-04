#!/usr/bin/env python3
"""Whole-catalog checker for Awesome Rust Alternatives.

Usage: python3 tools/check_catalog.py .   (from the repository root)

Checks every categories/*.md page: 10-cell table rows, alphabetical order,
description/bullet word limits, duplicate project names, and that the README
awesome list stays in sync with the category pages and counts.
"""
import os
import re
import sys

MAX_DESC = 25
MAX_REASON = 12
CAT_RE = re.compile(r"^\| [A-Za-z0-9]")
ENTRY_RE = re.compile(r"^- \[([^\]]+)\]\((https?://[^)]+)\) - (.+)$")
COUNT_RE = re.compile(r"\[([^\]]+)\]\(categories/([a-z0-9-]+\.md)\) \((\d+)\)")


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def words(text):
    plain = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    return len(plain.split())


def parse_categories(root):
    cat_dir = os.path.join(root, "categories")
    pages = {}
    problems = []
    totals = {}
    seen = {}

    for name in sorted(os.listdir(cat_dir)):
        if not name.endswith(".md"):
            continue
        path = os.path.join(cat_dir, name)
        text = open(path, encoding="utf-8").read()
        lines = text.splitlines()
        title = lines[0][2:].strip() if lines and lines[0].startswith("# ") else name
        rows = []
        in_table = False
        for lineno, line in enumerate(lines, 1):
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

        for match in re.finditer(r"^- \*\*(.+?)\*\* — (.+)$", text, re.M):
            if words(match.group(2)) > MAX_REASON:
                problems.append(f"{name}: bullet '{match.group(1)}' {words(match.group(2))} words")
        if "Data checked:" not in text:
            problems.append(f"{name}: missing 'Data checked' line")
        if not text.rstrip().endswith("[Back to the catalog](../README.md)"):
            problems.append(f"{name}: missing back link")

        pages[title] = {"file": name, "rows": rows}
        totals[name] = len(rows)

    return pages, totals, problems


def parse_readme(path, titles):
    sections = {}
    problems = []
    current = None
    for lineno, line in enumerate(open(path, encoding="utf-8"), 1):
        line = line.rstrip("\n")
        if line.startswith("## "):
            title = line[3:].strip()
            current = title if title in titles else None
            if current:
                sections[current] = []
            continue
        if current and line.startswith("- ["):
            match = ENTRY_RE.match(line)
            if not match:
                problems.append(f"README:{lineno}: invalid entry format")
                continue
            name, url, desc = match.group(1), match.group(2), match.group(3)
            if not desc[:1].isupper():
                problems.append(f"README:{lineno}: description must start uppercase")
            if not desc.endswith("."):
                problems.append(f"README:{lineno}: description must end with a period")
            sections[current].append((lineno, name, url, desc))
    return sections, problems


def main(root):
    pages, totals, problems = parse_categories(root)
    readme_path = os.path.join(root, "README.md")
    readme = open(readme_path, encoding="utf-8").read()

    sections, readme_problems = parse_readme(readme_path, set(pages))
    problems.extend(readme_problems)

    grand = sum(totals.values())

    for title, page in sorted(pages.items()):
        name = page["file"]
        rows = page["rows"]
        entries = sections.get(title)
        if entries is None:
            problems.append(f"README: missing section '{title}'")
            continue

        row_by_name = {c[0].lower(): c for _, c in rows}
        entry_by_name = {e[1].lower(): e for e in entries}

        seen_entries = set()
        prev = None
        for lineno, ename, eurl, _ in entries:
            key = ename.lower()
            if key in seen_entries:
                problems.append(f"README:{lineno}: duplicate entry '{ename}'")
            seen_entries.add(key)
            if prev and key < prev:
                problems.append(f"README:{lineno}: order, '{ename}' after '{prev}' in '{title}'")
            prev = key
            row = row_by_name.get(key)
            if not row:
                problems.append(f"README:{lineno}: entry '{ename}' has no category row")
                continue
            repo_m = re.search(r"\((https?://[^)]+)\)", row[9])
            repo = repo_m.group(1) if repo_m else ""
            if repo and eurl != repo:
                problems.append(f"README:{lineno}: '{ename}' URL does not match {name}")

        for lineno, c in rows:
            if c[0].lower() not in entry_by_name:
                problems.append(f"README: missing entry for '{c[0]}' in '{title}'")

        if f"categories/{name}" not in readme:
            problems.append(f"README: no link to categories/{name}")

    for match in COUNT_RE.finditer(readme):
        label, name, count = match.group(1), match.group(2), int(match.group(3))
        if name not in totals:
            problems.append(f"README: link to missing {name}")
        elif totals[name] != count:
            problems.append(f"README: {name} says {count}, page has {totals[name]}")

    declared = re.search(r"(\d+) entries across (\d+) categories", readme)
    if not declared:
        problems.append("README: missing 'N entries across N categories' line")
    else:
        if int(declared.group(1)) != grand:
            problems.append(f"README: says {declared.group(1)} entries, catalog has {grand}")
        if int(declared.group(2)) != len(totals):
            problems.append(f"README: says {declared.group(2)} categories, catalog has {len(totals)}")

    about_path = os.path.join(root, "docs", "about.md")
    if os.path.exists(about_path):
        about = open(about_path, encoding="utf-8").read()
        about_total = re.search(r"All (\d+) entries", about)
        if about_total and int(about_total.group(1)) != grand:
            problems.append(f"docs/about.md: says {about_total.group(1)} entries, catalog has {grand}")

    print(f"{len(totals)} pages, {grand} entries")
    for name, n in sorted(totals.items()):
        print(f"  {n:3d}  {name}")
    print("PASS" if not problems else f"FAIL ({len(problems)})")
    for p in problems:
        print("  " + p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
