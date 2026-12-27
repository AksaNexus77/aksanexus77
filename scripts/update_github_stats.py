#!/usr/bin/env python3
"""Refresh the self-hosted GitHub analytics SVGs shown in the profile README."""

from __future__ import annotations

import datetime as dt
import html
import json
import math
import os
import subprocess
import urllib.request
from collections import Counter
from pathlib import Path

USERNAME = "AksaNexus77"
ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
PKT = dt.timezone(dt.timedelta(hours=5))
API = "https://api.github.com"
FONT = "'Segoe UI', Ubuntu, 'Helvetica Neue', Arial, sans-serif"
BG, BORDER, TITLE, TEXT, MUTED, ACCENT = "#120F26", "#2A2350", "#C4B5FD", "#E5E7EB", "#A1A1AA", "#8B5CF6"
LANG_COLORS = {
    "Jupyter Notebook": "#DA5B0B",
    "TypeScript": "#3178C6",
    "Python": "#3572A5",
    "Kotlin": "#A97BFF",
    "HTML": "#E34C26",
    "JavaScript": "#F1E05A",
    "CSS": "#563D7C",
    "C++": "#F34B7D",
    "C": "#555555",
    "Shell": "#89E051",
}

CONTRIBUTIONS_QUERY = """
query($login: String!, $from: DateTime!, $to: DateTime!) {
  user(login: $login) {
    contributionsCollection(from: $from, to: $to) {
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      totalPullRequestReviewContributions
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}
"""


def github_token() -> str:
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        return token
    cred = subprocess.run(
        ["git", "credential", "fill"],
        input="url=https://github.com\n\n",
        text=True,
        capture_output=True,
        check=True,
    ).stdout
    for line in cred.splitlines():
        if line.startswith("password="):
            return line.split("=", 1)[1]
    raise RuntimeError("No GitHub token available")


def request_json(url: str, token: str, payload: dict | None = None) -> dict:
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(url, data=data)
    req.add_header("Authorization", f"Bearer {token}")
    req.add_header("User-Agent", "AksaNexus77-profile-stats")
    req.add_header("Accept", "application/vnd.github+json")
    if data is not None:
        req.add_header("Content-Type", "application/json")
    with urllib.request.urlopen(req, timeout=60) as response:
        return json.loads(response.read().decode())


def api_get(path: str, token: str) -> dict:
    return request_json(API + path, token)


def graphql(query: str, variables: dict, token: str) -> dict:
    result = request_json(API + "/graphql", token, {"query": query, "variables": variables})
    if "errors" in result:
        raise RuntimeError(result["errors"])
    return result["data"]


def collect_contributions(created_at: str, now: dt.datetime, token: str) -> tuple[dict, dict]:
    totals = {"commits": 0, "prs": 0, "issues": 0, "reviews": 0, "contributions": 0}
    days: dict[str, int] = {}
    cursor = dt.datetime.combine(
        dt.date.fromisoformat(created_at[:10]), dt.time.min, tzinfo=dt.timezone.utc
    )
    while cursor <= now:
        window_end = min(cursor + dt.timedelta(days=365) - dt.timedelta(seconds=1), now)
        data = graphql(
            CONTRIBUTIONS_QUERY,
            {
                "login": USERNAME,
                "from": cursor.strftime("%Y-%m-%dT%H:%M:%SZ"),
                "to": window_end.strftime("%Y-%m-%dT%H:%M:%SZ"),
            },
            token,
        )
        collection = data["user"]["contributionsCollection"]
        totals["commits"] += collection["totalCommitContributions"]
        totals["prs"] += collection["totalPullRequestContributions"]
        totals["issues"] += collection["totalIssueContributions"]
        totals["reviews"] += collection["totalPullRequestReviewContributions"]
        calendar = collection["contributionCalendar"]
        totals["contributions"] += calendar["totalContributions"]
        for week in calendar["weeks"]:
            for day in week["contributionDays"]:
                days[day["date"]] = day["contributionCount"]
        cursor = window_end + dt.timedelta(seconds=1)
    return totals, days


