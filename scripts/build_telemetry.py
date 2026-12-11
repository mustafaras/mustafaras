#!/usr/bin/env python3
"""Build assets/telemetry.svg — the activity instrument for the profile README.

Pulls live data from the GitHub GraphQL API and renders a single self-hosted SVG
in the site palette, so the README never depends on third-party card services.

    GITHUB_TOKEN=<token> python3 scripts/build_telemetry.py

The file is only rewritten when the fetch succeeds; a failed run leaves the
previously published instrument untouched.
"""
import datetime as dt
import json
import os
import sys
import urllib.request

LOGIN = "mustafaras"
OUT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets"))
TARGET = os.path.join(OUT, "telemetry.svg")

BG = "#0A0A0F"
SURFACE = "#101017"
SURFACE_2 = "#15151E"
INK = "#F3F1EA"
INK_2 = "#B6B3AA"
INK_3 = "#86847C"
LINE = "#1F1F28"
EMBER = "#FF6B35"
CYAN = "#5FD8D4"
VIOLET = "#A98CFF"

SERIF = "Georgia, 'Iowan Old Style', 'Times New Roman', serif"
MONO = "ui-monospace, 'JetBrains Mono', Menlo, Consolas, monospace"

LEVELS = ["#15151E", "#3A1A10", "#7A2F17", "#BF4720", "#FF6B35"]
MONTHS = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]


def token():
    for key in ("GITHUB_TOKEN", "GH_TOKEN", "TELEMETRY_TOKEN"):
        value = os.environ.get(key)
        if value:
            return value
    return None


QUERY = """
query($login: String!) {
  user(login: $login) {
    followers { totalCount }
    repositories(privacy: PUBLIC, ownerAffiliations: OWNER) { totalCount }
    starredRepositories { totalCount }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}
"""


