#!/usr/bin/env python3
"""Draw the 4 December 2026 world-news infographic (1024x1024 PNG).

Layout: navy masthead with AI-generated globe art, a wide lead card on the
Kyiv strikes, eight region panels with 38 short sourced stories, a numbers
strip and a sources footer. All text is drawn with Pillow so every label is
exactly legible; no text comes from the generated art.

Run: python3 draw_news.py  -> writes entry.png next to this file.
Requires Pillow at build time only; the shipped entry is produced by main.py
copying the vendored entry.png.
"""
import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024

NAVY = (14, 27, 46)
NAVY2 = (24, 45, 74)
GOLD = (212, 175, 105)
PAPER = (247, 243, 234)
INK = (22, 26, 34)
MUTED = (92, 96, 104)
RED = (178, 34, 34)
WHITE = (255, 255, 255)
CARD = (255, 255, 255)
LINE = (214, 208, 194)

REGION_COLORS = {
    "EUROPE": (31, 78, 121),
    "MIDDLE EAST": (146, 64, 14),
    "SOUTH ASIA": (27, 94, 61),
    "ASIA-PACIFIC": (88, 44, 120),
    "AFRICA": (150, 96, 8),
    "THE AMERICAS": (120, 32, 64),
    "TECH & SCIENCE": (42, 92, 96),
    "SPORT": (28, 84, 48),
}

PANELS = [
    ("EUROPE", [
        "EU force boards 'shadow fleet' tanker in Arabian Sea",
        "UK to sanction Russia's answer to Starlink satellites",
        "Norway ousts Nobel Peace Prize chair in a rare move",
        "German EV boom: pure electrics pass hybrids in Nov.",
        "France jails IS propagandist \u00c9milie K\u00f6nig for 16 years",
    ]),
    ("MIDDLE EAST", [
        "UAE quits the Quad group working on the Sudan war",
        "UN seeks $2.8bn to fight hunger in the Horn of Africa",
        "Israel approves limited stabilisation force for Gaza",
        "Settlers set fire to churches in the West Bank",
        "UN: Israel likely committed war crimes in Lebanon",
    ]),
    ("SOUTH ASIA", [
        "India passes women's reservation bills, 177-65 in Rajya Sabha",
        "CAT 2026 answer key released; objections open 8 Dec",
        "India-US trade talks continue in New Delhi",
        "Indian Navy ships guard shipping in the Arabian Sea",
        "Nepal declares 3,915 missing in August floods dead",
    ]),
    ("ASIA-PACIFIC", [
        "South Korea unveils EV plan: 2m cars a year by 2030",
        "Vanuatu launches global deep-sea science assessment",
        "Japan FM meets Pacific Islands ministers in Suva",
        "Toa Samoa leapfrog England to No. 3 in rugby league",
        "Indonesia marks World Anti-Corruption Day in 5 provinces",
    ]),
    ("AFRICA", [
        "Kenya court allows case against electoral chief",
        "EU moves to reopen dialogue with Sahel nations",
        "Gambia's Barrow seeks a disputed new term",
        "Eswatini gives illegal foreign firms 12 months to leave",
    ]),
    ("THE AMERICAS", [
        "Nvidia chief Jensen Huang grilled by US Senate",
        "US court clears way to execute Fort Hood gunman",
        "Chile frees French athletes held over geoglyph photos",
        "Rights body condemns murder of Ecuador journalist",
        "Family urges Congress probe into teen Nolan Wells' death",
    ]),
    ("TECH & SCIENCE", [
        "Clay Institute undecided on $1m Riemann AI-proof prize",
        "UN: strongest El Ni\u00f1o on record to peak in Dec-Jan",
        "M5.5 quake shakes Turkey's Corum province",
        "India launches CATCH 2.0: AI for cancer care",
    ]),
    ("SPORT", [
        "Chess: Gukesh draws Game 7; Sindarov leads 4.5-2.5",
        "Delhi Royals win Super 90 League opener in Nairobi",
        "Tanvi Sharma reaches Guwahati Masters last 16",
        "Atiqa Mir, 11, first Asian to win FIA Rising Stars junior",
        "India A women seal T20 series over England A",
    ]),
]

LEAD_HEAD = "KYIV UNDER FIRE"
LEAD_BODY = (
    "Russian missiles and drones hit Kyiv in a major daytime attack: "
    "25 people killed across Ukraine, the German embassy damaged, "
    "a drone strike filmed near the Opera House."
)
LEAD_SUB = (
    "At NATO talks in Brussels, US Secretary of State Rubio warns "
    "the war risks spreading beyond Ukraine."
)

NUMBERS = (
    "25 killed in Ukraine  |  $2.8bn UN appeal  |  "
    "M5.5 Turkey quake  |  177-65 India vote  |  4.5-2.5 chess"
)
FOOTER = (
    "All stories happened or were first reported on Friday 4 December 2026.  "
    "Sources: BBC, Reuters, IANS, AP, AFP, UN, PINA."
)


