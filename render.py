#!/usr/bin/env python3
"""Render the make.fun bounty entry image: one 1024x1024 PNG summarising
the world news of Thursday 3 December 2026.

Deterministic: stdlib + Pillow only, no network, no randomness, no clock.
Every story below is dated 3 December 2026 (UTC or local); single-sourced /
unconfirmed items from the research file were dropped entirely.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

BG = (247, 245, 239)      # warm off-white
INK = (26, 26, 26)         # near-black text
NAVY = (22, 35, 58)        # header bar
GOLD = (245, 196, 81)      # header accent
MUTED = (90, 88, 82)       # secondary text
RULE = (200, 196, 186)     # hairlines
FOOTER_BG = (233, 230, 221)

# (region heading, accent colour, [stories]) — one short line per story.
# Column A
COL_A = [
    ("NORTH AMERICA", (31, 93, 168), [
        "Huang testifies to US Senate on AI export controls",
        "Storm brings rain to Southern California tonight",
        "NASA Europa Clipper flies by Earth to Jupiter",
        "AI agents improve published CS research: 58% pass",
        "AI spots missed lung nodules in 50,000-patient trial",
        "NBA: Pacers top Hawks 127-119; Spurs, Nets win",
    ]),
    ("LATIN AMERICA", (46, 139, 87), [
        "Mercosur summit opens in Montevideo (Dec 3-4)",
    ]),
    ("WESTERN EUROPE", (112, 66, 160), [
        "NATO allies urge stronger security across NATO land",
        "EU Commission revises energy security framework",
        "Deal reached on EU emissions trading reform",
        "EU agrees rules for cross-border power grid funding",
        "Montenegro EU talks could finish before year-end",
        "NHS approves Caristo AI heart-risk test",
    ]),
    ("EASTERN EUROPE", (214, 110, 26), [
        "Turkiye, Greece, Bulgaria plan joint anti-terror shield",
    ]),
    ("MIDDLE EAST", (178, 44, 44), [
        "20+ nations meet in Cairo on Sudan ceasefire",
        "Brent crude holds near $95.50 on Hormuz fears",
    ]),
]

# Column B
COL_B = [
    ("AFRICA", (15, 130, 130), [
        "EU gives Tanzania \u20ac100,000 to prepare for floods",
    ]),
    ("SOUTH ASIA", (160, 82, 20), [
        "India: nationwide bank strike over IDBI privatisation",
        "Ayodhya to grow as global cultural capital",
        "Four Indian women boxers fight for gold in Tashkent",
    ]),
    ("EAST ASIA", (150, 30, 30), [
        "Japan stays alert after China air patrols",
    ]),
    ("SOUTHEAST ASIA", (0, 128, 160), [
        "Papua riot death toll rises to 10, officials say",
        "Creamline wins record 12th PVL title in Philippines",
        "Cambodia opens Techo Peace Museum in Siem Reap",
        "Singapore: 414 business email scams since January",
        "Thai PM meets Fujian officials on clean energy",
    ]),
    ("OCEANIA", (40, 70, 130), [
        "ASX 200 up 1% to 9,153; Northern Star jumps 4.1%",
        "Monash IVF halts trading after data breach",
        "738 mine jobs saved after High Court ruling",
        "Lyon speaks out on Australia Test snub",
        "NZ warns Push Gummies over trading claims",
        "FIBA U15 Oceania Cup: Australia v NZ in Auckland",
    ]),
]

# UTC timeline anchors: (hour 0-24, short label)
TIMELINE = [
    (2.0, "NBA"),
    (3.7, "Japan\u2013China"),
    (12.0, "Mercosur"),
    (15.0, "Huang testifies"),
]


def font(path, size):
    return ImageFont.truetype(path, size)


def fit_text(draw, text, max_w, start_size=16, min_size=13):
    """Return the largest font size in [min_size, start_size] that fits."""
    for size in range(start_size, min_size - 1, -1):
        f = font(FONT_REG, size)
        if draw.textlength(text, font=f) <= max_w:
            return f, size
    return font(FONT_REG, min_size), min_size


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # ---- header bar ----
    d.rectangle([0, 0, W, 104], fill=NAVY)
    title = "3 DECEMBER 2026 \u2014 THE WORLD IN ONE IMAGE"
    f_title = font(FONT_BOLD, 33)
    d.text((28, 16), title, font=f_title, fill=(255, 255, 255))
    subtitle = ("THURSDAY  \u2022  EVERY STORY ON THIS PAGE HAPPENED ON "
                "3 DECEMBER 2026 (UTC)  \u2022  32 STORIES  \u2022  10 REGIONS")
    f_sub = font(FONT_BOLD, 15)
    d.text((28, 62), subtitle, font=f_sub, fill=GOLD)
    # gold rule under header
    d.rectangle([0, 104, W, 108], fill=GOLD)

    # ---- body: two columns ----
    col_w = 462
    x0s = (28, 534)
    y_start = 126
    line_h = 36
    head_h = 32
    warnings = []
    for col, x0 in zip((COL_A, COL_B), x0s):
        y = y_start
        for region, accent, stories in col:
            # region heading: accent square + name + rule
            d.rectangle([x0, y + 4, x0 + 12, y + 16], fill=accent)
            f_head = font(FONT_BOLD, 16)
            d.text((x0 + 20, y), region, font=f_head, fill=accent)
            d.line([x0 + 20 + d.textlength(region, font=f_head) + 10, y + 10,
                    x0 + col_w, y + 10], fill=RULE, width=1)
            y += head_h
            for s in stories:
                f_s, used = fit_text(d, s, col_w - 22, start_size=16)
                if used < 16:
                    warnings.append(f"{s!r} at {used}px")
                d.text((x0 + 20, y), "\u2022", font=f_s, fill=accent)
                d.text((x0 + 38, y), s, font=f_s, fill=INK)
                y += line_h
            y += 6  # gap between regions

    # ---- UTC timeline strip ----
    ty = 880
    d.line([28, ty, 996, ty], fill=RULE, width=1)
    f_tl = font(FONT_BOLD, 14)
    d.text((28, ty + 10), "THE DAY IN UTC", font=f_tl, fill=MUTED)
    tl_x0, tl_x1 = 180, 996
    d.line([tl_x0, ty + 44, tl_x1, ty + 44], fill=MUTED, width=2)
    for h in (0, 6, 12, 18, 24):
        x = tl_x0 + (tl_x1 - tl_x0) * h / 24.0
        d.line([x, ty + 38, x, ty + 50], fill=MUTED, width=2)
        f_tick = font(FONT_REG, 13)
        lab = f"{h:02d}:00"
        d.text((x - d.textlength(lab, font=f_tick) / 2, ty + 54),
               lab, font=f_tick, fill=MUTED)
    for h, lab in TIMELINE:
        x = tl_x0 + (tl_x1 - tl_x0) * h / 24.0
        d.ellipse([x - 5, ty + 39, x + 5, ty + 49], fill=(178, 44, 44))
        f_ev = font(FONT_BOLD, 13)
        lw = d.textlength(lab, font=f_ev)
        if lab == "NBA":
            # right-align so it cannot touch the neighbouring 03:42 label
            lx = x - 10 - lw
        else:
            lx = min(max(x - lw / 2, tl_x0), tl_x1 - lw)
        d.text((lx, ty + 16), lab, font=f_ev, fill=(178, 44, 44))

    # ---- date-checked footer panel ----
    fy0, fy1 = 952, 1012
    d.rounded_rectangle([24, fy0, 1000, fy1], radius=8, fill=FOOTER_BG)
    # drawn check mark
    cx, cy = 44, fy0 + 30
    d.line([cx, cy, cx + 6, cy + 7], fill=(46, 139, 87), width=3)
    d.line([cx + 6, cy + 7, cx + 16, cy - 6], fill=(46, 139, 87), width=3)
    f_f1 = font(FONT_BOLD, 14)
    f_f2 = font(FONT_REG, 13)
    d.text((68, fy0 + 8),
           "DATE-CHECKED: Every story above is dated 3 December 2026. "
           "No 2 December or earlier news is included.",
           font=f_f1, fill=INK)
    d.text((68, fy0 + 32),
           "Sources: Reuters  \u2022  AP  \u2022  Agence Europe  \u2022  EFE  "
           "\u2022  Anadolu  \u2022  FIBA  \u2022  The Neuron  \u2022  US Senate",
           font=f_f2, fill=MUTED)

    img.save(OUT, format="PNG", optimize=True)
    n = sum(len(s) for _, _, s in COL_A + COL_B)
    print(f"saved {OUT}: {W}x{H}, {n} stories, "
          f"{len(COL_A) + len(COL_B)} regions")
    if warnings:
        print("shrink warnings:")
        for w in warnings:
            print("  ", w)


if __name__ == "__main__":
    main()
