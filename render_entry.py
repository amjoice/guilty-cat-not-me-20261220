#!/usr/bin/env python3
"""Render the guilty-cat entry image (local build step; Pillow allowed here)."""
from PIL import Image, ImageDraw, ImageFont
import math

S = 2
W = H = 1024 * S
img = Image.new("RGB", (W, H), (255, 241, 214))
d = ImageDraw.Draw(img, "RGBA")
INK = (43, 32, 28)

def sc(v): return int(v * S)
def box(x0, y0, x1, y1): return [sc(x0), sc(y0), sc(x1), sc(y1)]
def pts(p): return [(sc(x), sc(y)) for x, y in p]
def ell(b, fill, outline=INK, width=7):
    d.ellipse(box(*b), fill=fill, outline=outline, width=sc(width) if outline else 1)
def poly(p, fill, outline=INK, width=7, joint="curve"):
    d.polygon(pts(p), fill=fill)
    if outline:
        d.line(pts(p + [p[0]]), fill=outline, width=sc(width), joint=joint)
def line(p, fill=INK, width=7):
    d.line(pts(p), fill=fill, width=sc(width), joint="curve")
    for x, y in (p[0], p[-1]):
        r = width / 2
        d.ellipse(box(x-r, y-r, x+r, y+r), fill=fill)
def rrect(b, r, fill, outline=INK, width=7):
    d.rounded_rectangle(box(*b), radius=sc(r), fill=fill, outline=outline, width=sc(width))
def font(size):
    return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", sc(size))
def text(xy, s, size, fill=INK, anchor="mm", stroke=0, stroke_fill=(255,255,255)):
    d.text((sc(xy[0]), sc(xy[1])), s, font=font(size), fill=fill, anchor=anchor,
           stroke_width=sc(stroke), stroke_fill=stroke_fill)

# --- room: warm wall, teal tile band, wooden table ---
d.rectangle(box(0, 0, 1024, 1024), fill=(255, 241, 214))
for x in range(0, 1024, 128):
    d.rectangle(box(x, 0, x+64, 690), fill=(255, 233, 196))
d.rectangle(box(0, 610, 1024, 700), fill=(94, 178, 170))
for x in range(0, 1025, 128):
    line([(x, 610), (x, 700)], (70, 145, 140), 4)
line([(0, 610), (1024, 610)], (70, 145, 140), 5)
# table
d.rectangle(box(0, 700, 1024, 1024), fill=(166, 104, 58))
d.rectangle(box(0, 700, 1024, 728), fill=(196, 132, 76))
line([(0, 700), (1024, 700)], INK, 8)
for y, off in [(790, 0), (880, 60), (965, 20)]:
    line([(0, y), (1024, y)], (138, 82, 42), 4)
    for x in range(off, 1024, 260):
        d.arc(box(x, y-16, x+150, y+16), 10, 170, fill=(146, 90, 48), width=sc(3))

# crooked picture frame (also a victim)
poly([(58, 92), (252, 66), (272, 238), (78, 266)], (255, 255, 250), INK, 8)
poly([(84, 112), (230, 92), (246, 218), (100, 240)], (168, 220, 232), INK, 4)
ell((150, 128, 196, 174), (255, 205, 66), None)
poly([(96, 232), (160, 166), (206, 224), (226, 196), (242, 214)], (92, 168, 110), None)
line([(165, 66), (165, 34)], INK, 5)

# interrogation lamp + light cone
poly([(300, 0), (560, 0), (760, 720), (120, 720)], (255, 224, 130, 70), None)
line([(430, 0), (430, 58)], INK, 7)
poly([(356, 112), (504, 112), (462, 54), (398, 54)], (46, 52, 64), INK, 7)
ell((392, 96, 468, 132), (255, 214, 92), INK, 5)

# --- coffee puddle (under everything on table, right foreground) ---
def blob(cx, cy, rx, ry, wob=0.16, seed=0):
    p = []
    for i in range(28):
        a = i / 28 * 2 * math.pi
        r = 1 + wob * math.sin(a * 3 + seed) + 0.08 * math.sin(a * 5 + seed * 2)
        p.append((cx + rx * r * math.cos(a), cy + ry * r * math.sin(a)))
    return p
poly(blob(760, 902, 255, 72, seed=1), (74, 42, 24), (52, 28, 16), 5)
poly(blob(742, 892, 205, 52, seed=4), (96, 56, 30), None)
poly(blob(700, 884, 120, 30, seed=2), (122, 74, 40), None)
# splash droplets
for x, y, r in [(548, 838, 13), (590, 812, 9), (972, 820, 12), (940, 790, 8), (640, 950, 10), (985, 902, 9)]:
    ell((x-r, y-r*0.7, x+r, y+r*0.7), (84, 48, 27), None)
# dripping over table edge
poly([(880, 958), (916, 958), (910, 1018), (888, 1018)], (84, 48, 27), None)
ell((884, 1002, 914, 1032), (84, 48, 27), None)

