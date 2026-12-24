"""Draw the last 30 days of GitHub contributions as a push-to-talk voice waveform.

Standard library only, so the workflow has nothing to install.
Usage:
  python3 scripts/on_air.py --user NAME --out DIR         (reads GITHUB_TOKEN)
  python3 scripts/on_air.py --input calendar.json --out DIR
"""
import argparse
import datetime as dt
import json
import os
import pathlib
import sys
import urllib.request

DAYS = 30
WIDTH, HEIGHT = 344, 84
WAVE_X, WAVE_MID, WAVE_MAX = 58, 48, 38
PITCH, BAR = 6, 4
QUERY = """query($user: String!) { user(login: $user) { contributionsCollection {
  contributionCalendar { weeks { contributionDays { date contributionCount } } } } } }"""

THEMES = {
    "dark": dict(bg="#1d1738", edge="#3a2f6b", text="#ffffff", soft="#b9aef5", bar="#ffd23f", new="#6fe3c8", quiet="#4a3e82"),
    "light": dict(bg="#fff8e4", edge="#2b2140", text="#2b2140", soft="#6a5bb0", bar="#5d4ad6", new="#1f9d84", quiet="#cfc4ea"),
}

GLYPHS = {
    "A": "01110 10001 11111 10001 10001", "B": "11110 10001 11110 10001 11110", "C": "01111 10000 10000 10000 01111",
    "D": "11110 10001 10001 10001 11110", "E": "11111 10000 11110 10000 11111", "F": "11111 10000 11110 10000 10000",
    "G": "01111 10000 10011 10001 01111", "H": "10001 10001 11111 10001 10001", "I": "111 010 010 010 111",
    "J": "00111 00001 00001 10001 01110", "K": "10010 10100 11000 10100 10010", "L": "1000 1000 1000 1000 1111",
    "M": "10001 11011 10101 10001 10001", "N": "10001 11001 10101 10011 10001", "O": "01110 10001 10001 10001 01110",
    "P": "11110 10001 11110 10000 10000", "Q": "01110 10001 10101 10010 01101", "R": "11110 10001 11110 10010 10001",
    "S": "01111 10000 01110 00001 11110", "T": "11111 00100 00100 00100 00100", "U": "10001 10001 10001 10001 01110",
    "V": "10001 10001 01010 01010 00100", "W": "10001 10001 10101 11011 10001", "X": "10001 01010 00100 01010 10001",
    "Y": "10001 01010 00100 00100 00100", "Z": "11111 00010 00100 01000 11111", " ": "000 000 000 000 000",
    "0": "01110 10011 10101 11001 01110", "1": "010 110 010 010 111", "2": "11110 00001 01110 10000 11111",
    "3": "11110 00001 00110 00001 11110", "4": "10010 10010 11111 00010 00010", "5": "11111 10000 11110 00001 11110",
    "6": "01110 10000 11110 10001 01110", "7": "11111 00001 00010 00100 00100", "8": "01110 10001 01110 10001 01110",
    "9": "01110 10001 01111 00001 01110",
}


