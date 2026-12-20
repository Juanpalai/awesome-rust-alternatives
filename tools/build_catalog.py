#!/usr/bin/env python3
"""Generate the catalog pages from data/catalog.json.

data/catalog.json is the single source of truth. This script writes:

  - categories/*.md          (table, "Why choose it", notes)
  - README.md                (category sections, counts, footnote lines)
  - docs/about.md            (entry total and the Highlights list)

Usage (from the repository root):

  python3 tools/build_catalog.py           rewrite the generated files
  python3 tools/build_catalog.py --check   fail if a generated file is stale

Stdlib only; no install step.
"""
import json
import os
import re
import sys

HEADER = ("| Rust alternative | Replaces | What it does | Platforms | Interface | License "
          "| Last activity | Maturity | Download | Repo |")
SEPARATOR = "|---|---|---|---|---|---|---|---|---|---|"
HIGHLIGHT_COUNT = 10
REQUIRED = ("name", "category", "replaces", "description", "platforms", "interface", "license",
            "last_activity", "maturity", "download_label", "download_url", "repo_label",
            "repo_url", "alternative_to")


def load(root):
    with open(os.path.join(root, "data", "catalog.json"), encoding="utf-8") as fh:
        return json.load(fh)


def sort_key(entry):
    return entry["name"].lower()


def validate(data):
    problems = []
    files = {c["file"] for c in data["categories"]}
    for e in data["entries"]:
        for key in REQUIRED:
            if not e.get(key):
                problems.append(f"{e.get('name', '?')}: missing '{key}'")
        if e.get("category") not in files:
            problems.append(f"{e.get('name')}: unknown category '{e.get('category')}'")
        if e.get("stars") is not None and not isinstance(e["stars"], int):
            problems.append(f"{e['name']}: stars must be an integer or null")
    return problems


def table_row(e):
    return "| " + " | ".join([
        e["name"], e["replaces"], e["description"], " · ".join(e["platforms"]),
        e["interface"], e["license"], e["last_activity"], e["maturity"],
        f"[{e['download_label']}]({e['download_url']})",
        f"[{e['repo_label']}]({e['repo_url']})",
    ]) + " |"


def ordered_notes(cat, entries):
    """Notes follow cat['notes_order'] (entry names or literal text); new notes go last."""
    by_name = {e["name"]: e["note"] for e in entries if e.get("note")}
    result = []
    for item in cat.get("notes_order", []):
        if item in by_name:
            result.append(by_name.pop(item))
        elif item not in {e["name"] for e in entries}:
            result.append(item)
    result += [by_name[name] for name in sorted(by_name, key=str.lower)]
    return result


def render_page(data, cat):
    entries = sorted((e for e in data["entries"] if e["category"] == cat["file"]), key=sort_key)
    out = [f"# {cat['title']}", "", cat["intro"], "", HEADER, SEPARATOR]
    out += [table_row(e) for e in entries]
    out += ["", "### Why choose it", ""]
    out += [f"- **{e['name']}** — {e['why']}" for e in entries if e.get("why")]
    notes = ordered_notes(cat, entries)
    if notes:
        out += ["", "### Notes", ""] + [f"- {n}" for n in notes]
    out += ["", f"Data checked: {data['meta']['checked']}.", "", "[Back to the catalog](../README.md)", ""]
    return "\n".join(out)


def render_readme(data, text):
    cats = {c["title"]: c for c in data["categories"]}
    counts = {c["file"]: sum(1 for e in data["entries"] if e["category"] == c["file"])
              for c in data["categories"]}
    lines = text.split("\n")
    out = []
    i = 0
    while i < len(lines):
        line = lines[i]
        out.append(line)
        if line.startswith("## ") and line[3:].strip() in cats:
            cat = cats[line[3:].strip()]
            i += 1
            while i < len(lines) and not lines[i].startswith("- ["):
                out.append(lines[i])
                i += 1
            while i < len(lines) and lines[i].startswith("- ["):
                i += 1
            for e in sorted((e for e in data["entries"] if e["category"] == cat["file"]), key=sort_key):
                out.append(f"- [{e['name']}]({e['repo_url']}) - {e['description']} "
                           f"Alternative to {e['alternative_to']}.")
            continue
        i += 1
    text = "\n".join(out)
    total = len(data["entries"])
    text = re.sub(r"\d+ entries across \d+ categories\. Data checked: [^.]+\.",
                  f"{total} entries across {len(data['categories'])} categories. "
                  f"Data checked: {data['meta']['checked']}.", text)
    by_file = {c["file"]: c for c in data["categories"]}
    for group in data["meta"]["groups"]:
        links = ", ".join(f"[{by_file[f]['title']}](categories/{f}) ({counts[f]})" for f in group["files"])
        text = re.sub(rf"^{re.escape(group['label'])}: .*$", f"{group['label']}: {links}.", text, flags=re.M)
    return text


def short_label(cat):
    label = cat["title"][0] + cat["title"][1:].lower()
    return label.replace(" tv ", " TV ")


def highlights(data):
    cats = {c["file"]: c for c in data["categories"]}
    ranked = [e for e in data["entries"] if isinstance(e.get("stars"), int)]
    ranked.sort(key=lambda e: (-e["stars"], e["name"].lower()))
    lines = []
    for e in ranked[:HIGHLIGHT_COUNT]:
        text = e.get("highlight") or e["description"]
        lines.append(f"- **[{e['name']}]({e['repo_url']})** — {text} *({short_label(cats[e['category']])})*")
    return lines


def render_about(data, text):
    total = len(data["entries"])
    text = re.sub(r"All \d+ entries were checked in \*\*[^*]+\*\*\.",
                  f"All {total} entries were checked in **{data['meta']['checked']}**.", text)
    start = text.index("## Highlights")
    end = text.index("## Inclusion criteria")
    block = ("## Highlights\n\n"
             f"The ten most-starred projects in this catalog, checked in {data['meta']['checked']}.\n\n"
             + "\n".join(highlights(data)) + "\n\n")
    return text[:start] + block + text[end:]


def outputs(root, data):
    result = {}
    for cat in data["categories"]:
        result[os.path.join("categories", cat["file"])] = render_page(data, cat)
    for rel, fn in (("README.md", render_readme), ("docs/about.md", render_about)):
        with open(os.path.join(root, rel), encoding="utf-8") as fh:
            result[rel] = fn(data, fh.read())
    return result


def main(argv):
    check = "--check" in argv
    args = [a for a in argv if not a.startswith("--")]
    root = args[0] if args else "."
    data = load(root)
    problems = validate(data)
    if problems:
        print("data/catalog.json is invalid:")
        for p in problems:
            print("  " + p)
        return 1
    stale = []
    for rel, content in outputs(root, data).items():
        path = os.path.join(root, rel)
        current = open(path, encoding="utf-8").read() if os.path.exists(path) else None
        if current != content:
            stale.append(rel)
            if not check:
                with open(path, "w", encoding="utf-8") as fh:
                    fh.write(content)
    if check:
        if stale:
            print("Generated files are out of date. Run: python3 tools/build_catalog.py")
            for rel in stale:
                print("  " + rel)
            return 1
        print("Generated files are up to date.")
        return 0
    print(f"Updated {len(stale)} file(s)." if stale else "Nothing to update.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
