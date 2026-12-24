#!/usr/bin/env python3
"""
Zero-dependency GitHub Telemetry & Language Distribution SVG Generator.
Generates Editorial Bento Dark & Light SVGs matching hero-dark.svg / hero-light.svg.
Works automatically in GitHub Actions with built-in GITHUB_TOKEN (no PAT required).
"""

from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import os
import re
import urllib.error
import urllib.request
from pathlib import Path

LANG_COLORS = {
    "Python": "#3572A5",
    "C++": "#f34b7d",
    "TypeScript": "#3178c6",
    "JavaScript": "#f1e05a",
    "T-SQL": "#e38c00",
    "TSQL": "#e38c00",
    "Rust": "#dea584",
    "CUDA": "#76B900",
    "C": "#555555",
    "Go": "#00ADD8",
    "Java": "#b07219",
    "Jupyter Notebook": "#DA5B0B",
    "Vue": "#41b883",
    "Shell": "#89e051",
}

DISPLAY_NAMES = {
    "TSQL": "T-SQL",
}

DEMO_STATS = {
    "username": "khoidesu",
    "public_repos": 23,
    "non_fork_repos": 21,
    "total_stars": 1,
    "commits_year": 124,
    "core_langs": 6,
    "active_since": "2022",
    "prs": 2,
    "updated": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d UTC"),
    "is_demo": False,
    "languages": [
        ("Python", 52.8, "#3572A5"),
        ("JavaScript", 30.4, "#f1e05a"),
        ("TypeScript", 11.4, "#3178c6"),
        ("T-SQL", 2.8, "#e38c00"),
        ("C++", 2.6, "#f34b7d"),
    ],
}


def github_request(url: str, token: str | None = None, payload: dict | None = None) -> dict | list:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "khoidesu-editorial-bento-telemetry",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    data = None
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers)
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def read_cached_commits(out_dir: Path) -> int:
    existing = out_dir / "telemetry-dark.svg"
    if not existing.exists():
        return 0
    try:
        txt = existing.read_text(encoding="utf-8")
        m = re.search(r"COMMITS \(1Y\)</text>\s*<text[^>]*>(\d+)</text>", txt)
        return int(m.group(1)) if m else 0
    except Exception:
        return 0


def fetch_github_data(username: str, token: str | None, out_dir: Path) -> dict:
    if not username or username.lower() in ("your-username", "demo"):
        return DEMO_STATS

    try:
        user_info = github_request(f"https://api.github.com/users/{username}", token)
    except Exception as exc:
        print(f"[warn] Could not fetch user '{username}' ({exc}); using cached defaults.")
        return DEMO_STATS

    repos = []
    page = 1
    while page <= 3:
        batch = github_request(
            f"https://api.github.com/users/{username}/repos?per_page=100&type=owner&sort=updated&page={page}",
            token,
        )
        if not isinstance(batch, list) or not batch:
            break
        repos.extend(batch)
        if len(batch) < 100:
            break
        page += 1

    non_forks = [r for r in repos if not r.get("fork")]
    total_stars = sum(int(r.get("stargazers_count", 0)) for r in repos)

    # Aggregate language bytes across owned non-fork repos.
    # Weight .ipynb at 0.12x and fold into Python so embedded base64 plots inside notebooks
    # don't drown out actual source code in Python, TypeScript, T-SQL, and C++.
    lang_bytes: dict[str, int] = {}
    excluded = {"HTML", "CSS", "Makefile", "CMake", "Dockerfile", "Mako", "PHP", "Shell"}
    for repo in non_forks[:35]:
        lang_url = repo.get("languages_url")
        if not lang_url:
            continue
        try:
            ldata = github_request(lang_url, token)
            if isinstance(ldata, dict):
                for lang, count in ldata.items():
                    if lang in excluded:
                        continue
                    if lang == "Jupyter Notebook":
                        lang_bytes["Python"] = lang_bytes.get("Python", 0) + max(int(int(count) * 0.22), 1)
                    else:
                        disp = DISPLAY_NAMES.get(lang, lang)
                        lang_bytes[disp] = lang_bytes.get(disp, 0) + int(count)
        except Exception:
            primary = repo.get("language")
            if primary and primary not in excluded:
                disp = "Python" if primary == "Jupyter Notebook" else DISPLAY_NAMES.get(primary, primary)
                lang_bytes[disp] = lang_bytes.get(disp, 0) + max(int(repo.get("size", 1)) * 512, 1024)

    commits_year = read_cached_commits(out_dir)
    prs_total = 0

    if token:
        query = """
        query($login: String!) {
          user(login: $login) {
            contributionsCollection {
              totalCommitContributions
              restrictedContributionsCount
            }
            pullRequests(states: [OPEN, CLOSED, MERGED]) { totalCount }
          }
        }
        """
        try:
            gql = github_request(
                "https://api.github.com/graphql",
                token,
                {"query": query, "variables": {"login": username}},
            )
            u = (gql.get("data") or {}).get("user") or {}
            cc = u.get("contributionsCollection") or {}
            commits_year = int(cc.get("totalCommitContributions", 0)) + int(
                cc.get("restrictedContributionsCount", 0)
            )
            prs_total = int((u.get("pullRequests") or {}).get("totalCount", 0))
        except Exception as exc:
            print(f"[warn] GraphQL query skipped ({exc}); using REST + cached metrics.")

    total_b = sum(lang_bytes.values())
    if total_b > 0:
        sorted_langs = sorted(lang_bytes.items(), key=lambda kv: kv[1], reverse=True)[:5]
        top_sum = sum(v for _, v in sorted_langs)
        languages = [
            (
                name,
                round(v * 100.0 / top_sum, 1),
                LANG_COLORS.get(name, "#58a6ff"),
            )
            for name, v in sorted_langs
        ]
    else:
        languages = DEMO_STATS["languages"]

    created_at = str(user_info.get("created_at") or "2022")[:4]

    return {
        "username": username,
        "public_repos": int(user_info.get("public_repos", len(repos))),
        "non_fork_repos": len(non_forks),
        "total_stars": total_stars,
        "commits_year": commits_year,
        "core_langs": max(len(lang_bytes), len(languages)),
        "active_since": created_at,
        "prs": prs_total,
        "updated": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d UTC"),
        "is_demo": False,
        "languages": languages,
    }


