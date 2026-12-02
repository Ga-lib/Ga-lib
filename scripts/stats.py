"""Generate the GitHub stats card from the GraphQL API (run daily by the workflow).

Needs GITHUB_TOKEN in the environment. Writes assets/stats-dark.svg and assets/stats-light.svg.
"""
import json
import os
import urllib.request
from datetime import date, timedelta
from pathlib import Path

USER = "Ga-lib"
SKIP_LANGS = {"Jupyter Notebook"}  # notebook bytes are mostly saved outputs, not code
THEMES = {
    "dark": dict(bg1="#0b1020", bg2="#111a33", text="#e6edf7", muted="#8b98b5",
                 accent="#22d3ee", accent2="#a78bfa", edge="#24314f", track="#1b2540"),
    "light": dict(bg1="#f7f9fc", bg2="#eaf0fb", text="#0f172a", muted="#52607a",
                  accent="#0891b2", accent2="#7c3aed", edge="#c9d4e8", track="#dde5f3"),
}
FONT = "'Segoe UI', -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"


def gql(query, variables=None):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": variables or {}}).encode(),
        headers={"Authorization": f"bearer {os.environ['GITHUB_TOKEN']}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=60) as r:
        body = json.load(r)
    if "errors" in body:
        raise SystemExit(body["errors"])
    return body["data"]


def collect():
    d = gql("""query($u:String!){ user(login:$u){
      followers{totalCount}
      contributionsCollection{ contributionYears totalCommitContributions
        contributionCalendar{ totalContributions weeks{ contributionDays{ contributionCount date } } } }
      repositories(ownerAffiliations:OWNER, isFork:false, privacy:PUBLIC, first:100){ totalCount
        nodes{ stargazerCount languages(first:10, orderBy:{field:SIZE, direction:DESC}){ edges{ size node{ name color } } } } } } }""",
            {"u": USER})["user"]
    cc = d["contributionsCollection"]
    # all-time contributions: one query per year
    total = 0
    for y in cc["contributionYears"]:
        q = gql("""query($u:String!,$f:DateTime!,$t:DateTime!){ user(login:$u){
                   contributionsCollection(from:$f,to:$t){ contributionCalendar{ totalContributions } } } }""",
                {"u": USER, "f": f"{y}-01-01T00:00:00Z", "t": f"{y}-12-31T23:59:59Z"})
        total += q["user"]["contributionsCollection"]["contributionCalendar"]["totalContributions"]
    days = [day for w in cc["contributionCalendar"]["weeks"] for day in w["contributionDays"]]
    counts = {day["date"]: day["contributionCount"] for day in days}
    # current streak (today may still be empty) and longest streak in the last year
    cur, d0 = 0, date.today()
    if counts.get(d0.isoformat(), 0) == 0:
        d0 -= timedelta(days=1)
    while counts.get(d0.isoformat(), 0) > 0:
        cur += 1
        d0 -= timedelta(days=1)
    longest = run = 0
    for day in days:
        run = run + 1 if day["contributionCount"] > 0 else 0
        longest = max(longest, run)
    langs, stars = {}, 0
    for repo in d["repositories"]["nodes"]:
        stars += repo["stargazerCount"]
        for e in repo["languages"]["edges"]:
            n = e["node"]["name"]
            if n in SKIP_LANGS:
                continue
            size, color = langs.get(n, (0, e["node"]["color"] or "#888"))
            langs[n] = (size + e["size"], color)
    top = sorted(langs.items(), key=lambda kv: -kv[1][0])[:6]
    tot = sum(v[0] for _, v in top) or 1
    return dict(
        year=cc["contributionCalendar"]["totalContributions"], total=total, cur=cur, longest=longest,
        repos=d["repositories"]["totalCount"], stars=stars, commits=cc["totalCommitContributions"], followers=d["followers"]["totalCount"],
        langs=[(n, s / tot, c) for n, (s, c) in top],
    )


def render(s, t):
    W, H = 1000, 250
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="GitHub stats for {USER}">',
         f"""<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t['bg1']}"/><stop offset="1" stop-color="{t['bg2']}"/></linearGradient>
<linearGradient id="ac" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{t['accent']}"/><stop offset="1" stop-color="{t['accent2']}"/></linearGradient></defs>
<style>
 .h {{ font: 600 15px {FONT}; fill: {t['muted']}; letter-spacing: 1.2px; }}
 .v {{ font: 700 30px {FONT}; fill: {t['text']}; }}
 .l {{ font: 500 13px {FONT}; fill: {t['muted']}; }}
 .ln {{ font: 600 14px {FONT}; fill: {t['text']}; }}
 .bar {{ transform-box: fill-box; transform-origin: left; animation: grow 1.2s ease-out both; }}
 .fade {{ animation: fade .8s ease-out both; }}
 @keyframes grow {{ from {{ transform: scaleX(0) }} }}
 @keyframes fade {{ from {{ opacity: 0 }} }}
 @media (prefers-reduced-motion: reduce) {{ .bar, .fade {{ animation: none; }} }}
</style>""",
         f'<rect width="{W}" height="{H}" rx="16" fill="url(#bg)" stroke="{t["edge"]}"/>',
         f'<text class="h" x="36" y="46">ACTIVITY</text>',
         f'<line x1="520" y1="32" x2="520" y2="{H-32}" stroke="{t["edge"]}"/>',
         f'<text class="h" x="556" y="46">TOP LANGUAGES</text>']
    cells = [(f"{s['total']:,}", "contributions, all time"), (f"{s['year']:,}", "in the last year"),
             (f"{s['cur']} d", "current streak"), (f"{s['longest']} d", "longest streak (1 yr)"),
             (str(s["repos"]), "public repos"), (f"{s['commits']:,}", "commits, last year")]
    for i, (v, l) in enumerate(cells):
        x, y = 36 + (i % 3) * 160, 104 + (i // 3) * 86
        o.append(f'<g class="fade" style="animation-delay:{i*0.08:.2f}s"><text class="v" x="{x}" y="{y}">{v}</text>'
                 f'<text class="l" x="{x}" y="{y+24}">{l}</text></g>')
    for i, (name, frac, color) in enumerate(s["langs"]):
        y = 78 + i * 28
        o.append(f'<text class="ln" x="556" y="{y+5}">{name}</text>')
        o.append(f'<rect x="700" y="{y-6}" width="220" height="10" rx="5" fill="{t["track"]}"/>')
        o.append(f'<rect class="bar" style="animation-delay:{i*0.1:.1f}s" x="700" y="{y-6}" width="{max(220*frac, 6):.1f}" height="10" rx="5" fill="{color}"/>')
        o.append(f'<text class="l" x="934" y="{y+5}">{frac*100:.1f}%</text>')
    o.append("</svg>")
    return "\n".join(o)


if __name__ == "__main__":
    stats = collect()
    out = Path(__file__).resolve().parent.parent / "assets"
    out.mkdir(exist_ok=True)
    for name, theme in THEMES.items():
        (out / f"stats-{name}.svg").write_text(render(stats, theme), encoding="utf-8")
    print(json.dumps({k: v for k, v in stats.items() if k != "langs"}), [l[0] for l in stats["langs"]])
