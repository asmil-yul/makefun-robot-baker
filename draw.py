"""Original programmatic illustration: a tiny mint kitchen robot,
dusted in flour, proudly hoisting a hilariously lopsided sourdough
loaf that leans like a small tower. Drawn with PIL at 2x, downscaled
to a 1024x1024 PNG."""
import math
import random
from PIL import Image, ImageDraw, ImageFilter

S = 2
W = 1024 * S
img = Image.new("RGB", (W, W), (250, 231, 199))
d = ImageDraw.Draw(img, "RGBA")
random.seed(17)


def sc(v):
    return v * S


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def ell(x0, y0, x1, y1, **kw):
    d.ellipse(box(x0, y0, x1, y1), **kw)


def rr(x0, y0, x1, y1, r, **kw):
    d.rounded_rectangle(box(x0, y0, x1, y1), sc(r), **kw)


def line(pts, fill, width):
    d.line([(sc(x), sc(y)) for x, y in pts], fill=fill, width=sc(width), joint="curve")


def poly(pts, **kw):
    d.polygon([(sc(x), sc(y)) for x, y in pts], **kw)


# ---- kitchen backdrop: warm wall, arched dawn window, tiles ----
for y in range(1024):
    t = y / 1024
    d.line([(0, sc(y)), (W, sc(y))],
           fill=(int(252 - 26 * t), int(236 - 34 * t), int(205 - 42 * t)))
# checker floor
for row in range(4):
    for col in range(8):
        c = (222, 168, 118) if (row + col) % 2 else (240, 198, 152)
        d.rectangle(box(col * 128, 856 + row * 42, col * 128 + 128, 856 + row * 42 + 42), fill=c)
d.rectangle(box(0, 848, 1024, 860), fill=(160, 104, 66))
# window arch left
rr(66, 92, 330, 470, 120, fill=(255, 248, 230), outline=(146, 96, 58), width=sc(10))
rr(92, 118, 304, 444, 100, fill=(174, 220, 232))
ell(120, 150, 210, 240, fill=(255, 214, 110))  # morning sun
for cx, cy, s in [(215, 190, 46), (250, 215, 34), (140, 300, 40)]:
    ell(cx - s, cy - s * 0.4, cx + s, cy + s * 0.4, fill=(255, 255, 255, 220))
line([(198, 118), (198, 444)], (146, 96, 58), 8)
line([(92, 290), (304, 290)], (146, 96, 58), 8)
# shelf right with jars
rr(700, 210, 968, 232, 8, fill=(146, 96, 58))
for jx, jc, jh in [(726, (214, 120, 84), 86), (806, (120, 178, 160), 64), (876, (232, 178, 92), 96)]:
    rr(jx, 210 - jh, jx + 56, 210, 12, fill=jc, outline=(120, 78, 48), width=sc(4))
    rr(jx + 6, 196 - jh, jx + 50, 210 - jh + 14, 6, fill=(120, 78, 48))
    ell(jx + 12, 210 - jh + 26, jx + 30, 210 - jh + 58, fill=(255, 255, 255, 90))
# hanging pans
for px, pr in [(742, 44), (852, 54), (946, 38)]:
    line([(px, 300), (px, 336)], (90, 70, 55), 7)
    ell(px - pr, 336, px + pr, 336 + 2 * pr, fill=(96, 104, 112), outline=(58, 64, 72), width=sc(6))
    ell(px - pr + 14, 350, px + pr - 14, 336 + 2 * pr - 14, fill=(140, 150, 158))
# bunting
line([(0, 40), (512, 96), (1024, 40)], (146, 96, 58), 4)
flag_cols = [(214, 120, 84), (120, 178, 160), (232, 178, 92), (196, 120, 150)]
for i in range(9):
    fx = 60 + i * 112
    fy = 52 + 38 * math.sin(math.pi * fx / 1024)
    poly([(fx, fy), (fx + 56, fy + 4), (fx + 28, fy + 58)], fill=flag_cols[i % 4])

# ---- counter ----
rr(90, 742, 934, 772, 10, fill=(166, 110, 70))
rr(120, 772, 904, 856, 8, fill=(196, 140, 92))
for dx in (200, 470, 740):
    rr(dx, 790, dx + 130, 838, 8, outline=(146, 96, 58), width=sc(5))
