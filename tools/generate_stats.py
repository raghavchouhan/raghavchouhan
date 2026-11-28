#!/usr/bin/env python3
"""Build assets/stats/stats.svg from real, public GitHub data.

- Standard library only, so the workflow needs no `pip install`.
- One GraphQL request: contribution calendar, public non-fork repos, stars, languages.
- `--offline` renders the same layout with dashes instead of numbers (used for the
  first commit, so the README never shows invented figures).
"""
import html
import json
import os
import sys
import urllib.request
from datetime import datetime, timezone

USER = os.environ.get("GH_USER") or os.environ.get("GITHUB_REPOSITORY_OWNER") or "raghavchouhan"
TOKEN = os.environ.get("GITHUB_TOKEN", "")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "stats", "stats.svg")

CHALK, AUB, AUB2 = "#ECE8F7", "#2A1647", "#3D2268"
LIME, PINK, COBALT, LILAC = "#CFEA3A", "#FF4FA3", "#3347FF", "#C9BFEA"
DISPLAY = "Georgia, 'Times New Roman', 'Liberation Serif', serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"
LANG_COLORS = [PINK, COBALT, LIME, AUB, "#8E9BFF", LILAC]

QUERY = """
query($login: String!) {
  user(login: $login) {
    repositories(ownerAffiliations: OWNER, privacy: PUBLIC, isFork: false, first: 100) {
      totalCount
      nodes {
        stargazerCount
        languages(first: 8, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name } }
        }
      }
    }
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}
"""


def esc(s):
    return html.escape(str(s), quote=False)


