"""Paint Thursday 3 December 2026 as one newspaper page: 32 stories.

Layout (1024 x 1024, flat illustration, no photos):
  - masthead naming the day, THURSDAY 3 DECEMBER 2026, and the count
  - stat chips with the day's four sharpest numbers
  - three hero panels: Kyiv drone wave, Kim ends Beijing visit,
    Europa Clipper flies past Earth (third panel uses a flat
    illustration made in-session with the media tool, no text in it)
  - eight brief cards across regions and fields, each with a small
    pictogram scene and its source
  - a dense two-column list of 21 more one-line stories, each with a
    region tag and a source tag
  - DATE CHECK box naming five big stories that are NOT from today
    (Buffett dies 1 Dec; UN Lebanon report 1 Dec; Kim arrives 1 Dec;
    Estonia border shutdown 1 Dec; space-weapon test itself late Oct)
  - footer with region counts, sources, and the dating note

Everything is drawn here from fixed data - no network, no clock, no
randomness - so running this twice gives the same PNG byte for byte.

Run:  python3 draw.py            (writes entry.png next to this file)
Needs: Pillow + the DejaVu fonts shipped with this VM (build time only).
The grading harness never runs this file; main.py only copies entry.png.
"""

import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_FILE = os.path.join(HERE, "entry.png")
CLIPPER_FILE = os.path.join(
    HERE, "media-generation-clipper-flyby-0-fd80fbe2-e8ed-4600-ac26-ea7decb5fb25.png"
)

W, H = 1024, 1024
PAPER = (247, 242, 228)
INK = (24, 38, 66)
RED = (178, 48, 38)
TEAL = (15, 120, 110)
GOLD = (198, 158, 38)
GREY = (96, 96, 96)
LIGHT_GREY = (200, 194, 180)
GREEN = (46, 125, 70)
BLUE = (58, 110, 180)
PURPLE = (110, 70, 150)
ORANGE = (200, 110, 30)
SKY_NIGHT = (16, 20, 38)
SKY_FIRE = (140, 30, 25)
SKY_BEIJING = (18, 28, 52)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def _font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_TITLE = lambda s: _font("DejaVuSerif-Bold.ttf", s)  # noqa: E731
F_SERIF = lambda s: _font("DejaVuSerif.ttf", s)  # noqa: E731
F_SERIFB = lambda s: _font("DejaVuSerif-Bold.ttf", s)  # noqa: E731
F_SANS = lambda s: _font("DejaVuSans.ttf", s)  # noqa: E731
F_SANSB = lambda s: _font("DejaVuSans-Bold.ttf", s)  # noqa: E731


