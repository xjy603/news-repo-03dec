#!/usr/bin/env python3
"""Draw 'The World Today' — a one-image newspaper front page summing up
the world news of Thursday, 3 December 2026, on a 1024x1024 canvas
(the bounty gate caps the image at 1024x1024 pixels).

Stories (all reported on 3 Dec 2026):
  * Russian missile/drone strikes across Ukraine kill at least 24;
    German embassy and National Opera damaged in Kyiv; Kharkiv bus
    station hit; Moscow says 918 Ukrainian drones intercepted.
  * IRGC: tanker struck a sea mine in the Strait of Hormuz; the US
    economic squeeze on Iran reaches 100 days (Bessent: no Iranian
    oil moving by sea); Houthi missile debris injures four in Riyadh.
  * November 2026 was the first month on record averaging more than
    +2C above pre-industrial temperatures (Copernicus).
  * Israel: PM-elect Gadi Eisenkot's coalition path clears.
  * US Senate passes the Epstein Files Transparency Act II.
  * Xi Jinping tells Kim Jong Un China offers 'steadfast support'.
  * Nvidia CEO Jensen Huang testifies before the Senate Banking
    Committee on AI chips reaching China; Nvidia shares slide 3%.
"""
import os
import random

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 242, 231)
INK = (24, 22, 20)
RED = (168, 32, 28)
GREY = (96, 90, 82)
RULE = (40, 38, 34)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img, "RGBA")


def text_w(s, font):
    return d.textlength(s, font=font)


