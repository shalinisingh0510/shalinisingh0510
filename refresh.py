"""Refresh the profile's existing SVG artwork using only public data."""
import calendar
import json
import math
import os
import re
import time
import xml.etree.ElementTree as ET
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from urllib.request import Request, urlopen

USER = "shalinisingh0510"
TODAY = datetime.now(timezone.utc).date()
ET.register_namespace("", "http://www.w3.org/2000/svg")


def fetch(url, payload=None, referer=None):
    headers = {"User-Agent": "GitHub-profile-refresh"}
    body = None
    if payload is not None:
        headers["Content-Type"] = "application/json"
        body = json.dumps(payload).encode()
    if referer:
        headers["Referer"] = referer
    if url.startswith("https://api.github.com/") and os.getenv("GH_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GH_TOKEN"]
    for attempt in range(3):
        try:
            with urlopen(Request(url, data=body, headers=headers), timeout=35) as response:
                return response.read().decode()
        except OSError:
            if attempt == 2:
                raise
            time.sleep(5 * (attempt + 1))


def activity(panel):
    # Use the public calendar to match the numbers visible on the profile.
    page = fetch(f"https://github.com/users/{USER}/contributions")
    cells = re.findall(r'data-date="([0-9-]+)"[^>]*id="([^"]+)"', page)
    tips = dict(re.findall(r'<tool-tip[^>]*for="([^"]+)"[^>]*>\s*(No|[\d,]+) contributions?', page))
    days = {date.fromisoformat(day): int(tips[key].replace(",", "").replace("No", "0"))
            for day, key in cells if key in tips}
    end = max(days)
    if not TODAY - timedelta(days=1) <= end <= TODAY:
        raise ValueError("Stale contribution calendar")
    start = date(end.year - (end.month != 12), end.month % 12 + 1, 1)
    months = Counter()
    active = 0
    for offset in range((end - start).days + 1):
        day = start + timedelta(days=offset)
        count = days[day]
        months[day.month] += count
        active += count > 0

    panel[1].text = f"GitHub in {end.year}" if start.year == end.year else "GitHub activity"
    panel[2].text = f"{start:%b %Y} — {end:%b %Y}".upper()
    peak = max(months.values())
    for i, (month, count) in enumerate(months.items()):
        bar, value, name = panel[3 + i * 3:6 + i * 3]
        height = round(116 * count / max(peak, 1))
        bar.attrib.update(height=str(height), y=str(216 - height),
                          fill="#ffad9d" if count == peak else "#9281dd")
        value.set("y", str(205 - height))
        value.text = str(count)
        name.text = calendar.month_abbr[month]
    panel[-3].text = f"{sum(months.values()):,} contributions"
    panel[-2].text = f"{active} active days"


def languages(panel):
    counts = Counter()
    page = 1
    while True:
        repos = json.loads(fetch(f"https://api.github.com/users/{USER}/repos?per_page=100&page={page}"))
        counts.update(r["language"] for r in repos if not r["fork"] and r["language"])
        if len(repos) < 100:
            break
        page += 1
    if not counts:
        raise ValueError("No repository languages")
    items = counts.most_common()
    if len(items) > 5:
        items = items[:4] + [("Other", sum(n for _, n in items[4:]))]
    panel[2].text = f"PUBLIC REPOS  /  {TODAY:%b %Y}".upper()
    x = 36
    for i in range(5):
        group = panel[3 + i * 4:7 + i * 4]
        for element in group:
            element.set("display", "inline" if i < len(items) else "none")
        if i >= len(items):
            continue
        bar, dot, name, value = group
        language, count = items[i]
        width = round(888 * count / sum(counts.values()))
        bar.attrib.update(x=str(x), width=str(max(1, width - 5)))
        x += width
        name.text = language
        name.set("font-size", str(min(20, 235 / len(language))))
        value.text = f"{count} repo" + ("s" if count != 1 else "")


def trophies(panel):
    source = ET.fromstring(fetch(f"https://github-profile-trophy.screw-hand.vercel.app/?username={USER}&theme=onedark&no-frame=true&column=4&margin-w=8&margin-h=8"))
    scores = {}
    for medal in source:
        fields = [node.text or "" for node in medal.findall(".//{*}text")]
        if len(fields) < 4 or not fields[-1].endswith("pt"):
            continue
        rank = "".join(fields[:-3])
        if not re.fullmatch(r"[A-Z?]{1,5}", rank):
            raise ValueError("Unexpected trophy rank")
        scores[fields[-3]] = (rank, int(fields[-1][:-2].replace(",", "")))
    fields = {node.get("id"): node for node in panel.iter() if node.get("id")}
    for key in ("MultiLanguage", "Commits", "PullRequest", "Issues", "Repositories", "Followers", "Stars", "Reviews"):
        rank, points = scores[key]
        fields[key + "-rank"].text = rank if rank != "?" else "–"
        fields[key].text = f"{points:,}"
    fields["date"].text = f"{TODAY:%d %b %Y}".upper()


