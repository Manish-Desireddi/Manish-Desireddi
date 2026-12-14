#!/usr/bin/env python3
"""Builds the live stats and contribution graph SVGs straight from the GitHub GraphQL API.

Replaces the third-party widgets (activity graph, stats, streak) that started
returning HTTP 402 once their shared hosting quotas ran out. Needs GH_TOKEN; use a
PAT with read:user and repo scope if private contributions should be counted.
"""
import datetime as dt
import json
import os
import pathlib
import sys
import urllib.request

from svgkit import BG, DISPLAY, MONO, MUTED, ORANGE, PINK, SURFACE, TEXT, W, at, esc, odometer, svg

LOGIN = os.environ.get("PROFILE_LOGIN", "Manish-Desireddi")
# published to the orphan `stats` branch by the workflow, never committed to main
OUT = pathlib.Path(os.environ.get("PROFILE_OUT") or pathlib.Path(__file__).resolve().parent.parent / "live")
DEBUG = os.environ.get("DEBUG") == "1" or os.environ.get("LOG_LEVEL") == "debug"

QUERY = """
query($login:String!){
  user(login:$login){
    followers{totalCount}
    repositories(ownerAffiliations:OWNER,isFork:false,first:100){
      totalCount
      nodes{isPrivate stargazerCount languages(first:8,orderBy:{field:SIZE,direction:DESC}){edges{size node{name color}}}}
    }
    contributionsCollection{
      totalCommitContributions totalPullRequestContributions totalIssueContributions
      contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}
    }
  }
}"""


def fetch():
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if not token:
        sys.exit("GH_TOKEN is not set; cannot query the GitHub API")
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": LOGIN}}).encode(),
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json", "User-Agent": "profile-readme-renderer"},
    )
    started = dt.datetime.now()
    with urllib.request.urlopen(request, timeout=30) as response:
        payload = json.load(response)
    if DEBUG:
        print(f"[debug] graphql {(dt.datetime.now() - started).total_seconds():.2f}s bytes={len(json.dumps(payload))}", file=sys.stderr)
    if "errors" in payload:
        sys.exit(f"GraphQL error: {payload['errors']}")
    return payload["data"]["user"]


def streaks(days):
    """Longest run and the current run, where today may still be zero without breaking it."""
    longest = run = 0
    for day in days:
        run = run + 1 if day["contributionCount"] else 0
        longest = max(longest, run)
    current = 0
    for i, day in enumerate(reversed(days)):
        if day["contributionCount"]:
            current += 1
        elif i != 0:
            break
    return current, longest


def level(count, peak):
    if count == 0:
        return 0
    return min(4, 1 + int(3 * count / max(peak, 1)))


LEVEL_COLORS = ["#1c1230", "#5b2a6e", "#c0267f", PINK, ORANGE]


def contributions_svg(user):
    cal = user["contributionsCollection"]["contributionCalendar"]
    weeks = cal["weeks"]
    days = [d for w in weeks for d in w["contributionDays"]]
    peak = max((d["contributionCount"] for d in days), default=1)
    cur, longest = streaks(days)
    cell, gap, x0, y0 = 11, 3, 28, 64
    cells = ""
    for wi, week in enumerate(weeks):
        for di, day in enumerate(week["contributionDays"]):
            lv = level(day["contributionCount"], peak)
            cells += (f'<rect class="c" style="animation-delay:{0.5 + wi * 0.04:.2f}s" x="{x0 + wi * (cell + gap)}" y="{y0 + di * (cell + gap)}" '
                      f'width="{cell}" height="{cell}" fill="{LEVEL_COLORS[lv]}"><title>{day["date"]}: {day["contributionCount"]}</title></rect>')
    graph_w = len(weeks) * (cell + gap)
    height = y0 + 7 * (cell + gap) + 40
    legend = "".join(f'<rect x="{W - 190 + i * 16}" y="{height - 26}" width="11" height="11" fill="{c}"/>' for i, c in enumerate(LEVEL_COLORS))
    body = (
        f'<rect width="{W}" height="{height}" fill="{SURFACE}" stroke="{PINK}" stroke-opacity=".3"/>'
        f'<text x="28" y="30" font-family="{DISPLAY}" font-size="15" fill="#fff">{cal["totalContributions"]} CONTRIBUTIONS // LAST 12 MONTHS</text>'
        f'<text x="{W - 28}" y="30" text-anchor="end" font-family="{MONO}" font-size="11" letter-spacing="1.5" fill="{ORANGE}">CURRENT STREAK {cur}D  ·  LONGEST {longest}D</text>'
        f'<rect x="28" y="42" width="{graph_w - gap}" height="1" fill="{PINK}" opacity=".3"/>'
        f'{cells}'
        f'<text x="{W - 200}" y="{height - 16}" text-anchor="end" font-family="{MONO}" font-size="10" fill="{MUTED}">LESS</text>{legend}'
        f'<text x="{W - 100}" y="{height - 16}" font-family="{MONO}" font-size="10" fill="{MUTED}">MORE</text>'
    )
    # cells fill in calendar order, so the animation reads as time passing
    css = ".c{animation:cell .45s ease-out both}@keyframes cell{from{opacity:0;transform:translateY(-6px)}}"
    return svg(W, height, body, "", css, f"GitHub contribution graph: {cal['totalContributions']} contributions in the last year")