def wrap(s, font, width):
    lines, cur = [], ""
    for word in s.split():
        trial = word if not cur else cur + " " + word
        if text_w(trial, font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(x, y, s, font, width, leading, color=INK):
    for line in wrap(s, font, width):
        d.text((x, y), line, font=font, fill=color)
        y += leading
    return y


def centered(y, s, font, color=INK):
    d.text(((W - text_w(s, font)) / 2, y), s, font=font, fill=color)


def rule(x0, x1, y, width=2, color=RULE):
    d.line([(x0, y), (x1, y)], fill=color, width=width)


def kicker(x, y, s, color=RED, size=16):
    d.text((x, y), s, font=F(SANS_B, size), fill=color)


# ---------------------------------------------------------------- masthead
MX = 44
d.rectangle([16, 16, W - 16, H - 16], outline=RULE, width=3)
d.rectangle([23, 23, W - 23, H - 23], outline=RULE, width=1)

d.text((MX, 34), "VOL. I  ·  No. 338", font=F(SANS, 15), fill=GREY)
right = "ONE DAY · ONE IMAGE"
d.text((W - MX - text_w(right, F(SANS, 15)), 34), right, font=F(SANS, 15), fill=GREY)
rule(MX, W - MX, 60)
centered(70, "THE WORLD TODAY", F(SERIF_B, 74))
rule(MX, W - MX, 156, 4, RED)
centered(166, "Thursday, 3 December 2026", F(SERIF_B, 26))
rule(MX, W - MX, 198)

# ---------------------------------------------------------------- lead story
Y = 212
kicker(MX, Y, "UKRAINE  ·  WAR")
Y += 24
for line in ["RUSSIAN STRIKES POUND UKRAINE;",
             "24 DEAD, GERMAN EMBASSY HIT"]:
    d.text((MX, Y), line, font=F(SERIF_B, 38), fill=INK)
    Y += 46
Y += 4


def lead_scene(x, y, w, h):
    """Night over Kyiv: skyline, drones, searchlights, fires."""
    sky_top, sky_bot = (16, 24, 52), (64, 52, 66)
    for i in range(h):
        t = i / h
        c = tuple(int(sky_top[j] + (sky_bot[j] - sky_top[j]) * t) for j in range(3))
        d.line([(x, y + i), (x + w, y + i)], fill=c)
    random.seed(7)
    for _ in range(60):
        sx, sy = x + random.randint(6, w - 6), y + random.randint(4, h // 2)
        d.point((sx, sy), fill=(210, 215, 235))
    for bx, tx in [(x + 110, x + 380), (x + w - 150, x + w - 430)]:
        d.polygon([(bx, y + h), (bx + 16, y + h), (tx, y + 16), (tx - 22, y + 26)],
                  fill=(235, 230, 190, 60))
    base = y + h
    blocks = [(0, 76, 84), (88, 58, 112), (158, 94, 68), (262, 52, 102),
              (326, 82, 78), (420, 60, 110), (492, 94, 72), (598, 54, 98),
              (664, 88, 84), (764, 62, 106), (838, 76, 88)]
    for bx, bw, bh in blocks:
        d.rectangle([x + bx, base - bh, x + bx + bw, base], fill=(8, 10, 18))
    cx = x + 205
    d.rectangle([cx - 21, base - 96, cx + 21, base], fill=(8, 10, 18))
    d.ellipse([cx - 19, base - 118, cx + 19, base - 92], fill=(8, 10, 18))
    d.rectangle([cx - 2, base - 134, cx + 2, base - 114], fill=(8, 10, 18))
    tx = x + w - 205
    d.polygon([(tx - 5, base), (tx + 5, base), (tx + 1, base - 120), (tx - 1, base - 120)],
              fill=(8, 10, 18))
    d.line([(tx - 37, base - 84), (tx + 37, base - 84)], fill=(8, 10, 18), width=3)
    d.line([(tx - 26, base - 103), (tx + 26, base - 103)], fill=(8, 10, 18), width=3)
    for _ in range(85):
        bx, bw, bh = blocks[random.randint(0, len(blocks) - 1)]
        wx = x + bx + random.randint(5, max(6, bw - 10))
        wy = base - random.randint(8, max(9, bh - 9))
        d.rectangle([wx, wy, wx + 3, wy + 4], fill=(240, 190, 90))
    for dx, dy in [(185, 42), (345, 27), (545, 54), (715, 32), (810, 67)]:
        d.line([(x + dx - 8, y + dy), (x + dx + 8, y + dy)], fill=(200, 200, 210), width=2)
        d.line([(x + dx, y + dy - 6), (x + dx, y + dy + 6)], fill=(200, 200, 210), width=2)
        d.line([(x + dx - 37, y + dy + 16), (x + dx - 9, y + dy + 3)],
               fill=(200, 200, 210, 90), width=1)
    for ex, ey, r in [(322, base - 79, 27), (626, base - 59, 21), (130, base - 92, 17)]:
        for rr in range(r, 0, -4):
            d.ellipse([ex - rr, ey - rr, ex + rr, ey + rr], fill=(255, 140, 40, 26))
        d.ellipse([ex - 6, ey - 6, ex + 6, ey + 6], fill=(255, 205, 110))
    d.rectangle([x, y, x + w, y + h], outline=(10, 10, 12), width=2)


lead_scene(MX, Y, W - 2 * MX, 132)
Y += 140
d.text((MX, Y), "Kyiv under fire: drones and missiles over the capital in the early hours of Thursday.",
       font=F(SERIF, 14), fill=GREY)
Y += 24
Y = para(MX, Y,
         "Missiles and drones struck cities across Ukraine, killing at least 24 people. In Kyiv "
         "the German embassy and the National Opera were damaged, and four died at a shopping "
         "centre in Obolon; a bus-station strike in Kharkiv killed six. Moscow said it "
         "intercepted 918 Ukrainian drones overnight.",
         F(SERIF, 17), W - 2 * MX, 23)
Y += 8
rule(MX, W - MX, Y)
Y += 14

# ---------------------------------------------------------------- two columns
COL_L, COL_W = MX, 452
COL_R = MX + 484
col_top = Y

y = col_top
kicker(COL_L, y, "IRAN WAR  ·  DAY 100 OF THE SQUEEZE", size=15)
y += 22
for line in wrap("TANKER STRIKES A MINE IN THE STRAIT OF HORMUZ", F(SERIF_B, 24), COL_W):
    d.text((COL_L, y), line, font=F(SERIF_B, 24), fill=INK)
    y += 30
y += 2
y = para(COL_L, y,
         "Iran's Revolutionary Guard said an oil tanker exploded and caught fire after hitting "
         "a sea mine while leaving the strait by its southern route. In Washington, Treasury "
         "Secretary Scott Bessent marked 100 days of the US squeeze by declaring that no "
         "Iranian oil is moving by sea.",
         F(SERIF, 15.5), COL_W, 21)
left_end = y

panel_h = 196
d.rectangle([COL_R, col_top, COL_R + 452, col_top + panel_h], fill=(226, 236, 228),
            outline=RULE, width=2)
px, py = COL_R + 18, col_top + 13
kicker(px, py, "CLIMATE", (30, 96, 60), 15)
py += 22
for line in wrap("NOVEMBER CROSSES +2°C", F(SERIF_B, 24), 300):
    d.text((px, py), line, font=F(SERIF_B, 24), fill=INK)
    py += 30
py += 2
para(px, py,
     "Last month was the first on record whose global average temperature ran more than "
     "2°C above pre-industrial levels (Copernicus). A guardrail line, crossed in one "
     "month.",
     F(SERIF, 15), 292, 20)
tx, ttop, tbot = COL_R + 356, col_top + 30, col_top + 124
d.rounded_rectangle([tx - 8, ttop, tx + 8, tbot], 8, outline=INK, width=2)
d.ellipse([tx - 19, tbot - 5, tx + 19, tbot + 33], outline=INK, width=2)
d.rectangle([tx - 4, ttop + 20, tx + 4, tbot + 5], fill=RED)
d.ellipse([tx - 13, tbot, tx + 13, tbot + 26], fill=RED)
for i, lab in enumerate(["+2°", "+1.5°", "+1°"]):
    ly = ttop + 26 + i * 38
    d.line([(tx + 13, ly), (tx + 26, ly)], fill=INK, width=2)
    d.text((tx + 30, ly - 8), lab, font=F(SANS_B, 13), fill=INK)
right_end = col_top + panel_h

Y = max(left_end, right_end) + 14
d.line([(COL_R - 17, col_top), (COL_R - 17, Y - 18)], fill=RULE, width=1)
rule(MX, W - MX, Y)
Y += 14

# ---------------------------------------------------------------- three shorts
shorts = [
    ("ISRAEL", "EISENKOT CLOSES IN ON POWER",
     "The PM-elect's bid to unseat Netanyahu is back on track as allied lawmakers "
     "break ranks."),
    ("WASHINGTON", "SENATE PASSES EPSTEIN FILES ACT",
     "A unanimous Senate vote sends the bill to Trump, a day after the House's "
     "419–4 vote."),
    ("ASIA", "XI TO KIM: “STEADFAST SUPPORT”",
     "Beijing and Pyongyang agree to deepen cooperation as Kim visits; Xi pledges "
     "support."),
]
sw = (W - 2 * MX - 2 * 28) // 3
short_end = Y
for i, (kick, head, body) in enumerate(shorts):
    x = MX + i * (sw + 28)
    y = Y
    kicker(x, y, kick, size=14)
    y += 20
    for line in wrap(head, F(SERIF_B, 18), sw):
        d.text((x, y), line, font=F(SERIF_B, 18), fill=INK)
        y += 23
    y += 1
    y = para(x, y, body, F(SERIF, 13.5), sw, 18)
    short_end = max(short_end, y)
    if i < 2:
        d.line([(x + sw + 14, Y), (x + sw + 14, short_end)], fill=RULE, width=1)
Y = short_end + 12

# ---------------------------------------------------------------- ticker
bar_y = H - 70
d.rectangle([MX, bar_y, W - MX, H - 32], fill=INK)
ty = bar_y + 7
d.text((MX + 14, ty), "ALSO TODAY", font=F(SANS_B, 13), fill=(255, 196, 0))
ticker = ("Nvidia chief faces Senate on AI chips to China −3%  +++  Nobel Peace Prize chief "
          "ousted  +++  100+ feared dead in Mauritania boat sinking  +++  Denmark & France "
          "sign nuclear pact  +++  Houthi debris injures four in Riyadh  +++  Bad Bunny tops "
          "Spotify Wrapped")
tx0 = MX + 128
for line in wrap(ticker, F(SANS, 12), W - MX - tx0 - 12):
    d.text((tx0, ty), line, font=F(SANS, 12), fill=(245, 242, 235))
    ty += 16.5

out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out_path)
print("wrote", out_path, img.size)
