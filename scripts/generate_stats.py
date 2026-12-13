#!/usr/bin/env python3
"""Sync live upstream pull requests into krapplehu/README.md."""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

USERNAME = os.environ.get("GITHUB_USERNAME", "krapplehu")
TOKEN = os.environ.get("GITHUB_TOKEN", "").strip()
ROOT = Path(__file__).resolve().parent.parent


def gh_get(path: str) -> dict | list:
    clean = path.lstrip("/")
    if not TOKEN and shutil.which("gh"):
        out = subprocess.check_output(["gh", "api", clean], text=True)
        return json.loads(out)
    url = f"https://api.github.com/{clean}"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": f"{USERNAME}-profile-sync",
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> int:
    try:
        pr_query = urllib.parse.quote(f"author:{USERNAME} type:pr")
        pr_search = gh_get(f"search/issues?q={pr_query}&sort=created&order=desc&per_page=40")
    except urllib.error.URLError as exc:
        print(f"GitHub API request failed: {exc}", file=sys.stderr)
        return 1

    rows = []
    for item in pr_search.get("items", []):
        parts = item.get("repository_url", "").rstrip("/").split("/")
        if len(parts) < 2:
            continue
        full_repo = f"{parts[-2]}/{parts[-1]}"
        if full_repo.lower().startswith(f"{USERNAME.lower()}/"):
            continue
        pr_info = item.get("pull_request") or {}
        is_merged = bool(pr_info.get("merged_at"))
        state = "merged" if is_merged else item.get("state", "open").lower()
        if state == "closed" and not is_merged:
            continue
        safe_title = item["title"].replace("|", "\\|")
        rows.append(
            f'| `{full_repo}` | [#{item["number"]}: {safe_title}]({item["html_url"]}) | `{state}` |'
        )

    readme_path = ROOT / "README.md"
    content = readme_path.read_text(encoding="utf-8")
    start_marker = "<!-- UPSTREAM_PRS:START -->"
    end_marker = "<!-- UPSTREAM_PRS:END -->"
    table = "\n".join(
        ["| Repository | Pull Request | Status |", "| --- | --- | --- |"] + rows[:25]
    )
    updated = re.sub(
        rf"{re.escape(start_marker)}.*?{re.escape(end_marker)}",
        f"{start_marker}\n{table}\n{end_marker}",
        content,
        flags=re.DOTALL,
    )
    readme_path.write_text(updated, encoding="utf-8")
    print(f"Synced {len(rows)} upstream PRs into README.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