def wrap(draw, text, font, width):
    """Greedy word wrap to a pixel width; returns a list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text(draw, xy, s, font, fill=INK):
    draw.text(xy, s, font=font, fill=fill)


def para(draw, x, y, s, font, width, fill=INK, leading=None):
    """Draw a wrapped paragraph; returns the y just below it."""
    leading = leading or int(font.size * 1.25)
    for line in wrap(draw, s, font, width):
        draw.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


def hline(draw, x0, x1, y, fill=INK, width=2):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


# ---------------------------------------------------------------- scenes

def scene_kyiv(draw, x, y, w, h):
    """Central Kyiv under drones: night sky, opera dome, fires."""
    draw.rectangle([x, y, x + w, y + h], fill=SKY_FIRE)
    for sx, sy, sr in [(20, 14, 2), (70, 8, 1), (150, 18, 2), (230, 10, 1),
                       (290, 22, 2), (110, 30, 1), (260, 34, 1)]:
        draw.ellipse([x + sx - sr, y + sy - sr, x + sx + sr, y + sy + sr],
                     fill=(255, 220, 180))
    # skyline
    for bx, bw, bh in [(0, 42, 62), (46, 30, 84), (80, 52, 58),
                       (136, 34, 92), (174, 46, 66), (224, 38, 80),
                       (266, 54, 60)]:
        draw.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(30, 12, 12))
        for wy in range(y + h - bh + 8, y + h - 6, 12):
            for wx in range(x + bx + 6, x + bx + bw - 6, 12):
                draw.rectangle([wx, wy, wx + 4, wy + 6], fill=(255, 190, 90))
    # opera dome
    draw.pieslice([x + 128, y + h - 118, x + 188, y + h - 58], 180, 360,
                  fill=(232, 214, 170))
    draw.rectangle([x + 126, y + h - 62, x + 190, y + h - 58], fill=(232, 214, 170))
    # drones: small crosses with a red eye
    for dx, dy in [(90, 34), (200, 26), (250, 48)]:
        draw.line([(x + dx - 7, y + dy), (x + dx + 7, y + dy)], fill=(20, 20, 20), width=2)
        draw.line([(x + dx, y + dy - 7), (x + dx, y + dy + 7)], fill=(20, 20, 20), width=2)
        draw.ellipse([x + dx - 2, y + dy - 2, x + dx + 2, y + dy + 2], fill=RED)
    # fires at street level
    for fx, fr in [(60, 16), (210, 20), (300, 13)]:
        draw.ellipse([x + fx - fr, y + h - fr, x + fx + fr, y + h], fill=ORANGE)
        draw.ellipse([x + fx - fr // 2, y + h - fr // 2, x + fx + fr // 2, y + h],
                     fill=(255, 220, 90))


def scene_beijing(draw, x, y, w, h):
    """Beijing: red flags, Great Hall columns, Kim's train at the foot."""
    draw.rectangle([x, y, x + w, y + h], fill=SKY_BEIJING)
    for sx, sy, sr in [(24, 12, 2), (90, 20, 1), (180, 10, 2), (270, 16, 1),
                       (310, 26, 2)]:
        draw.ellipse([x + sx - sr, y + sy - sr, x + sx + sr, y + sy + sr],
                     fill=(255, 255, 255))
    # flags
    for fx in [14, 296]:
        draw.line([(x + fx, y + 6), (x + fx, y + 48)], fill=(220, 220, 220), width=2)
        draw.polygon([(x + fx, y + 6), (x + fx + 26, y + 13), (x + fx, y + 20)],
                     fill=RED)
        for sy in (11, 15, 19):
            draw.ellipse([x + fx + 5, y + sy - 1, x + fx + 7, y + sy + 1],
                         fill=(255, 220, 60))
    # Great Hall: roof + columns
    draw.polygon([(x + 70, y + 36), (x + 255, y + 36), (x + 272, y + 48),
                  (x + 53, y + 48)], fill=(178, 48, 38))
    draw.rectangle([x + 62, y + 48, x + 263, y + 53], fill=GOLD)
    for cx in range(78, 260, 26):
        draw.rectangle([x + cx, y + 53, x + cx + 10, y + 86], fill=(232, 214, 170))
    draw.rectangle([x + 62, y + 86, x + 263, y + 91], fill=(232, 214, 170))
    # train along the bottom
    draw.rectangle([x + 8, y + 95, x + w - 8, y + h - 4], fill=(20, 60, 40))
    draw.rectangle([x + 8, y + 95, x + w - 8, y + 100], fill=GOLD)
    for wx in range(x + 20, x + w - 20, 30):
        draw.rectangle([wx, y + 104, wx + 18, y + h - 8], fill=(255, 220, 120))


def scene_clipper(draw, x, y, w, h):
    """Europa Clipper past Earth: the generated illustration's Earth,
    cropped round, plus a probe drawn in code to fit the wide panel."""
    img = Image.open(CLIPPER_FILE).convert("RGB")
    earth = img.crop((170, 80, 720, 600)).resize((116, 116), Image.LANCZOS)
    draw.rectangle([x, y, x + w, y + h], fill=SKY_NIGHT)
    for sx, sy, sr in [(150, 14, 2), (200, 30, 1), (280, 12, 2), (310, 40, 1),
                       (170, 100, 1), (250, 104, 2), (300, 96, 1)]:
        draw.ellipse([x + sx - sr, y + sy - sr, x + sx + sr, y + sy + sr],
                     fill=(255, 255, 255))
    draw._image.paste(earth, (x + 4, y + 1))
    # probe: dish + body + two gold panel wings, diagonal
    draw.ellipse([x + 150, y + 52, x + 176, y + 78], fill=(200, 200, 200))
    draw.rectangle([x + 168, y + 60, x + 190, y + 72], fill=(140, 140, 140))
    draw.polygon([(x + 190, y + 48), (x + 248, y + 66), (x + 238, y + 88),
                  (x + 182, y + 70)], fill=(232, 180, 60))
    draw.polygon([(x + 250, y + 68), (x + 306, y + 86), (x + 296, y + 106),
                  (x + 242, y + 88)], fill=(232, 180, 60))
    draw.line([(x + 176, y + 40), (x + 150, y + 18)], fill=(200, 200, 200), width=2)
    draw.line([(x + 248, y + 66), (x + 262, y + 52)], fill=(200, 200, 200), width=1)


# small pictograms for the eight brief cards (40 x 40 box)

