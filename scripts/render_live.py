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

from kit import CARD, EDGE, INK, MUTED, PEACH, TEXT, W, at, svg, t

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


LEVEL_COLORS = ["#281B34", "#7A2A6B", "#D0457C", "#FF7A5E", "#FFD08A"]


def contributions_svg(user):
    cal = user["contributionsCollection"]["contributionCalendar"]
    weeks = cal["weeks"]
    days = [d for w in weeks for d in w["contributionDays"]]
    peak = max((d["contributionCount"] for d in days), default=1)
    current, longest = streaks(days)
    x0, y0, gap = 28, 88, 3
    cell = (W - 2 * x0 + gap) / len(weeks) - gap
    pitch = cell + gap
    # the first week can start mid-week, so rows come from the weekday rather than list position
    cells = "".join(
        f'<rect x="{x0 + wi * pitch:.1f}" y="{y0 + ((dt.date.fromisoformat(day["date"]).weekday() + 1) % 7) * pitch:.1f}" '
        f'width="{cell:.1f}" height="{cell:.1f}" fill="{LEVEL_COLORS[level(day["contributionCount"], peak)]}"/>'
        for wi, week in enumerate(weeks) for day in week["contributionDays"]
    )
    bottom = y0 + 7 * pitch
    height = round(bottom + 38)
    legend = "".join(f'<rect x="{W - 28 - 44 - (5 - i) * 17}" y="{bottom + 11:.1f}" width="13" height="13" fill="{c}"/>' for i, c in enumerate(LEVEL_COLORS))
    body = (
        f'<rect width="{W}" height="{height}" fill="{CARD}"/>'
        f'<g {at(.1)}>{t(27, 48, str(cal["totalContributions"]), "D", 32, "#fff")}</g>'
        f'<g {at(.2)}>{t(27, 70, "contributions in the last 12 months", "I", 14, MUTED)}</g>'
        f'<g {at(.3)}>{t(W - 150, 48, f"{current} days", "D", 22, PEACH, "end")}{t(W - 150, 70, "current streak", "I", 14, MUTED, "end")}'
        f'{t(W - 28, 48, f"{longest} days", "D", 22, PEACH, "end")}{t(W - 28, 70, "longest streak", "I", 14, MUTED, "end")}</g>'
        f'<g class="wipe">{cells}</g>'
        f'{t(W - 28 - 44 - 5 * 17 - 8, bottom + 22, "Less", "I", 13, MUTED, "end")}{legend}{t(W - 28, bottom + 22, "More", "I", 13, MUTED, "end")}'
    )
    # one stepped wipe in calendar order: the year fills in week by week
    css = f".wipe{{animation:wipe 2.2s steps({len(weeks)},end) .4s both}}@keyframes wipe{{from{{clip-path:inset(0 100% 0 0)}}}}"
    return svg(W, height, body, "", css, f"{cal['totalContributions']} GitHub contributions in the last 12 months", prebuilt=True)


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
    grand = sum(v[0] for v in totals.values()) or 1
    tiles = [
        (coll["totalCommitContributions"], "Commits, 12 mo"), (coll["totalPullRequestContributions"], "Pull requests, 12 mo"),
        (coll["totalIssueContributions"], "Issues, 12 mo"), (sum(r["stargazerCount"] for r in repos), "Stars"),
        (user["repositories"]["totalCount"], "Repositories"), (user["followers"]["totalCount"], "Followers"),
    ]
    stamp = dt.datetime.now(dt.timezone.utc).strftime("Updated %d %b %Y, %H:%M UTC")
    col = (W - 56) / 6
    body = ""
    for i, (value, label) in enumerate(tiles):
        body += f'<g {at(.1 + i * .08)}>{t(27 + i * col, 54, str(value), "D", 32, "#fff")}{t(28 + i * col, 77, label, "I", 13, MUTED)}</g>'
    top_y, row_h, bar_x, bar_w = 104, 29, 152, W - 152 - 100
    body += (f'<rect x="28" y="{top_y}" width="{W - 56}" height="1" fill="{EDGE}"/>'
             f'<g {at(.5)}>{t(28, top_y + 33, "LANGUAGES BY CODE VOLUME", "O", 15, PEACH, "", 1.6)}{t(W - 28, top_y + 33, stamp, "I", 13, MUTED, "end")}</g>')
    for i, (name, (size, _)) in enumerate(top):
        y, pct = top_y + 54 + i * row_h, 100 * size / grand
        width = max(3, bar_w * size / top[0][1][0])
        body += (f'<g {at(.55 + i * .08, "in")}>{t(28, y + 12, name, "J", 14, TEXT)}{t(W - 28, y + 12, f"{pct:.1f}%", "J", 14, PEACH, "end")}</g>'
                 f'<rect x="{bar_x}" y="{y}" width="{bar_w}" height="14" fill="{INK}"/>'
                 f'<rect class="growx" style="animation-delay:{.6 + i * .08:.2f}s" x="{bar_x}" y="{y}" width="{width:.1f}" height="14" fill="url(#sun)"/>')
    height = top_y + 54 + len(top) * row_h + 14
    return svg(W, height, f'<rect width="{W}" height="{height}" fill="{CARD}"/>{body}', "", "", "GitHub activity totals and top languages", prebuilt=True)


def main():
    user = fetch()
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "contributions.svg").write_text(contributions_svg(user), encoding="utf-8")
    (OUT / "stats.svg").write_text(stats_svg(user), encoding="utf-8")
    print("live assets written to", OUT)


if __name__ == "__main__":
    main()
