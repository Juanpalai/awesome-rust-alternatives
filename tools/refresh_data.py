#!/usr/bin/env python3
"""Refresh stars and last-activity dates in data/catalog.json from the source hosts.

Usage (from the repository root):

  python3 tools/refresh_data.py                 refresh stars and last activity
  python3 tools/refresh_data.py --only stars    refresh one field (stars or activity)
  python3 tools/refresh_data.py --dry-run       print the changes without saving

Reads public APIs for GitHub, GitLab and Codeberg. For GitHub it uses the
GITHUB_TOKEN or GH_TOKEN environment variable, or `gh auth token` when available.
Last activity is the month of the newest commit on the default branch.
It never edits descriptions, licenses, platforms or maturity: those need a human check.
After refreshing, run tools/build_catalog.py to regenerate the pages.
"""
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

CATALOG = os.path.join("data", "catalog.json")


def github_token():
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        return token
    try:
        return subprocess.run(["gh", "auth", "token"], capture_output=True, text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return None


def get_json(url, headers=None):
    req = urllib.request.Request(url, headers={"User-Agent": "catalog-refresh", **(headers or {})})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.load(resp)
        except urllib.error.HTTPError as err:
            if err.code in (403, 429, 502, 503) and attempt < 2:
                time.sleep(5 * (attempt + 1))
                continue
            raise
    return None


def split_repo(url):
    parts = urllib.parse.urlparse(url)
    return parts.netloc.lower(), parts.path.strip("/")


def fetch(url, token):
    """Return (stars, 'YYYY-MM') for a repository URL; either may be None."""
    host, path = split_repo(url)
    if host == "github.com":
        headers = {"Accept": "application/vnd.github+json"}
        if token:
            headers["Authorization"] = f"Bearer {token}"
        repo = get_json(f"https://api.github.com/repos/{path}", headers)
        commits = get_json(f"https://api.github.com/repos/{path}/commits?per_page=1", headers)
        date = commits[0]["commit"]["committer"]["date"][:7] if commits else None
        return repo["stargazers_count"], date
    if host.startswith("gitlab."):
        base = f"https://{host}/api/v4/projects/{urllib.parse.quote(path, safe='')}"
        repo = get_json(base)
        commits = get_json(base + "/repository/commits?per_page=1")
        return repo.get("star_count"), (commits[0]["committed_date"][:7] if commits else None)
    if host == "codeberg.org":
        base = f"https://codeberg.org/api/v1/repos/{path}"
        repo = get_json(base)
        commits = get_json(base + "/commits?limit=1&stat=false&verification=false&files=false")
        return repo.get("stars_count"), (commits[0]["commit"]["committer"]["date"][:7] if commits else None)
    return None, None


def main(argv):
    dry = "--dry-run" in argv
    only = argv[argv.index("--only") + 1] if "--only" in argv else None
    if only not in (None, "stars", "activity"):
        print("--only must be 'stars' or 'activity'")
        return 2
    with open(CATALOG, encoding="utf-8") as fh:
        data = json.load(fh)
    token = github_token()
    failures = 0
    for e in data["entries"]:
        try:
            stars, date = fetch(e["repo_url"], token)
        except Exception as err:  # keep going; report at the end
            failures += 1
            print(f"FAILED {e['name']}: {err}")
            continue
        if only in (None, "stars") and stars is not None and stars != e.get("stars"):
            print(f"{e['name']}: stars {e.get('stars')} -> {stars}")
            e["stars"] = stars
        if only in (None, "activity") and date and date != e["last_activity"]:
            print(f"{e['name']}: last activity {e['last_activity']} -> {date}")
            e["last_activity"] = date
    if not dry:
        with open(CATALOG, "w", encoding="utf-8") as fh:
            json.dump(data, fh, indent=1, ensure_ascii=False)
            fh.write("\n")
    print(f"Done with {failures} failure(s)." + (" (dry run, nothing saved)" if dry else ""))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