def collect_repos(token: str) -> tuple[int, list[tuple[str, float]]]:
    repos = []
    page = 1
    while True:
        batch = api_get(
            f"/users/{USERNAME}/repos?type=owner&per_page=100&page={page}&sort=updated", token
        )
        if not batch:
            break
        repos.extend(batch)
        if len(batch) < 100:
            break
        page += 1

    stars = sum(repo["stargazers_count"] for repo in repos)
    languages: Counter[str] = Counter()
    for repo in repos:
        if repo["fork"]:
            continue
        languages.update(api_get(f"/repos/{repo['full_name']}/languages", token))
    total_bytes = sum(languages.values()) or 1
    top = [(name, 100 * size / total_bytes) for name, size in languages.most_common(6)]
    return stars, top


def compute_streaks(
    days: dict[str, int], today: dt.date
) -> tuple[tuple[int, dt.date | None, dt.date | None], tuple[int, dt.date | None, dt.date | None]]:
    counts = {dt.date.fromisoformat(day): count for day, count in days.items()}
    cursor = today if counts.get(today, 0) > 0 else today - dt.timedelta(days=1)
    end = cursor
    while counts.get(cursor, 0) > 0:
        cursor -= dt.timedelta(days=1)
    start = cursor + dt.timedelta(days=1)
    current_len = (end - start).days + 1 if end >= start else 0

    best = run = 0
    best_start = best_end = run_start = None
    for day in sorted(counts):
        if counts[day] > 0:
            if run == 0:
                run_start = day
            run += 1
            if run > best:
                best, best_start, best_end = run, run_start, day
        else:
            run = 0
    current = (current_len, start if current_len else None, end if current_len else None)
    longest = (best, best_start, best_end)
    return current, longest


def fmt_date(day: dt.date) -> str:
    return f"{day:%b} {day.day}, {day.year}"


def fmt_range(start: dt.date | None, end: dt.date | None) -> str:
    if not start or not end:
        return "No active streak"
    if start.year == end.year:
        return f"{start:%b} {start.day} – {end:%b} {end.day}"
    return f"{start:%b} {start.day}, {start.year} – {end:%b} {end.day}, {end.year}"


def svg_header(width: int, height: int, title: str, desc: str, updated: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="card-title card-desc">\n'
        f'  <title id="card-title">{html.escape(title)}</title>\n'
        f'  <desc id="card-desc">{html.escape(desc)}</desc>\n'
        f'  <rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="12" '
        f'fill="{BG}" stroke="{BORDER}"/>\n'
        f'  <text x="24" y="32" fill="{TITLE}" font-family="{FONT}" font-size="18" '
        f'font-weight="600">{html.escape(title)}</text>\n'
        f'  <text x="{width - 24}" y="31" fill="{MUTED}" font-family="{FONT}" '
        f'font-size="10" text-anchor="end">Updated {updated}</text>\n'
        f'  <line x1="24" y1="44" x2="{width - 24}" y2="44" stroke="{BORDER}"/>\n'
    )


def calculate_rank(
    commits: int,
    prs: int,
    issues: int,
    reviews: int,
    stars: int,
    followers: int,
) -> dict:
    """Rank formula adapted from github-readme-stats, using all-time commit median."""
    def exp_cdf(x: float) -> float:
        return 1 - 2 ** -x

    def log_normal_cdf(x: float) -> float:
        return x / (1 + x)

    weighted = [
        (2, exp_cdf(commits / 1000)),
        (3, exp_cdf(prs / 50)),
        (1, exp_cdf(issues / 25)),
        (1, exp_cdf(reviews / 2)),
        (4, log_normal_cdf(stars / 50)),
        (1, log_normal_cdf(followers / 10)),
    ]
    total_weight = sum(weight for weight, _ in weighted)
    percentile = (1 - sum(weight * score for weight, score in weighted) / total_weight) * 100
    thresholds = [1, 12.5, 25, 37.5, 50, 62.5, 75, 87.5, 100]
    levels = ["S", "A+", "A", "A-", "B+", "B", "B-", "C+", "C"]
    level = next((lvl for lvl, limit in zip(levels, thresholds) if percentile <= limit), levels[-1])
    return {"level": level, "percentile": percentile}


