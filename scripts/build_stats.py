"""Generates the live "telemetry" dashboard (assets/stats-{dark,light}.svg).

Runs in GitHub Actions on a schedule; needs GITHUB_TOKEN (or GH_TOKEN) in env.

    GITHUB_TOKEN=$(gh auth token) python3 scripts/build_stats.py
"""
from __future__ import annotations

import datetime as dt
import json
import math
import os
import urllib.request
from collections import defaultdict

from svgkit import THEMES, document, spans, text, tw, write
from build_static import BASE_CSS, amber_grad, frame, grid_bg

USER = os.environ.get("GH_USER", "AvAkanksh")
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
# Markup / notebooks / vendored code that would drown the signal.
SKIP_LANGS = {"Jupyter Notebook", "HTML", "CSS", "SCSS", "TeX", "Roff", "Makefile", "CMake", "Dockerfile"}
SKIP_REPOS = {"bustub", "lessdumb"}  # course skeleton / code authored by others


def gql(query: str, **variables):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": variables}).encode(),
        headers={"Authorization": f"bearer {TOKEN}", "User-Agent": "profile-telemetry"},
    )
    with urllib.request.urlopen(req, timeout=60) as r:
        out = json.load(r)
    if "errors" in out:
        raise SystemExit(f"GraphQL error: {out['errors']}")
    return out["data"]


def fetch():
    base = gql(
        """query($u:String!){user(login:$u){createdAt followers{totalCount}
        pullRequests{totalCount} issues{totalCount}
        contributionsCollection{contributionYears}}}""",
        u=USER,
    )["user"]

    days: dict[str, int] = {}
    year_totals = {}
    for y in base["contributionsCollection"]["contributionYears"]:
        frm = f"{y}-01-01T00:00:00Z"
        to = f"{y}-12-31T23:59:59Z"
        cal = gql(
            """query($u:String!,$f:DateTime!,$t:DateTime!){user(login:$u){
            contributionsCollection(from:$f,to:$t){contributionCalendar{totalContributions
            weeks{contributionDays{date contributionCount}}}}}}""",
            u=USER, f=frm, t=to,
        )["user"]["contributionsCollection"]["contributionCalendar"]
        year_totals[y] = cal["totalContributions"]
        for w in cal["weeks"]:
            for d in w["contributionDays"]:
                days[d["date"]] = d["contributionCount"]

    # Last 12 months calendar (exactly what the GitHub profile graph shows).
    lastcc = gql(
        """query($u:String!){user(login:$u){contributionsCollection{totalCommitContributions restrictedContributionsCount contributionCalendar{
        totalContributions weeks{contributionDays{date contributionCount weekday}}}}}}""",
        u=USER,
    )["user"]["contributionsCollection"]
    last = lastcc["contributionCalendar"]

    stars, repos, langs, cursor = 0, 0, defaultdict(float), None
    colors = {}
    while True:
        page = gql(
            """query($u:String!,$c:String){user(login:$u){repositories(first:100,after:$c,
            ownerAffiliations:OWNER,isFork:false,privacy:PUBLIC){pageInfo{hasNextPage endCursor}
            nodes{name stargazerCount languages(first:10,orderBy:{field:SIZE,direction:DESC}){
            edges{size node{name color}}}}}}}""",
            u=USER, c=cursor,
        )["user"]["repositories"]
        for r in page["nodes"]:
            repos += 1
            stars += r["stargazerCount"]
            if r["name"] in SKIP_REPOS:
                continue
            for e in r["languages"]["edges"]:
                n = e["node"]["name"]
                if n in SKIP_LANGS:
                    continue
                # sqrt damping: one giant repo shouldn't dominate the mix
                langs[n] += math.sqrt(e["size"])
                colors[n] = e["node"]["color"] or "#888888"
        if not page["pageInfo"]["hasNextPage"]:
            break
        cursor = page["pageInfo"]["endCursor"]

    today = dt.date.today().isoformat()
    ordered = sorted(d for d in days if d <= today)
    cur = longest = run = 0
    for d in ordered:
        run = run + 1 if days[d] > 0 else 0
        longest = max(longest, run)
    # current streak: allow today to be empty without breaking it
    for d in reversed(ordered):
        if days[d] > 0:
            cur += 1
        elif d == today:
            continue
        else:
            break

    return {
        "year": last["totalContributions"],
        "all": sum(year_totals.values()),
        "since": min(year_totals) if year_totals else 2019,
        "cur": cur,
        "longest": longest,
        "stars": stars,
        "repos": repos,
        "prs": base["pullRequests"]["totalCount"],
        "commits": lastcc["totalCommitContributions"],
        "followers": base["followers"]["totalCount"],
        "weeks": last["weeks"],
        "langs": sorted(langs.items(), key=lambda kv: -kv[1]),
        "colors": colors,
        "busiest": max(days.values()) if days else 0,
        "active": sum(1 for w in last["weeks"] for d in w["contributionDays"] if d["contributionCount"]),
    }


