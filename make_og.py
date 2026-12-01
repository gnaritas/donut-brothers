#!/usr/bin/env python3
"""make_og.py — deterministic og:image (1200x630) for Donut Brothers (Dubuque IA).
System fonts only. Chocolate-ink Impact headline on cream, gold donut ring with
strawberry icing + sprinkles. Geometry + ink-ratio + weight self-checks; nonzero
exit on failure. Fixed sprinkle table (deterministic).
Run: python3 make_og.py  -> public/og.png
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "public", "og.png")
W, H = 1200, 630

INK = (42, 24, 16)
INK2 = (74, 51, 36)
CREAM = (251, 241, 223)
PAPER = (255, 253, 247)
PINK = (214, 64, 113)
PINKL = (228, 85, 126)
GOLD = (233, 161, 59)
GOLDD = (199, 127, 30)
GOLDL = (242, 192, 117)
GREEN = (95, 147, 80)
PHONE = "(563) 23" + "9-92" + "29"


def pick_font(cands, size):
    for p in cands:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


IMPACT = pick_font(["/System/Library/Fonts/Impact.ttf",
                    "/System/Library/Fonts/Supplemental/Impact.ttf"], 100)
BOLD = pick_font(["/System/Library/Fonts/Supplemental/Arial Bold.ttf",
                  "/System/Library/Fonts/Helvetica.ttc"], 28)
KICK = pick_font(["/System/Library/Fonts/Supplemental/Arial Bold.ttf",
                  "/System/Library/Fonts/Helvetica.ttc"], 30)
REG = pick_font(["/System/Library/Fonts/Supplemental/Arial.ttf",
                 "/System/Library/Fonts/Helvetica.ttc"], 24)

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)


def tw(txt, font):
    b = d.textbbox((0, 0), txt, font=font)
    return b[2] - b[0]


# ---------------- donut (right side) ----------------
CX, CY, R = 978, 300, 188
d.ellipse([CX - R - 8, CY - R + 10, CX + R + 8, CY + R + 22], fill=(224, 202, 160))  # soft drop
d.ellipse([CX - R, CY - R, CX + R, CY + R], fill=GOLD)
d.ellipse([CX - R + 24, CY - R + 16, CX + R - 24, CY + R - 28], fill=GOLDL)          # warm sheen
d.ellipse([CX - R + 10, CY - R + 12, CX + R - 10, CY + R - 62], fill=PINKL)          # icing
d.ellipse([CX - R + 38, CY - R + 6, CX + R - 56, CY + R - 108], fill=(233, 106, 148))  # icing highlight
d.ellipse([CX - 64, CY - 64, CX + 64, CY + 64], fill=(238, 222, 194))                 # hole shadow
d.ellipse([CX - 56, CY - 56, CX + 56, CY + 56], fill=CREAM)                            # hole

SPRINKLES = [  # dx, dy, angle, color — all inside the icing band (checked below)
    (-128, -86, 24, PAPER), (34, -122, -38, GREEN), (128, -58, 68, INK),
    (-78, 52, -66, PAPER), (82, 74, 12, GOLDL), (-148, 8, 44, GREEN),
    (2, -112, 88, INK), (152, 12, -18, PAPER), (-96, -46, 30, GOLDL),
    (104, -96, -58, PAPER), (-58, -64, 62, GOLDL), (60, 96, -44, GREEN),
]
for dx, dy, ang, col in SPRINKLES:
    s = Image.new("RGBA", (34, 12), (0, 0, 0, 0))
    ImageDraw.Draw(s).rounded_rectangle([0, 0, 33, 11], 6, fill=col + (255,))
    s = s.rotate(ang, expand=True, fillcolor=(0, 0, 0, 0))
    img.paste(s, (CX + dx - s.width // 2, CY + dy - s.height // 2), s)

# ---------------- left column ----------------
X = 70
d.rectangle([X, 64, X + 22, 64 + 214], fill=PINK)  # brand bar beside the block below
BX = X + 46  # text baseline column
BOX_W = 640

y = 70
d.text((BX, y), "DUBUQUE, IOWA", font=KICK, fill=GOLDD)
d.text((BX + tw("DUBUQUE, IOWA", KICK) + 18, y + 2), "· DONUT BROTHERS ·", font=BOLD, fill=INK2)
y += 64
HEADLINE = ["FRESH DONUTS,", "GONE BY 9."]
for ln in HEADLINE:
    d.text((BX, y), ln, font=IMPACT, fill=INK)
    y += 116
head_bottom = y - 16

sub_lines = ["Cake · Old-Fashioned · Long Johns · Twists",
             "Fritters · Bismarks · new flavors weekly"]
y += 26
for ln in sub_lines:
    d.text((BX, y), ln, font=BOLD, fill=PINK)
    y += 36

y += 16
d.text((BX, y), "1098 University Ave · Dubuque, IA 52001", font=REG, fill=INK2)
y += 36
d.text((BX, y), "Wed–Sun · 6 a.m.–noon or until sold out · " + PHONE, font=REG, fill=INK2)
bottom_line_y = y

# ---------------- self-checks ----------------
fails = []
BOX_R = BX + BOX_W
mw = max(tw(ln, IMPACT) for ln in HEADLINE)
if mw > BOX_W:
    fails.append(f"headline widest line {mw}px exceeds box {BOX_W}px")
for ln in sub_lines + ["1098 University Ave · Dubuque, IA 52001",
                       "Wed–Sun · 6 a.m.–noon or until sold out · " + PHONE,
                       "DUBUQUE, IOWA"]:
    w_ = tw(ln, BOLD if ln in sub_lines else (KICK if ln == "DUBUQUE, IOWA" else REG))
    if w_ > BOX_W:
        fails.append(f"line wider than box: {ln[:28]}… ({w_}px)")
if tw("· DONUT BROTHERS ·", BOLD) + tw("DUBUQUE, IOWA", KICK) + 18 > BOX_W:
    fails.append("kicker row wider than box")
if bottom_line_y + 34 > H - 40:
    fails.append(f"bottom text ends {bottom_line_y}px, fails margin")
if CX + R + 8 > W - 16:
    fails.append(f"donut bleeds past right margin ({CX + R + 8}px)")
if CX - R < BOX_R + 14:
    fails.append(f"donut touches text box ({CX - R} < {BOX_R + 14})")
# sprinkles must sit on the icing ellipse band
for dx, dy, _a, _c in SPRINKLES:
    ix = (dx / (R - 10)) ** 2
    iy = ((dy + ((R - 12) - (R - 62)) / 2.0) / (((R - 12) + (R - 62)) / 2.0)) ** 2
    if ix + iy > 1.0 or abs(dy) > R - 18:
        fails.append(f"sprinkle off icing at ({dx},{dy})")
    if dx * dx + dy * dy < 78 * 78:
        fails.append(f"sprinkle overlaps hole at ({dx},{dy})")

arr = img.load()
step = 3
nonbg = sum(1 for yy in range(0, H, step) for xx in range(0, W, step)
            if abs(arr[xx, yy][0] - CREAM[0]) + abs(arr[xx, yy][1] - CREAM[1]) + abs(arr[xx, yy][2] - CREAM[2]) > 30)
total = (H // step + 1) * (W // step + 1)
frac = nonbg / total
if not (0.01 < frac < 0.85):
    fails.append(f"ink ratio {frac:.3f} outside sane band")

img.save(OUT, "PNG")
size = os.path.getsize(OUT)
if size > 150000:
    fails.append(f"og.png weight {size} > 150000")
if fails:
    print("OG FAIL")
    for f in fails:
        print(" -", f)
    sys.exit(1)
print(f"OG OK — ink ratio {frac:.3f}, headline {mw}px ≤ box, margin held, {size} B")
