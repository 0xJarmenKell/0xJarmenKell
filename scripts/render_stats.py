"""Render matched dark & light GitHub activity telemetry panels.

    python scripts/render_stats.py            # uses GH_TOKEN / GITHUB_TOKEN if set
    GH_USER=someone python scripts/render_stats.py

Writes assets/dark/stats.svg and assets/light/stats.svg.
Standard library only so .github/workflows/profile-stats.yml needs no installs.
"""
from __future__ import annotations

import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from collections import Counter
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from design import (  # noqa: E402
    THEMES,
    W,
    esc,
    surface_frame,
    svg,
    verify_theme_contrast,
)

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
UA = {"User-Agent": "profile-stats-renderer"}

# Markup/templating files inflate byte counts without reflecting application code.
EXCLUDE = {
    "HTML",
    "CSS",
    "SCSS",
    "Sass",
    "Less",
    "EJS",
    "Makefile",
    "Dockerfile",
    "Procfile",
    "Batchfile",
}
ALIASES = {"Hack": "PHP"}  # Linguist frequently classifies PHP templates as Hack.


@dataclass
class Stats:
    login: str
    created_year: int
    public_repos: int
    days: dict[date, int] = field(default_factory=dict)
    lang_bytes: Counter = field(default_factory=Counter)


# ─────────────────────────────── fetching ───────────────────────────────

def http(url: str, *, data: bytes | None = None, headers: dict | None = None, tries: int = 4) -> bytes:
    req = urllib.request.Request(url, data=data, headers={**UA, **(headers or {})})
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read()
        except (urllib.error.URLError, TimeoutError):
            if attempt == tries - 1:
                raise
            time.sleep(2 ** attempt)
    raise AssertionError("unreachable")


def gql(token: str, query: str, **variables) -> dict:
    body = json.dumps({"query": query, "variables": variables}).encode()
    res = json.loads(
        http(
            "https://api.github.com/graphql",
            data=body,
            headers={
                "Authorization": f"bearer {token}",
                "Content-Type": "application/json",
            },
        )
    )
    if res.get("errors"):
        raise RuntimeError(res["errors"])
    return res["data"]


Q_USER = """query($login:String!,$after:String){user(login:$login){createdAt
 all:repositories(ownerAffiliations:OWNER,privacy:PUBLIC){totalCount}
 repositories(ownerAffiliations:OWNER,privacy:PUBLIC,isFork:false,first:100,after:$after){
  pageInfo{hasNextPage endCursor}
  nodes{languages(first:10,orderBy:{field:SIZE,direction:DESC}){edges{size node{name}}}}}}}"""

Q_CAL = """query($login:String!,$from:DateTime!,$to:DateTime!){user(login:$login){
 contributionsCollection(from:$from,to:$to){contributionCalendar{
  weeks{contributionDays{date contributionCount}}}}}}"""