def render(t, s):
    W, H = 1280, 384
    b = [f"<defs>{amber_grad(t)}</defs>", frame(W, H, t, 16)]
    b.append(grid_bg(W, H, t, uid="sg"))
    now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    b.append(spans(32, 42, [("❯ ", t["amber"], 800), ("gh telemetry ", t["text"], 700),
                            (f"--user {USER} --since {s['since']}", t["muted"])], size=17))
    b.append(f'<circle cx="{W - 32 - tw("synced " + now, 14) - 14:.1f}" cy="37" r="4.5" fill="{t["green"]}" class="pulse"/>')
    b.append(text(W - 32, 42, f"synced {now}", 14, t["muted"], 400, "end"))

    # KPI tiles
    kpis = [
        ("CONTRIBUTIONS · 12M", f"{s['year']:,}", "amber"),
        (f"ALL-TIME · SINCE {s['since']}", f"{s['all']:,}", "text"),
        ("ACTIVE DAYS · 12M", f"{s['active']}", "green"),
        ("LONGEST STREAK", f"{s['longest']}d", "cyan"),
        ("ORIGINAL REPOS", f"{s['repos']}", "text"),
        ("STARS EARNED", f"{s['stars']}", "amber"),
        ("COMMITS · 12M", f"{s['commits']:,}", "violet"),
        ("BEST DAY", f"{s['busiest']}", "green"),
    ]
    tx, ty, tw_, th, gap = 32, 68, 206, 66, 12
    for i, (lab, val, col) in enumerate(kpis):
        x = tx + (i % 2) * (tw_ + gap)
        y = ty + (i // 2) * (th + gap)
        b.append(f'<g class="fade" style="animation-delay:{0.1 + i * 0.07:.2f}s">'
                 f'<rect x="{x}" y="{y}" width="{tw_}" height="{th}" rx="10" fill="{t["panel"]}" stroke="{t["border"]}"/>'
                 f'{text(x + 14, y + 23, lab, 13, t["muted"], 700)}'
                 f'{text(x + 14, y + 54, val, 27, t[col], 800)}</g>')

    # heatmap
    hx, hy = 484, 68
    weeks = s["weeks"][-53:]
    cell, stepx = 11, (W - 32 - hx) / 53
    b.append(spans(hx, hy + 12, [("CONTRIBUTION GRAPH", t["muted"], 700), ("  · last 12 months", t["dim"])], size=13))
    counts = sorted(d["contributionCount"] for w in weeks for d in w["contributionDays"] if d["contributionCount"])
    q = lambda p: counts[min(len(counts) - 1, int(p * len(counts)))] if counts else 1
    th_ = [q(0.25), q(0.5), q(0.75)]

    def level(c):
        if c == 0:
            return 0
        return 1 + sum(c > v for v in th_)

    top = hy + 44
    last_month = None
    for wi, w in enumerate(weeks):
        x = hx + wi * stepx
        first = w["contributionDays"][0]["date"]
        m = first[5:7]
        lbl = (wi == 0 and int(first[8:10]) <= 20) or (m != last_month and wi > 1 and int(first[8:10]) <= 7)
        if lbl:
            b.append(text(x, top - 9, dt.date.fromisoformat(first).strftime("%b"), 12, t["dim"]))
        last_month = m
        for d in w["contributionDays"]:
            y = top + d["weekday"] * stepx
            lv = level(d["contributionCount"])
            b.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{cell}" height="{cell}" rx="2.5" fill="{t["heat"][lv]}" '
                     f'class="fade" style="animation-delay:{wi * 0.018:.2f}s"><title>{d["date"]}: {d["contributionCount"]}</title></rect>')
    ly = top + 7 * stepx + 18
    b.append(text(hx, ly, "less", 12, t["dim"]))
    for i, c in enumerate(t["heat"]):
        b.append(f'<rect x="{hx + 40 + i * 15}" y="{ly - 10}" width="11" height="11" rx="2.5" fill="{c}"/>')
    b.append(text(hx + 40 + 5 * 15 + 4, ly, "more", 12, t["dim"]))

    # languages
    langs = s["langs"][:6]
    total = sum(v for _, v in langs) or 1
    lyy = 288
    b.append(spans(hx, lyy, [("LANGUAGE MIX", t["muted"], 700), ("  · original public repos, by size", t["dim"])], size=13))
    pal = [t["amber"], t["cyan"], t["green"], t["violet"], t["red"], t["amber2"]]
    s["colors"] = {n: pal[i] for i, (n, _) in enumerate(langs)}
    bx, bw = hx, W - 32 - hx
    x = bx
    b.append(f'<clipPath id="lb"><rect x="{bx}" y="{lyy + 12}" width="{bw}" height="12" rx="6"/></clipPath><g clip-path="url(#lb)">')
    for i, (n, v) in enumerate(langs):
        w = bw * v / total
        b.append(f'<rect x="{x:.1f}" y="{lyy + 12}" width="{w + 0.5:.1f}" height="12" fill="{s["colors"][n]}" class="bar" '
                 f'style="animation-delay:{0.6 + i * 0.1:.1f}s"/>')
        x += w
    b.append("</g>")
    colw = bw / 3
    for i, (n, v) in enumerate(langs):
        x = bx + (i % 3) * colw
        y = lyy + 52 + (i // 3) * 26
        b.append(f'<circle cx="{x + 5}" cy="{y - 4}" r="5" fill="{s["colors"][n]}"/>')
        b.append(spans(x + 16, y, [(n, t["text"], 700), (f"  {v / total * 100:.1f}%", t["muted"])], size=14))
    return document(W, H, "".join(b), BASE_CSS, f"GitHub telemetry for {USER}")


if __name__ == "__main__":
    if not TOKEN:
        raise SystemExit("set GITHUB_TOKEN")
    stats = fetch()
    print({k: v for k, v in stats.items() if k not in ("weeks", "colors")})
    for mode, theme in THEMES.items():
        write(f"stats-{mode}.svg", render(theme, stats))
