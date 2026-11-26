#!/usr/bin/env python3
"""Draw the 25 November 2026 world-news front page (1024x1024 PNG).

Stories verified 26 Nov 2026 against Reuters / AP / CNN / WSJ / Nature:
 1. Strait of Hormuz - IRGC says two tankers hit naval mines, caught fire (claim only).
 2. Houthis claim Ras Tanura refinery strike; Riyadh PIF tower hit, 11 hurt.
 3. Shenzhou-24 launches, first Pakistani in orbit (Muhammad Zeeshan Ali).
 4. Huawei convicted on 10 of 12 counts in Brooklyn (bank fraud, trade secrets).
 5. AI stocks fall again on Wednesday despite Huang's return as Nvidia CEO.
 6. Sudan: RSF drone strikes kill 19 civilians in Blue Nile state.
 7. Odesa: Russian strike kills two, incl. a teenager (reported 25 Nov).
 8. Australia & Solomon Islands sign security treaty (no foreign bases).
"""
import math
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 232)
INK = (17, 17, 17)
RED = (178, 34, 34)
NAVY = (26, 42, 74)
GREY = (90, 88, 82)
TINT = (232, 226, 208)
GOLD = (176, 124, 24)

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, max_w, leading, color=INK):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def headline(draw, x, y, text, size, max_w, color=INK):
    fnt = font(FB, size)
    return text_block(draw, x, y, text, fnt, max_w, size + 4, color)


def rule(draw, x0, y, x1, w=2, color=INK):
    draw.line([(x0, y), (x1, y)], fill=color, width=w)


def explosion(draw, cx, cy, r, color=(255, 140, 0)):
    pts = []
    for i in range(16):
        ang = math.pi * i / 8
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    draw.polygon(pts, fill=color)


def waves(draw, x, y, w, color=(70, 110, 160)):
    for i in range(3):
        yy = y + i * 9
        draw.arc([x, yy, x + w, yy + 16], 180, 360, fill=color, width=3)


def panel(draw, x, y, w, h, kicker, head, body, pict):
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=2)
    draw.rectangle([x, y, x + w, y + 30], fill=NAVY)
    draw.text((x + 10, y + 6), kicker, font=font(FB, 15), fill=(255, 255, 255))
    py = y + 38
    pict(draw, x + 12, py, w - 24, 80)
    ty = py + 88
    y_after_head = headline(draw, x + 10, ty, head, 23, w - 20)
    text_block(draw, x + 10, y_after_head + 6, body, font(FR, 14), w - 20, 16, GREY)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
M = 24
R = W - M

# ---- Masthead ----
d.text((M, 26), "THE WORLD IN ONE IMAGE", font=font(FB, 46), fill=INK)
d.text((M, 82), "WEDNESDAY, 25 NOVEMBER 2026", font=font(FB, 22), fill=RED)
d.text((R - 330, 86), "ONE DAY  ·  ONE PAGE", font=font(FB, 18), fill=GREY)
rule(d, M, 118, R, 4)
rule(d, M, 124, R, 1)

# ---- Lead story: Hormuz ----
LY, LH = 134, 186
d.rectangle([M, LY, R, LY + LH], outline=INK, width=2)
d.rectangle([M, LY, R, LY + 30], fill=RED)
d.text((M + 10, LY + 6), "LEAD  ·  STRAIT OF HORMUZ", font=font(FB, 15), fill=(255, 255, 255))
tx = M + 12
hy = headline(d, tx, LY + 42, "TWO TANKERS HIT MINES IN THE STRAIT", 30, 560)
text_block(d, tx, hy + 6,
           "Iran's Revolutionary Guards say two tankers struck naval mines, exploded "
           "and caught fire in the Strait of Hormuz. Tehran alone claims it — "
           "no independent confirmation.",
           font(FR, 16), 560, 20, GREY)