def stats_svg(user):
    repos = user["repositories"]["nodes"]
    coll = user["contributionsCollection"]
    totals = {}
    for repo in repos:
        for edge in repo["languages"]["edges"]:
            lang = edge["node"]
            entry = totals.setdefault(lang["name"], [0, lang["color"] or MUTED])
            entry[0] += edge["size"]
    top = sorted(totals.items(), key=lambda kv: -kv[1][0])[:6]
    grand = sum(v[0] for _, v in top) or 1
    stars = sum(r["stargazerCount"] for r in repos)
    tiles = [
        ("COMMITS · 12M", coll["totalCommitContributions"]), ("PULL REQS · 12M", coll["totalPullRequestContributions"]),
        ("ISSUES · 12M", coll["totalIssueContributions"]), ("STARS", stars),
        ("REPOSITORIES", user["repositories"]["totalCount"]), ("FOLLOWERS", user["followers"]["totalCount"]),
    ]
    stamp = dt.datetime.now(dt.timezone.utc).strftime("UPDATED %Y-%m-%d %H:%M UTC")
    tile_w = (W - 5 * 12) / 6
    body = ""
    for i, (label, value) in enumerate(tiles):
        x = i * (tile_w + 12)
        body += (f'<g transform="translate({x:.1f},0)"><g {at(.1 + i * .12)}>'
                 f'<rect width="{tile_w:.1f}" height="84" fill="{SURFACE}" stroke="{PINK}" stroke-opacity=".3"/>'
                 f'<text x="{tile_w / 2:.1f}" y="26" text-anchor="middle" font-family="{MONO}" font-size="9.5" letter-spacing="1.2" fill="{MUTED}">{label}</text>'
                 f'<rect width="3" height="84" fill="url(#gBrandV)"/>'
                 f'{odometer(str(value), tile_w / 2, 64, 30, .45 + i * .12)}</g></g>')
    top_y, row_h = 104, 26
    body += (f'<g {at(.6)}><rect y="{top_y}" width="{W}" height="{len(top) * row_h + 52}" fill="{SURFACE}" stroke="{PINK}" stroke-opacity=".3"/>'
             f'<text x="22" y="{top_y + 28}" font-family="{DISPLAY}" font-size="14" fill="{PINK}">TOP LANGUAGES // BY CODE VOLUME</text>'
             f'<text x="{W - 22}" y="{top_y + 28}" text-anchor="end" font-family="{MONO}" font-size="10" letter-spacing="1.5" fill="{MUTED}">{stamp}</text>')
    bar_x, bar_w = 150, W - 150 - 90
    for i, (name, (size, color)) in enumerate(top):
        y = top_y + 50 + i * row_h
        pct = 100 * size / grand
        body += (f'<text x="22" y="{y + 11}" font-family="{MONO}" font-size="12" fill="{TEXT}">{esc(name)}</text>'
                 f'<rect x="{bar_x}" y="{y}" width="{bar_w}" height="14" fill="{BG}"/>'
                 f'<rect class="bar" style="animation-delay:{1.0 + i * .1:.2f}s" x="{bar_x}" y="{y}" width="{bar_w * pct / 100:.1f}" height="14" fill="{color}"/>'
                 f'<text x="{W - 22}" y="{y + 11}" text-anchor="end" font-family="{MONO}" font-size="12" fill="{ORANGE}">{pct:.1f}%</text>')
    body += "</g>"
    height = top_y + len(top) * row_h + 52
    css = ".bar{transform-box:fill-box;transform-origin:left;animation:grow 1.2s cubic-bezier(.16,.8,.24,1) both}"
    return svg(W, height, body, "", css, "GitHub stats and top languages")


def main():
    user = fetch()
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "contributions.svg").write_text(contributions_svg(user), encoding="utf-8")
    (OUT / "stats.svg").write_text(stats_svg(user), encoding="utf-8")
    print("live assets written to", OUT)


if __name__ == "__main__":
    main()