# paw-print trail from mug toward cat
def pawprint(x, y, s=1.0, ang=0, col=(74, 42, 24)):
    ca, sa = math.cos(ang), math.sin(ang)
    def rot(dx, dy): return (x + (dx*ca - dy*sa)*s, y + (dx*sa + dy*ca)*s)
    for dx, dy, rx, ry in [(0, 8, 17, 13), (-20, -8, 8, 11), (-7, -15, 8, 11), (7, -15, 8, 11), (20, -8, 8, 11)]:
        cx, cy = rot(dx, dy)
        ell((cx-rx*s, cy-ry*s, cx+rx*s, cy+ry*s), col, None)
pawprint(648, 846, 0.85, -0.5)
pawprint(586, 884, 0.95, 0.4)
pawprint(652, 928, 0.8, -0.3)

# --- CAT ---
ORANGE = (244, 150, 62); DARKOR = (205, 106, 34); CREAM = (255, 226, 184)
# tail curling round the left, tip dipped in coffee
tail=[(250,852),(170,884),(104,862),(76,796),(96,728),(158,692),(216,700)]
line(tail, INK, 70); line(tail, ORANGE, 56)
line([(250, 850), (120, 880), (82, 800), (130, 726), (210, 716)], INK, 0) if False else None
for x, y in [(104, 848), (96, 782), (140, 732)]:
    line([(x-16, y-22), (x+18, y+16)], DARKOR, 13)
ell((176, 688, 248, 744), (96, 56, 30), INK, 6)  # coffee-dipped tail tip
# body (sitting, pear-shaped)
poly([(250, 560), (530, 560), (590, 760), (575, 905), (215, 905), (195, 750)], ORANGE, INK, 8)
ell((292, 630, 500, 905), CREAM, None)          # belly
# body stripes
for x, y in [(238, 650), (232, 720), (552, 650), (558, 725)]:
    line([(x-26, y), (x+24, y+14)], DARKOR, 13)
# haunches / feet
ell((196, 838, 348, 922), ORANGE, INK, 7)
ell((452, 838, 604, 922), ORANGE, INK, 7)
for x in (248, 292, 504, 548):
    line([(x, 884), (x, 912)], INK, 5)

# ears FLAT sideways (guilt!)
poly([(246, 238), (58, 372), (196, 430), (252, 360)], ORANGE, INK, 8)
poly([(534, 238), (722, 372), (584, 430), (528, 360)], ORANGE, INK, 8)
poly([(222, 292), (118, 366), (196, 398), (234, 350)], (248, 178, 170), None)
poly([(558, 292), (662, 366), (584, 398), (546, 350)], (248, 178, 170), None)

