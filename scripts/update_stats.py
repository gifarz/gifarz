#!/usr/bin/env python3
"""Refresh the GitHub stats strip used by the gifarz/gifarz profile README.

Reads live data from the GitHub GraphQL and REST APIs, then regenerates:
  assets/stats-dark.svg
  assets/stats-light.svg

Requires a GITHUB_TOKEN environment variable (the workflow provides one).
"""

from __future__ import annotations

import json
import os
import sys
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
LOGIN = "gifarz"
USER_AGENT = "gifarz-profile-stats"

FONT_SANS = "'Inter', 'Segoe UI', 'Helvetica Neue', Arial, sans-serif"
FONT_MONO = "'JetBrains Mono', 'SFMono-Regular', Menlo, Consolas, monospace"


def github_request(url: str, token: str, *, payload: dict | None = None) -> dict:
    data = None
    headers = {
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {token}",
        "User-Agent": USER_AGENT,
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as response:
        return json.load(response)


def fetch_stats(token: str) -> dict[str, int]:
    query = """
    query($login: String!) {
      user(login: $login) {
        repositories(privacy: PUBLIC, ownerAffiliations: OWNER, first: 1) {
          totalCount
        }
        contributionsCollection {
          contributionCalendar {
            totalContributions
            weeks {
              contributionDays { contributionCount }
            }
          }
        }
      }
    }
    """
    data = github_request(
        "https://api.github.com/graphql",
        token,
        payload={"query": query, "variables": {"login": LOGIN}},
    )
    if data.get("errors"):
        raise RuntimeError(f"GraphQL errors: {data['errors']}")
    user = data["data"]["user"]

    contributions = user["contributionsCollection"]["contributionCalendar"]
    days = [
        day
        for week in contributions["weeks"]
        for day in week["contributionDays"]
    ]

    search_url = (
        "https://api.github.com/search/issues?"
        + urllib.parse.urlencode(
            {"q": f"author:{LOGIN} type:pr is:merged", "per_page": 1}
        )
    )
    merged = github_request(search_url, token)

    return {
        "repos": int(user["repositories"]["totalCount"]),
        "contributions": int(contributions["totalContributions"]),
        "merged_prs": int(merged["total_count"]),
        "active_days": sum(1 for day in days if day["contributionCount"] > 0),
    }


ICONS = {
    "repos": (
        '<rect x="3.5" y="4" width="17" height="16" rx="3.5"/>'
        '<path d="M3.5 9h17"/>'
        '<path d="M8 13h8M8 16.5h5"/>'
    ),
    "pulse": '<path d="M3 12h4l2.6-6.5 4.3 13 2.6-6.5H21"/>',
    "merge": (
        '<circle cx="6" cy="6" r="2.4"/>'
        '<circle cx="18" cy="18" r="2.4"/>'
        '<path d="M6 8.4v11.1"/>'
        '<path d="M18 15.6V9a3 3 0 0 0-3-3h-4.5"/>'
        '<path d="M12.5 3.2 10 6l2.5 2.8"/>'
    ),
    "calendar": (
        '<rect x="3.5" y="5.5" width="17" height="15" rx="3.5"/>'
        '<path d="M3.5 10.5h17M8.5 3.5v4M15.5 3.5v4"/>'
    ),
}

METRICS = (
    {"key": "repos", "icon": "repos", "label": "Public repositories", "dark": "#60A5FA", "light": "#2563EB"},
    {"key": "contributions", "icon": "pulse", "label": "Contributions · 1 year", "dark": "#22D3EE", "light": "#0891B2"},
    {"key": "merged_prs", "icon": "merge", "label": "Merged pull requests", "dark": "#A78BFA", "light": "#7C3AED"},
    {"key": "active_days", "icon": "calendar", "label": "Active days · 1 year", "dark": "#34D399", "light": "#059669"},
)


def stats_svg(stats: dict[str, int], theme: str) -> str:
    dark = theme == "dark"
    title_color = "#F8FAFC" if dark else "#0F172A"
    label_color = "#CBD5E1" if dark else "#475569"
    tile_fill = "#0B1222" if dark else "#FFFFFF"
    tile_stroke = "#26344F" if dark else "#DDE5F0"
    glow_opacity = "0.20" if dark else "0.11"
    icon_bg_opacity = "0.14" if dark else "0.10"
    alt_text = "GitHub stats for Gifar: " + ", ".join(
        f"{stats[m['key']]:,} {m['label'].lower()}" for m in METRICS
    )

    defs = []
    tiles = []
    for i, metric in enumerate(METRICS):
        accent = metric["dark"] if dark else metric["light"]
        value = f"{stats[metric['key']]:,}"
        label = metric["label"]
        x = 24 + i * 312
        y = 16
        defs.append(
            f'    <radialGradient id="glow{i}" cx="0.5" cy="0.5" r="0.5">\n'
            f'      <stop offset="0" stop-color="{accent}" stop-opacity="{glow_opacity}"/>\n'
            f'      <stop offset="1" stop-color="{accent}" stop-opacity="0"/>\n'
            f"    </radialGradient>\n"
            f'    <clipPath id="tile{i}"><rect x="{x}" y="{y}" width="296" height="134" rx="22"/></clipPath>'
        )
        tiles.append(
            f"""  <g>
    <g clip-path="url(#tile{i})">
      <rect x="{x}" y="{y}" width="296" height="134" rx="22" fill="{tile_fill}"/>
      <circle cx="{x + 282}" cy="{y + 4}" r="92" fill="url(#glow{i})"/>
    </g>
    <rect x="{x + 0.75}" y="{y + 0.75}" width="294.5" height="132.5" rx="21.25" fill="none" stroke="{tile_stroke}" stroke-width="1.5"/>
    <circle cx="{x + 252}" cy="{y + 40}" r="18" fill="{accent}" fill-opacity="{icon_bg_opacity}"/>
    <g transform="translate({x + 241.5}, {y + 29.5}) scale(0.875)" fill="none" stroke="{accent}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
      {ICONS[metric['icon']]}
    </g>
    <text x="{x + 28}" y="{y + 72}" font-family="{FONT_SANS}" font-size="50" font-weight="800" letter-spacing="-1.6" fill="{title_color}">{value}</text>
    <text x="{x + 28}" y="{y + 106}" font-family="{FONT_SANS}" font-size="17" font-weight="600" fill="{label_color}">{label}</text>
  </g>"""
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 166" width="1280" height="166" role="img" aria-labelledby="statsTitle">
  <title id="statsTitle">{alt_text}</title>
  <defs>
{chr(10).join(defs)}
  </defs>
{chr(10).join(tiles)}
</svg>
"""


def main() -> None:
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        print("GITHUB_TOKEN is required", file=sys.stderr)
        sys.exit(1)

    stats = fetch_stats(token)
    print("Fetched stats:", stats)

    for theme in ("dark", "light"):
        target = ASSETS / f"stats-{theme}.svg"
        content = stats_svg(stats, theme)
        old = target.read_text(encoding="utf-8") if target.exists() else None
        if old == content:
            print(f"unchanged {target.relative_to(ROOT)}")
        else:
            target.write_text(content, encoding="utf-8", newline="\n")
            print(f"wrote {target.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
