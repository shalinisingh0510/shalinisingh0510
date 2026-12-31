"""Refresh the profile's existing SVG artwork using only public data."""
import calendar
import json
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


def fetch(url):
    headers = {"User-Agent": "GitHub-profile-refresh"}
    if url.startswith("https://api.github.com/") and os.getenv("GH_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GH_TOKEN"]
    for attempt in range(3):
        try:
            with urlopen(Request(url, headers=headers), timeout=35) as response:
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
    for i, key in enumerate(["MultiLanguage", "Commits", "PullRequest", "Issues", "Repositories", "Followers"]):
        medal, title, value = panel[3 + i * 3:6 + i * 3]
        rank, points = scores[key]
        medal.find("{*}text").text = rank
        value.text = str(points)
    panel[2].text = f"{TODAY:%d %b %Y}".upper()
    panel[-1].text = f"Stars received   {scores['Stars'][1]}     ·     Reviews   {scores['Reviews'][1]}"


if __name__ == "__main__":
    failed = []
    for name, update in [("year", activity), ("languages", languages), ("trophies", trophies)]:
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
