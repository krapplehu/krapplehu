#!/usr/bin/env python3
"""Generate dark/light live GitHub telemetry SVGs and sync upstream PR table in README.md."""

from __future__ import annotations

import datetime as dt
import html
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
        "User-Agent": f"{USERNAME}-profile-stats",
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def truncate(text: str, limit: int) -> str:
    text = " ".join(text.split())
    if len(text) <= limit:
        return text
    return text[: limit - 1].rstrip() + "…"


def fetch_metrics() -> dict:
    user = gh_get(f"users/{USERNAME}")
    repos = gh_get(f"users/{USERNAME}/repos?per_page=100&type=owner")
    pr_query = urllib.parse.quote(f"author:{USERNAME} type:pr")
    pr_search = gh_get(f"search/issues?q={pr_query}&sort=created&order=desc&per_page=40")

    upstream_prs = []
    upstream_repos = set()
    merged_count = 0
    open_count = 0

    for item in pr_search.get("items", []):
        repo_url = item.get("repository_url", "")
        parts = repo_url.rstrip("/").split("/")
        if len(parts) < 2:
            continue
        full_repo = f"{parts[-2]}/{parts[-1]}"
        if full_repo.lower().startswith(f"{USERNAME.lower()}/"):
            continue
        pr_info = item.get("pull_request") or {}
        is_merged = bool(pr_info.get("merged_at"))
        state = "MERGED" if is_merged else item.get("state", "open").upper()
        if state == "CLOSED" and not is_merged:
            continue
        if is_merged:
            merged_count += 1
        elif state == "OPEN":
            open_count += 1
        upstream_repos.add(full_repo)
        upstream_prs.append(
            {
                "repo": full_repo,
                "number": item["number"],
                "title": item["title"],
                "state": state,
                "url": item["html_url"],
                "created_at": item.get("created_at", ""),
            }
        )

    lang_counts: dict[str, int] = {}
    for repo in repos:
        lang = repo.get("language")
        if not lang:
            continue
        weight = 1 if repo.get("fork") else 3
        lang_counts[lang] = lang_counts.get(lang, 0) + weight

    # Include languages of external upstream repos contributed to (forks often omit language in REST).
    for ext_repo in sorted(upstream_repos)[:12]:
        try:
            meta = gh_get(f"repos/{ext_repo}")
            lang = meta.get("language")
            if lang:
                lang_counts[lang] = lang_counts.get(lang, 0) + 2
        except urllib.error.URLError:
            pass

    sorted_langs = sorted(lang_counts.items(), key=lambda kv: (-kv[1], kv[0]))[:4]
    total_weight = sum(w for _, w in sorted_langs) or 1
    lang_palette = {
        "Go": "#00ADD8",
        "TypeScript": "#3178C6",
        "PHP": "#8892BF",
        "JavaScript": "#F1E05A",
        "Python": "#3572A5",
        "Shell": "#34D399",
        "Rust": "#DEA584",
    }
    languages = [
        {
            "name": name,
            "pct": round(weight * 100 / total_weight),
            "color": lang_palette.get(name, "#10B981"),
        }
        for name, weight in sorted_langs
    ]
    if languages:
        diff = 100 - sum(l["pct"] for l in languages)
        languages[0]["pct"] += diff

    return {
        "public_repos": int(user.get("public_repos", len(repos))),
        "upstream_pr_total": len(upstream_prs),
        "merged_prs": merged_count,
        "open_prs": open_count,
        "upstream_repo_count": len(upstream_repos),
        "languages": languages,
        "recent_prs": upstream_prs[:5],
        "all_prs": upstream_prs[:20],
        "updated": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
    }


