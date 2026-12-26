"""Refresh profile cards from public metrics. Never commit a provider's raw SVG."""
from hashlib import sha256
from pathlib import Path
import re
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET

ASSETS = Path(__file__).resolve().parents[2] / "assets"
USER = "MUHAMMADUSAMA64874"
RANK = f"https://github-readme-stats-fast.vercel.app/api?username={USER}&show=reviews&disable_animations=true&show_icons=true&rank_icon=default"
STREAK = f"https://streak-stats.demolab.com/?user={USER}&disable_animations=true&theme=dark&mode=daily"
LIME, WHITE, GREY = "#c2fa40", "#f2f5ed", "#b1bbad"


def fetch(url):
    request = Request(url, headers={"User-Agent": "profile-readme-refresh"})
    with urlopen(request, timeout=20) as response:
        data = response.read(100_001)
    if len(data) > 100_000 or b"<!DOCTYPE" in data.upper() or b"<!ENTITY" in data.upper():
        raise ValueError("Unexpected response")
    root = ET.fromstring(data)
    if root.tag != "{http://www.w3.org/2000/svg}svg":
        raise ValueError("Expected SVG")
    return root


def checked(pattern, value):
    if not re.fullmatch(pattern, value, re.ASCII):
        raise ValueError("Unexpected metric format")
    return value


def text(x, y, value, size=14, color=WHITE, weight=400, anchor="start"):
    return (f'  <text x="{x}" y="{y}" font-size="{size}" fill="{color}" '
            f'font-weight="{weight}" text-anchor="{anchor}">{value}</text>')


def card(title, parts):
    body = "\n".join(parts)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="420" height="196" viewBox="0 0 420 196" role="img" aria-labelledby="title">
  <title id="title">{title}</title>
  <rect x=".5" y=".5" width="419" height="195" rx="13" fill="#10130f" stroke="#32392d"/>
  <g font-family="Segoe UI, DejaVu Sans, Arial, sans-serif">
{body}
  </g>
</svg>
"""


def stats(root):
    nodes = {e.get("data-testid"): (e.text or "").strip() for e in root.iter() if e.get("data-testid")}
    grade = checked(r"S|[ABC][+-]?", nodes["level-rank-icon"])
    rows = [("Commits (1y)", "commits"), ("Pull requests", "prs"),
            ("PR reviews (1y)", "reviews"), ("Issues", "issues"),
            ("Stars earned", "stars"), ("Repos contributed to (1y)", "contribs")]
    parts = [
        '<path d="M23 35v-7m6 7V18m6 17V24" fill="none" stroke="#c2fa40" stroke-width="3" stroke-linecap="round"/>',
        text(48, 34, "GitHub stats", 18, LIME, 700),
        '<circle cx="342" cy="95" r="45" fill="#1a2114" stroke="#c2fa40" stroke-width="3"/>',
        text(342, 106, grade, 32, WHITE, 700, "middle"),
        text(342, 166, "Rank", 14, GREY, 600, "middle"),
    ]
    title = [f"GitHub stats, rank {grade}"]
    for i, (label, key) in enumerate(rows):
        number = checked(r"[0-9][0-9,]*(?:\.[0-9]+)?[kKmM]?", nodes[key])
        title.append(f"{label} {number}")
        y = 59 + 23 * i
        parts.extend([text(22, y, label, 14, GREY), text(258, y, number, 15, WHITE, 700, "end")])
    return card(", ".join(title), parts)


def streak(root):
    values = [" ".join("".join(e.itertext()).split()) for e in root.findall(".//{*}text")]
    if len(values) != 9 or [values[i] for i in (1, 3, 7)] != [
        "Total Contributions", "Current Streak", "Longest Streak"
    ]:
        raise ValueError("Streak service layout changed")
    total, current, longest = [int(checked(r"[0-9]{1,9}", values[i].replace(",", ""))) for i in (0, 5, 6)]
    if current > longest or longest > total:
        raise ValueError("Inconsistent streaks")
    dates = [checked(r"[A-Za-z0-9 ,.\u2013-]{1,40}", values[i]) for i in (2, 4, 8)]
    parts = [
        '<path d="M21 20h17v15H21zm0 5h17m-13-8v5m9-5v5" fill="none" stroke="#c2fa40" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>',
        text(50, 34, "Total contributions", 18, LIME, 700),
        text(398, 36, f"{total:,}", 26, WHITE, 700, "end"),
        text(22, 57, dates[0], 13, GREY),
        '<path d="M22 72h376" stroke="#32392d"/>',
    ]
    title = [f"{total:,} total contributions"]
    for i, (label, count) in enumerate([("Current streak", current), ("Longest streak", longest)]):
        y = 99 + 51 * i
        days = f"{count:,} day" + ("" if count == 1 else "s")
        title.append(f"{label} {days}")
        parts.extend([text(22, y, label, 15, WHITE, 600),
                      text(22, y + 21, dates[i + 1], 13, GREY),
                      text(398, y + 9, days, 21, LIME if not i else WHITE, 700, "end")])
    return card(", ".join(title), parts)


def refresh():
    readme = ASSETS.parent / "README.md"
    original = readme.read_text(encoding="utf-8")
    updated = original
    for name, url, render in [("stats", RANK, stats), ("streak", STREAK, streak)]:
        path = ASSETS / f"github-{name}.svg"
        try:
            svg = render(fetch(url))
            ET.fromstring(svg)
        except (OSError, ValueError, KeyError, AttributeError, ET.ParseError) as error:
            if not path.exists():
                raise
            print(f"::warning::Keeping previous {name} card ({type(error).__name__})")
            continue
        path.write_text(svg, encoding="utf-8")
        version = sha256(svg.encode("utf-8")).hexdigest()[:12]
        updated = re.sub(
            rf'assets/github-{name}\.svg(?:\?v=[a-zA-Z0-9]+)?(?=")',
            f"assets/github-{name}.svg?v={version}",
            updated,
        )
        print(f"Updated {name}")
    if original != updated:
        readme.write_text(updated, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    refresh()
