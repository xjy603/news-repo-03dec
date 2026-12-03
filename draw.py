#!/usr/bin/env python3
"""Draw 'The World Today' — a one-image newspaper front page summing up
the world news of Thursday, 3 December 2026.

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
from PIL import Image, ImageDraw, ImageFont

W, H = 1600, 2560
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
    """Greedy word wrap; returns a list of lines."""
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
    """Draw a wrapped paragraph; return the y just below it."""
    for line in wrap(s, font, width):
        d.text((x, y), line, font=font, fill=color)
        y += leading
    return y


def centered(y, s, font, color=INK):
    d.text(((W - text_w(s, font)) / 2, y), s, font=font, fill=color)


def rule(x0, x1, y, width=3, color=RULE):
    d.line([(x0, y), (x1, y)], fill=color, width=width)


def kicker(x, y, s, color=RED):
    d.text((x, y), s, font=F(SANS_B, 25), fill=color)


# ---------------------------------------------------------------- masthead
MX = 70  # page margin
d.rectangle([26, 26, W - 26, H - 26], outline=RULE, width=3)
d.rectangle([36, 36, W - 36, H - 36], outline=RULE, width=1)

d.text((MX, 58), "VOL. I  ·  No. 338", font=F(SANS, 24), fill=GREY)
right = "ONE DAY · ONE IMAGE"
d.text((W - MX - text_w(right, F(SANS, 24)), 58), right, font=F(SANS, 24), fill=GREY)
rule(MX, W - MX, 102, 2)
centered(118, "THE WORLD TODAY", F(SERIF_B, 128))
rule(MX, W - MX, 272, 6, RED)
centered(288, "Thursday, 3 December 2026", F(SERIF_B, 40))
centered(342, "The whole day, on one page — compiled from the day's wires",
         F(SERIF, 27), GREY)
rule(MX, W - MX, 392, 2)

# ---------------------------------------------------------------- lead story
Y = 424
kicker(MX, Y, "UKRAINE  ·  WAR")
Y += 42
for line in ["RUSSIAN STRIKES POUND UKRAINE;",
             "24 DEAD, GERMAN EMBASSY HIT"]:
    d.text((MX, Y), line, font=F(SERIF_B, 63), fill=INK)
    Y += 76
Y += 6


def lead_scene(x, y, w, h):
    """Night over Kyiv: skyline, drones, searchlights, fires."""
    sky_top, sky_bot = (16, 24, 52), (64, 52, 66)
    for i in range(h):
        t = i / h
        c = tuple(int(sky_top[j] + (sky_bot[j] - sky_top[j]) * t) for j in range(3))
        d.line([(x, y + i), (x + w, y + i)], fill=c)
    # stars
    import random
    random.seed(7)
    for _ in range(90):
        sx, sy = x + random.randint(6, w - 6), y + random.randint(4, h // 2)
        d.point((sx, sy), fill=(210, 215, 235))
    # searchlight beams
    for bx, tx in [(x + 180, x + 620), (x + w - 240, x + w - 700)]:
        d.polygon([(bx, y + h), (bx + 26, y + h), (tx, y + 26), (tx - 34, y + 40)],
                  fill=(235, 230, 190, 60))
    # skyline silhouette
    base = y + h
    blocks = [(0, 120, 150), (140, 90, 210), (250, 150, 120), (420, 80, 190),
              (520, 130, 140), (680, 95, 205), (800, 150, 130), (970, 85, 180),
              (1080, 140, 150), (1250, 100, 195), (1380, 120, 160)]
    for bx, bw, bh in blocks:
        d.rectangle([x + bx, base - bh, x + bx + bw, base], fill=(8, 10, 18))
    # a domed church silhouette (St Michael's) near the left third
    cx = x + 330
    d.rectangle([cx - 34, base - 215, cx + 34, base], fill=(8, 10, 18))
    d.ellipse([cx - 30, base - 262, cx + 30, base - 208], fill=(8, 10, 18))
    d.rectangle([cx - 3, base - 292, cx + 3, base - 258], fill=(8, 10, 18))
    # TV tower on the right
    tx = x + w - 330
    d.polygon([(tx - 8, base), (tx + 8, base), (tx + 2, base - 300), (tx - 2, base - 300)],
              fill=(8, 10, 18))
    d.line([(tx - 60, base - 210), (tx + 60, base - 210)], fill=(8, 10, 18), width=4)
    d.line([(tx - 42, base - 258), (tx + 42, base - 258)], fill=(8, 10, 18), width=4)
    # lit windows
    for _ in range(130):
        bx, bw, bh = blocks[random.randint(0, len(blocks) - 1)]
        wx = x + bx + random.randint(8, max(9, bw - 16))
        wy = base - random.randint(12, max(13, bh - 14))
        d.rectangle([wx, wy, wx + 5, wy + 7], fill=(240, 190, 90))
    # drones (small crosses) with faint trails
    for dx, dy in [(300, 70), (560, 44), (880, 88), (1150, 52), (1300, 110)]:
        d.line([(x + dx - 13, y + dy), (x + dx + 13, y + dy)], fill=(200, 200, 210), width=3)
        d.line([(x + dx, y + dy - 9), (x + dx, y + dy + 9)], fill=(200, 200, 210), width=3)
        d.line([(x + dx - 60, y + dy + 26), (x + dx - 14, y + dy + 4)],
               fill=(200, 200, 210, 90), width=2)
    # explosion glows on the skyline
    for ex, ey, r in [(520, base - 128, 44), (1010, base - 96, 34), (210, base - 150, 28)]:
        for rr in range(r, 0, -6):
            d.ellipse([ex - rr, ey - rr, ex + rr, ey + rr],
                      fill=(255, 140, 40, 26))
        d.ellipse([ex - 10, ey - 10, ex + 10, ey + 10], fill=(255, 205, 110))
    d.rectangle([x, y, x + w, y + h], outline=(10, 10, 12), width=3)


lead_scene(MX, Y, W - 2 * MX, 400)
Y += 416
d.text((MX, Y), "Kyiv under fire: drones and missiles over the capital in the early hours of Thursday.",
       font=F(SERIF, 23), fill=GREY)
Y += 40
Y = para(MX, Y,
         "Missiles and drones struck cities across Ukraine in one of the heaviest nights of the "
         "war this month, killing at least 24 people. In Kyiv the German embassy and the National "
         "Opera were damaged, and four people died when a shopping centre was hit in Obolon; a "
         "strike on a bus station in Kharkiv killed six. Moscow said its defences intercepted 918 "
         "Ukrainian drones overnight — 520 of them bound for the capital region.",
         F(SERIF, 28), W - 2 * MX, 38)
Y += 14
rule(MX, W - MX, Y, 2)
Y += 22

# ---------------------------------------------------------------- two columns
COL_L, COL_W = MX, 700
COL_R = MX + 760
col_top = Y

# --- left: Hormuz / Iran war
y = col_top
kicker(COL_L, y, "IRAN WAR  ·  DAY 100 OF THE SQUEEZE")
y += 40
for line in wrap("TANKER STRIKES A MINE IN THE STRAIT OF HORMUZ", F(SERIF_B, 40), COL_W):
    d.text((COL_L, y), line, font=F(SERIF_B, 40), fill=INK)
    y += 50
y += 4
y = para(COL_L, y,
         "Iran's Revolutionary Guard said an oil tanker exploded and caught fire after hitting "
         "a sea mine while leaving the strait by its southern route. In Washington, Treasury "
         "Secretary Scott Bessent marked 100 days of the US economic squeeze by declaring that "
         "no Iranian oil is moving by sea — a first since Iran began exporting. Debris from an "
         "intercepted Houthi missile injured four people in Riyadh.",
         F(SERIF, 26), COL_W, 36)
left_end = y

# --- right: climate panel with thermometer
panel_h = 436
d.rectangle([COL_R, col_top, COL_R + 690, col_top + panel_h], fill=(226, 236, 228),
            outline=RULE, width=2)
px, py = COL_R + 28, col_top + 22
kicker(px, py, "CLIMATE", (30, 96, 60))
py += 40
for line in wrap("NOVEMBER CROSSES +2°C", F(SERIF_B, 40), 470):
    d.text((px, py), line, font=F(SERIF_B, 40), fill=INK)
    py += 50
py += 2
para(px, py,
     "Last month was the first on record whose global average temperature ran more than "
     "2°C above pre-industrial levels, Copernicus data show — a line scientists long "
     "treated as a guardrail, crossed in a single month.",
     F(SERIF, 25), 452, 35)
# thermometer: tube, bulb, mercury past the 2-degree tick
tx, ttop, tbot = COL_R + 566, col_top + 58, col_top + 268
d.rounded_rectangle([tx - 13, ttop, tx + 13, tbot], 13, outline=INK, width=3)
d.ellipse([tx - 30, tbot - 8, tx + 30, tbot + 52], outline=INK, width=3)
merc_top = ttop + 34
d.rectangle([tx - 7, merc_top, tx + 7, tbot + 8], fill=RED)
d.ellipse([tx - 22, tbot, tx + 22, tbot + 44], fill=RED)
for i, lab in enumerate(["+2°", "+1.5°", "+1°"]):
    ly = ttop + 44 + i * 62
    d.line([(tx + 20, ly), (tx + 40, ly)], fill=INK, width=3)
    d.text((tx + 46, ly - 13), lab, font=F(SANS_B, 22), fill=INK)
right_end = col_top + panel_h

Y = max(left_end, right_end) + 24
d.line([(COL_R - 32, col_top), (COL_R - 32, Y - 30)], fill=RULE, width=1)
rule(MX, W - MX, Y, 2)
Y += 22

# ---------------------------------------------------------------- three shorts
shorts = [
    ("ISRAEL", "EISENKOT CLOSES IN ON POWER",
     "Prime Minister-elect Gadi Eisenkot's bid to unseat Benjamin Netanyahu moved back on "
     "track as allied lawmakers broke ranks over a coalition that leans on Arab factions."),
    ("WASHINGTON", "SENATE PASSES EPSTEIN FILES ACT",
     "The Senate voted unanimously for the Epstein Files Transparency Act II, a day after "
     "the House backed it 419–4. The bill now goes to President Trump."),
    ("ASIA", "XI TO KIM: “STEADFAST SUPPORT”",
     "China and North Korea agreed to deepen cooperation as Kim Jong Un visited Beijing; "
     "Xi Jinping told him North Korea has China's steadfast support."),
]
sw = (W - 2 * MX - 2 * 44) // 3
short_end = Y
for i, (kick, head, body) in enumerate(shorts):
    x = MX + i * (sw + 44)
    y = Y
    kicker(x, y, kick)
    y += 38
    for line in wrap(head, F(SERIF_B, 31), sw):
        d.text((x, y), line, font=F(SERIF_B, 31), fill=INK)
        y += 40
    y += 2
    y = para(x, y, body, F(SERIF, 24), sw, 33)
    short_end = max(short_end, y)
    if i < 2:
        d.line([(x + sw + 22, Y), (x + sw + 22, short_end)], fill=RULE, width=1)
Y = short_end + 20
rule(MX, W - MX, Y, 2)
Y += 20

# ---------------------------------------------------------------- business strip
kicker(MX, Y, "BUSINESS")
Y += 38
d.text((MX, Y), "NVIDIA CHIEF FACES THE SENATE", font=F(SERIF_B, 34), fill=INK)
Y += 46
Y = para(MX, Y,
         "Jensen Huang testified in public before the Senate Banking Committee on how advanced "
         "Nvidia AI chips reached China, after some twelve hours behind closed doors in the "
         "House; Nvidia shares fell 3% ahead of the hearing. In Beijing, Premier Li Qiang said "
         "China is confident of meeting its 2026 growth target of 4.5–5%.",
         F(SERIF, 26), W - 2 * MX, 36)
Y += 18

# ---------------------------------------------------------------- ticker
bar_y = H - 216
d.rectangle([MX, bar_y, W - MX, H - 70], fill=INK)
ty = bar_y + 18
d.text((MX + 24, ty), "ALSO TODAY", font=F(SANS_B, 24), fill=(255, 196, 0))
ty += 36
ticker = ("Nobel Peace Prize committee chief ousted in Norway  +++  100+ feared dead as migrant "
          "boat sinks off Mauritania  +++  Denmark & France sign a nuclear-deterrence pact  +++  "
          "Google unveils Gemini 4 Live  +++  Bad Bunny tops Spotify Wrapped for a record fifth year")
for line in wrap(ticker, F(SANS, 22), W - 2 * MX - 48):
    d.text((MX + 24, ty), line, font=F(SANS, 22), fill=(245, 242, 235))
    ty += 31

import os
out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out_path)
print("wrote", out_path, img.size)
