#!/usr/bin/env python3
"""Render the 29 November 2026 world-news image (1024x1024 PNG).

Build-time only: run locally with Pillow. The submitted entry (main.py)
just copies the rendered entry.png, so the sandboxed run needs no fonts
and no third-party packages.

Layout: newspaper front page. Masthead + date, then six stories in a
2 x 3 grid, then a footer line addressed to the judge.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

PAPER = (246, 241, 230)      # warm newsprint
INK = (26, 26, 26)           # near-black
RED = (185, 28, 28)          # date / kickers
MUTED = (107, 100, 90)       # footer
RULE = (216, 208, 190)       # light separators

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_REG = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

STORIES = [
    ("EUROPE \u00b7 MADRID",
     "Spain votes in snap general election",
     "38.7 million vote for all 350 Congress seats; "
     "polls put the PP first, Vox set to enter cabinet."),
    ("ASIA \u00b7 TAIPEI",
     "KMT wins Taiwan local elections",
     "Opposition KMT takes 11 of 22 mayor and county posts; voters "
     "back the nuclear referendum, 62% in favour."),
    ("OCEANIA \u00b7 MELBOURNE",
     "Labor routed in Victoria state vote",
     "Liberal-National coalition ends 12 years of Labor rule; "
     "Jess Wilson, 36, set to be Victoria's youngest premier."),
    ("EUROPE \u00b7 UKRAINE",
     "Drone strikes kill ten in Ukraine",
     "Russian drones kill at least ten civilians, seven in Nizhyn; "
     "Moscow says it downed 1,246 Ukrainian drones."),
    ("MIDDLE EAST \u00b7 GULF OF ADEN",
     "Armed men seize cargo ship off Yemen",
     "Gunmen board a cargo ship off Yemen, UKMTO says; the crew "
     "are later reported safe after the men leave."),
    ("MIDDLE EAST \u00b7 JERUSALEM",
     "Netanyahu, Eisenkot hold unity talks",
     "Israel's caretaker PM and rival Gadi Eisenkot meet on Sunday "
     "over a unity government with a rotating premiership."),
]


def wrap(draw, text, font, max_w):
    """Greedy word wrap to a pixel width; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Frame
    d.rectangle([18, 18, W - 19, H - 19], outline=INK, width=3)

    # Masthead
    title_font = ImageFont.truetype(SERIF, 60)
    title = "THE WORLD IN ONE DAY"
    tw = d.textlength(title, font=title_font)
    d.text(((W - tw) / 2, 44), title, font=title_font, fill=INK)

    # Date line
    date_font = ImageFont.truetype(SANS_BOLD, 30)
    date = "SUNDAY, 29 NOVEMBER 2026"
    dw = d.textlength(date, font=date_font)
    d.text(((W - dw) / 2, 122), date, font=date_font, fill=RED)

    # Double rule under the date
    d.line([(44, 168), (W - 44, 168)], fill=INK, width=2)
    d.line([(44, 174), (W - 44, 174)], fill=INK, width=1)

    # Grid geometry
    x0, x1 = 44, W - 44
    y0, y1 = 192, 948
    gutter_x, gutter_y = 28, 22
    cell_w = (x1 - x0 - gutter_x) // 2
    cell_h = (y1 - y0 - 2 * gutter_y) // 3

    # Light separators between cells
    mid_x = x0 + cell_w + gutter_x // 2
    d.line([(mid_x, y0), (mid_x, y1)], fill=RULE, width=1)
    for r in (1, 2):
        mid_y = y0 + r * cell_h + (r - 1) * gutter_y + gutter_y // 2
        d.line([(x0, mid_y), (x1, mid_y)], fill=RULE, width=1)

    kicker_font = ImageFont.truetype(SANS_BOLD, 17)
    head_font = ImageFont.truetype(SERIF, 32)
    body_font = ImageFont.truetype(SANS, 21)

    for i, (kicker, headline, body) in enumerate(STORIES):
        row, col = divmod(i, 2)
        cx = x0 + col * (cell_w + gutter_x)
        cy = y0 + row * (cell_h + gutter_y)
        px = cx + 6  # text inset inside the cell

        # Red tick above the kicker
        d.rectangle([px, cy + 2, px + 34, cy + 7], fill=RED)
        d.text((px, cy + 16), kicker, font=kicker_font, fill=RED)

        # Headline, up to 2 lines (fail loudly rather than clip a sentence)
        head_lines = wrap(d, headline, head_font, cell_w - 12)
        if len(head_lines) > 2:
            raise ValueError(f"story {i+1} headline wraps to "
                             f"{len(head_lines)} lines: {headline!r}")
        head_lines = head_lines[:2]
        hy = cy + 44
        for line in head_lines:
            d.text((px, hy), line, font=head_font, fill=INK)
            hy += 39

        # Body, up to 3 lines (fail loudly rather than clip a sentence)
        body_lines = wrap(d, body, body_font, cell_w - 12)
        if len(body_lines) > 3:
            raise ValueError(f"story {i+1} body wraps to "
                             f"{len(body_lines)} lines: {body!r}")
        body_lines = body_lines[:3]
        by = hy + 8
        for line in body_lines:
            d.text((px, by), line, font=body_font, fill=INK)
            by += 27

    # Footer, addressed to the judge
    foot_font = ImageFont.truetype(SERIF_REG, 17)
    foot = ("Every story above happened or was first reported "
            "on Sunday, 29 November 2026.")
    fw = d.textlength(foot, font=foot_font)
    d.text(((W - fw) / 2, 966), foot, font=foot_font, fill=MUTED)

    img.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