# flour sack + rolling pin on counter
poly([(150, 742), (168, 652), (252, 652), (268, 742)], fill=(238, 226, 200), outline=(170, 140, 100), width=sc(4))
ell(164, 630, 256, 668, fill=(255, 252, 244), outline=(170, 140, 100), width=sc(4))
ell(192, 690, 228, 716, fill=(214, 120, 84))
rr(716, 716, 872, 742, 13, fill=(222, 176, 124), outline=(160, 110, 70), width=sc(4))
line([(700, 729), (716, 729)], (160, 110, 70), 10)
line([(872, 729), (892, 729)], (160, 110, 70), 10)
# wheat in a vase
poly([(884, 742), (896, 668), (928, 668), (940, 742)], fill=(120, 178, 160), outline=(80, 130, 116), width=sc(4))
for k in range(5):
    ang = -0.5 + k * 0.25
    tx, ty = 912 + 90 * math.sin(ang), 668 - 96 * math.cos(ang)
    line([(912, 672), (tx, ty)], (196, 152, 74), 5)
    for g in range(4):
        gx, gy = 912 + (tx - 912) * (0.55 + g * 0.13), 672 + (ty - 672) * (0.55 + g * 0.13)
        ell(gx - 9, gy - 16, gx + 9, gy + 16, fill=(232, 188, 104), outline=(196, 152, 74), width=sc(2))

# soft shadow under robot
ell(330, 812, 700, 872, fill=(120, 74, 40, 90))

# ---- the lopsided loaf, held high on a tray (leans right) ----
# tray, drawn after the robot's raised arms so the mitts grip its rim;
# here only the loaf, one big oval tilted like a leaning tower
loaf = Image.new("RGBA", (W, W), (0, 0, 0, 0))
ld = ImageDraw.Draw(loaf)
ld.ellipse(box(392, 92, 676, 330), fill=(198, 126, 64, 255), outline=(146, 86, 40, 255), width=sc(6))
ld.ellipse(box(448, 52, 676, 198), fill=(188, 116, 58, 255), outline=(146, 86, 40, 255), width=sc(5))
# drooping right cheek: the loaf sags hard on one side, so the
# lopsided gag reads even at thumbnail size
ld.ellipse(box(560, 196, 716, 348), fill=(192, 120, 60, 255), outline=(146, 86, 40, 255), width=sc(6))
ld.ellipse(box(596, 226, 676, 306), fill=(222, 156, 92, 150))
ld.ellipse(box(440, 120, 560, 210), fill=(222, 156, 92, 160))
for sx, sy, ln in [(470, 262, 92), (492, 204, 88), (522, 150, 72)]:
    ld.line([(sc(sx), sc(sy)), (sc(sx + ln), sc(sy - 30))], fill=(250, 226, 182, 255), width=sc(15))
    ld.line([(sc(sx), sc(sy)), (sc(sx + ln), sc(sy - 30))], fill=(255, 240, 206, 255), width=sc(7))