def stats_svg(stats: dict, rank: dict, updated: str) -> str:
    desc = (
        f"{stats['stars']} total stars, {stats['commits']} total commits, "
        f"{stats['prs']} pull requests, {stats['issues']} issues, "
        f"rank {rank['level']}. Updated {updated}."
    )
    parts = [svg_header(580, 195, "GitHub Analytics", desc, updated)]
    parts.append(f'  <line x1="235" y1="60" x2="235" y2="180" stroke="{BORDER}"/>\n')
    parts.append(f'  <line x1="446" y1="60" x2="446" y2="180" stroke="{BORDER}"/>\n')
    items = [
        ("Total Stars Earned", stats["stars"], 28, 38, 76, 108),
        ("Total Commits", stats["commits"], 239, 249, 76, 108),
        ("Total Pull Requests", stats["prs"], 28, 38, 144, 176),
        ("Total Issues", stats["issues"], 239, 249, 144, 176),
    ]
    for label, value, bar_x, text_x, label_y, value_y in items:
        parts.append(
            f'  <rect x="{bar_x}" y="{label_y - 11}" width="3" height="12" rx="1.5" fill="{ACCENT}"/>\n'
            f'  <text x="{text_x}" y="{label_y}" fill="{MUTED}" font-family="{FONT}" '
            f'font-size="12">{label}</text>\n'
            f'  <text x="{text_x}" y="{value_y}" fill="{TEXT}" font-family="{FONT}" '
            f'font-size="27" font-weight="700">{value}</text>\n'
        )
    cx, cy, radius = 513, 120, 40
    circumference = 2 * math.pi * radius
    progress = max(0.0, min(100.0, 100 - rank["percentile"]))
    parts.append(
        f'  <circle cx="{cx}" cy="{cy}" r="{radius}" fill="none" stroke="{BORDER}" stroke-width="6"/>\n'
    )
    if progress > 0:
        arc = circumference * progress / 100
        parts.append(
            f'  <circle cx="{cx}" cy="{cy}" r="{radius}" fill="none" stroke="{ACCENT}" '
            f'stroke-width="6" stroke-linecap="round" stroke-dasharray="{arc:.2f} {circumference:.2f}" '
            f'transform="rotate(-90 {cx} {cy})"/>\n'
        )
    parts.append(
        f'  <text x="{cx}" y="{cy + 9}" fill="{TITLE}" font-family="{FONT}" font-size="26" '
        f'font-weight="700" text-anchor="middle">{html.escape(rank["level"])}</text>\n'
    )
    parts.append("</svg>\n")
    return "".join(parts)


def streak_svg(
    total: int,
    created: dt.date,
    current: tuple[int, dt.date | None, dt.date | None],
    longest: tuple[int, dt.date | None, dt.date | None],
    updated: str,
) -> str:
    cur_len, cur_start, cur_end = current
    best_len, best_start, best_end = longest
    desc = (
        f"{total} contributions since {fmt_date(created)}; current streak {cur_len} days "
        f"({fmt_range(cur_start, cur_end)}); longest streak {best_len} days "
        f"({fmt_range(best_start, best_end)}). Updated {updated}."
    )
    parts = [svg_header(495, 195, "GitHub Streak", desc, updated)]
    parts.append(f'  <line x1="174" y1="60" x2="174" y2="180" stroke="{BORDER}"/>\n')
    parts.append(f'  <line x1="321" y1="60" x2="321" y2="180" stroke="{BORDER}"/>\n')
    columns = [
        (87, "Total Contributions", str(total), f"since {fmt_date(created)}", TEXT),
        (247, "Current Streak", f"{cur_len} days", fmt_range(cur_start, cur_end), TITLE),
        (408, "Longest Streak", f"{best_len} days", fmt_range(best_start, best_end), TEXT),
    ]
    for center, label, value, sub, color in columns:
        parts.append(
            f'  <text x="{center}" y="78" fill="{MUTED}" font-family="{FONT}" font-size="12" '
            f'text-anchor="middle">{label}</text>\n'
            f'  <text x="{center}" y="122" fill="{color}" font-family="{FONT}" font-size="26" '
            f'font-weight="700" text-anchor="middle">{value}</text>\n'
            f'  <text x="{center}" y="146" fill="{MUTED}" font-family="{FONT}" font-size="11" '
            f'text-anchor="middle">{sub}</text>\n'
        )
    parts.append("</svg>\n")
    return "".join(parts)


