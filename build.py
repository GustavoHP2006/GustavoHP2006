#!/usr/bin/env python3
"""Generates dark_mode.svg and light_mode.svg. Edit INFO, then run: python3 build.py"""

from html import escape
from pathlib import Path

USER, HOST = "gustavo", "github"
COMMAND = "fastfetch"

# ("title", text) | ("row", key, value) | ("section", text) | ("gap",) | ("palette",)
INFO = [
    ("title", "Gustavo Henrique Patricio"),
    ("row", "Role", "RPA Developer | Full Stack"),
    ("row", "OS", "CachyOS Linux"),
    ("row", "Uptime", "on GitHub since 2022"),
    ("gap",),
    ("section", "Stack"),
    ("row", "Languages", "Python, TypeScript, JavaScript"),
    ("row", "Frontend", "Vue, HTML, CSS"),
    ("row", "Automation", "Selenium, PyAutoGUI, pandas"),
    ("row", "Tools", "Linux, Git"),
    ("gap",),
    ("section", "Projects"),
    ("row", "RPA-CHALLENGE", "Bot for rpachallenge.com"),
    ("gap",),
    ("section", "Contact"),
    ("row", "LinkedIn", "in/gustavoph"),
    ("gap",),
    ("palette",),
]

LOGO = r"""
           .-------------------------:
          .+=========================.
         :++===++==================-       :++-
        :*++====+++++=============-        .==:
       -*+++=====+***++==========:
      =*++++========------------:
     =*+++++=====-                     ...
   .+*+++++=-===:                    .=+++=:
  :++++=====-==:                     -*****+
 :++========-=.                      .=+**+.
.+==========-.                          .
 :+++++++====-                                .--==-.
  :++==========.                             :+++++++:
   .-===========.                            =*****+*+
    .-===========:                           .+*****+:
      -=======++++:::::::::::::::::::::::::-:  .---:
       :======++++====+++******************=.
        :=====+++==========++++++++++++++*-
         .====++==============++++++++++*-
          .===+==================+++++++:
           .-=======================+++:
             ..........................
""".strip("\n").split("\n")

THEMES = {
    "dark": {
        "bg": "#0f1518", "bar": "#172024", "border": "#2b383d",
        "text": "#d5dfe0", "muted": "#8b9b9f", "accent": "#2fd6b5",
        "logo": {".:-": "#1c7f78", "=": "#1fae9b", "+": "#2fd6b5", "*": "#8ff0d8"},
        "palette": ["#f0716b", "#e9b15c", "#8fd16a", "#2fd6b5", "#62b0ef", "#c192ee"],
    },
    "light": {
        "bg": "#fbfdfc", "bar": "#edf3f1", "border": "#c9d6d3",
        "text": "#1d2b2d", "muted": "#5a6b6e", "accent": "#00766a",
        "logo": {".:-": "#7cc4b8", "=": "#2fa292", "+": "#00867a", "*": "#00564f"},
        "palette": ["#c93c37", "#a86a00", "#3d7f1f", "#00867a", "#1f6fb8", "#8446b8"],
    },
}

WIDTH, PAD, BAR = 880, 26, 34
TEXT_SIZE, TEXT_ADV, TEXT_LEAD = 14, 8.4, 20
LOGO_SIZE, LOGO_ADV, LOGO_LEAD = 11.5, 6.9, 15.5
INFO_X = 432
KEY_COLS = 15
FONT = "ui-monospace,SFMono-Regular,Menlo,Consolas,'DejaVu Sans Mono','Liberation Mono',monospace"


def run(x, y, text, color, adv=TEXT_ADV, cls=""):
    """One text run. textLength pins its width, so columns line up in any monospace font."""
    attr = f' class="{cls}"' if cls else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" textLength="{len(text) * adv:.1f}" '
            f'lengthAdjust="spacingAndGlyphs"{attr}>{escape(text)}</text>')


def logo_line(line, y, colors):
    def color_of(ch):
        return next((c for chars, c in colors.items() if ch in chars), None)

    out, i = [], 0
    while i < len(line):
        j, color = i, color_of(line[i])
        while j < len(line) and color_of(line[j]) == color:
            j += 1
        if color:
            out.append(run(PAD + i * LOGO_ADV, y, line[i:j], color, LOGO_ADV))
        i = j
    return "".join(out)


def prompt(y, t):
    who = f"{USER}@{HOST}"
    end = PAD + len(who) * TEXT_ADV
    return (run(PAD, y, who, t["accent"], cls="b") + run(end, y, ":~$", t["muted"]),
            end + 4 * TEXT_ADV)