def fetch():
    if not TOKEN:
        sys.exit("GITHUB_TOKEN is not set. Run this inside the workflow, or export a token.")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": USER}}).encode(),
        headers={"Authorization": f"Bearer {TOKEN}", "Content-Type": "application/json",
                 "User-Agent": "profile-readme-stats"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        payload = json.load(r)
    if payload.get("errors") or not payload.get("data", {}).get("user"):
        sys.exit(f"GitHub API error: {payload.get('errors')}")
    return payload["data"]["user"]


def summarise(user):
    cal = user["contributionsCollection"]["contributionCalendar"]
    weeks = [[d["contributionCount"] for d in w["contributionDays"]] for w in cal["weeks"]]
    days = sorted((d["date"], d["contributionCount"]) for w in cal["weeks"] for d in w["contributionDays"])
    counts = [c for _, c in days]

    longest = run = 0
    for c in counts:
        run = run + 1 if c > 0 else 0
        longest = max(longest, run)

    trimmed = counts[:-1] if counts and counts[-1] == 0 else counts  # today may still be empty
    current = 0
    for c in reversed(trimmed):
        if c == 0:
            break
        current += 1

    repos = user["repositories"]["nodes"]
    langs = {}
    for r in repos:
        for e in r["languages"]["edges"]:
            langs[e["node"]["name"]] = langs.get(e["node"]["name"], 0) + e["size"]

    return {
        "total": cal["totalContributions"],
        "weekly": [sum(w) for w in weeks],
        "current": current,
        "longest": longest,
        "repos": user["repositories"]["totalCount"],
        "stars": sum(r["stargazerCount"] for r in repos),
        "langs": sorted(langs.items(), key=lambda kv: -kv[1]),
        "updated": datetime.now(timezone.utc).strftime("%d %b %Y"),
    }


def render(d):
    W, H = 1000, 488
    live = d is not None
    dash = "&#8212;"

    def num(key):
        return esc(f"{d[key]:,}") if live else dash

    o = [f'<rect width="{W}" height="{H}" rx="28" fill="{CHALK}"/>',
         f'<text x="48" y="46" font-family="{MONO}" font-size="13" fill="{AUB}">by the numbers</text>',
         f'<text x="952" y="46" font-family="{MONO}" font-size="13" fill="{AUB2}" text-anchor="end">'
         + (f"public github data, refreshed {esc(d['updated'])} UTC" if live else "waiting for the first workflow run")
         + "</text>",
         f'<line x1="48" y1="62" x2="952" y2="62" stroke="{AUB}" stroke-width="1.5"/>']

    # headline number
    big = 128 if (not live or len(f"{d['total']:,}") <= 5) else 92  # keep long numbers clear of the chart
    o.append(f'<text x="48" y="206" font-family="{DISPLAY}" font-size="{big}" font-weight="700" fill="{AUB}">{num("total")}</text>')
    o.append(f'<text x="52" y="238" font-family="{MONO}" font-size="14" fill="{AUB}">contributions in the last 12 months</text>')

    # weekly bars
    x0, x1, base, maxh = 440, 952, 238, 118
    o.append(f'<text x="{x0}" y="98" font-family="{MONO}" font-size="13" fill="{AUB2}">weekly activity</text>')
    weekly = d["weekly"] if live else [0] * 53
    n = max(len(weekly), 1)
    step = (x1 - x0) / n
    bw = max(step - 2.5, 2)
    top = max(weekly) if live and max(weekly) > 0 else 1
    peak = weekly.index(max(weekly)) if live and max(weekly) > 0 else -1
    for i, v in enumerate(weekly):
        h = max(3, v / top * maxh) if live else 3
        col = PINK if i == peak else (AUB if live else LILAC)
        o.append(f'<rect x="{x0 + i * step:.1f}" y="{base - h:.1f}" width="{bw:.1f}" height="{h:.1f}" rx="2" fill="{col}"/>')
    o.append(f'<line x1="{x0}" y1="{base + 6}" x2="{x1}" y2="{base + 6}" stroke="{AUB}" stroke-width="1"/>')

    o.append(f'<line x1="48" y1="274" x2="952" y2="274" stroke="{LILAC}" stroke-width="1.5"/>')

    # four numbers
    for x, key, label in [(48, "current", "current streak, days"), (300, "longest", "longest streak, days"),
                          (552, "repos", "public repositories"), (804, "stars", "stars received")]:
        o.append(f'<text x="{x}" y="332" font-family="{DISPLAY}" font-size="48" font-weight="700" fill="{AUB}">{num(key)}</text>')
        o.append(f'<text x="{x + 2}" y="356" font-family="{MONO}" font-size="13" fill="{AUB2}">{label}</text>')

    # languages
    o.append(f'<text x="48" y="398" font-family="{MONO}" font-size="13" fill="{AUB2}">languages, by code size in public repositories</text>')
    if live and d["langs"]:
        total = sum(b for _, b in d["langs"]) or 1
        top5 = d["langs"][:5]
        rest = sum(b for _, b in d["langs"][5:])
        items = top5 + ([("Other", rest)] if rest else [])
        x = 48.0
        for i, (name, b) in enumerate(items):
            w = 904 * b / total
            o.append(f'<rect x="{x:.1f}" y="410" width="{max(w - 3, 2):.1f}" height="18" rx="9" fill="{LANG_COLORS[i % len(LANG_COLORS)]}"/>')
            x += w
        lx = 48
        for i, (name, b) in enumerate(items):
            label = f"{name} {b / total * 100:.0f}%"
            o.append(f'<circle cx="{lx + 6}" cy="454" r="6" fill="{LANG_COLORS[i % len(LANG_COLORS)]}"/>'
                     f'<text x="{lx + 20}" y="459" font-family="{MONO}" font-size="14" fill="{AUB}">{esc(label)}</text>')
            lx += 20 + len(label) * 8.6 + 26
    else:
        o.append(f'<rect x="48" y="410" width="904" height="18" rx="9" fill="{LILAC}"/>')
        o.append(f'<text x="48" y="459" font-family="{MONO}" font-size="14" fill="{AUB}">'
                 + ("no language data yet" if live else "filled in by the workflow, from real data") + "</text>")

    title = "GitHub activity by the numbers"
    desc = ("Editorial infographic of public GitHub data: contributions in the last 12 months, weekly activity bars, "
            "current and longest streak, public repositories, stars and language mix.")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
            f'aria-labelledby="t d"><title id="t">{title}</title><desc id="d">{desc}</desc>{"".join(o)}</svg>\n')


def main():
    data = None if "--offline" in sys.argv else summarise(fetch())
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(render(data))
    print("wrote", os.path.normpath(OUT), "(offline placeholder)" if data is None else "")


if __name__ == "__main__":
    main()