def fetch_graphql(login: str, token: str) -> Stats:
    after, st = None, None
    while True:
        u = gql(token, Q_USER, login=login, after=after)["user"]
        if st is None:
            st = Stats(login, int(u["createdAt"][:4]), u["all"]["totalCount"])
        for repo in u["repositories"]["nodes"]:
            for edge in repo["languages"]["edges"]:
                st.lang_bytes[edge["node"]["name"]] += edge["size"]
        page = u["repositories"]["pageInfo"]
        if not page["hasNextPage"]:
            break
        after = page["endCursor"]

    now = datetime.now(timezone.utc)
    for year in range(st.created_year, now.year + 1):
        to = min(datetime(year, 12, 31, 23, 59, 59, tzinfo=timezone.utc), now)
        cal = gql(
            token,
            Q_CAL,
            login=login,
            **{"from": f"{year}-01-01T00:00:00Z", "to": to.strftime("%Y-%m-%dT%H:%M:%SZ")},
        )
        for wk in cal["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]:
            for d in wk["contributionDays"]:
                st.days[date.fromisoformat(d["date"])] = d["contributionCount"]
    return st


def parse_calendar_html(html: str) -> dict[date, int]:
    ids = dict(re.findall(r'data-date="(\d{4}-\d\d-\d\d)" id="(contribution-day-component-\d+-\d+)"', html))
    by_id = {v: k for k, v in ids.items()}
    out: dict[date, int] = {}
    for cid, n in re.findall(r'for="(contribution-day-component-\d+-\d+)"[^>]*>(No|[\d,]+) contribution', html):
        if cid in by_id:
            out[date.fromisoformat(by_id[cid])] = 0 if n == "No" else int(n.replace(",", ""))
    return out


def fetch_public(login: str) -> Stats:
    user = json.loads(http(f"https://api.github.com/users/{login}"))
    repos, page = [], 1
    while True:
        batch = json.loads(http(f"https://api.github.com/users/{login}/repos?per_page=100&type=owner&page={page}"))
        repos += batch
        if len(batch) < 100:
            break
        page += 1
    st = Stats(login, int(user["created_at"][:4]), user["public_repos"])
    for r in repos:
        if not r["fork"] and r["language"]:
            st.lang_bytes[r["language"]] += max(r["size"], 1) * 1024
    today = date.today()
    for year in range(st.created_year, today.year + 1):
        html = http(f"https://github.com/users/{login}/contributions?from={year}-01-01&to={year}-12-31").decode()
        st.days.update({d: n for d, n in parse_calendar_html(html).items() if d <= today})
    return st


# ─────────────────────────────── metrics ────────────────────────────────

def streaks(days: dict[date, int], today: date) -> tuple[int, int]:
    longest = run = 0
    for d in sorted(days):
        if d > today:
            break
        run = run + 1 if days[d] > 0 else 0
        longest = max(longest, run)
    cur, d = 0, today
    if days.get(d, 0) == 0:
        d -= timedelta(days=1)
    while days.get(d, 0) > 0:
        cur += 1
        d -= timedelta(days=1)
    return longest, cur


def top_languages(lang_bytes: Counter, n: int = 6) -> list[tuple[str, float]]:
    merged: Counter = Counter()
    for k, v in lang_bytes.items():
        k = ALIASES.get(k, k)
        if k not in EXCLUDE:
            merged[k] += v
    total = sum(merged.values()) or 1
    top = merged.most_common(n)
    rest = total - sum(v for _, v in top)
    out = [(k, v / total * 100) for k, v in top]
    if rest / total > 0.005:
        out.append(("Other", rest / total * 100))
    return out


# ─────────────────────────────── render ─────────────────────────────────

def render(st: Stats, t: dict[str, str], today: date | None = None) -> str:
    today = today or datetime.now(timezone.utc).date()
    w, h = W, 396
    pad = 28
    inner_w = w - pad * 2  # 844px

    longest, _current = streaks(st.days, today)
    total = sum(v for d, v in st.days.items() if d <= today)
    start = today - timedelta(days=(today.weekday() + 1) % 7) - timedelta(weeks=52)
    window = {
        start + timedelta(days=i): st.days.get(start + timedelta(days=i), 0)
        for i in range((today - start).days + 1)
    }
    year_total = sum(v for d, v in window.items() if d > today - timedelta(days=365))
    langs = top_languages(st.lang_bytes)

    lang_colors = [t[f"lang{i}"] for i in range(7)]
    levels = [t[f"heat{i}"] for i in range(5)]

    defs = f'<clipPath id="lang-bar"><rect x="{pad}" y="166" width="{inner_w}" height="8" rx="4"/></clipPath>'

    b = [surface_frame(w, h, t, rx=12)]

    # Header
    b.append(
        f'<text x="{pad}" y="42" class="sans" font-size="20" font-weight="700" '
        f'letter-spacing="-0.3" fill="{t["ink"]}">GitHub activity</text>'
    )
    b.append(
        f'<text x="{w - pad}" y="41" text-anchor="end" class="mono" font-size="11" '
        f'fill="{t["ink3"]}">Updated {today.isoformat()}</text>'
    )

    # 5-column architectural metric strip (hairline dividers, no nested cards)
    b.append(f'<path d="M{pad} 60.5H{w - pad}" stroke="{t["rule"]}"/>')
    b.append(f'<path d="M{pad} 130.5H{w - pad}" stroke="{t["rule"]}"/>')

    metrics = [
        (f"{total:,}", "", "All-time contributions"),
        (f"{year_total:,}", "", "Past 12 months"),
        (f"{st.public_repos:,}", "", "Public repositories"),
        (f"{longest:,}", "days" if longest != 1 else "day", "Longest streak"),
        (str(st.created_year), "", "Active since"),
    ]
    col_w = inner_w / len(metrics)
    for i, (val, unit, label) in enumerate(metrics):
        cx = pad + i * col_w
        if i > 0:
            b.append(f'<path d="M{cx:.1f} 74V118" stroke="{t["rule"]}"/>')
        tx = cx + (18 if i > 0 else 0)
        unit_span = (
            f'<tspan dx="4" font-size="13" font-weight="500" letter-spacing="0" fill="{t["ink2"]}">{esc(unit)}</tspan>'
            if unit
            else ""
        )
        b.append(
            f'<text x="{tx:.1f}" y="97" class="num" font-size="24" font-weight="700" '
            f'letter-spacing="-0.5" fill="{t["ink"]}">{esc(val)}{unit_span}</text>'
        )
        b.append(
            f'<text x="{tx:.1f}" y="117" class="sans" font-size="11.5" '
            f'fill="{t["ink3"]}">{esc(label)}</text>'
        )

    # Language breakdown bar + single-row legend
    b.append(
        f'<text x="{pad}" y="156" class="sans" font-size="12" font-weight="600" '
        f'fill="{t["ink2"]}">Top languages</text>'
    )
    b.append(f'<g clip-path="url(#lang-bar)"><rect x="{pad}" y="166" width="{inner_w}" height="8" fill="{t["heat0"]}"/>')
    bx = float(pad)
    for i, (_, pct) in enumerate(langs):
        seg_w = inner_w * pct / 100.0
        b.append(f'<rect x="{bx:.2f}" y="166" width="{seg_w + 0.5:.2f}" height="8" fill="{lang_colors[i % len(lang_colors)]}"/>')
        bx += seg_w
    b.append("</g>")

    shown_langs = langs[:6]
    leg_step = inner_w / max(len(shown_langs), 1)
    for i, (name, pct) in enumerate(shown_langs):
        lx = pad + i * leg_step
        col = lang_colors[i % len(lang_colors)]
        b.append(f'<circle cx="{lx + 4:.1f}" cy="192" r="3.5" fill="{col}"/>')
        b.append(
            f'<text x="{lx + 13:.1f}" y="196" class="sans" font-size="12" font-weight="500" '
            f'fill="{t["ink"]}">{esc(name)} '
            f'<tspan class="mono" font-size="11" font-weight="400" fill="{t["ink3"]}">{pct:.1f}%</tspan></text>'
        )

    b.append(f'<path d="M{pad} 214.5H{w - pad}" stroke="{t["rule"]}"/>')

    # 52-week contribution heatmap
    nz = sorted(v for v in window.values() if v > 0)
    q = [nz[int(len(nz) * f)] if nz else 1 for f in (0.25, 0.5, 0.75)]

    def level(v: int) -> int:
        return 0 if v <= 0 else 1 if v <= q[0] else 2 if v <= q[1] else 3 if v <= q[2] else 4

    n_cols = ((today - start).days // 7) + 1
    cell = 12
    step = 15.85
    grid_w = (n_cols - 1) * step + cell
    x0 = pad + (inner_w - grid_w) / 2.0
    y0 = 244

    last_month = None
    last_label_x = -100.0
    for d, v in window.items():
        c, r = (d - start).days // 7, (d - start).days % 7
        cx_ = x0 + c * step
        if r == 0 and d.month != last_month and c < n_cols - 2 and cx_ - last_label_x >= 32:
            b.append(
                f'<text x="{cx_:.1f}" y="{y0 - 9}" class="mono" font-size="10" '
                f'fill="{t["ink3"]}">{d.strftime("%b")}</text>'
            )
            last_month = d.month
            last_label_x = cx_
        b.append(
            f'<rect x="{cx_:.1f}" y="{y0 + r * 15:.1f}" width="{cell}" height="{cell}" rx="2.5" '
            f'fill="{levels[level(v)]}"><title>{v} on {d.isoformat()}</title></rect>'
        )

    # Heatmap footer + legend
    fy = 374
    b.append(
        f'<text x="{pad}" y="{fy}" class="sans" font-size="12" fill="{t["ink2"]}">'
        f'{year_total:,} contributions in the last 12 months</text>'
    )
    sw_step = 15
    legend_right = w - pad
    more_x = legend_right
    sw_start = legend_right - 34 - 5 * sw_step
    b.append(
        f'<text x="{sw_start - 8}" y="{fy}" text-anchor="end" class="sans" font-size="11" '
        f'fill="{t["ink3"]}">Less</text>'
    )
    for i, col in enumerate(levels):
        b.append(f'<rect x="{sw_start + i * sw_step}" y="{fy - 10}" width="11" height="11" rx="2.5" fill="{col}"/>')
    b.append(
        f'<text x="{more_x}" y="{fy}" text-anchor="end" class="sans" font-size="11" '
        f'fill="{t["ink3"]}">More</text>'
    )

    title = (
        f"GitHub activity for {st.login}: {total:,} contributions all-time, "
        f"{year_total:,} in the past year, longest streak {longest} days, "
        f"top languages " + ", ".join(n for n, _ in langs[:4])
    )
    return svg(w, h, "\n".join(b), title=title, defs=defs)


def main() -> None:
    verify_theme_contrast()
    login = os.environ.get("GH_USER") or os.environ.get("GITHUB_REPOSITORY_OWNER") or "0xJarmenKell"
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    st = fetch_graphql(login, token) if token else fetch_public(login)
    for theme, tokens in THEMES.items():
        path = OUT / theme / "stats.svg"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(render(st, tokens), encoding="utf-8", newline="\n")
        print(f"wrote {path.relative_to(ROOT)} for {login} ({'graphql' if token else 'public fallback'})")


if __name__ == "__main__":
    main()
