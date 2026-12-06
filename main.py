#!/usr/bin/env python3
"""Draw the one-image summary of Monday 7 December 2026 world news.

Layout (1024x1024, Pillow only, fully deterministic, no network):
  masthead -> lead story (Schumer steps aside) -> three story cards
  (Nigeria Plateau attacks, Gaza strike, Somalia Baidoa fighting) ->
  two wide cards (UN Rohingya session, Australia shark attack) ->
  briefs ticker -> footer with sources.
Every picture on the page is drawn with Pillow shapes from the news data
below; no photo or pasted image is used anywhere. All stories are the
freshest world news of the Monday 7 December 2026 news cycle, each with
its source named on the page.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FD = "/usr/share/fonts/truetype/dejavu"

PAPER = (247, 243, 231)
INK = (22, 22, 22)
NAVY = (18, 38, 66)
NAVY_LT = (30, 62, 102)
RED = (178, 34, 44)
GOLD = (197, 146, 44)
GREY = (96, 92, 82)
RULE = (70, 66, 56)
CARD = (255, 253, 246)
SKY = (214, 230, 242)
ORANGE = (224, 110, 30)
FLAME = (240, 160, 40)
SEA = (24, 90, 130)
SAND = (232, 196, 138)

W, H = 1024, 1024


def f(name, size):
    try:
        return ImageFont.truetype(os.path.join(FD, name), size)
    except OSError:
        return ImageFont.load_default()


SERIF_B = lambda s: f("DejaVuSerif-Bold.ttf", s)   # noqa: E731
SERIF = lambda s: f("DejaVuSerif.ttf", s)          # noqa: E731
SANS_B = lambda s: f("DejaVuSans-Bold.ttf", s)     # noqa: E731
SANS = lambda s: f("DejaVuSans.ttf", s)            # noqa: E731


def wrap(draw, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if draw.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def para(draw, xy, text, font, width, fill=INK, leading=None):
    x, y = xy
    lh = leading or int(font.size * 1.28)
    for ln in wrap(draw, text, font, width):
        draw.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y


def headline(draw, xy, text, font, width, fill=INK):
    return para(draw, xy, text, font, width, fill=fill, leading=int(font.size * 1.12))


# ---------------------------------------------------------------- pictures
def draw_capitol(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=SKY)
    d.ellipse([x1 - 74, y0 + 14, x1 - 34, y0 + 54], fill=(240, 200, 90))
    cx = (x0 + x1) // 2
    # dome
    d.pieslice([cx - 70, y0 + 34, cx + 70, y0 + 150], 180, 360, fill=(235, 235, 228))
    d.rectangle([cx - 70, y0 + 92, cx + 70, y0 + 100], fill=(210, 210, 200))
    d.rectangle([cx - 96, y0 + 100, cx + 96, y0 + 112], fill=(225, 225, 216))
    # columns
    for i in range(7):
        px = cx - 84 + i * 28
        d.rectangle([px, y0 + 112, px + 12, y0 + 158], fill=(245, 245, 238))
    d.rectangle([x0 + 20, y0 + 158, x1 - 20, y0 + 170], fill=(200, 200, 190))
    # flag on top
    d.line([(cx, y0 + 34), (cx, y0 + 8)], fill=(60, 60, 60), width=3)
    d.polygon([(cx, y0 + 8), (cx + 26, y0 + 14), (cx, y0 + 20)], fill=(178, 34, 52))
    # lawn
    d.rectangle([x0, y1 - 10, x1, y1], fill=(90, 140, 80))


def draw_village(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(238, 214, 170))
    d.ellipse([x0 + 18, y0 + 12, x0 + 58, y0 + 52], fill=(240, 180, 80))
    # huts
    for hx, hw in ((x0 + 30, 90), (x0 + 150, 110), (x1 - 120, 80)):
        d.rectangle([hx, y1 - 52, hx + hw, y1], fill=(160, 110, 60))
        d.polygon([(hx - 8, y1 - 52), (hx + hw // 2, y1 - 92), (hx + hw + 8, y1 - 52)],
                  fill=(120, 70, 40))
    # smoke plume
    for (sx, sy, r) in ((x0 + 210, y0 + 26, 10), (x0 + 228, y0 + 14, 13), (x0 + 250, y0 + 6, 9)):
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(110, 104, 96))
    d.rectangle([x0, y1 - 6, x1, y1], fill=(120, 88, 52))


def draw_city(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(226, 214, 190))
    # skyline
    heights = [70, 110, 84, 126, 96, 60, 118]
    bw = (x1 - x0) // len(heights)
    for i, hh in enumerate(heights):
        bx = x0 + i * bw + 4
        d.rectangle([bx, y1 - hh, bx + bw - 8, y1], fill=(96, 88, 78))
        for wy in range(y1 - hh + 10, y1 - 8, 16):
            d.rectangle([bx + 6, wy, bx + 12, wy + 8], fill=(240, 210, 120))
    # smoke columns
    for sx in (x0 + 60, x0 + 190, x0 + 280):
        for j, r in enumerate((8, 12, 16)):
            sy = y0 + 18 + j * 14
            d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(120, 116, 110))
    d.rectangle([x0, y1 - 4, x1, y1], fill=(70, 64, 56))


def draw_desert(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=SAND)
    d.ellipse([x1 - 78, y0 + 12, x1 - 34, y0 + 56], fill=(240, 180, 80))
    d.polygon([(x0, y1), (x0 + (x1 - x0) * 0.45, y0 + 62),
               (x0 + (x1 - x0) * 0.9, y1)], fill=(206, 158, 96))
    d.polygon([(x0 + (x1 - x0) * 0.4, y1), (x0 + (x1 - x0) * 0.75, y0 + 78),
               (x1, y1)], fill=(186, 138, 80))
    # acacia tree
    tx = x0 + 56
    d.line([(tx, y1), (tx, y0 + 78)], fill=(90, 60, 30), width=6)
    d.ellipse([tx - 34, y0 + 52, tx + 34, y0 + 84], fill=(110, 140, 60))
    # dust / fighting haze
    for (sx, sy, r) in ((x0 + 190, y0 + 40, 12), (x0 + 220, y0 + 26, 16), (x0 + 254, y0 + 44, 10)):
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(200, 180, 140))


def draw_globe(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(14, 24, 44))
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    r = min(x1 - x0, y1 - y0) // 2 - 10
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(40, 110, 170))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(150, 190, 230), width=2)
    d.ellipse([cx - r // 2, cy - r, cx + r // 2, cy + r], outline=(150, 190, 230), width=1)
    d.line([(cx - r, cy), (cx + r, cy)], fill=(150, 190, 230), width=1)
    d.arc([cx - r, cy - r // 2, cx + r, cy + r // 2], 0, 360, fill=(150, 190, 230), width=1)
    # land blobs
    d.ellipse([cx - r + 12, cy - 26, cx - 8, cy + 6], fill=(90, 160, 90))
    d.ellipse([cx + 2, cy + 4, cx + r - 14, cy + 30], fill=(90, 160, 90))
    d.ellipse([cx - 20, cy - r + 12, cx + 14, cy - 14], fill=(110, 170, 100))


def draw_sea(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=SEA)
    # waves
    for wy in (y0 + 30, y0 + 62, y0 + 94):
        for k in range(4):
            wx = x0 + 14 + k * 46
            d.arc([wx, wy, wx + 34, wy + 18], 180, 360, fill=(180, 220, 240), width=3)
    # shark fin + surfboard
    fx = (x0 + x1) // 2
    d.polygon([(fx - 26, y1 - 34), (fx + 26, y1 - 34), (fx + 4, y1 - 78)], fill=(40, 60, 80))
    d.polygon([(fx - 70, y1 - 22), (fx - 30, y1 - 30), (fx - 68, y1 - 12)], fill=(240, 200, 90))
    d.ellipse([x1 - 60, y0 + 10, x1 - 24, y0 + 46], fill=(250, 220, 130))


# ------------------------------------------------------------------- page
def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead
    d.rectangle([0, 0, W, 116], fill=NAVY)
    d.text((32, 14), "THE WORLD IN ONE DAY", font=SERIF_B(46), fill=(255, 255, 255))
    d.text((32, 72), "MONDAY  7  DECEMBER  2026", font=SANS_B(24), fill=(240, 200, 90))
    d.text((W - 32, 76), "WORLD NEWS  •  ONE IMAGE", font=SANS(18),
           fill=(200, 210, 225), anchor="ra")
    d.rectangle([0, 116, W, 120], fill=GOLD)

    # ---- Lead story: Schumer steps aside
    y = 136
    d.text((32, y), "LEAD STORY  •  UNITED STATES", font=SANS_B(16), fill=RED)
    y += 28
    y = headline(d, (32, y), "Schumer will not seek re-election in 2028",
                 SERIF_B(38), 560)
    y += 10
    y = para(d, (32, y),
             "Senate Democratic leader Chuck Schumer told the New York Times "
             "he will not run again in 2028, ending a career that shaped his "
             "party. The announcement follows a bid to oust him as leader.",
             SANS(20), 560)
    y += 12
    d.text((32, y), "Source: Associated Press, 7 December 2026",
           font=SANS_B(15), fill=GREY)
    draw_capitol(d, (624, 136, 992, 316))
    d.rectangle([624, 316, 992, 320], fill=RULE)
    d.text((624, 326), "Senate Democratic leader since 2017.",
           font=SANS(16), fill=GREY)
    d.line([32, 396, 992, 396], fill=RULE, width=2)

    # ---- Three story cards
    cards = [
        ("NIGERIA", "72 killed in Plateau attacks",
         "Gunmen killed at least 72 people in three days of attacks on "
         "villages in Plateau State, Amnesty International said. No group "
         "claimed responsibility. (AP, 7 Dec 2026)", draw_village),
        ("MIDDLE EAST", "Strike kills Hamas military chief",
         "An Israeli airstrike killed Hamas' military chief in Gaza early "
         "Sunday, AP reports, as Israel's opposition leader faces a "
         "midnight deadline to form a government. (AP, 7 Dec 2026)",
         draw_city),
        ("SOMALIA", "Heavy fighting erupts in Baidoa",
         "Heavy fighting broke out in the southern city of Baidoa on "
         "Sunday, Reuters reports, as Somalia's election crisis heads "
         "toward crunch talks on Monday. (Reuters, 7 Dec 2026)",
         draw_desert),
    ]
    cy, ch = 414, 330
    cw = 304
    for i, (tag, head, body, art) in enumerate(cards):
        x0 = 32 + i * (cw + 16)
        d.rectangle([x0, cy, x0 + cw, cy + ch], fill=CARD, outline=RULE, width=1)
        art(d, (x0 + 1, cy + 1, x0 + cw - 1, cy + 118))
        ty = cy + 128
        d.text((x0 + 14, ty), tag, font=SANS_B(14), fill=RED)
        ty = headline(d, (x0 + 14, ty + 22), head, SERIF_B(24), cw - 28)
        para(d, (x0 + 14, ty + 8), body, SANS(15), cw - 28)

    # ---- Two wide cards
    wy, wh = 760, 126
    # UN Rohingya session
    d.rectangle([32, wy, 504, wy + wh], fill=CARD, outline=RULE, width=1)
    draw_globe(d, (33, wy + 1, 210, wy + wh - 1))
    d.text((224, wy + 10), "UNITED NATIONS  •  GENEVA", font=SANS_B(14), fill=RED)
    hy = headline(d, (224, wy + 32), "UN holds special session on Rohingya",
                  SERIF_B(20), 266)
    para(d, (224, hy + 6), "UN rights council meets on Rohingya today. "
         "(UN Geneva, 7 Dec 2026)", SANS(14), 266)
    # Shark attack
    d.rectangle([520, wy, 992, wy + wh], fill=CARD, outline=RULE, width=1)
    draw_sea(d, (521, wy + 1, 698, wy + wh - 1))
    d.text((712, wy + 10), "AUSTRALIA", font=SANS_B(14), fill=RED)
    hy = headline(d, (712, wy + 32), "Surfer killed in shark attack",
                  SERIF_B(20), 266)
    para(d, (712, hy + 6), "A 22-year-old died off Narooma, NSW. "
         "(Reuters, 7 Dec 2026)", SANS(14), 266)

    # ---- Briefs ticker
    by = 898
    d.rectangle([0, by, W, by + 2], fill=GOLD)
    d.text((32, by + 14), "ALSO TODAY", font=SANS_B(16), fill=RED)
    briefs = [
        "Kennedy Center Honors held tonight in Washington.",
        "Le Pen meets Meloni in Rome on European right.",
        "Huge car bomb used in Pakistan mine attack: minister.",
        "US strike kills six on alleged drug boat in Caribbean.",
    ]
    yy = by + 40
    for i, b in enumerate(briefs):
        bx = 48 if i % 2 == 0 else 540
        byy = yy + (i // 2) * 26
        d.text((bx, byy), "\u2022  " + b, font=SANS(15), fill=INK)
    d.text((32, 1002),
           "Sources: AP, Reuters, UN Geneva, Jagran Josh  •  Events of 7 December 2026",
           font=SANS(13), fill=GREY)
    return img


def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out.mkdir(parents=True, exist_ok=True)
    img = render()
    target = out / "entry.png"
    img.save(target, optimize=True)
    print("saved", target, target.stat().st_size, "bytes")


if __name__ == "__main__":
    from pathlib import Path
    main()