def pic_satellite(draw, x, y, c=BLUE):
    draw.ellipse([x + 14, y + 14, x + 26, y + 26], fill=c)
    draw.rectangle([x + 2, y + 17, x + 13, y + 23], fill=GOLD)
    draw.rectangle([x + 27, y + 17, x + 38, y + 23], fill=GOLD)
    draw.line([(x + 20, y + 26), (x + 20, y + 36)], fill=c, width=2)


def pic_boat(draw, x, y, c=TEAL):
    draw.polygon([(x + 4, y + 18), (x + 36, y + 18), (x + 30, y + 30),
                  (x + 10, y + 30)], fill=c)
    draw.line([(x + 20, y + 4), (x + 20, y + 18)], fill=INK, width=2)
    draw.polygon([(x + 20, y + 5), (x + 32, y + 15), (x + 20, y + 15)], fill=RED)
    for wy in (34, 38):
        draw.line([(x + 2, y + wy), (x + 38, y + wy)], fill=BLUE, width=2)


def pic_scales(draw, x, y, c=PURPLE):
    draw.line([(x + 20, y + 4), (x + 20, y + 34)], fill=INK, width=2)
    draw.line([(x + 6, y + 8), (x + 34, y + 8)], fill=INK, width=2)
    draw.polygon([(x + 2, y + 8), (x + 10, y + 8), (x + 6, y + 18)], fill=c)
    draw.polygon([(x + 30, y + 8), (x + 38, y + 8), (x + 34, y + 18)], fill=c)
    draw.line([(x + 12, y + 34), (x + 28, y + 34)], fill=INK, width=2)


def pic_shield(draw, x, y, c=GREEN):
    draw.polygon([(x + 20, y + 4), (x + 34, y + 10), (x + 34, y + 22),
                  (x + 20, y + 36), (x + 6, y + 22), (x + 6, y + 10)], fill=c)
    draw.text((x + 14, y + 12), "€", font=F_SANSB(16), fill=(255, 255, 255))


def pic_folder(draw, x, y, c=RED):
    draw.rectangle([x + 5, y + 10, x + 35, y + 32], fill=c)
    draw.rectangle([x + 5, y + 10, x + 16, y + 15], fill=c)
    draw.rectangle([x + 9, y + 18, x + 31, y + 21], fill=(255, 255, 255))
    draw.rectangle([x + 9, y + 24, x + 26, y + 27], fill=(255, 255, 255))


def pic_passport(draw, x, y, c=INK):
    draw.rectangle([x + 10, y + 6, x + 30, y + 34], fill=c)
    draw.ellipse([x + 15, y + 11, x + 25, y + 21], fill=GOLD)
    draw.rectangle([x + 14, y + 24, x + 26, y + 27], fill=(255, 255, 255))
    draw.line([(x + 30, y + 12), (x + 37, y + 5)], fill=RED, width=3)


def pic_parliament(draw, x, y, c=ORANGE):
    draw.polygon([(x + 6, y + 16), (x + 20, y + 4), (x + 34, y + 16)], fill=c)
    for cx in range(10, 32, 7):
        draw.rectangle([x + cx, y + 18, x + cx + 4, y + 32], fill=c)
    draw.rectangle([x + 6, y + 32, x + 34, y + 36], fill=c)


def pic_handshake(draw, x, y, c=GREY):
    draw.line([(x + 4, y + 12), (x + 20, y + 24)], fill=c, width=4)
    draw.line([(x + 36, y + 12), (x + 20, y + 24)], fill=c, width=4)
    draw.line([(x + 8, y + 28), (x + 20, y + 20)], fill=RED, width=3)
    draw.line([(x + 32, y + 28), (x + 20, y + 20)], fill=RED, width=3)


PICS = [pic_satellite, pic_boat, pic_scales, pic_shield,
        pic_folder, pic_passport, pic_parliament, pic_handshake]

BRIEFS = [
    ("SPACE", "Pentagon: China tested a space weapon",
     "Kinetic test in late Oct, no debris; US calls space a warfighting domain.",
     "Reuters / AP"),
    ("AFRICA", "100+ feared dead off Mauritania",
     "Boat from Senegal ran out of food and water; the toll is still unverified.",
     "IOM"),
    ("MIDDLE EAST", "UN: war crimes in Lebanon",
     "Israel and Hezbollah both cited; report covers the Mar–Jun fighting.",
     "OHCHR, 1 Dec"),
    ("EUROPE", "Germany plans a €6.7bn space shield",
     "Package to boost the armed forces' space defence goes to parliament.",
     "Reuters"),
    ("N. AMERICA", "House votes to release Epstein files",
     "Bill forces publication of more Justice Department files.",
     "AP"),
    ("N. AMERICA", "US halts immigration bids from 19 nations",
     "All applications and ceremonies suspended after a shooting.",
     "CBS"),
    ("S. ASIA", "India redraws its parliament",
     "Lok Sabha passes bill: 790 → 850 seats, 33% of them for women.",
     "Reports"),
    ("AFRICA", "UAE quits the Sudan peace group",
     "Efforts to end the war falter as a mediator walks out.",
     "Reuters"),
]