def fmt_num(n: int) -> str:
    if n >= 1000:
        return f"{n / 1000:.1f}k"
    return str(n)


def render_telemetry_svg(stats: dict, theme: str) -> str:
    dark = theme == "dark"
    bg = "#0d1117" if dark else "#ffffff"
    border = "#30363d" if dark else "#d0d7de"
    card_bg = "#161b22" if dark else "#f8fafc"
    card_border = "#21262d" if dark else "#e2e8f0"
    title_fg = "#f0f6fc" if dark else "#0f172a"
    sub_fg = "#8b949e" if dark else "#64748b"
    accent = "#38bdf8" if dark else "#0284c7"
    emerald = "#34d399" if dark else "#059669"
    indigo = "#818cf8" if dark else "#4f46e5"

    commits_label = fmt_num(stats["commits_year"]) if stats["commits_year"] > 0 else "Active"
    sixth_cell = (
        ("STARS EARNED", fmt_num(stats["total_stars"]), indigo)
        if stats.get("total_stars", 0) >= 10
        else ("PRIMARY TRACK", "DL · AI", indigo)
    )

    items = [
        ("COMMITS (1Y)", commits_label, accent),
        ("PUBLIC REPOS", fmt_num(stats["public_repos"]), emerald),
        ("ORIGINAL REPOS", fmt_num(stats.get("non_fork_repos", stats["public_repos"])), indigo),
        ("CORE LANGUAGES", f"{stats.get('core_langs', 5)}+", accent),
        ("ACTIVE SINCE", str(stats.get("active_since", "2022")), emerald),
        sixth_cell,
    ]

    cells_svg = []
    for idx, (label, val, col) in enumerate(items):
        col_idx = idx % 3
        row_idx = idx // 3
        x = 24 + col_idx * 182
        y = 66 + row_idx * 72
        cells_svg.append(
            f"""
    <g transform="translate({x}, {y})">
      <rect x="0" y="0" width="170" height="60" rx="10" fill="{card_bg}" stroke="{card_border}" stroke-width="1" />
      <rect x="12" y="14" width="3" height="32" rx="1.5" fill="{col}" />
      <text x="24" y="26" fill="{sub_fg}" font-size="10" font-weight="600" letter-spacing="0.5" class="mono">{html.escape(label)}</text>
      <text x="24" y="48" fill="{title_fg}" font-size="19" font-weight="700" class="sans">{html.escape(val)}</text>
    </g>"""
        )

    badge_text = "STARTER PREVIEW" if stats.get("is_demo") else f"SYNCED {stats['updated']}"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 580 232" width="100%" height="100%" role="img" aria-label="GitHub Engineering Telemetry">
  <style>
    .sans {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Helvetica, Arial, sans-serif; }}
    .mono {{ font-family: ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace; }}
  </style>
  <rect x="1" y="1" width="578" height="230" rx="14" fill="{bg}" stroke="{border}" stroke-width="1.4" />
  <text x="24" y="36" fill="{title_fg}" font-size="15" font-weight="700" class="sans">◈ Engineering &amp; Research Telemetry</text>
  <text x="554" y="35" text-anchor="end" fill="{sub_fg}" font-size="10.5" class="mono">{html.escape(badge_text)}</text>
  <line x1="24" y1="50" x2="556" y2="50" stroke="{card_border}" stroke-width="1" />
  {''.join(cells_svg)}