def parse_days(payload):
    """Return [(date, count)] in date order from a GraphQL answer."""
    if payload.get("errors") or not (payload.get("data") or {}).get("user"):
        raise ValueError("GitHub did not return a contribution calendar")
    weeks = payload["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    days = [(dt.date.fromisoformat(d["date"]), int(d["contributionCount"])) for w in weeks for d in w["contributionDays"]]
    return sorted(days)


def window(days, size=DAYS):
    """The latest `size` days. A short or silent window is refused, so a bad answer never replaces a good card."""
    recent = days[-size:]
    if len(recent) < size:
        raise ValueError(f"expected {size} days, got {len(recent)}")
    if not any(count for _, count in recent):
        raise ValueError("no contributions in the window")
    return recent


def bar_height(count, peak):
    """Pixels on each side of the centre line. A day with work is always taller than a silent one."""
    return 0 if count == 0 else max(2, round(count / peak * WAVE_MAX / 2))


def text_width(text, scale=1):
    return sum(len(GLYPHS[c].split()[0]) + 1 for c in text) * scale - scale


def draw_text(text, x, y, colour, scale=1):
    path = []
    for char in text:
        rows = GLYPHS[char].split()
        for r, row in enumerate(rows):
            for c, bit in enumerate(row):
                if bit == "1":
                    path.append(f"M{x + c * scale} {y + r * scale}h{scale}v{scale}h-{scale}z")
        x += (len(rows[0]) + 1) * scale
    return f'<path fill="{colour}" d="{"".join(path)}"/>'


def rect(x, y, w, h, colour, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{colour}"{extra}/>'


def radio(x, y):
    ink, yellow, shade, screen = "#2b2140", "#ffd23f", "#e0a424", "#243a5e"
    parts = [rect(x + 4, y, 4, 17, ink), rect(x + 5, y + 1, 2, 16, "#8d86a8"), rect(x + 18, y + 11, 6, 6, ink),
             rect(x + 19, y + 12, 4, 5, "#8d86a8"), rect(x + 1, y + 16, 28, 46, ink), rect(x, y + 17, 30, 44, ink),
             rect(x + 2, y + 18, 26, 42, yellow), rect(x + 2, y + 57, 26, 3, shade), rect(x + 5, y + 21, 20, 13, ink),
             rect(x + 6, y + 22, 18, 11, screen), rect(x - 3, y + 27, 3, 14, ink), rect(x - 2, y + 28, 2, 12, "#ff6b6b")]
    parts += [rect(x + 8 + i * 3, y + 27 - h // 2, 2, h, "#6fe3c8") for i, h in enumerate((3, 7, 5, 9, 3))]
    parts += [rect(x + 7, y + 39 + i * 4, 16, 2, ink) for i in range(4)]
    parts.append(rect(x + 24, y + 13, 3, 3, "#ff6b6b", ' class="led"'))
    return "".join(parts)


def label(day):
    return f"{day.day} {day:%b}".upper()


def render(days, theme):
    t = THEMES[theme]
    total, peak = sum(c for _, c in days), max(c for _, c in days)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" shape-rendering="crispEdges" role="img">',
           f"<title>{total} contributions in the last {len(days)} days</title>",
           "<style>.b{animation:p 6s linear infinite}.led{animation:l 1.2s steps(2,jump-none) infinite}"
           "@keyframes p{0%,6%{opacity:1}14%,100%{opacity:.82}}@keyframes l{from{opacity:1}to{opacity:.25}}"
           "@media (prefers-reduced-motion:reduce){.b,.led{animation:none}}</style>",
           rect(1, 0, WIDTH - 2, HEIGHT, t["edge"]), rect(0, 1, WIDTH, HEIGHT - 2, t["edge"]),
           rect(1, 1, WIDTH - 2, HEIGHT - 2, t["bg"]), radio(14, 10)]
    out.append(rect(WAVE_X, 9, text_width("ON AIR") + 6, 9, "#ff6b6b"))
    out.append(draw_text("ON AIR", WAVE_X + 3, 11, "#ffffff"))
    out.append(draw_text(f"MY LAST {len(days)} DAYS ON GITHUB", WAVE_X + 45, 11, t["soft"]))
    for i, (_, count) in enumerate(days):
        x, half = WAVE_X + i * PITCH, bar_height(count, peak)
        if half:
            colour = t["new"] if i >= len(days) - 7 else t["bar"]
            delay = f' class="b" style="animation-delay:{i * 0.2 - 6:.1f}s"'
            out.append(rect(x, WAVE_MID - half, BAR, half * 2, colour, delay))
        else:
            out.append(rect(x, WAVE_MID - 1, BAR, 2, t["quiet"]))
    out.append(draw_text(label(days[0][0]), WAVE_X, 72, t["soft"]))
    end = label(days[-1][0])
    out.append(draw_text(end, WAVE_X + len(days) * PITCH - (PITCH - BAR) - text_width(end), 72, t["soft"]))
    number = str(total)
    scale = 3 if len(number) <= 3 else 2
    middle = 290
    out.append(draw_text(number, middle - text_width(number, scale) // 2, 34, t["text"], scale))
    out.append(draw_text("CONTRIBUTIONS", middle - text_width("CONTRIBUTIONS") // 2, 56, t["soft"]))
    return "".join(out) + "</svg>\n"


def fetch(user, token):
    body = json.dumps({"query": QUERY, "variables": {"user": user}}).encode()
    request = urllib.request.Request("https://api.github.com/graphql", data=body,
                                     headers={"Authorization": f"Bearer {token}", "User-Agent": "on-air-card"})
    with urllib.request.urlopen(request, timeout=30) as answer:
        return json.load(answer)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--user")
    source.add_argument("--input", type=pathlib.Path)
    parser.add_argument("--out", type=pathlib.Path, required=True)
    args = parser.parse_args(argv)
    payload = json.loads(args.input.read_text()) if args.input else fetch(args.user, os.environ["GITHUB_TOKEN"])
    try:
        days = window(parse_days(payload))
    except ValueError as problem:
        print(f"on-air: {problem}; keeping the current card", file=sys.stderr)
        return 1
    args.out.mkdir(parents=True, exist_ok=True)
    for theme in THEMES:
        (args.out / f"on-air-{theme}.svg").write_text(render(days, theme), encoding="utf-8")
    print(f"on-air: {sum(c for _, c in days)} contributions, {days[0][0]} to {days[-1][0]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