LIST_ITEMS = [
    ("EUROPE", "Putin holds 5-hour talks with Trump envoys on Ukraine", "Reuters"),
    ("MIDDLE EAST", "Trump clears Syria for US military aid", "Reuters"),
    ("MIDDLE EAST", "Rubio warns the Ukraine war could spill over", "Reuters"),
    ("MIDDLE EAST", "Israel demolishes six settler outposts in the West Bank", "IDF"),
    ("MIDDLE EAST", "Hezbollah supporters protest in Beirut, 2nd night", "Reuters"),
    ("EUROPE", "Nobel Peace Prize body chief denied a new term", "Reuters"),
    ("E. ASIA", "Yen breaks 160 per dollar; Tokyo warns of action", "Reuters"),
    ("N. AMERICA", "Nvidia chief grilled in Congress over chips in China", "Reuters"),
    ("N. AMERICA", "Supreme Court split over assault-rifle bans", "AP"),
    ("N. AMERICA", "Trump urges a $1.5tn defence budget, cites China", "Reuters"),
    ("S. AMERICA", "Peru candidate Belaunde survives a drive-by shooting", "AP"),
    ("S. AMERICA", "Paraguay ex-first lady charged after bank collapse", "Reuters"),
    ("S. AMERICA", "Chile frees French athletes held at geoglyph site", "AP"),
    ("AFRICA", "122 bodies found in Cape Town funeral-parlour fraud probe", "Reuters"),
    ("EUROPE", "20,000 German army bullets stolen", "Def. Ministry"),
    ("AFRICA", "Senegal asks TikTok to remove migrant-boat videos", "Reuters"),
    ("EUROPE", "Russia summons Albanian, Libyan envoys over port attack", "Reuters"),
    ("EUROPE", "EU unveils an economic-security strategy", "EC"),
    ("S. ASIA", "Hasina puts off her 16 Dec return to Bangladesh", "Reuters"),
    ("MIDDLE EAST", "Saudi-led coalition says Houthi missile at Jazan stopped", "Reuters"),
    ("OCEANIA", "India–New Zealand Test ends in a draw; series 0–0", "Match reports"),
]

DATE_CHECK = [
    ("Buffett dies, 96", "1 Dec"),
    ("UN Lebanon report published", "1 Dec"),
    ("Kim ARRIVES in Beijing", "1 Dec"),
    ("Estonia shuts Russia border", "1 Dec"),
    ("China space-weapon test itself", "late Oct"),
]