def render_svg(data: dict, dark: bool) -> str:
    if dark:
        c = {
            "bg": "#0d1117",
            "panel": "#111827",
            "border": "#1f2937",
            "divider": "#1e293b",
            "title": "#f8fafc",
            "text": "#cbd5e1",
            "muted": "#64748b",
            "accent": "#34d399",
            "accent2": "#38bdf8",
            "pill_bg": "#0f172a",
            "open_bg": "#064e3b",
            "open_fg": "#6ee7b7",
            "merged_bg": "#3b0764",
            "merged_fg": "#d8b4fe",
            "bar_bg": "#1e293b",
        }
    else:
        c = {
            "bg": "#ffffff",
            "panel": "#f8fafc",
            "border": "#d0d7de",
            "divider": "#e2e8f0",
            "title": "#0f172a",
            "text": "#334155",
            "muted": "#64748b",
            "accent": "#059669",
            "accent2": "#0284c7",
            "pill_bg": "#ffffff",
            "open_bg": "#d1fae5",
            "open_fg": "#065f46",
            "merged_bg": "#f3e8ff",
            "merged_fg": "#6b21a8",
            "bar_bg": "#e2e8f0",
        }

    # Stacked language bar (width 310px)
    bar_x = 0.0
    bar_w = 310.0
    bar_rects = []
    legend_items = []
    lx = 0.0
    for lang in data["languages"]:
        seg_w = max(6.0, bar_w * lang["pct"] / 100.0)
        if bar_x + seg_w > bar_w:
            seg_w = max(0.0, bar_w - bar_x)
        bar_rects.append(
            f'<rect x="{bar_x:.1f}" y="0" width="{seg_w:.1f}" height="8" fill="{lang["color"]}"/>'
        )
        bar_x += seg_w
        label = f'{lang["name"]} {lang["pct"]}%'
        legend_items.append(
            f'<circle cx="{lx + 4:.1f}" cy="24" r="3.5" fill="{lang["color"]}"/>'
            f'<text x="{lx + 12:.1f}" y="27.5" class="mono" font-size="10" fill="{c["text"]}">{html.escape(label)}</text>'
        )
        lx += len(label) * 6.3 + 20

    # Right panel PR rows
    pr_rows = []
    for idx, pr in enumerate(data["recent_prs"]):
        y = 56 + idx * 34
        is_merged = pr["state"] == "MERGED"
        badge_bg = c["merged_bg"] if is_merged else c["open_bg"]
        badge_fg = c["merged_fg"] if is_merged else c["open_fg"]
        badge_txt = "MERGED" if is_merged else "OPEN"
        repo_name = truncate(pr["repo"], 36)
        pr_num = f'#{pr["number"]}'
        pr_title = truncate(pr["title"], 58)
        sep = (
            f'<line x1="18" y1="{y + 22}" x2="468" y2="{y + 22}" stroke="{c["divider"]}" stroke-width="0.8"/>'
            if idx < len(data["recent_prs"]) - 1
            else ""
        )
        pr_rows.append(
            f"""      <g>
        <rect x="18" y="{y - 10}" width="52" height="17" rx="4" fill="{badge_bg}"/>
        <text x="44" y="{y + 2}" text-anchor="middle" class="mono" font-size="9.5" font-weight="700" fill="{badge_fg}">{badge_txt}</text>
        <text x="80" y="{y + 1}" class="mono" font-size="11" font-weight="600" fill="{c["title"]}">{html.escape(repo_name)}</text>
        <text x="468" y="{y + 1}" text-anchor="end" class="mono" font-size="10.5" font-weight="600" fill="{c["accent2"]}">{html.escape(pr_num)}</text>
        <text x="80" y="{y + 15}" class="sans" font-size="10.5" fill="{c["muted"]}">{html.escape(pr_title)}</text>
        {sep}
      </g>"""
        )

    if not pr_rows:
        pr_rows.append(
            f'      <text x="18" y="72" class="mono" font-size="11" fill="{c["muted"]}">No external PRs indexed yet.</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="900" height="252" viewBox="0 0 900 252" role="img" aria-label="Krapple Live GitHub Activity">
  <defs>
    <clipPath id="langClip"><rect x="0" y="0" width="310" height="8" rx="4"/></clipPath>
  </defs>
  <style>
    .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, "Liberation Mono", monospace; }}
    .sans {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; }}
  </style>

  <rect x="0.5" y="0.5" width="899" height="251" rx="14" fill="{c["bg"]}" stroke="{c["border"]}" stroke-width="1"/>

  <!-- Left Panel: Engineering Snapshot -->
  <g transform="translate(20, 18)">
    <rect x="0" y="0" width="356" height="216" rx="10" fill="{c["panel"]}" stroke="{c["border"]}" stroke-width="1"/>
    <text x="20" y="28" class="mono" font-size="11" font-weight="700" fill="{c["muted"]}" letter-spacing="0.8">GITHUB SNAPSHOT</text>
    <text x="336" y="28" text-anchor="end" class="mono" font-size="10.5" fill="{c["accent"]}">@{html.escape(USERNAME)}</text>
    <line x1="20" y1="39" x2="336" y2="39" stroke="{c["divider"]}" stroke-width="1"/>

    <!-- 3 metric boxes -->
    <g transform="translate(20, 52)">
      <rect x="0" y="0" width="98" height="64" rx="8" fill="{c["pill_bg"]}" stroke="{c["border"]}" stroke-width="0.9"/>
      <text x="49" y="30" text-anchor="middle" class="sans" font-size="24" font-weight="800" fill="{c["title"]}">{data["upstream_pr_total"]}</text>
      <text x="49" y="49" text-anchor="middle" class="mono" font-size="9.5" fill="{c["muted"]}">UPSTREAM PRs</text>

      <rect x="109" y="0" width="98" height="64" rx="8" fill="{c["pill_bg"]}" stroke="{c["border"]}" stroke-width="0.9"/>
      <text x="158" y="30" text-anchor="middle" class="sans" font-size="24" font-weight="800" fill="{c["accent"]}">{data["upstream_repo_count"]}</text>
      <text x="158" y="49" text-anchor="middle" class="mono" font-size="9.5" fill="{c["muted"]}">OSS PROJECTS</text>

      <rect x="218" y="0" width="98" height="64" rx="8" fill="{c["pill_bg"]}" stroke="{c["border"]}" stroke-width="0.9"/>
      <text x="267" y="30" text-anchor="middle" class="sans" font-size="24" font-weight="800" fill="{c["accent2"]}">{data["public_repos"]}</text>
      <text x="267" y="49" text-anchor="middle" class="mono" font-size="9.5" fill="{c["muted"]}">PUBLIC REPOS</text>
    </g>

    <!-- Language breakdown -->
    <text x="20" y="142" class="mono" font-size="10.5" font-weight="600" fill="{c["muted"]}">PRIMARY STACK</text>
    <g transform="translate(20, 152)">
      <rect x="0" y="0" width="310" height="8" rx="4" fill="{c["bar_bg"]}"/>
      <g clip-path="url(#langClip)">
        {"".join(bar_rects)}
      </g>
      {"".join(legend_items)}
    </g>

    <text x="20" y="203" class="mono" font-size="9.5" fill="{c["muted"]}">Auto-updated · {html.escape(data["updated"])}</text>
  </g>

  <!-- Right Panel: Live Upstream PR Feed -->
  <g transform="translate(394, 18)">
    <rect x="0" y="0" width="486" height="216" rx="10" fill="{c["panel"]}" stroke="{c["border"]}" stroke-width="1"/>
    <text x="18" y="28" class="mono" font-size="11" font-weight="700" fill="{c["muted"]}" letter-spacing="0.8">RECENT UPSTREAM PULL REQUESTS</text>
    <text x="468" y="28" text-anchor="end" class="mono" font-size="10.5" fill="{c["accent"]}">{data["open_prs"]} open · {data["merged_prs"]} merged</text>
    <line x1="18" y1="39" x2="468" y2="39" stroke="{c["divider"]}" stroke-width="1"/>
{chr(10).join(pr_rows)}
  </g>