def font(name, size):
    for path in (
        f"/usr/share/fonts/truetype/dejavu/{name}.ttf",
        f"/usr/share/fonts/truetype/noto/NotoSans-{name}.ttf",
    ):
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default(size=size)


F_TITLE = font("DejaVuSans-Bold", 46)
F_KICKER = font("DejaVuSans-Bold", 19)
F_SUB = font("DejaVuSans", 17)
F_LEAD_HEAD = font("DejaVuSans-Bold", 30)
F_LEAD_BODY = font("DejaVuSans", 19)
F_LEAD_SUB = font("DejaVuSans", 16)
F_PANEL_TITLE = font("DejaVuSans-Bold", 17)
F_STORY = font("DejaVuSans", 14)
F_NUMBERS = font("DejaVuSans-Bold", 15)
F_FOOTER = font("DejaVuSans", 13)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to pixel width; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_panel(draw, x, y, w, h, title, stories):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=6,
                           fill=CARD, outline=LINE, width=1)
    color = REGION_COLORS[title]
    draw.rounded_rectangle([x, y, x + w, y + 30], radius=6, fill=color)
    draw.rectangle([x, y + 20, x + w, y + 30], fill=color)
    draw.text((x + 12, y + 6), title, font=F_PANEL_TITLE, fill=WHITE)
    inner_w = w - 24
    cy = y + 40
    for story in stories:
        lines = wrap(draw, "\u2022  " + story, F_STORY, inner_w)
        for line in lines[:2]:
            draw.text((x + 12, cy), line, font=F_STORY, fill=INK)
            cy += 18
        cy += 2
    return cy


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # --- Masthead ---
    draw.rectangle([0, 0, W, 118], fill=NAVY)
    draw.rectangle([0, 118, W, 122], fill=GOLD)
    draw.text((24, 14), "THE WORLD IN ONE IMAGE", font=F_KICKER, fill=GOLD)
    draw.text((24, 38), "FRIDAY 4 DECEMBER 2026", font=F_TITLE, fill=WHITE)
    draw.text((24, 90), "38 stories from every region - what happened today",
              font=F_SUB, fill=(196, 205, 218))
    # Globe art, circular crop with gold ring.
    globe_path = os.path.join(HERE, "globe.png")
    if os.path.exists(globe_path):
        globe = Image.open(globe_path).convert("RGB")
        side = min(globe.size)
        globe = globe.crop(((globe.width - side) // 2,
                            (globe.height - side) // 2,
                            (globe.width + side) // 2,
                            (globe.height + side) // 2))
        globe = globe.resize((104, 104), Image.LANCZOS)
        mask = Image.new("L", (104, 104), 0)
        ImageDraw.Draw(mask).ellipse([0, 0, 103, 103], fill=255)
        img.paste(globe, (896, 7), mask)
        draw.ellipse([896, 7, 999, 110], outline=GOLD, width=3)

    # --- Lead card ---
    lx, ly, lw, lh = 16, 130, W - 32, 112
    draw.rounded_rectangle([lx, ly, lx + lw, ly + lh], radius=8,
                           fill=CARD, outline=LINE, width=1)
    draw.rectangle([lx, ly + 8, lx + 6, ly + lh - 8], fill=RED)
    draw.text((lx + 20, ly + 8), LEAD_HEAD, font=F_LEAD_HEAD, fill=RED)
    body_lines = wrap(draw, LEAD_BODY, F_LEAD_BODY, lw - 40)
    by = ly + 42
    for line in body_lines:
        draw.text((lx + 20, by), line, font=F_LEAD_BODY, fill=INK)
        by += 22
    draw.text((lx + 20, ly + lh - 21), LEAD_SUB, font=F_LEAD_SUB, fill=MUTED)

    # --- Region grid: 2 cols x 4 rows ---
    gx, gy = 16, 250
    pw, ph, gap = 488, 164, 14
    for i, (title, stories) in enumerate(PANELS):
        col, row = i % 2, i // 2
        draw_panel(draw, gx + col * (pw + gap), gy + row * (ph + gap),
                   pw, ph, title, stories)

    # --- Numbers strip ---
    ny = 250 + 4 * ph + 3 * gap + 8
    draw.rounded_rectangle([16, ny, W - 16, ny + 36], radius=6, fill=NAVY2)
    tw = draw.textlength(NUMBERS, font=F_NUMBERS)
    draw.text(((W - tw) / 2, ny + 9), NUMBERS, font=F_NUMBERS, fill=WHITE)

    # --- Footer ---
    fy = ny + 44
    fw = draw.textlength(FOOTER, font=F_FOOTER)
    draw.text(((W - fw) / 2, fy), FOOTER, font=F_FOOTER, fill=MUTED)

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print(f"wrote {out} {os.path.getsize(out)} bytes")


if __name__ == "__main__":
    main()