def info_line(item, y, t):
    kind = item[0]
    if kind == "title":
        rule = f'<path d="M{INFO_X} {y + 9:.1f}H{WIDTH - PAD}" stroke="{t["border"]}"/>'
        return run(INFO_X, y, item[1], t["accent"], cls="b") + rule
    if kind == "section":
        start = INFO_X + (len(item[1]) + 1) * TEXT_ADV
        rule = f'<path d="M{start:.1f} {y - 4:.1f}H{WIDTH - PAD}" stroke="{t["border"]}"/>'
        return run(INFO_X, y, item[1], t["muted"]) + rule
    if kind == "row":
        return (run(INFO_X, y, item[1], t["accent"])
                + run(INFO_X + KEY_COLS * TEXT_ADV, y, item[2], t["text"]))
    if kind == "palette":
        return "".join(f'<rect x="{INFO_X + i * 30}" y="{y - 12:.1f}" width="30" height="14" fill="{c}"/>'
                       for i, c in enumerate(t["palette"]))
    return ""


def build(t):
    first = BAR + 30
    top = first + 34
    heights = [10 if item[0] == "gap" else 26 if item[0] == "title" else TEXT_LEAD for item in INFO]
    block = max(sum(heights), len(LOGO) * LOGO_LEAD)
    last = top + block + 22
    height = round(last + 24)

    body = []

    def reveal(content, delay, cls="r"):
        if content:
            body.append(f'<g class="{cls}" style="animation-delay:{delay:.2f}s">{content}</g>')

    head, cmd_x = prompt(first, t)
    cmd_w = len(COMMAND) * TEXT_ADV
    body.append(head)
    body.append(f'<clipPath id="c"><rect class="type" x="{cmd_x:.1f}" y="{first - 16}" '
                f'width="{cmd_w:.1f}" height="22"/></clipPath>')
    body.append(f'<g clip-path="url(#c)">{run(cmd_x, first, COMMAND, t["text"])}</g>')

    logo_y = top + (block - len(LOGO) * LOGO_LEAD) / 2
    for i, line in enumerate(LOGO):
        reveal(logo_line(line, logo_y + i * LOGO_LEAD, t["logo"]), 1.1 + i * 0.035, "r logo")

    y = top + (block - sum(heights)) / 2
    for i, (item, h) in enumerate(zip(INFO, heights)):
        reveal(info_line(item, y, t), 1.1 + i * 0.045)
        y += h

    tail, cur_x = prompt(last, t)
    reveal(tail + f'<rect class="cur" x="{cur_x:.1f}" y="{last - 12:.1f}" width="8.4" height="16" '
                  f'fill="{t["text"]}"/>', 2.1)

    label = escape("; ".join(f"{i[1]}: {i[2]}" for i in INFO if i[0] == "row"), quote=True)
    bx, by = WIDTH - 22, BAR / 2
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {height}" width="{WIDTH}" height="{height}" role="img" aria-label="{label}">
<style>
text{{font-family:{FONT};font-size:{TEXT_SIZE}px;white-space:pre}}
.logo text{{font-size:{LOGO_SIZE}px}}
.b{{font-weight:700}}
.r{{animation:show .2s ease-out both}}
.type{{transform-box:fill-box;transform-origin:left;animation:type .7s steps({len(COMMAND)}) .25s both}}
.cur{{animation:blink 1.1s steps(1) infinite}}
@keyframes show{{from{{opacity:0}}}}
@keyframes type{{from{{transform:scaleX(0)}}}}
@keyframes blink{{50%{{opacity:0}}}}
@media (prefers-reduced-motion:reduce){{.r,.type,.cur{{animation:none}}}}
</style>
<rect x=".5" y=".5" width="{WIDTH - 1}" height="{height - 1}" rx="8" fill="{t['bg']}" stroke="{t['border']}"/>
<path d="M1 {BAR}V8.5A7.5 7.5 0 0 1 8.5 1H{WIDTH - 8.5}A7.5 7.5 0 0 1 {WIDTH - 1} 8.5V{BAR}Z" fill="{t['bar']}"/>
<path d="M1 {BAR}.5H{WIDTH - 1}" stroke="{t['border']}"/>
{run(PAD, by + 5, f"{USER}@{HOST}: ~", t['muted'])}
<g stroke="{t['muted']}" stroke-width="1.3" fill="none"><path d="M{bx - 52} {by + 4}h9"/><rect x="{bx - 28}" y="{by - 4.5}" width="9" height="9"/><path d="M{bx - 5} {by - 4.5}l9 9m0 -9l-9 9"/></g>
{chr(10).join(body)}
</svg>
"""


if __name__ == "__main__":
    here = Path(__file__).parent
    for name, theme in THEMES.items():
        (here / f"{name}_mode.svg").write_text(build(theme), encoding="utf-8")