# tanker pictogram, right side
px, py = 640, LY + 42
d.rectangle([px, py + 112, px + 330, py + 122], fill=(70, 110, 160))
waves(d, px, py + 124, 330)
d.rectangle([px + 20, py + 74, px + 300, py + 112], fill=(40, 40, 44))          # hull
d.rectangle([px + 40, py + 50, px + 130, py + 74], fill=(120, 40, 36))          # containers
d.rectangle([px + 150, py + 42, px + 210, py + 74], fill=(200, 200, 200))      # bridge
d.rectangle([px + 230, py + 56, px + 280, py + 74], fill=(120, 40, 36))
explosion(d, px + 260, py + 24, 28)
d.ellipse([px + 60, py + 6, px + 110, py + 42], fill=(120, 120, 120))          # smoke
d.ellipse([px + 90, py - 2, px + 140, py + 28], fill=(150, 150, 150))

# ---- Row 1: three panels ----
PW = (R - M - 24) // 3
PH = 238
RY1 = 330


def pict_rocket(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=TINT)
    cx = x + w // 2
    draw.polygon([(cx, y + 6), (cx + 15, y + 30), (cx - 15, y + 30)], fill=RED)
    draw.rectangle([cx - 15, y + 30, cx + 15, y + 64], fill=(240, 240, 240), outline=INK)
    draw.ellipse([cx - 6, y + 42, cx + 6, y + 54], fill=(70, 130, 200))
    draw.polygon([(cx - 15, y + 54), (cx - 28, y + 72), (cx - 15, y + 66)], fill=RED)
    draw.polygon([(cx + 15, y + 54), (cx + 28, y + 72), (cx + 15, y + 66)], fill=RED)
    draw.polygon([(cx - 8, y + 64), (cx + 8, y + 64), (cx, y + 80)], fill=(255, 140, 0))
    for sx, sy in [(x + 18, y + 12), (x + w - 22, y + 20), (x + 30, y + 66), (x + w - 34, y + 62)]:
        draw.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=GOLD)


def pict_court(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=TINT)
    cx = x + w // 2
    draw.polygon([(cx - 66, y + 24), (cx + 66, y + 24), (cx, y + 4)], fill=NAVY)
    for ox in [-52, -13, 26]:
        draw.rectangle([cx + ox, y + 28, cx + ox + 13, y + 66], fill=(90, 88, 82))
    draw.rectangle([cx - 74, y + 66, cx + 74, y + 74], fill=NAVY)
    draw.rectangle([cx - 84, y + 74, cx + 84, y + 79], fill=NAVY)


def pict_flame(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=TINT)
    cx = x + w // 2
    draw.polygon([(cx, y + 8), (cx + 24, y + 40), (cx + 13, y + 40), (cx + 32, y + 60),
                  (cx + 11, y + 78), (cx - 11, y + 78), (cx - 32, y + 60), (cx - 13, y + 40),
                  (cx - 24, y + 40)], fill=(255, 140, 0))
    draw.polygon([(cx, y + 40), (cx + 12, y + 56), (cx + 5, y + 56), (cx + 15, y + 70),
                  (cx - 15, y + 70), (cx - 5, y + 56), (cx - 12, y + 56)], fill=(220, 40, 20))
    draw.rectangle([x + 20, y + 70, x + w - 20, y + 78], fill=(60, 60, 60))


panel(d, M, RY1, PW, PH, "SPACE", "FIRST PAKISTANI IN ORBIT",
      "Shenzhou-24 launches with Muhammad Zeeshan Ali, the first foreign astronaut "
      "aboard Tiangong.",
      pict_rocket)
panel(d, M + PW + 12, RY1, PW, PH, "USA  ·  COURTS", "HUAWEI CONVICTED",
      "Brooklyn jury: guilty on 10 of 12 counts — bank fraud, wire fraud, sanctions "
      "breaches, trade-secret theft.",
      pict_court)
panel(d, M + 2 * (PW + 12), RY1, PW, PH, "SAUDI ARABIA", "HOUTHIS HIT REFINERY",
      "Houthis claim a strike on Ras Tanura refinery. Riyadh says four drones were "
      "downed; a tower strike wounds 11.",
      pict_flame)

# ---- Row 2: three panels ----
RY2 = RY1 + PH + 12