</svg>
"""


def render_languages_svg(stats: dict, theme: str) -> str:
    dark = theme == "dark"
    bg = "#0d1117" if dark else "#ffffff"
    border = "#30363d" if dark else "#d0d7de"
    track_bg = "#161b22" if dark else "#f1f5f9"
    divider = "#21262d" if dark else "#e2e8f0"
    title_fg = "#f0f6fc" if dark else "#0f172a"
    text_fg = "#c9d1d9" if dark else "#334155"
    sub_fg = "#8b949e" if dark else "#64748b"

    langs = stats["languages"]
    bar_width = 532.0
    cursor = 24.0
    segments = []
    for name, pct, color in langs:
        w = max(bar_width * (pct / 100.0), 6.0)
        if cursor + w > 24.0 + bar_width:
            w = max((24.0 + bar_width) - cursor, 2.0)
        segments.append(
            f'<rect x="{cursor:.1f}" y="66" width="{w:.1f}" height="12" fill="{color}" />'
        )
        cursor += w

    rows = []
    for idx, (name, pct, color) in enumerate(langs):
        col_idx = idx % 2
        row_idx = idx // 2
        x = 28 + col_idx * 268
        y = 110 + row_idx * 36
        bar_mini = max(min(224.0 * (pct / 100.0), 224.0), 6.0)
        rows.append(
            f"""
    <g transform="translate({x}, {y})">
      <circle cx="6" cy="6" r="5" fill="{color}" />
      <text x="18" y="10" fill="{text_fg}" font-size="12.5" font-weight="600" class="sans">{html.escape(name)}</text>
      <text x="242" y="10" text-anchor="end" fill="{sub_fg}" font-size="11.5" class="mono">{pct:.1f}%</text>
      <rect x="18" y="17" width="224" height="4" rx="2" fill="{track_bg}" />
      <rect x="18" y="17" width="{bar_mini:.1f}" height="4" rx="2" fill="{color}" />
    </g>"""
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 580 232" width="100%" height="100%" role="img" aria-label="Primary Languages Distribution">
  <defs>
    <clipPath id="barClip">
      <rect x="24" y="66" width="532" height="12" rx="6" />
    </clipPath>
  </defs>
  <style>
    .sans {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Helvetica, Arial, sans-serif; }}
    .mono {{ font-family: ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace; }}
  </style>
  <rect x="1" y="1" width="578" height="230" rx="14" fill="{bg}" stroke="{border}" stroke-width="1.4" />
  <text x="24" y="36" fill="{title_fg}" font-size="15" font-weight="700" class="sans">◇ Codebase Language Footprint</text>
  <text x="554" y="35" text-anchor="end" fill="{sub_fg}" font-size="10.5" class="mono">NON-FORK · IPYNB NORMALIZED</text>
  <line x1="24" y1="50" x2="556" y2="50" stroke="{divider}" stroke-width="1" />
  <rect x="24" y="66" width="532" height="12" rx="6" fill="{track_bg}" />
  <g clip-path="url(#barClip)">
    {''.join(segments)}
  </g>
  {''.join(rows)}
</svg>
"""


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate Editorial Bento GitHub telemetry SVGs.")
    parser.add_argument("--user", default=os.environ.get("GITHUB_ACTOR", "khoidesu"))
    parser.add_argument("--out-dir", default="assets/generated")
    args = parser.parse_args()

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    token = os.environ.get("GITHUB_TOKEN") or None
    stats = fetch_github_data(args.user, token, out_dir)

    (out_dir / "telemetry-dark.svg").write_text(render_telemetry_svg(stats, "dark"), encoding="utf-8")
    (out_dir / "telemetry-light.svg").write_text(render_telemetry_svg(stats, "light"), encoding="utf-8")
    (out_dir / "languages-dark.svg").write_text(render_languages_svg(stats, "dark"), encoding="utf-8")
    (out_dir / "languages-light.svg").write_text(render_languages_svg(stats, "light"), encoding="utf-8")
    print(f"[ok] Generated telemetry & language SVGs for @{args.user} in {out_dir}")


if __name__ == "__main__":
    main()