def langs_svg(languages: list[tuple[str, float]], updated: str) -> str:
    summary = ", ".join(f"{name} {pct:.1f}%" for name, pct in languages)
    desc = f"Top languages across public repositories: {summary}. Updated {updated}."
    parts = [svg_header(320, 195, "Top Languages", desc, updated)]
    for i, (name, pct) in enumerate(languages):
        y = 68 + i * 20
        color = LANG_COLORS.get(name, ACCENT)
        width = max(2.0, 78 * pct / 100)
        parts.append(
            f'  <circle cx="27" cy="{y - 4}" r="4" fill="{color}"/>\n'
            f'  <text x="38" y="{y}" fill="{TEXT}" font-family="{FONT}" font-size="12">{html.escape(name)}</text>\n'
            f'  <rect x="178" y="{y - 8}" width="78" height="6" rx="3" fill="#241F3D"/>\n'
            f'  <rect x="178" y="{y - 8}" width="{width:.1f}" height="6" rx="3" fill="{color}"/>\n'
            f'  <text x="296" y="{y}" fill="{MUTED}" font-family="{FONT}" font-size="11" '
            f'text-anchor="end">{pct:.1f}%</text>\n'
        )
    parts.append("</svg>\n")
    return "".join(parts)


def main() -> None:
    token = github_token()
    user = api_get(f"/users/{USERNAME}", token)
    created = dt.date.fromisoformat(user["created_at"][:10])
    now = dt.datetime.now(dt.timezone.utc)
    today = now.astimezone(PKT).date()

    totals, days = collect_contributions(user["created_at"], now, token)
    current, longest = compute_streaks(days, today)
    stars, languages = collect_repos(token)
    rank = calculate_rank(
        commits=totals["commits"],
        prs=totals["prs"],
        issues=totals["issues"],
        reviews=totals["reviews"],
        stars=stars,
        followers=user["followers"],
    )
    updated = fmt_date(today)
    stats = {
        "stars": stars,
        "commits": totals["commits"],
        "prs": totals["prs"],
        "issues": totals["issues"],
    }
    outputs = {
        "github-stats.svg": stats_svg(stats, rank, updated),
        "github-streak.svg": streak_svg(totals["contributions"], created, current, longest, updated),
        "top-languages.svg": langs_svg(languages, updated),
    }
    ASSETS.mkdir(exist_ok=True)
    for name, content in outputs.items():
        path = ASSETS / name
        if not path.exists() or path.read_text(encoding="utf-8") != content:
            path.write_text(content, encoding="utf-8", newline="\n")
            print("updated", path.relative_to(ROOT))
        else:
            print("unchanged", path.relative_to(ROOT))
    print(
        f"stars={stars} commits={totals['commits']} prs={totals['prs']} "
        f"issues={totals['issues']} contributions={totals['contributions']} "
        f"current_streak={current[0]} longest_streak={longest[0]} "
        f"rank={rank['level']} ({rank['percentile']:.1f})"
    )


if __name__ == "__main__":
    main()