loaf = loaf.rotate(-21, center=(sc(536), sc(310)), resample=Image.BICUBIC)
img.paste(Image.alpha_composite(img.convert("RGBA"), loaf).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")
# flour dusting on loaf + a triumphant little flag
for _ in range(46):
    fx, fy = random.uniform(450, 690), random.uniform(90, 290)
    r = random.uniform(3, 9)
    ell(fx - r, fy - r * 0.6, fx + r, fy + r * 0.6, fill=(255, 252, 244, 170))
line([(640, 96), (640, 30)], (120, 78, 48), 6)
poly([(640, 30), (712, 46), (640, 66)], fill=(214, 84, 84))
ell(630, 20, 650, 40, fill=(232, 178, 92), outline=(170, 120, 50), width=sc(3))

# ---- tiny robot: mint body, big earnest eyes, tilted chef hat ----
# legs + shoes (one tiptoe, straining proudly)
line([(470, 742), (452, 812)], (70, 120, 112), 34)
line([(562, 742), (596, 800)], (70, 120, 112), 34)
ell(404, 800, 502, 842, fill=(214, 84, 84), outline=(150, 52, 52), width=sc(5))
ell(556, 786, 652, 826, fill=(214, 84, 84), outline=(150, 52, 52), width=sc(5))
# arms raised wide, outside the head, up to the tray rim
line([(424, 566), (352, 452), (366, 344)], (70, 120, 112), 36)
line([(608, 566), (682, 452), (668, 344)], (70, 120, 112), 36)
# body
rr(408, 520, 624, 756, 70, fill=(110, 196, 178), outline=(62, 128, 116), width=sc(7))
# apron
poly([(452, 580), (580, 580), (606, 740), (426, 740)], fill=(255, 248, 232), outline=(206, 182, 140), width=sc(5))
rr(486, 662, 546, 716, 10, outline=(206, 182, 140), width=sc(5))
ell(498, 600, 534, 634, fill=(214, 120, 84))  # heart-ish badge
poly([(516, 646), (496, 618), (536, 618)], fill=(214, 120, 84))
# neck + head
rr(486, 492, 546, 536, 12, fill=(86, 150, 138), outline=(62, 128, 116), width=sc(5))
rr(386, 330, 646, 522, 84, fill=(150, 222, 204), outline=(62, 128, 116), width=sc(7))
# ears / antenna with a wheat sprig
ell(356, 408, 398, 470, fill=(232, 178, 92), outline=(170, 120, 50), width=sc(5))
ell(634, 408, 676, 470, fill=(232, 178, 92), outline=(170, 120, 50), width=sc(5))
# face screen
rr(420, 366, 612, 492, 60, fill=(38, 52, 64))
# eyes: both gazing up at the loaf, huge and hopeful
for ex in (478, 554):
    ell(ex - 34, 392, ex + 34, 460, fill=(255, 255, 255))
    ell(ex - 17, 392, ex + 17, 432, fill=(38, 52, 64))
    ell(ex - 8, 396, ex + 6, 412, fill=(255, 255, 255))
# raised brows + open proud smile
line([(448, 384), (478, 372), (508, 384)], (255, 214, 110), 8)
line([(524, 384), (554, 372), (584, 384)], (255, 214, 110), 8)
d.pieslice(box(488, 430, 544, 486), 15, 165, fill=(255, 160, 140))
line([(488, 452), (544, 452)], (255, 255, 255), 7)
# blush
ell(430, 448, 472, 472, fill=(255, 150, 140, 200))
ell(560, 448, 602, 472, fill=(255, 150, 140, 200))
# chef hat, tilted, flour-dusted
hat = Image.new("RGBA", (W, W), (0, 0, 0, 0))
hd = ImageDraw.Draw(hat)
for hx, hy, hr in [(398, 316, 52), (452, 292, 62), (506, 316, 52)]:
    hd.ellipse(box(hx - hr, hy - hr * 0.8, hx + hr, hy + hr * 0.8),
               fill=(255, 252, 246, 255), outline=(206, 196, 178, 255), width=sc(5))
hd.rounded_rectangle(box(384, 320, 520, 366), sc(16),
                     fill=(255, 252, 246, 255), outline=(206, 196, 178, 255), width=sc(5))
hat = hat.rotate(-16, center=(sc(470), sc(330)), resample=Image.BICUBIC)
img.paste(Image.alpha_composite(img.convert("RGBA"), hat).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")
# tray under the loaf, gripped by both oven mitts
ell(340, 302, 694, 350, fill=(150, 158, 166), outline=(96, 104, 112), width=sc(6))
ell(366, 308, 668, 338, fill=(196, 204, 212))
ell(330, 298, 396, 356, fill=(255, 214, 110), outline=(190, 140, 60), width=sc(5))
ell(638, 298, 704, 356, fill=(255, 214, 110), outline=(190, 140, 60), width=sc(5))
line([(348, 318), (378, 318)], (190, 140, 60), 6)
line([(656, 318), (686, 318)], (190, 140, 60), 6)
# flour dust all over robot: face, body, mitts, plus a flour handprint
for _ in range(90):
    fx, fy = random.uniform(392, 650), random.uniform(336, 750)
    r = random.uniform(2.5, 8)
    ell(fx - r, fy - r * 0.6, fx + r, fy + r * 0.6, fill=(255, 252, 244, 190))
ell(452, 596, 492, 636, fill=(255, 252, 244, 210))  # handprint palm
for hx in (452, 466, 480, 492):
    ell(hx - 6, 566, hx + 6, 600, fill=(255, 252, 244, 210))
# flour footprints + sparkles of pride
for fx, fy in [(360, 880), (300, 916), (680, 884), (748, 920)]:
    ell(fx - 26, fy - 12, fx + 26, fy + 12, fill=(255, 252, 244, 160))
for sx, sy, sr in [(716, 150, 20), (330, 210, 16), (760, 300, 14), (300, 420, 13), (700, 520, 15)]:
    poly([(sx, sy - sr), (sx + sr * 0.32, sy - sr * 0.32), (sx + sr, sy),
          (sx + sr * 0.32, sy + sr * 0.32), (sx, sy + sr), (sx - sr * 0.32, sy + sr * 0.32),
          (sx - sr, sy), (sx - sr * 0.32, sy - sr * 0.32)], fill=(255, 196, 84))

img = img.resize((1024, 1024), Image.LANCZOS)
img.save("entry.png", optimize=True)
print("entry.png 1024x1024")