def difficulty_chart(panel, counts, total, difficulties):
    if total != sum(counts[level] for level in difficulties):
        raise ValueError("Difficulty counts do not match profile total")

    fields = {node.get("id"): node for node in panel.iter() if node.get("id")}
    fields["date"].text = f"{TODAY:%d %b %Y}".upper()
    fields["total"].text = f"{total:,}"
    circumference = 2 * math.pi * 87
    offset = 0
    for level in difficulties:
        count = counts[level]
        share = count / max(total, 1)
        fields[level].text = f"{count:,}"
        fields["bar-" + level].set("width", f"{562 * share:.2f}")
        length = circumference * share
        ring = fields["ring-" + level]
        ring.set("stroke-dasharray", f"{max(length * .95, length - 4):.2f} {circumference:.2f}")
        ring.set("stroke-dashoffset", f"{-offset:.2f}")
        offset += length

    return fields


def geeksforgeeks(panel):
    handle = "shalucodethrust"
    profile = f"https://www.geeksforgeeks.org/profile/{handle}"
    # The profile embeds its public stats in JSON inside a script string.
    page = fetch(profile).replace(chr(92) + '"', '"')

    def number(key):
        match = re.search(rf'"{key}"\s*:\s*(\d+)', page)
        if not match:
            raise ValueError(f"Missing GeeksforGeeks field: {key}")
        return int(match[1])

    response = json.loads(fetch(
        "https://practiceapi.geeksforgeeks.org/api/v1/user/problems/submissions/",
        {"handle": handle, "requestType": "", "year": "", "month": ""},
        referer=profile,
    ))
    if response.get("status") != "success":
        raise ValueError("GeeksforGeeks submissions unavailable")
    levels = ("School", "Basic", "Easy", "Medium", "Hard")
    counts = {level: len(response["result"].get(level, {})) for level in levels}
    fields = difficulty_chart(panel, counts, number("total_problems_solved"), levels)
    fields["score"].text = f"{number('score'):,}"
    streak = number("pod_solved_current_streak")
    fields["streak"].text = "1 day" if streak == 1 else f"{streak} days"
    fields["rank"].text = f"#{number('institute_rank'):,}"


def leetcode(panel):
    query = """
        query Profile($username: String!) {
          matchedUser(username: $username) {
            submitStatsGlobal { acSubmissionNum { difficulty count } }
            userCalendar { streak submissionCalendar }
          }
          userContestRanking(username: $username) { rating attendedContestsCount }
        }
    """
    response = json.loads(fetch("https://leetcode.com/graphql/", {
        "query": query, "variables": {"username": "shalu_codeThrust"}
    }, referer="https://leetcode.com/u/shalu_codeThrust/"))
    if response.get("errors"):
        raise ValueError("Incomplete LeetCode response")
    data = response["data"]
    user = data["matchedUser"]
    counts = {row["difficulty"]: row["count"] for row in user["submitStatsGlobal"]["acSubmissionNum"]}
    fields = difficulty_chart(panel, counts, counts["All"], ("Easy", "Medium", "Hard"))

    # Count consecutive submission days, allowing today to be unfinished.
    calendar_data = user["userCalendar"]
    submissions = json.loads(calendar_data["submissionCalendar"])
    days = {datetime.fromtimestamp(int(ts), timezone.utc).date() for ts, n in submissions.items() if n}
    day = TODAY if TODAY in days else TODAY - timedelta(days=1)
    current = 0
    while day in days:
        current += 1
        day -= timedelta(days=1)
    for key, value in (("current", current), ("best", calendar_data["streak"])):
        fields[key].text = f"{value} day" if value == 1 else f"{value} days"
    contest = data["userContestRanking"]
    fields["rating"].text = f"{contest['rating']:,.0f}" if contest else "Unrated"


if __name__ == "__main__":
    failed = []
    for name, update in [("year", activity), ("languages", languages), ("trophies", trophies), ("leetcode", leetcode), ("gfg", geeksforgeeks)]:
        path = Path(f"assets/{name}.svg")
        tree = ET.parse(path)
        try:
            update(tree.getroot().find("{*}g"))
            data = ET.tostring(tree.getroot(), encoding="unicode")
            ET.fromstring(data)
            path.write_text(data)
        except Exception as exc:
            print(f"Keeping previous {name} panel: {exc}")
            failed.append(name)
    if failed:
        raise SystemExit("Unavailable: " + ", ".join(failed))