def pict_chart(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=TINT)
    draw.line([(x + 16, y + 10), (x + 16, y + 72)], fill=INK, width=2)
    draw.line([(x + 16, y + 72), (x + w - 12, y + 72)], fill=INK, width=2)
    pts = [(x + 22, y + 20), (x + 60, y + 27), (x + 100, y + 24), (x + 140, y + 40),
           (x + 180, y + 37), (x + 220, y + 53), (x + 258, y + 64)]
    draw.line(pts, fill=RED, width=4)
    draw.polygon([(x + 258, y + 64), (x + 243, y + 60), (x + 252, y + 46)], fill=RED)


def pict_drone(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=TINT)
    cx, cy = x + w // 2, y + h // 2 + 2
    draw.ellipse([cx - 32, cy - 11, cx + 32, cy + 11], fill=(40, 40, 44))
    draw.ellipse([cx - 7, cy - 4, cx + 7, cy + 4], fill=(220, 40, 20))
    for ox, oy in [(-48, -20), (48, -20), (-48, 20), (48, 20)]:
        draw.line([(cx, cy), (cx + ox, cy + oy)], fill=INK, width=3)
        draw.ellipse([cx + ox - 15, cy + oy - 4, cx + ox + 15, cy + oy + 4], fill=(150, 150, 150))


def pict_building(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=TINT)
    draw.rectangle([x + 60, y + 16, x + 128, y + 80], fill=(90, 88, 82))
    draw.rectangle([x + 148, y + 34, x + 206, y + 80], fill=(120, 118, 110))
    for yy in range(24, 76, 13):
        for xx in (71, 93, 115):
            draw.rectangle([x + xx, y + yy, x + xx + 8, y + yy + 7], fill=(255, 220, 120))
    explosion(d, x + 188, y + 20, 15, (255, 140, 0))
    draw.line([(x + 60, y + 16), (x + 94, y + 46), (x + 80, y + 80)], fill=INK, width=2)


panel(d, M, RY2, PW, PH, "MARKETS", "AI STOCKS FALL AGAIN",
      "Tech slides Wednesday even after Nvidia reinstates Jensen Huang. "
      "Nasdaq -0.6%; Nvidia -3.9%.",
      pict_chart)
panel(d, M + PW + 12, RY2, PW, PH, "SUDAN", "DRONES KILL 19 CIVILIANS",
      "RSF drone strikes hit homes in Damazin, Blue Nile, killing 19 and wounding "
      "20, Emergency Lawyers reports.",
      pict_drone)
panel(d, M + 2 * (PW + 12), RY2, PW, PH, "UKRAINE", "ODESA STRIKE KILLS TWO",
      "A Russian strike on Odesa kills two, including a 17-year-old, and injures "
      "three. Kyiv drone attack injures two.",
      pict_building)

# ---- Bottom strip: Solomon Islands ----
BY = RY2 + PH + 12
BH = 108
d.rectangle([M, BY, R, BY + BH], outline=INK, width=2)
d.rectangle([M, BY, R, BY + 30], fill=NAVY)
d.text((M + 10, BY + 6), "PACIFIC", font=font(FB, 15), fill=(255, 255, 255))
headline(d, M + 12, BY + 40, "AUSTRALIA–SOLOMON ISLANDS SIGN SECURITY TREATY", 24, R - M - 24)
text_block(d, M + 12, BY + 74,
           "Canberra becomes Honiara's defence partner of choice: no foreign military bases on "
           "Solomon Islands soil, with A$740m over ten years for police, schools and infrastructure.",
           font(FR, 15), R - M - 24, 19, GREY)

# ---- Footer ----
FY = BY + BH + 10
rule(d, M, FY, R, 1)
d.text((M, FY + 8), "All stories happened or were first reported on Wednesday 25 November 2026.",
       font=font(FR, 14), fill=GREY)
d.text((M, FY + 28), "Sources: Reuters  ·  AP  ·  CNN  ·  WSJ  ·  Nature",
       font=font(FR, 14), fill=GREY)
d.text((R - 210, FY + 8), "25 NOV 2026", font=font(FB, 16), fill=RED)

img.save("entry.png", optimize=True)
print("saved entry.png")