def fetch(tok):
    body = json.dumps({"query": QUERY, "variables": {"login": LOGIN}}).encode()
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=body,
        headers={
            "Authorization": f"bearer {tok}",
            "Content-Type": "application/json",
            "User-Agent": "mustafaras-telemetry",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        payload = json.load(resp)
    if "errors" in payload:
        raise RuntimeError(payload["errors"])
    user = payload["data"]["user"]
    cal = user["contributionsCollection"]["contributionCalendar"]
    days = [d for week in cal["weeks"] for d in week["contributionDays"]]
    return {
        "followers": user["followers"]["totalCount"],
        "repos": user["repositories"]["totalCount"],
        "stars": user["starredRepositories"]["totalCount"],
        "commits": user["contributionsCollection"]["totalCommitContributions"],
        "prs": user["contributionsCollection"]["totalPullRequestContributions"],
        "issues": user["contributionsCollection"]["totalIssueContributions"],
        "total": cal["totalContributions"],
        "weeks": [[d["contributionCount"] for d in week["contributionDays"]] for week in cal["weeks"]],
        "days": [(d["date"], d["contributionCount"]) for d in days],
    }


def streaks(days):
    counts = [count for _, count in days]
    current = 0
    i = len(counts) - 1
    if i >= 0 and counts[i] == 0:
        i -= 1  # today is not counted yet by GitHub
    while i >= 0 and counts[i] > 0:
        current += 1
        i -= 1
    longest = run = 0
    for count in counts:
        run = run + 1 if count > 0 else 0
        longest = max(longest, run)
    return current, longest


def monthly(days):
    buckets = {}
    for date, count in days:
        buckets[date[:7]] = buckets.get(date[:7], 0) + count
    keys = sorted(buckets)[-12:]
    return [(k, buckets[k]) for k in keys]


def level(count):
    if count <= 0:
        return 0
    if count <= 2:
        return 1
    if count <= 5:
        return 2
    if count <= 9:
        return 3
    return 4


def esc(text):
    return (text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def render(data):
    W, H = 1000, 396
    p = [
        f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" '
        f'role="img" aria-label="Activity instrument - {data["total"]} contributions, {data["repos"]} repositories">',
        f"""<defs>
<linearGradient id="tg-bg" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0" stop-color="{BG}"/><stop offset="0.55" stop-color="#0C0C12"/><stop offset="1" stop-color="{SURFACE}"/>
</linearGradient>
<radialGradient id="tg-warm" cx="0.5" cy="0.5" r="0.5">
  <stop offset="0" stop-color="{EMBER}" stop-opacity="0.13"/><stop offset="1" stop-color="{EMBER}" stop-opacity="0"/>
</radialGradient>
<linearGradient id="tg-bar" x1="0" y1="1" x2="0" y2="0">
  <stop offset="0" stop-color="{EMBER}" stop-opacity="0.28"/><stop offset="1" stop-color="{EMBER}" stop-opacity="0.95"/>
</linearGradient>
<linearGradient id="tg-rule" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="{EMBER}"/><stop offset="0.5" stop-color="{EMBER}" stop-opacity="0.25"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0.35"/>
</linearGradient>
</defs>""",
        f'<rect width="{W}" height="{H}" rx="8" fill="url(#tg-bg)"/>',
        f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="8" fill="none" stroke="{LINE}"/>',
        f'<ellipse cx="120" cy="0" rx="300" ry="150" fill="url(#tg-warm)"/>',
        # header
        f'<text x="34" y="40" font-family="{MONO}" font-size="9.5" letter-spacing="2.4" fill="{INK_3}">FIG. 06 — ACTIVITY INSTRUMENT</text>',
        f'<text x="966" y="40" text-anchor="end" font-family="{MONO}" font-size="9.5" letter-spacing="2.4" fill="{INK_3}">SYNCED {dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d · %H:%M")} UTC</text>',
        f'<path d="M34 56 H966" stroke="url(#tg-rule)" stroke-width="1" opacity="0.9"/>',
    ]

    current, longest = streaks(data["days"])
    metrics = [
        ("CONTRIBUTIONS · 12 MO", f'{data["total"]:,}', INK, CYAN),
        ("CURRENT STREAK · DAYS", f"{current}", EMBER, EMBER),
        ("LONGEST STREAK · DAYS", f"{longest}", INK, VIOLET),
        ("PUBLIC REPOSITORIES", f'{data["repos"]}', INK, CYAN),
    ]
    x = 34
    for i, (label, value, colour, dot) in enumerate(metrics):
        y = 88 + i * 62
        p.append(f'<circle cx="{x + 3}" cy="{y - 3}" r="2.4" fill="{dot}" opacity="0.9"/>')
        p.append(f'<text x="{x + 14}" y="{y}" font-family="{MONO}" font-size="9" letter-spacing="1.9" fill="{INK_3}">{label}</text>')
        p.append(f'<text x="{x}" y="{y + 34}" font-family="{SERIF}" font-size="33" fill="{colour}">{value}</text>')
        if i < 3:
            p.append(f'<path d="M{x} {y + 46} H262" stroke="{LINE}" stroke-width="1"/>')

    # heatmap
    hx, hy = 320, 96
    cell, gap = 9.4, 2.6
    step = cell + gap
    weeks = data["weeks"]
    months_seen = set()
    for wi, week in enumerate(weeks):
        for di, count in enumerate(week):
            cx, cy = hx + wi * step, hy + di * step
            p.append(f'<rect x="{cx:.1f}" y="{cy:.1f}" width="{cell}" height="{cell}" rx="1.6" fill="{LEVELS[level(count)]}"/>')
    # a label at every column where the calendar month changes
    cursor, prev_month = 0, None
    for wi, week in enumerate(weeks):
        month = data["days"][cursor][0][:7]
        if month != prev_month:
            if prev_month is not None and wi > 0:
                p.append(f'<text x="{hx + wi * step:.1f}" y="{hy - 9}" font-family="{MONO}" font-size="8" letter-spacing="1.2" fill="{INK_3}">{MONTHS[int(month[5:7]) - 1]}</text>')
            prev_month = month
        cursor += len(week)

    # column rule
    p.append(f'<path d="M292 80 V340" stroke="{LINE}" stroke-width="1"/>')

    # legend
    lx = 966 - (5 * 13) - 44
    p.append(f'<text x="{lx - 22}" y="{hy + 7 * step + 12}" text-anchor="end" font-family="{MONO}" font-size="8.5" letter-spacing="1.2" fill="{INK_3}">LESS</text>')
    for i, colour in enumerate(LEVELS):
        p.append(f'<rect x="{lx + i * 13:.1f}" y="{hy + 7 * step + 3:.1f}" width="9.4" height="9.4" rx="1.6" fill="{colour}"/>')
    p.append(f'<text x="{lx + 5 * 13 + 6}" y="{hy + 7 * step + 12}" font-family="{MONO}" font-size="8.5" letter-spacing="1.2" fill="{INK_3}">MORE</text>')

    # monthly volume
    sep_y = hy + 7 * step + 26
    p.append(f'<path d="M320 {sep_y} H966" stroke="{LINE}" stroke-width="1"/>')
    p.append(f'<text x="320" y="{sep_y + 20}" font-family="{MONO}" font-size="9" letter-spacing="1.7" fill="{INK_3}">MONTHLY VOLUME · TRAILING 12 MONTHS</text>')
    bars = monthly(data["days"])
    top, base = sep_y + 34, 340
    peak = max((c for _, c in bars), default=1) or 1
    band = (966 - 320) / len(bars)
    for i, (key, count) in enumerate(bars):
        height = max(2.0, (base - top) * (count / peak))
        bx = 320 + i * band
        p.append(f'<rect x="{bx + 4:.1f}" y="{base - height:.1f}" width="{band - 16:.1f}" height="{height:.1f}" rx="1.5" fill="url(#tg-bar)"/>')
        p.append(f'<text x="{bx + 4:.1f}" y="{base - height - 7:.1f}" font-family="{MONO}" font-size="8.5" fill="{INK_2}">{count}</text>')
        p.append(f'<text x="{bx + 4:.1f}" y="{base + 16}" font-family="{MONO}" font-size="8.5" letter-spacing="1.1" fill="{INK_3}">{MONTHS[int(key[5:7]) - 1]}</text>')
    p.append(f'<path d="M320 {base + 0.5} H966" stroke="{LINE}" stroke-width="1"/>')

    # footer strip
    p.append(f'<path d="M34 366 H966" stroke="{LINE}" stroke-width="1"/>')
    strip = (f'SOURCE GITHUB GRAPHQL v4 · COMMITS {data["commits"]:,} · PULL REQUESTS {data["prs"]:,} '
             f'· ISSUES {data["issues"]:,} · STARS {data["stars"]:,} · FOLLOWERS {data["followers"]:,}')
    p.append(f'<text x="34" y="384" font-family="{MONO}" font-size="9" letter-spacing="1.5" fill="{INK_3}">{esc(strip)}</text>')
    p.append("</svg>")
    return "\n".join(p)


def main():
    tok = token()
    if not tok:
        sys.exit("no GitHub token in GITHUB_TOKEN / GH_TOKEN / TELEMETRY_TOKEN")
    data = fetch(tok)
    if not data["total"]:
        sys.exit("GraphQL returned an empty contribution calendar; keeping the previous instrument")
    svg = render(data)
    os.makedirs(OUT, exist_ok=True)
    tmp = TARGET + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(svg)
    os.replace(tmp, TARGET)
    print(f"telemetry.svg  ({os.path.getsize(TARGET)} B)  "
          f"{data['total']} contributions · streak {streaks(data['days'])[0]} · repos {data['repos']}")


if __name__ == "__main__":
    main()