# head — big, round, readable at thumbnail size
ell((150, 168, 630, 610), ORANGE, INK, 9)
# forehead stripes
for x in (318, 390, 462):
    line([(x, 196), (x + (x-390)//6, 258)], DARKOR, 16)
for x, y, dx in [(196, 330, 44), (202, 400, 40), (584, 330, -44), (578, 400, -40)]:
    line([(x, y), (x+dx, y+10)], DARKOR, 13)
# muzzle
ell((268, 452, 512, 592), CREAM, None)

# worried raised brows
line([(224, 318), (292, 282), (356, 272)], INK, 13)
line([(556, 318), (488, 282), (424, 272)], INK, 13)
# HUGE eyes, pupils darting AWAY from the mug (to the left) — side-eye
ell((222, 322, 362, 478), (255, 255, 255), INK, 8)
ell((418, 322, 558, 478), (255, 255, 255), INK, 8)
ell((230, 340, 282, 424), (30, 24, 22), None)   # pupils hard left+up, away from mug
ell((426, 340, 478, 424), (30, 24, 22), None)
ell((240, 352, 260, 376), (255, 255, 255), None)
ell((436, 352, 456, 376), (255, 255, 255), None)
# heavy guilty eyelids
d.arc(box(222, 322, 362, 478), 180, 360, fill=INK, width=sc(10))
d.arc(box(418, 322, 558, 478), 180, 360, fill=INK, width=sc(10))
# nose + wobbly guilty mouth (tiny whistle of innocence)
poly([(362, 486), (418, 486), (390, 518)], (232, 102, 118), INK, 6)
line([(390, 518), (390, 534)], INK, 6)
wob = [(390 + 34*math.sin(i/9*math.pi*2.2), 534 + i*3.4) for i in range(10)]
# wavy mouth: two arcs
d.arc(box(322, 516, 392, 574), 15, 165, fill=INK, width=sc(8))
d.arc(box(388, 516, 458, 574), 15, 165, fill=INK, width=sc(8))
ell((376, 548, 404, 576), (150, 70, 70), INK, 5)  # tiny open 'o' — mid-whistle
# drooping whiskers
for (x0, y0, x1, y1) in [(286, 500, 150, 478), (286, 528, 146, 540), (290, 554, 176, 600),
                          (494, 500, 630, 478), (494, 528, 634, 540), (490, 554, 604, 600)]:
    line([(x0, y0), ((x0+x1)//2, (y0+y1)//2 + 12), (x1, y1)], INK, 5)
# sweat drops flying off
for x, y, s in [(176, 238, 1.0), (612, 224, 1.15), (648, 300, 0.8)]:
    poly([(x, y-34*s), (x+20*s, y+16*s), (x-20*s, y+16*s)], (120, 200, 240), INK, 5)
    ell((x-20*s, y-2*s, x+20*s, y+34*s), (120, 200, 240), INK, 5)
    ell((x-9*s, y+2*s, x+3*s, y+18*s), (210, 240, 255), None)
# blush
ell((206, 478, 292, 526), (248, 150, 130, 150), None)
ell((488, 478, 574, 526), (248, 150, 130, 150), None)

pawprint(392, 742, 1.15, 0.25, (122, 74, 40))  # coffee print stamped on belly: evidence!

# raised paw: "STOP. Wasn't me." — palm to camera, between cat and mug
line([(540, 660), (636, 560)], ORANGE, 74)
line([(540, 660), (636, 560)], INK, 0) if False else None
# arm outline hints
line([(512, 632), (600, 524)], INK, 6)
line([(572, 692), (664, 596)], INK, 6)
ell((578, 438, 712, 580), ORANGE, INK, 8)              # paw
ell((612, 500, 678, 562), (248, 178, 170), INK, 5)    # main pad
for x, y in [(600, 468), (636, 452), (672, 468)]:
    ell((x-17, y-22, x+17, y+22), (248, 178, 170), INK, 5)  # toe beans
# other front leg planted IN the puddle, coffee-stained
line([(470, 700), (520, 856)], ORANGE, 66)
line([(440, 690), (486, 842)], INK, 6)
line([(502, 712), (552, 852)], INK, 6)
ell((466, 828, 586, 908), ORANGE, INK, 7)
poly(blob(526, 884, 58, 26, seed=7), (96, 56, 30), None)  # stained paw
for x in (502, 532, 560):
    line([(x, 848), (x, 874)], INK, 5)

# --- knocked-over mug, foreground right, mouth toward viewer ---
# handle (up, behind)
d.arc(box(736, 636, 884, 790), 180, 360, fill=INK, width=sc(40))
d.arc(box(736, 636, 884, 790), 180, 360, fill=(38, 120, 140), width=sc(26))
# body lying on its side
poly([(700, 726), (916, 700), (936, 862), (716, 892)], (46, 150, 172), INK, 8)
poly([(700, 726), (916, 700), (922, 748), (706, 776)], (86, 188, 206), None)
# open mouth of mug (ellipse at right end) with coffee inside + pouring lip
ell((856, 692, 952, 872), (240, 248, 250), INK, 8)
ell((878, 716, 932, 848), (74, 42, 24), INK, 5)
ell((888, 736, 918, 792), (122, 74, 40), None)
# coffee stream from mug mouth into puddle
poly([(918, 830), (950, 826), (962, 902), (916, 908)], (84, 48, 27), None)
# mug label gag
rrect((716, 752, 852, 828), 14, (255, 250, 238), INK, 5)
text((780, 776), "WORLD'S", 22)
text((780, 804), "BEST BOSS", 22)
line([(720, 826), (848, 754)], (216, 48, 48), 9)  # crossed out!
# steam curls rising from spill, one shaped like a question mark-ish swirl
for x0, ph in [(800, 0), (880, 2)]:
    p = [(x0 + 26*math.sin(i/14*math.pi*2 + ph), 690 - i*11) for i in range(15)]
    line(p, (150, 160, 165, 200), 9)
# coffee beans scattered
for x, y, a in [(620, 790, 0.4), (676, 820, -0.6), (958, 748, 0.9), (700, 952, 0.2)]:
    ca, sa = math.cos(a), math.sin(a)
    ell((x-20, y-13, x+20, y+13), (96, 56, 30), INK, 4)
    line([(x-16*ca, y-16*sa), (x+16*ca, y+16*sa)], (60, 34, 18), 5)

# --- speech bubble: the denial ---
poly([(612, 196), (700, 268), (742, 190)], (255, 255, 255), INK, 7)
rrect((596, 52, 992, 216), 44, (255, 255, 255), INK, 8)
text((794, 104), "I SAW", 62)
text((794, 168), "NOTHING.", 62)
# small motion lines by raised paw
for (x0, y0, x1, y1) in [(724, 452, 762, 430), (734, 512, 776, 512), (720, 568, 756, 592)]:
    line([(x0, y0), (x1, y1)], INK, 8)

img = img.resize((1024, 1024), Image.LANCZOS)
img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