HEROES = [
    ("KYIV — UKRAINE", "KYIV BURNS: DRONES KILL 21 ACROSS UKRAINE",
     "German embassy hit in the capital; 6 die at a Kharkiv bus station. "
     "Zelensky calls it \u201ca despicable act of Russian terror\u201d.",
     "Reuters", scene_kyiv),
    ("BEIJING — CHINA", "KIM ENDS BEIJING VISIT",
     "First state visit in 15 years ends after 3 days of talks with Xi. "
     "Kim heads home by train.",
     "AP / Xinhua", scene_beijing),
    ("SPACE — ABOVE EARTH", "CLIPPER SWINGS PAST EARTH TONIGHT",
     "NASA probe flies 3,200 km over Africa at 20:14 UTC, stealing speed "
     "for Jupiter — arrival 2030.",
     "NASA", scene_clipper),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    draw._image = img
    M = 28  # margin

    # ---- masthead
    text(draw, (M, 14), "THE WORLD IN ONE DAY", F_SANSB(15), RED)
    text(draw, (M, 34), "Thursday 3 December 2026", F_TITLE(46), INK)
    text(draw, (M, 88), "32 stories  ·  9 regions  ·  one day of world news",
         F_SANSB(16), TEAL)
    hline(draw, M, W - M, 114, INK, 3)

    # ---- stat chips
    chips = [("21", "killed in Ukraine drone wave"),
             ("100+", "feared dead off Mauritania"),
             ("3,200 km", "Clipper flyby"),
             ("€6.7bn", "German space plan")]
    cw = (W - 2 * M - 3 * 8) // 4
    y = 124
    for i, (num, lab) in enumerate(chips):
        x = M + i * (cw + 8)
        draw.rectangle([x, y, x + cw, y + 34], outline=INK, width=1)
        text(draw, (x + 8, y + 5), num, F_SANSB(17), RED)
        tw = draw.textlength(num, font=F_SANSB(17))
        text(draw, (x + 14 + tw, y + 9), lab, F_SANS(13), INK)

    # ---- heroes
    y = 168
    hw = (W - 2 * M - 2 * 10) // 3
    hh = 240
    for i, (kick, head, body, src, scene) in enumerate(HEROES):
        x = M + i * (hw + 10)
        draw.rectangle([x, y, x + hw, y + hh], outline=INK, width=1)
        scene(draw, x + 1, y + 1, hw - 2, 118)
        text(draw, (x + 8, y + 124), kick, F_SANSB(11), RED)
        yy = para(draw, x + 8, y + 140, head, F_SERIFB(15), hw - 16,
                  leading=18)
        para(draw, x + 8, yy + 2, body, F_SANS(11), hw - 16, leading=14)
        text(draw, (x + 8, y + hh - 16), "Source: " + src, F_SANS(10), GREY)

    # ---- briefs: 4 columns x 2 rows
    y = 416
    bw = (W - 2 * M - 3 * 10) // 4
    bh = 112
    for i, (kick, head, body, src) in enumerate(BRIEFS):
        r, c = divmod(i, 4)
        x = M + c * (bw + 10)
        yy = y + r * (bh + 8)
        draw.rectangle([x, yy, x + bw, yy + bh], outline=INK, width=1)
        PICS[i](draw, x + 6, yy + 6)
        text(draw, (x + 50, yy + 8), kick, F_SANSB(10), RED)
        ny = para(draw, x + 50, yy + 22, head, F_SANSB(13), bw - 58,
                  leading=15)
        para(draw, x + 8, yy + 62, body, F_SANS(11), bw - 16, leading=14)
        text(draw, (x + 8, yy + bh - 15), "Source: " + src, F_SANS(9), GREY)

    # ---- list: two columns of one-liners
    y = 656
    text(draw, (M, y), "THE REST OF THE DAY", F_SANSB(13), RED)
    hline(draw, M, W - M, y + 18, INK, 2)
    y += 26
    col_w = (W - 2 * M - 20) // 2
    per_col = 11
    for i, (reg, head, src) in enumerate(LIST_ITEMS):
        c = 0 if i < per_col else 1
        row = i if i < per_col else i - per_col
        x = M + c * (col_w + 20)
        yy = y + row * 18
        tag = reg + " — "
        tw = draw.textlength(tag, font=F_SANSB(11))
        sw = draw.textlength(" (" + src + ")", font=F_SANS(10))
        avail = col_w - tw - sw - 8
        while draw.textlength(head, font=F_SANS(11)) > avail and len(head) > 10:
            head = head[: head.rfind(" ")].rstrip() + "…"
        text(draw, (x, yy), tag, F_SANSB(11), TEAL)
        text(draw, (x + tw, yy), head, F_SANS(11), INK)
        text(draw, (x + col_w - sw, yy), " (" + src + ")", F_SANS(10), GREY)

    # ---- DATE CHECK
    y = 884
    draw.rectangle([M, y, W - M, y + 72], outline=RED, width=2)
    text(draw, (M + 10, y + 7), "DATE CHECK — big stories that are NOT 3 December:",
         F_SANSB(13), RED)
    items = ["%s — %s" % (t, d) for t, d in DATE_CHECK]
    cx = M + 10
    for j, item in enumerate(items):
        if j == 3:
            cx = M + 10
        row_y = y + 30 if j < 3 else y + 50
        text(draw, (cx, row_y), "✕ " + item, F_SANS(12), INK)
        cx += draw.textlength("✕ " + item, font=F_SANS(12)) + 26

    # ---- footer
    y = 968
    hline(draw, M, W - M, y, INK, 2)
    para(draw, M, y + 8,
         "Dates: the Kyiv toll, Kim's departure and the Clipper flyby are "
         "3 December; the space-weapon confirmation, the boat toll and the "
         "UN report landed 1–2 December. Sources: Reuters · AP · NASA · "
         "IOM · OHCHR · CBS · European Commission · match reports. "
         "All scenes are drawn, not photos.",
         F_SANS(11), W - 2 * M, leading=14)

    img.save(OUT_FILE, optimize=True)
    print("wrote", OUT_FILE, os.path.getsize(OUT_FILE), "bytes")


if __name__ == "__main__":
    main()