</svg>
"""


def update_readme_prs(data: dict) -> None:
    readme_path = ROOT / "README.md"
    if not readme_path.exists():
        return
    content = readme_path.read_text(encoding="utf-8")
    start_marker = "<!-- UPSTREAM_PRS:START -->"
    end_marker = "<!-- UPSTREAM_PRS:END -->"
    if start_marker not in content or end_marker not in content:
        return

    lines = [
        "| Repository | Pull Request | Status |",
        "| --- | --- | --- |",
    ]
    for pr in data["all_prs"]:
        badge = (
            "![Merged](https://img.shields.io/badge/merged-8957e5?style=flat-square)"
            if pr["state"] == "MERGED"
            else "![Open](https://img.shields.io/badge/open-238636?style=flat-square)"
        )
        safe_title = pr["title"].replace("|", "\\|")
        lines.append(
            f'| `{pr["repo"]}` | [#{pr["number"]}: {safe_title}]({pr["url"]}) | {badge} |'
        )
    table = "\n".join(lines)
    updated = re.sub(
        rf"{re.escape(start_marker)}.*?{re.escape(end_marker)}",
        f"{start_marker}\n{table}\n{end_marker}",
        content,
        flags=re.DOTALL,
    )
    readme_path.write_text(updated, encoding="utf-8")


def main() -> int:
    try:
        data = fetch_metrics()
    except urllib.error.URLError as exc:
        print(f"GitHub API request failed: {exc}", file=sys.stderr)
        return 1

    assets = ROOT / "assets"
    assets.mkdir(parents=True, exist_ok=True)
    (assets / "stats-dark.svg").write_text(render_svg(data, dark=True), encoding="utf-8")
    (assets / "stats-light.svg").write_text(render_svg(data, dark=False), encoding="utf-8")
    update_readme_prs(data)
    print(
        f"Updated stats SVGs and README PR table: {data['upstream_pr_total']} upstream PRs "
        f"({data['open_prs']} open, {data['merged_prs']} merged) across {data['upstream_repo_count']} repos."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
