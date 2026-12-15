"""Ep28 scenes: Benjamin Mays. King's "spiritual mentor"; cotton farm in rural South Carolina, parents born into
slavery, four-month school year; SC State high school, top of his class 1916; Bates College (Maine), prove he could
compete, 1920; doctorate University of Chicago; 1940 Morehouse president, Tuesday chapel, fight segregation; 15-year-old
King; 1968 eulogy at Morehouse; 27 years. Helpers carried over from ep27. No mouths."""
from lib import *

HAIR_DK = (0.10, 0.08, 0.07)
NAVY = (0.16, 0.20, 0.34)
CHAR = (0.25, 0.25, 0.28)
GRAY = (0.80, 0.80, 0.80)
SKIN_LT = (0.93, 0.80, 0.68)
RED = (0.78, 0.14, 0.14)
PAPER = (0.98, 0.95, 0.86)
WOOD = (0.62, 0.48, 0.32)
WOOD_DK = (0.42, 0.31, 0.20)
FISK_BLUE = (0.18, 0.30, 0.58)
DRESSES = [(0.30, 0.20, 0.36), (0.20, 0.24, 0.38), (0.36, 0.16, 0.20), (0.22, 0.30, 0.26), (0.28, 0.22, 0.16)]
COATS = [CHAR, NAVY, (0.30, 0.22, 0.16), (0.18, 0.18, 0.22)]

NO_ARM = set()

MAN_POSES = {  # (elbow, hand) per side (viewer-left, viewer-right), relative to feet
    "rest":  (((-62, -250), (-58, -175)), ((62, -250), (58, -175))),
    "hold":  (((-62, -250), (-58, -175)), ((95, -265), (140, -330))),
    "open":  (((-95, -270), (-150, -320)), ((95, -270), (150, -320))),
    "sing":  (((-70, -250), (-30, -235)), ((70, -250), (30, -235))),   # hands clasped at chest
    "point": (((-62, -250), (-58, -175)), ((110, -300), (175, -360))),
    "write": (((-62, -250), (-58, -175)), ((90, -240), (150, -200))),
}


def eyes(cr, hy, t, skin, off=0.9):
    ph = (t + off) % 3.7
    op = 0.25 if ph < 0.13 else 1.0
    for dx in (-16, 16):
        cr.save(); cr.translate(dx, hy - 4); cr.scale(1, op); cr.arc(0, 0, 8.5, 0, 2 * math.pi); cr.restore()
        cr.set_source_rgb(1, 1, 1); cr.fill()
        if skin != BLACK:
            cr.save(); cr.translate(dx, hy - 4); cr.scale(1, op); cr.arc(0, 0, 8.5, 0, 2 * math.pi); cr.restore()
            cr.set_source_rgb(*INK); cr.set_line_width(2); cr.stroke()
        if op > 0.5:
            cr.arc(dx + 1, hy - 3, 3.8, 0, 2 * math.pi); cr.set_source_rgb(*BLACK); cr.fill()


def arms(cr, pose, pose_to, pose_t, bob, col, skin, sh_y=-318, sh_x=50):
    pa = MAN_POSES[pose]; pb = MAN_POSES[pose_to] if pose_to else pa
    k = ease(clamp(pose_t)) if pose_to else 0.0
    hands = []
    for side, sx in ((0, -sh_x), (1, sh_x)):
        if side in NO_ARM:
            hands.append((sx, sh_y + bob))
            continue
        (ea, ha), (eb, hb) = pa[side], pb[side]
        e = (ea[0] + (eb[0] - ea[0]) * k, ea[1] + (eb[1] - ea[1]) * k + bob)
        h = (ha[0] + (hb[0] - ha[0]) * k, ha[1] + (hb[1] - ha[1]) * k + bob)
        for w, c in ((32, INK), (24, col)):
            cr.move_to(sx, sh_y + bob); cr.line_to(*e); cr.line_to(*h)
            cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.set_line_cap(cairo.LINE_CAP_ROUND)
            cr.set_line_width(w); cr.set_source_rgb(*c); cr.stroke()
        cr.arc(h[0], h[1], 13, 0, 2 * math.pi); cr.set_source_rgb(*skin); cr.fill_preserve()
        cr.set_source_rgb(*INK); cr.set_line_width(3); cr.stroke()
        hands.append(h)
    return hands


def man(cr, x, y, s=1.0, t=0.0, suit=NAVY, tie=MAROON, skin=BLACK, hair=None, pose="rest", pose_to=None,
        pose_t=0.0, walking=False, beard=None, whiskers=False, prop=None):
    """Stylized man (no mouth, no lips). beard = colour for a full beard (Grant)."""
    if s <= 0.01:
        return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.save(); cr.scale(1, 0.12); cr.arc(0, 30, 110, 0, 2 * math.pi); cr.restore()
    cr.set_source_rgba(0, 0, 0, 0.12); cr.fill()
    sw = math.sin(t * 8) * 14 if walking else 0
    bob = -abs(math.sin(t * 8)) * 5 if walking else math.sin(t * 2.0) * 2
    cr.set_line_cap(cairo.LINE_CAP_ROUND)
    for dx, d in ((-22, -sw), (22, sw)):
        cr.move_to(dx, -170 + bob); cr.line_to(dx + d, -8)
        cr.set_source_rgb(*INK); cr.set_line_width(34); cr.stroke()
        cr.move_to(dx, -170 + bob); cr.line_to(dx + d, -8)
        cr.set_source_rgb(*suit); cr.set_line_width(26); cr.stroke()
        cr.save(); cr.translate(dx + d + 8, 0); cr.scale(1, 0.5); cr.arc(0, 0, 22, math.pi, 2 * math.pi); cr.restore()
        cr.set_source_rgb(*BLACK); cr.fill()
    cr.move_to(-58, -330 + bob); cr.line_to(58, -330 + bob); cr.line_to(52, -160 + bob); cr.line_to(-52, -160 + bob)
    cr.close_path(); cr.set_source_rgb(*suit); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    cr.move_to(-24, -330 + bob); cr.line_to(0, -270 + bob); cr.line_to(24, -330 + bob); cr.close_path()
    cr.set_source_rgb(1, 1, 1); cr.fill()
    cr.move_to(-8, -322 + bob); cr.line_to(8, -322 + bob); cr.line_to(11, -280 + bob); cr.line_to(0, -268 + bob)
    cr.line_to(-11, -280 + bob); cr.close_path(); cr.set_source_rgb(*tie); cr.fill()
    hands = arms(cr, pose, pose_to, pose_t, bob, suit, skin)
    if prop == "ledger":
        hx, hy = hands[1]
        cr.save(); cr.translate(hx - 6, hy - 10); cr.rotate(-0.2)
        cr.rectangle(-40, -50, 80, 100); cr.set_source_rgb(*FISK_BLUE); cr.fill_preserve()
        cr.set_source_rgb(*INK); cr.set_line_width(3); cr.stroke()
        cr.rectangle(-28, -36, 56, 14); cr.set_source_rgb(*GOLDC); cr.fill(); cr.restore()
    hy = -385 + bob
    cr.rectangle(-14, -345 + bob, 28, 22); cr.set_source_rgb(*skin); cr.fill()
    cr.arc(0, hy, 48, 0, 2 * math.pi); cr.set_source_rgb(*skin); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(4 if skin != BLACK else 0.01); cr.stroke()
    if hair:
        cr.arc(0, hy, 48, math.pi * 1.05, math.pi * 1.95); cr.set_source_rgb(*hair); cr.set_line_width(14); cr.stroke()
    if whiskers:
        for dx in (-40, 40):
            cr.save(); cr.translate(dx, hy + 18); cr.scale(0.55, 1); cr.arc(0, 0, 24, 0, 2 * math.pi); cr.restore()
        cr.set_source_rgb(*(hair or GRAY)); cr.fill()
    if beard:  # full beard covering the jaw; no mouth
        cr.move_to(-48, hy - 2); cr.curve_to(-46, hy + 70, 46, hy + 70, 48, hy - 2)
        cr.curve_to(30, hy + 22, -30, hy + 22, -48, hy - 2); cr.close_path()
        cr.set_source_rgb(*beard); cr.fill()
    eyes(cr, hy, t, skin)
    cr.restore()


def woman(cr, x, y, s=1.0, t=0.0, dress=DRESSES[0], skin=BLACK, pose="rest", pose_to=None, pose_t=0.0,
          walking=False, hair=BLACK, crown=False, veil=False):
    """Stylized woman in a long 1870s dress (no mouth, no lips). crown/veil for Queen Victoria."""
    if s <= 0.01:
        return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.save(); cr.scale(1, 0.12); cr.arc(0, 30, 140, 0, 2 * math.pi); cr.restore()
    cr.set_source_rgba(0, 0, 0, 0.12); cr.fill()
    bob = -abs(math.sin(t * 8)) * 5 if walking else math.sin(t * 2.0) * 2.5
    sway = math.sin(t * 8) * 6 if walking else 0
    cr.move_to(-105 + sway, 0); cr.curve_to(-88, -150, -62, -260, -52, -330 + bob)
    cr.line_to(52, -330 + bob); cr.curve_to(62, -260, 88, -150, 105 + sway, 0); cr.close_path()
    cr.set_source_rgb(*dress); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    cr.move_to(-62, -240 + bob); cr.line_to(62, -240 + bob)
    cr.set_source_rgba(0, 0, 0, 0.35); cr.set_line_width(10); cr.stroke()
    arms(cr, pose, pose_to, pose_t, bob, dress, skin, sh_y=-315, sh_x=52)
    cr.move_to(-30, -330 + bob); cr.line_to(0, -300 + bob); cr.line_to(30, -330 + bob); cr.close_path()
    cr.set_source_rgb(1, 1, 1); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(3); cr.stroke()
    hy = -380 + bob
    if veil:
        cr.move_to(-60, hy - 40); cr.curve_to(-80, hy + 40, -70, hy + 90, -62, hy + 110)
        cr.line_to(62, hy + 110); cr.curve_to(70, hy + 90, 80, hy + 40, 60, hy - 40); cr.close_path()
        cr.set_source_rgb(0.96, 0.96, 0.96); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(3); cr.stroke()
    cr.arc(0, hy - 46, 26, 0, 2 * math.pi); cr.set_source_rgb(*hair); cr.fill()
    cr.arc(0, hy, 49, 0, 2 * math.pi); cr.set_source_rgb(*skin); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(4 if skin != BLACK else 0.01); cr.stroke()
    if skin != BLACK:
        cr.arc(0, hy, 49, math.pi * 1.0, math.pi * 2.0); cr.set_source_rgb(*hair); cr.set_line_width(16); cr.stroke()
    if crown:
        cr.move_to(-26, hy - 44); cr.line_to(-26, hy - 74); cr.line_to(-13, hy - 58); cr.line_to(0, hy - 82)
        cr.line_to(13, hy - 58); cr.line_to(26, hy - 74); cr.line_to(26, hy - 44); cr.close_path()
        cr.set_source_rgb(*GOLDC); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(3); cr.stroke()
    eyes(cr, hy, t, skin, off=1.7)
    cr.restore()


BRICK = (0.66, 0.30, 0.24)
GRASS = (0.52, 0.68, 0.40)


def sceneout(cr, t, a, b):
    k = max(0, (t - (b - 0.5)) / 0.5)
    if k > 0:
        cr.set_source_rgba(*BG, k); cr.paint()
    k0 = 1 - clamp((t - a) / 0.3)
    if k0 > 0:
        cr.set_source_rgba(*BG, k0 * 0.9); cr.paint()


def name_tag(cr, s1, s2, x, y, alpha, size=42):
    if alpha <= 0:
        return
    cr.save(); cr.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    cr.set_font_size(size); w1 = cr.text_extents(s1).x_advance
    cr.set_font_size(size * 0.7); w2 = cr.text_extents(s2).x_advance if s2 else 0
    w = max(w1, w2) + 50; h = size * 1.25 + (size * 0.95 if s2 else 0)
    cr.restore()
    panel(cr, x - w / 2, y, w, h, MAROON, r=16, lw=4, alpha=alpha)
    text(cr, s1, x, y + size * 1.02, size, GOLDC, alpha=alpha)
    if s2:
        text(cr, s2, x, y + size * 1.9, size * 0.7, (1, 1, 1), alpha=alpha)


def stamp(cr, s, x, y, p, col=RED, size=70, rot=-0.08):
    if p <= 0:
        return
    cr.save(); cr.translate(x, y); cr.rotate(rot)
    k = 1.5 - 0.5 * ease(p); cr.scale(k, k)
    cr.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); cr.set_font_size(size)
    w = cr.text_extents(s).x_advance
    rounded_rect(cr, -w / 2 - 30, -size * 0.95, w + 60, size * 1.35, 14)
    cr.set_source_rgba(*col, p); cr.set_line_width(10); cr.stroke()
    text(cr, s, 0, 0, size, col, alpha=p)
    cr.restore()




def mustache(cr, x, hy, s, col=HAIR_DK, w=24):
    """Thin mustache bar under the eyes (no mouth, no lips)."""
    cr.save(); cr.translate(x, hy); cr.scale(s, s)
    rounded_rect(cr, -w, 16, 2 * w, 8, 4); cr.set_source_rgb(*col); cr.fill()
    cr.restore()


def glasses(cr, x, hy, s):
    cr.save(); cr.translate(x, hy); cr.scale(s, s)
    cr.set_source_rgb(*INK); cr.set_line_width(4)
    for dx in (-16, 16):
        cr.arc(dx, -4, 13, 0, 2 * math.pi); cr.stroke()
    cr.move_to(-3, -4); cr.line_to(3, -4); cr.stroke()
    cr.restore()


def grad_cap(cr, x, hy, s):
    cr.save(); cr.translate(x, hy); cr.scale(s, s)
    cr.move_to(-72, -56); cr.line_to(0, -84); cr.line_to(72, -56); cr.line_to(0, -30); cr.close_path()
    cr.set_source_rgb(*BLACK); cr.fill()
    cr.move_to(56, -54); cr.line_to(64, -12); cr.set_source_rgb(*GOLDC); cr.set_line_width(4); cr.stroke()
    cr.restore()


def head_y(y, s, t):
    return y + (-385 + math.sin(t * 2.0) * 2) * s


def street(cr, sky=(0.84, 0.90, 0.97)):
    bg(cr, sky, (0.96, 0.93, 0.86))
    cr.rectangle(0, 880, W, 200); cr.set_source_rgb(0.72, 0.70, 0.66); cr.fill()
    cr.move_to(0, 880); cr.line_to(W, 880); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()


def arrow(cr, x0, y0, x1, y1, p, col=MAROON, lw=16):
    if p <= 0:
        return
    xe = x0 + (x1 - x0) * ease(p); ye = y0 + (y1 - y0) * ease(p)
    cr.set_source_rgba(*col, min(1, p * 2)); cr.set_line_width(lw); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    cr.move_to(x0, y0); cr.line_to(xe, ye); cr.stroke()
    ang = math.atan2(y1 - y0, x1 - x0)
    cr.move_to(xe, ye)
    cr.line_to(xe - 40 * math.cos(ang - 0.5), ye - 40 * math.sin(ang - 0.5))
    cr.line_to(xe - 40 * math.cos(ang + 0.5), ye - 40 * math.sin(ang + 0.5)); cr.close_path(); cr.fill()



WOOD_DK = (0.42, 0.31, 0.20)
def brick(cr, x, y, w=70, h=32, col=BRICK):
    cr.rectangle(x - w / 2, y - h / 2, w, h); cr.set_source_rgb(*col); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(3); cr.stroke()

def money(cr, x, y, label, p, w=420, h=190, col=(0.55, 0.72, 0.50)):
    if p <= 0:
        return
    k = back_out(p)
    cr.save(); cr.translate(x, y); cr.scale(k, k); cr.rotate(-0.05)
    rounded_rect(cr, -w / 2, -h / 2, w, h, 16); cr.set_source_rgb(*col); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    rounded_rect(cr, -w / 2 + 18, -h / 2 + 18, w - 36, h - 36, 10); cr.set_source_rgba(1, 1, 1, 0.35); cr.fill()
    text(cr, label, 0, h * 0.2, h * 0.5, (0.12, 0.30, 0.14))
    cr.restore()


AT_BLUE = (0.16, 0.26, 0.55)   # school colours (blue and gold); no logos or seals
AT_GOLD = GOLDC
TILE = (0.90, 0.88, 0.80)
RED_S = (0.74, 0.16, 0.16)
def store_wall(cr, t, sign=True):
    bg(cr, (0.96, 0.92, 0.82), (0.90, 0.84, 0.72))
    cr.rectangle(0, 700, W, 380); cr.set_source_rgb(*TILE); cr.fill()
    for k in range(0, W, 120):
        cr.move_to(k, 700); cr.line_to(k, H)
    cr.set_source_rgba(0, 0, 0, 0.08); cr.set_line_width(3); cr.stroke()
    cr.rectangle(0, 690, W, 16); cr.set_source_rgb(*WOOD_DK); cr.fill()


def counter(cr, t, y=760, stools=6, x0=260, gap=270):
    for k in range(stools):
        x = x0 + k * gap
        cr.rectangle(x - 8, y + 130, 16, 190); cr.set_source_rgb(0.55, 0.55, 0.58); cr.fill()
        cr.save(); cr.translate(x, y + 125); cr.scale(1, 0.35); cr.arc(0, 0, 62, 0, 2 * math.pi); cr.restore()
        cr.set_source_rgb(*RED_S); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    cr.rectangle(0, y + 30, W, 80); cr.set_source_rgb(*WOOD); cr.fill()
    cr.rectangle(0, y, W, 44); cr.set_source_rgb(0.95, 0.94, 0.90); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()


def mug(cr, x, y, s=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.rectangle(-20, -40, 40, 40); cr.set_source_rgb(1, 1, 1); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(3); cr.stroke()
    cr.arc(24, -22, 12, -1.5, 1.5); cr.stroke(); cr.restore()





STU_SKINS = [BLACK, (0.34, 0.22, 0.15), (0.42, 0.28, 0.19), (0.26, 0.17, 0.12)]
STU_COATS = [CHAR, NAVY, (0.30, 0.22, 0.16), (0.18, 0.30, 0.26), (0.36, 0.16, 0.20)]
def student(cr, k, x, y, s, t, pose="rest", walking=False):
    skin = STU_SKINS[k % len(STU_SKINS)]
    if k % 3 == 1:
        woman(cr, x, y, s, t + k * 0.4, dress=DRESSES[k % len(DRESSES)], skin=skin, pose=pose, walking=walking,
              hair=HAIR_DK)
    else:
        man(cr, x, y, s, t + k * 0.4, suit=STU_COATS[k % len(STU_COATS)], tie=[MAROON, GOLDC, (0.9, 0.9, 0.9)][k % 3],
            skin=skin, hair=HAIR_DK, pose=pose, walking=walking)


def crowd(cr, t, n, x0, gap, y, s, start=0.0, step=0.08, pose="rest", rows=1, dy=-70, ds=0.85):
    for r in range(rows - 1, -1, -1):
        for k in range(n):
            q = prog(t, start + (k + r * n) * step, 0.4)
            if q <= 0:
                continue
            xs = x0 + k * gap + (gap / 2 if r % 2 else 0)
            student(cr, k + r * 3, xs, y + r * dy, s * (ds ** r) * back_out(q), t, pose=pose)


def campus(cr, sky=(0.84, 0.90, 0.97)):
    bg(cr, sky, (0.96, 0.93, 0.86))
    cr.rectangle(0, 860, W, 220); cr.set_source_rgb(*GRASS); cr.fill()


def office(cr):
    bg(cr, (0.93, 0.90, 0.84), (0.88, 0.83, 0.74))
    cr.rectangle(0, 860, W, 220); cr.set_source_rgb(0.55, 0.42, 0.30); cr.fill()
    cr.rectangle(120, 160, 360, 260); cr.set_source_rgb(0.80, 0.88, 0.96); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    cr.move_to(300, 160); cr.line_to(300, 420); cr.move_to(120, 290); cr.line_to(480, 290); cr.stroke()





WHITE_SKIN = (0.93, 0.80, 0.68)
ALC_PURPLE = (0.50, 0.10, 0.16)  # timeline year colour (garnet here)

def timeline(cr, t, items, y, x0=220, x1=1700, start=0.0):
    """items: list of (x_frac, year, label, t_show)."""
    pl = prog(t, start, 0.6)
    if pl <= 0:
        return
    cr.move_to(x0, y); cr.line_to(x0 + (x1 - x0) * ease(pl), y)
    cr.set_source_rgb(*INK); cr.set_line_width(10); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    for fx, year, label, ts in items:
        q = prog(t, ts, 0.4)
        if q <= 0:
            continue
        x = x0 + (x1 - x0) * fx
        cr.arc(x, y, 26 * back_out(q), 0, 2 * math.pi); cr.set_source_rgb(*GOLDC); cr.fill_preserve()
        cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
        text(cr, year, x, y - 60, 72, ALC_PURPLE, alpha=q)
        for j, line in enumerate(label.split("\n")):
            text(cr, line, x, y + 85 + j * 52, 44, TEXT, alpha=q)




# ================= EP15 PROPS AND PEOPLE
GARNET = (0.50, 0.10, 0.16)       # SC State colours (garnet and blue); no logos or seals
SCS_BLUE = (0.10, 0.24, 0.52)
NIGHT_TOP = (0.06, 0.08, 0.16)
NIGHT_BOT = (0.14, 0.15, 0.24)
KHAKI = (0.55, 0.50, 0.36)
HELMET = (0.30, 0.30, 0.30)
WHITE = (1, 1, 1)
CANDLE = (0.97, 0.95, 0.88)
FLAME = (1.0, 0.70, 0.20)
HAMMOND_SKIN = (0.30, 0.20, 0.14)
SMITH_SKIN = (0.38, 0.25, 0.17)
MIDDLETON_SKIN = (0.26, 0.17, 0.12)
SELLERS_SKIN = (0.34, 0.22, 0.15)


def night(cr, grass=True):
    bg(cr, NIGHT_TOP, NIGHT_BOT)
    rnd = random.Random(7)
    for _ in range(40):
        x, y = rnd.uniform(0, W), rnd.uniform(0, 520)
        cr.arc(x, y, rnd.uniform(1.5, 3.2), 0, 2 * math.pi); cr.set_source_rgba(1, 1, 1, 0.55); cr.fill()
    if grass:
        cr.rectangle(0, 860, W, 220); cr.set_source_rgb(0.12, 0.20, 0.14); cr.fill()


def patrolman(cr, k, x, y, s, t, pose="rest"):
    """1968 state highway patrolman: khaki uniform, helmet (no weapon drawn, no mouth)."""
    if s <= 0.01:
        return
    man(cr, x, y, s, t + k * 0.5, suit=KHAKI, tie=(0.20, 0.20, 0.20), skin=WHITE_SKIN, hair=HAIR_DK, pose=pose)
    hy = head_y(y, s, t + k * 0.5)
    cr.save(); cr.translate(x, hy); cr.scale(s, s)
    cr.arc(0, -8, 54, math.pi, 2 * math.pi); cr.close_path(); cr.set_source_rgb(*HELMET); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    cr.rectangle(-66, -12, 132, 12); cr.set_source_rgb(*HELMET); cr.fill()
    cr.restore()


def patrol_line(cr, t, n, x0, gap, y, s, start=0.0, step=0.06):
    for k in range(n):
        q = prog(t, start + k * step, 0.4)
        if q > 0:
            patrolman(cr, k, x0 + k * gap, y, s * back_out(q), t)


def flashes(cr, t, start, x0, x1, y, dur=1.6):
    """Abstract gunfire: brief white streaks and a screen flash. No wounds shown."""
    if t < start or t > start + dur:
        return
    rnd = random.Random(int((t - start) * 12))
    for _ in range(7):
        x = rnd.uniform(x0, x1); yy = y + rnd.uniform(-60, 60)
        cr.move_to(x, yy); cr.line_to(x - rnd.uniform(220, 420), yy + rnd.uniform(-20, 20))
        cr.set_source_rgba(1, 0.95, 0.75, 0.85); cr.set_line_width(5); cr.stroke()
    k = 1 - (t - start) / dur
    cr.set_source_rgba(1, 1, 1, 0.22 * k * (0.5 + 0.5 * math.sin((t - start) * 40))); cr.paint()


def bonfire(cr, x, y, s, t, alpha=1.0):
    if alpha <= 0:
        return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.save(); cr.scale(1, 0.3); cr.arc(0, 0, 420, 0, 2 * math.pi); cr.restore()
    g = cairo.RadialGradient(0, -120, 20, 0, -120, 520)
    g.add_color_stop_rgba(0, 1, 0.75, 0.3, 0.45 * alpha); g.add_color_stop_rgba(1, 1, 0.6, 0.2, 0)
    cr.set_source(g); cr.paint()
    for ang in (-0.35, 0.35):
        cr.save(); cr.rotate(ang); cr.rectangle(-150, -22, 300, 44); cr.restore()
        cr.set_source_rgba(*WOOD_DK, alpha); cr.fill()
    for j, col in enumerate(((1.0, 0.45, 0.10), (1.0, 0.70, 0.20), (1.0, 0.92, 0.55))):
        f = 1 + 0.08 * math.sin(t * 9 + j)
        hh = (230 - j * 60) * f; ww = 120 - j * 30
        cr.move_to(-ww, -10); cr.curve_to(-ww, -hh * 0.5, -20, -hh * 0.7, 0, -hh)
        cr.curve_to(20, -hh * 0.7, ww, -hh * 0.5, ww, -10); cr.close_path()
        cr.set_source_rgba(*col, alpha); cr.fill()
    cr.restore()


def candle(cr, x, y, s, t, p=1.0):
    if p <= 0:
        return
    k = back_out(p)
    cr.save(); cr.translate(x, y); cr.scale(s * k, s * k)
    g = cairo.RadialGradient(0, -170, 5, 0, -170, 120)
    g.add_color_stop_rgba(0, 1, 0.8, 0.4, 0.5); g.add_color_stop_rgba(1, 1, 0.8, 0.4, 0)
    cr.set_source(g); cr.arc(0, -170, 120, 0, 2 * math.pi); cr.fill()
    rounded_rect(cr, -26, -130, 52, 130, 8); cr.set_source_rgb(*CANDLE); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(3); cr.stroke()
    f = 1 + 0.1 * math.sin(t * 11)
    cr.move_to(0, -132); cr.curve_to(-16, -150, -6, -175 * f, 0, -190 * f); cr.curve_to(6, -175 * f, 16, -150, 0, -132)
    cr.set_source_rgb(*FLAME); cr.fill()
    cr.restore()



# ================= EP16 PROPS AND PEOPLE
H_BLUE = (0.10, 0.25, 0.52)     # Hampton colours (blue and white); no logos or seals
LEAF = (0.27, 0.45, 0.25)
LEAF_LT = (0.38, 0.56, 0.32)
LEAF_DK = (0.20, 0.34, 0.20)
BARK = (0.40, 0.29, 0.20)
WATER = (0.10, 0.16, 0.30)
STONE = (0.62, 0.60, 0.56)
UNION = (0.15, 0.20, 0.40)
PEAKE_SKIN = (0.55, 0.38, 0.26)
PEAKE_DRESS = (0.24, 0.20, 0.30)
DAY_SKY = (0.80, 0.90, 0.98)


def oak(cr, x, y, s=1.0, t=0.0, p=1.0, dark=False):
    """Wide Southern live oak: short thick trunk, long low limbs, broad flat crown."""
    if p <= 0:
        return
    k = back_out(p)
    cr.save(); cr.translate(x, y); cr.scale(s * k, s * k)
    sw = math.sin(t * 0.9) * 4
    bark = tuple(c * (0.55 if dark else 1) for c in BARK)
    cr.move_to(-70, 0); cr.curve_to(-60, -120, -50, -200, -40, -260); cr.line_to(40, -260)
    cr.curve_to(50, -200, 60, -120, 70, 0); cr.close_path()
    cr.set_source_rgb(*bark); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    for dx, ex, ey in ((-1, -560, -330), (1, 560, -330), (-1, -330, -420), (1, 330, -430)):
        cr.move_to(0, -240); cr.curve_to(dx * 120, -300, ex * 0.6, ey + 20, ex, ey + sw)
        cr.set_source_rgb(*INK); cr.set_line_width(40); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
        cr.move_to(0, -240); cr.curve_to(dx * 120, -300, ex * 0.6, ey + 20, ex, ey + sw)
        cr.set_source_rgb(*bark); cr.set_line_width(30); cr.stroke()
    blobs = [(-600, -380, 120), (-470, -450, 150), (-300, -500, 170), (-110, -540, 180), (110, -540, 180),
             (300, -500, 170), (470, -450, 150), (600, -380, 120), (-380, -360, 120), (0, -430, 160), (380, -360, 120)]
    for cols, off in (((LEAF_DK,), 14), ((LEAF,), 0)):
        for bx, by, r in blobs:
            col = tuple(c * (0.5 if dark else 1) for c in cols[0])
            cr.arc(bx, by - off + sw * 0.5, r, 0, 2 * math.pi); cr.set_source_rgb(*col); cr.fill()
    for bx, by, r in blobs[::2]:
        col = tuple(c * (0.5 if dark else 1) for c in LEAF_LT)
        cr.arc(bx - r * 0.25, by - r * 0.35 + sw * 0.5, r * 0.45, 0, 2 * math.pi); cr.set_source_rgb(*col); cr.fill()
    cr.restore()


def day_ground(cr, sky=DAY_SKY, grass=GRASS):
    bg(cr, sky, (0.96, 0.93, 0.86))
    cr.rectangle(0, 900, W, 180); cr.set_source_rgb(*grass); cr.fill()
    cr.move_to(0, 900); cr.line_to(W, 900); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()


def peake(cr, x, y, s, t, **kw):
    """Mary Peake: stylized woman in a long dark dress with white collar and hair bun (no mouth)."""
    woman(cr, x, y, s, t, dress=PEAKE_DRESS, skin=PEAKE_SKIN, hair=HAIR_DK, **kw)


def butler(cr, x, y, s, t, **kw):
    """Gen. Benjamin Butler: stylized white man in a Union blue coat, mustache, gold shoulder boards (no mouth)."""
    if s <= 0.01:
        return
    man(cr, x, y, s, t, suit=UNION, tie=UNION, skin=WHITE_SKIN, hair=(0.35, 0.28, 0.22), **kw)
    hy = head_y(y, s, t)
    mustache(cr, x, hy, s, col=(0.35, 0.28, 0.22))
    for dx in (-50, 50):
        cr.save(); cr.translate(x, hy); cr.scale(s, s)
        rounded_rect(cr, dx - 22, 58, 44, 14, 4); cr.set_source_rgb(*GOLDC); cr.fill(); cr.restore()


def armstrong(cr, x, y, s, t, **kw):
    """Samuel Chapman Armstrong: stylized white man in a dark coat (no mouth)."""
    man(cr, x, y, s, t, suit=(0.18, 0.18, 0.22), tie=H_BLUE, skin=WHITE_SKIN, hair=(0.55, 0.42, 0.28), **kw)


def washington(cr, x, y, s, t, cap=0.0, **kw):
    """Booker T. Washington as a young graduate: dark suit, short hair (no mouth)."""
    if s <= 0.01:
        return
    man(cr, x, y, s, t, suit=(0.16, 0.16, 0.20), tie=H_BLUE, skin=(0.40, 0.27, 0.18), hair=HAIR_DK, **kw)
    if cap > 0:
        cr.save(); cr.translate(0, -(1 - ease(cap)) * 120)
        grad_cap(cr, x, head_y(y, s, t), s)
        cr.restore()


SKINS = [BLACK, (0.34, 0.22, 0.15), (0.42, 0.28, 0.19), (0.26, 0.17, 0.12), (0.50, 0.34, 0.22)]
CLOTHES = [(0.45, 0.36, 0.26), (0.30, 0.30, 0.34), (0.50, 0.30, 0.24), (0.28, 0.36, 0.30), (0.36, 0.30, 0.40)]


def freedperson(cr, k, x, y, s, t, pose="rest", walking=False):
    skin = SKINS[k % len(SKINS)]
    if k % 2 == 1:
        woman(cr, x, y, s, t + k * 0.4, dress=CLOTHES[k % len(CLOTHES)], skin=skin, hair=HAIR_DK, pose=pose,
              walking=walking)
    else:
        man(cr, x, y, s, t + k * 0.4, suit=CLOTHES[k % len(CLOTHES)], tie=(0.85, 0.82, 0.74), skin=skin,
            hair=HAIR_DK, pose=pose, walking=walking)


def child(cr, k, x, y, s, t):
    kid(cr, x, y, s, dress=CLOTHES[k % len(CLOTHES)], girl=(k % 2 == 0), t=t + k * 0.3)


def slate(cr, x, y, s=1.0, label="A B C"):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    rounded_rect(cr, -110, -75, 220, 150, 10); cr.set_source_rgb(*WOOD); cr.fill()
    rounded_rect(cr, -95, -60, 190, 120, 6); cr.set_source_rgb(0.18, 0.22, 0.20); cr.fill()
    text(cr, label, 0, 16, 44, (0.95, 0.95, 0.92), font="Poppins")
    cr.restore()


def book(cr, x, y, s=1.0, rot=0.0):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    for side in (-1, 1):
        cr.move_to(0, -50); cr.curve_to(side * 40, -64, side * 90, -60, side * 110, -50)
        cr.line_to(side * 110, 50); cr.curve_to(side * 90, 40, side * 40, 36, 0, 50); cr.close_path()
        cr.set_source_rgb(0.98, 0.96, 0.88); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
        for j in range(4):
            cr.move_to(side * 22, -30 + j * 18); cr.line_to(side * 92, -30 + j * 18)
        cr.set_source_rgba(0, 0, 0, 0.35); cr.set_line_width(3); cr.stroke()
    cr.restore()


def scroll(cr, x, y, s=1.0, p=1.0):
    if p <= 0:
        return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    h = 240 * ease(p)
    cr.rectangle(-130, -h / 2, 260, h); cr.set_source_rgb(*PAPER); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    for j in range(int(6 * ease(p))):
        cr.move_to(-95, -h / 2 + 40 + j * 30); cr.line_to(95, -h / 2 + 40 + j * 30)
    cr.set_source_rgba(0, 0, 0, 0.35); cr.set_line_width(4); cr.stroke()
    for yy in (-h / 2, h / 2):
        rounded_rect(cr, -145, yy - 14, 290, 28, 12); cr.set_source_rgb(*WOOD); cr.fill_preserve()
        cr.set_source_rgb(*INK); cr.set_line_width(3); cr.stroke()
    cr.restore()


def fort(cr, x, y, s=1.0, flag=True, t=0.0):
    """Generic stone fort wall with a U.S. flag (1861)."""
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.move_to(-420, 0); cr.line_to(-380, -230); cr.line_to(380, -230); cr.line_to(420, 0); cr.close_path()
    cr.set_source_rgb(*STONE); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    for k in range(-380, 381, 76):
        cr.rectangle(k - 22, -268, 44, 40); cr.set_source_rgb(*STONE); cr.fill_preserve()
        cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    for j in range(1, 4):
        cr.move_to(-400 + j * 5, -j * 58); cr.line_to(400 - j * 5, -j * 58)
    cr.set_source_rgba(0, 0, 0, 0.2); cr.set_line_width(3); cr.stroke()
    rounded_rect(cr, -60, -130, 120, 130, 50); cr.set_source_rgb(0.25, 0.20, 0.16); cr.fill()
    if flag:
        cr.rectangle(-4, -520, 8, 260); cr.set_source_rgb(*INK); cr.fill()
        wv = math.sin(t * 3) * 6
        fw, fh = 210, 130
        for r in range(7):
            cr.rectangle(4, -520 + r * fh / 7 + wv * (r % 2) * 0.2, fw, fh / 7)
            cr.set_source_rgb(*((0.75, 0.14, 0.16) if r % 2 == 0 else (1, 1, 1))); cr.fill()
        cr.rectangle(4, -520, fw * 0.42, fh * 4 / 7); cr.set_source_rgb(*UNION); cr.fill()
        cr.rectangle(4, -520, fw, fh); cr.set_source_rgb(*INK); cr.set_line_width(3); cr.stroke()
    cr.restore()


def boat(cr, x, y, s, t):
    """Small rowboat with three stylized men rowing (no mouths)."""
    cr.save(); cr.translate(x, y + math.sin(t * 2.4) * 6); cr.scale(s, s)
    for j, dx in enumerate((-150, 0, 150)):
        man(cr, dx, 0, 0.55, t + j * 0.7, suit=CLOTHES[j], tie=CLOTHES[j], skin=SKINS[j + 1], hair=HAIR_DK,
            pose="hold")
        ang = math.sin(t * 3 + j * 0.3) * 0.35
        cr.save(); cr.translate(dx + 50, -150); cr.rotate(0.9 + ang)
        cr.move_to(0, 0); cr.line_to(0, 230); cr.set_source_rgb(*WOOD_DK); cr.set_line_width(10); cr.stroke()
        cr.restore()
    cr.move_to(-300, -60); cr.line_to(300, -60); cr.curve_to(270, 40, 200, 60, 150, 60); cr.line_to(-150, 60)
    cr.curve_to(-220, 60, -280, 30, -300, -60); cr.close_path()
    cr.set_source_rgb(*WOOD); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    cr.restore()


def waves(cr, y, t, col=(0.22, 0.30, 0.48)):
    cr.rectangle(0, y, W, H - y); cr.set_source_rgb(*WATER); cr.fill()
    for r in range(4):
        yy = y + 30 + r * 50
        cr.move_to(0, yy)
        for xx in range(0, W + 40, 40):
            cr.line_to(xx, yy + math.sin(xx * 0.02 + t * 2 + r) * 8)
        cr.set_source_rgb(*col); cr.set_line_width(4); cr.stroke()


def moon(cr, x, y, r=60):
    cr.arc(x, y, r, 0, 2 * math.pi); cr.set_source_rgb(0.98, 0.95, 0.80); cr.fill()


def sun(cr, x, y, r=70, t=0.0):
    for k in range(12):
        a = k * math.pi / 6 + t * 0.3
        cr.move_to(x + math.cos(a) * (r + 15), y + math.sin(a) * (r + 15))
        cr.line_to(x + math.cos(a) * (r + 45), y + math.sin(a) * (r + 45))
    cr.set_source_rgb(*GOLDC); cr.set_line_width(8); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    cr.arc(x, y, r, 0, 2 * math.pi); cr.set_source_rgb(1.0, 0.82, 0.30); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()


def gravestone(cr, x, y, s, p, lines):
    if p <= 0:
        return
    k = back_out(p)
    cr.save(); cr.translate(x, y); cr.scale(s * k, s * k)
    cr.move_to(-300, 0); cr.line_to(-300, -420); cr.curve_to(-300, -560, 300, -560, 300, -420); cr.line_to(300, 0)
    cr.close_path(); cr.set_source_rgb(0.80, 0.79, 0.76); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(7); cr.stroke()
    for j, (ln, sz, col) in enumerate(lines):
        text(cr, ln, 0, -400 + j * 72, sz, col)
    cr.restore()


def school_bldg(cr, x, y, s, p):
    if p <= 0:
        return
    k = back_out(p)
    cr.save(); cr.translate(x, y); cr.scale(s * k, s * k)
    cr.rectangle(-300, -320, 600, 320); cr.set_source_rgb(*BRICK); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    cr.move_to(-340, -320); cr.line_to(0, -470); cr.line_to(340, -320); cr.close_path()
    cr.set_source_rgb(0.30, 0.28, 0.30); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    cr.rectangle(-30, -560, 60, 110); cr.set_source_rgb(0.95, 0.94, 0.90); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    for wx in (-210, -110, 110, 210):
        for wy in (-270, -150):
            cr.rectangle(wx - 30, wy, 60, 80); cr.set_source_rgb(0.85, 0.92, 0.98); cr.fill_preserve()
            cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    rounded_rect(cr, -45, -140, 90, 140, 40); cr.set_source_rgb(*WOOD_DK); cr.fill()
    cr.restore()




# ================= EP17 PEOPLE AND PROPS
HU_BLUE = (0.05, 0.20, 0.45)     # Howard colours (blue, red, white); no logos or seals
HU_RED = (0.76, 0.12, 0.18)
HAIR_LT = (0.55, 0.40, 0.25)
HAIR_BLOND = (0.78, 0.62, 0.35)
GIRL_DRESSES = [(0.42, 0.30, 0.46), (0.25, 0.38, 0.52), (0.55, 0.30, 0.28), (0.30, 0.42, 0.34)]


def white_girl(cr, k, x, y, s, t, walking=False, pose="rest"):
    woman(cr, x, y, s, t + k * 0.5, dress=GIRL_DRESSES[k % 4], skin=WHITE_SKIN,
          hair=[HAIR_LT, HAIR_BLOND, HAIR_DK, HAIR_LT][k % 4], walking=walking, pose=pose)


def founder(cr, k, x, y, s, t, pose="rest"):
    """Church members of 1866: stylized men in dark frock coats (no mouth)."""
    man(cr, x, y, s, t + k * 0.6, suit=[CHAR, NAVY, (0.18, 0.18, 0.22), (0.30, 0.22, 0.16)][k % 4], tie=(0.9, 0.9, 0.9),
        skin=WHITE_SKIN, hair=[GRAY, HAIR_LT, HAIR_DK, GRAY][k % 4], whiskers=(k % 2 == 0), pose=pose)


def a_johnson(cr, x, y, s, t, **kw):
    """President Andrew Johnson: stylized white man, black coat, clean-shaven, grey hair (no mouth)."""
    man(cr, x, y, s, t, suit=(0.12, 0.12, 0.14), tie=(0.12, 0.12, 0.14), skin=WHITE_SKIN, hair=(0.45, 0.42, 0.40), **kw)


def oo_howard(cr, x, y, s, t, **kw):
    """Gen. Oliver Otis Howard: Union blue, full beard, empty right sleeve pinned up (no mouth)."""
    if s <= 0.01:
        return
    NO_ARM.add(0)
    man(cr, x, y, s, t, suit=UNION, tie=UNION, skin=WHITE_SKIN, hair=(0.40, 0.30, 0.22), beard=(0.40, 0.30, 0.22), **kw)
    NO_ARM.discard(0)
    bob = math.sin(t * 2.0) * 2
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    # empty sleeve folded and pinned at the chest
    cr.move_to(-50, -318 + bob); cr.curve_to(-78, -300, -74, -262, -40, -258 + bob)
    cr.set_source_rgb(*INK); cr.set_line_width(30); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    cr.move_to(-50, -318 + bob); cr.curve_to(-78, -300, -74, -262, -40, -258 + bob)
    cr.set_source_rgb(*UNION); cr.set_line_width(22); cr.stroke()
    cr.arc(-38, -258 + bob, 5, 0, 2 * math.pi); cr.set_source_rgb(*GOLDC); cr.fill()
    for dx in (-50, 50):
        rounded_rect(cr, dx - 22, -330 + bob, 44, 14, 4); cr.set_source_rgb(*GOLDC); cr.fill()
    cr.restore()


def m_johnson(cr, x, y, s, t, **kw):
    """Mordecai Wyatt Johnson: dark suit, glasses, short dark hair (no mouth)."""
    if s <= 0.01:
        return
    man(cr, x, y, s, t, suit=(0.14, 0.14, 0.18), tie=HU_RED, skin=(0.36, 0.24, 0.16), hair=HAIR_DK, **kw)
    glasses(cr, x, head_y(y, s, t), s)


def marshall(cr, x, y, s, t, cap=0.0, **kw):
    """Thurgood Marshall as a young law graduate: suit, thin mustache (no mouth, no lips)."""
    if s <= 0.01:
        return
    man(cr, x, y, s, t, suit=(0.20, 0.22, 0.28), tie=HU_BLUE, skin=(0.62, 0.45, 0.32), hair=HAIR_DK, **kw)
    hy = head_y(y, s, t)
    mustache(cr, x, hy, s)
    if cap > 0:
        cr.save(); cr.translate(0, -(1 - ease(cap)) * 120)
        grad_cap(cr, x, hy, s)
        cr.restore()


def houston(cr, x, y, s, t, **kw):
    """Charles Hamilton Houston: grey suit, round glasses, thin mustache (no mouth, no lips)."""
    if s <= 0.01:
        return
    man(cr, x, y, s, t, suit=(0.34, 0.34, 0.38), tie=HU_RED, skin=(0.48, 0.33, 0.22), hair=HAIR_DK, **kw)
    hy = head_y(y, s, t)
    glasses(cr, x, hy, s)
    mustache(cr, x, hy, s, w=20)


def church(cr, x, y, s=1.0, p=1.0):
    if p <= 0:
        return
    k = back_out(p)
    cr.save(); cr.translate(x, y); cr.scale(s * k, s * k)
    cr.rectangle(-260, -330, 520, 330); cr.set_source_rgb(0.92, 0.90, 0.84); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    cr.move_to(-290, -330); cr.line_to(0, -470); cr.line_to(290, -330); cr.close_path()
    cr.set_source_rgb(0.36, 0.30, 0.30); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    cr.rectangle(-60, -620, 120, 200); cr.set_source_rgb(0.92, 0.90, 0.84); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    cr.move_to(-75, -620); cr.line_to(0, -760); cr.line_to(75, -620); cr.close_path()
    cr.set_source_rgb(0.36, 0.30, 0.30); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    cr.move_to(0, -760); cr.line_to(0, -830); cr.move_to(-25, -805); cr.line_to(25, -805)
    cr.set_line_width(8); cr.stroke()
    for wx in (-170, 170):
        rounded_rect(cr, wx - 40, -270, 80, 150, 38); cr.set_source_rgb(0.80, 0.88, 0.96); cr.fill_preserve()
        cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    rounded_rect(cr, -55, -190, 110, 190, 50); cr.set_source_rgb(*WOOD_DK); cr.fill()
    cr.restore()


def table(cr, x, y, w=900):
    cr.rectangle(x - w / 2, y, w, 40); cr.set_source_rgb(*WOOD); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    for dx in (-w / 2 + 40, w / 2 - 60):
        cr.rectangle(x + dx, y + 40, 20, 150); cr.set_source_rgb(*WOOD_DK); cr.fill()


def courthouse(cr, x, y, s=1.0, p=1.0):
    """Generic columned court building (no specific landmark)."""
    if p <= 0:
        return
    k = back_out(p)
    cr.save(); cr.translate(x, y); cr.scale(s * k, s * k)
    c = (0.95, 0.94, 0.90)
    cr.rectangle(-380, -60, 760, 60); cr.set_source_rgb(*c); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    for j in range(8):
        cx = -320 + j * 91
        cr.rectangle(cx - 22, -360, 44, 300); cr.set_source_rgb(*c); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    cr.rectangle(-360, -400, 720, 40); cr.set_source_rgb(*c); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    cr.move_to(-380, -400); cr.line_to(0, -540); cr.line_to(380, -400); cr.close_path()
    cr.set_source_rgb(*c); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    cr.restore()


def pen(cr, x, y, s=1.0):
    cr.save(); cr.translate(x, y); cr.rotate(0.6); cr.scale(s, s)
    cr.move_to(0, 0); cr.line_to(-10, -120); cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    cr.move_to(-10, -120); cr.curve_to(-60, -170, -40, -230, -14, -250); cr.curve_to(0, -200, 6, -150, -10, -120)
    cr.set_source_rgb(0.97, 0.97, 0.95); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(3); cr.stroke()
    cr.restore()



LAMP = (1.0, 0.85, 0.45)
SPEL_BLUE = (0.16, 0.30, 0.56)
def church_basement(cr, x, gy, s=1.0, lamp=1.0, t=0.0):
    """Cutaway: church above the ground line gy, basement room below it (x = centre)."""
    bg(cr, (0.86, 0.91, 0.97), (0.95, 0.93, 0.88))
    church(cr, x, gy, 0.62 * s)
    cr.rectangle(0, gy, W, H - gy); cr.set_source_rgb(0.56, 0.44, 0.32); cr.fill()
    w = 1000 * s; h = H - gy - 10
    rounded_rect(cr, x - w / 2, gy + 20, w, h - 30, 18); cr.set_source_rgb(0.80, 0.70, 0.56); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    cr.move_to(0, gy); cr.line_to(W, gy); cr.set_line_width(5); cr.stroke()
    if lamp > 0:
        g = cairo.RadialGradient(x, gy + 70, 10, x, gy + 70, 420)
        fl = 0.9 + 0.1 * math.sin(t * 7)
        g.add_color_stop_rgba(0, *LAMP, 0.55 * lamp * fl); g.add_color_stop_rgba(1, *LAMP, 0)
        cr.set_source(g); rounded_rect(cr, x - w / 2, gy + 20, w, h - 30, 18); cr.fill()
        cr.arc(x, gy + 70, 16, 0, 2 * math.pi); cr.set_source_rgb(*LAMP); cr.fill()
    # stairs on the left
    for k in range(6):
        cr.rectangle(x - w / 2 + 10 + k * 26, gy + 30 + k * 55, 120 - k * 18, 14)
        cr.set_source_rgb(*WOOD_DK); cr.fill()


def blackboard(cr, x, y, w=300, h=170, txt=None):
    rounded_rect(cr, x - w / 2, y - h / 2, w, h, 8); cr.set_source_rgb(0.16, 0.26, 0.20); cr.fill_preserve()
    cr.set_source_rgb(*WOOD_DK); cr.set_line_width(10); cr.stroke()
    if txt:
        text(cr, txt, x, y + 18, 54, (0.95, 0.95, 0.90), bold=False)


def college_hall(cr, x, y, s=1.0, p=1.0):
    """Generic brick college hall with a cupola (no seal, no logo)."""
    if p <= 0:
        return
    cr.save(); cr.translate(x, y); cr.scale(s * back_out(p), s * back_out(p))
    cr.rectangle(-380, -340, 760, 340); cr.set_source_rgb(0.72, 0.36, 0.28); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    cr.move_to(-410, -340); cr.line_to(0, -470); cr.line_to(410, -340); cr.close_path()
    cr.set_source_rgb(0.30, 0.28, 0.30); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    cr.rectangle(-50, -560, 100, 110); cr.set_source_rgb(0.97, 0.96, 0.92); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    cr.move_to(-66, -560); cr.line_to(0, -620); cr.line_to(66, -560); cr.close_path()
    cr.set_source_rgb(*SPEL_BLUE); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    for r in range(2):
        for c in range(6):
            if r == 1 and c in (2, 3):
                continue
            wx = -320 + c * 128; wy = -300 + r * 140
            cr.rectangle(wx - 28, wy, 56, 84); cr.set_source_rgb(0.98, 0.90, 0.66); cr.fill_preserve()
            cr.set_source_rgb(*INK); cr.set_line_width(3); cr.stroke()
    cr.rectangle(-60, -150, 120, 150); cr.set_source_rgb(*WOOD_DK); cr.fill()
    for cx in (-110, -60, 60, 110):
        cr.rectangle(cx - 9, -170, 18, 170); cr.set_source_rgb(0.97, 0.96, 0.92); cr.fill()
    cr.restore()


def lawn(cr, sky=(0.86, 0.92, 0.98)):
    bg(cr, sky, (0.96, 0.93, 0.86))
    cr.rectangle(0, 880, W, 200); cr.set_source_rgb(*GRASS); cr.fill()
    cr.move_to(0, 880); cr.line_to(W, 880); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()




# ================= EP18 PEOPLE AND PROPS (no logos or seals; school names as text only)
MH_MAROON = (0.47, 0.09, 0.15)    # Morehouse colours (maroon and white)
WJW_SKIN = (0.62, 0.45, 0.32)
COULTER_SKIN = (0.28, 0.18, 0.12)
HOPE_SKIN = (0.86, 0.72, 0.58)
MLK_SKIN = (0.36, 0.24, 0.16)
MEN_SKINS = [BLACK, (0.34, 0.22, 0.15), (0.42, 0.28, 0.19), (0.26, 0.17, 0.12), (0.50, 0.34, 0.22)]
MEN_COATS = [CHAR, NAVY, (0.30, 0.22, 0.16), (0.18, 0.30, 0.26), (0.36, 0.16, 0.20)]


def man_k(cr, k, x, y, s, t, pose="rest", walking=False):
    """Generic Black man (student), varied skin and coat; no mouth."""
    man(cr, x, y, s, t + k * 0.37, suit=MEN_COATS[k % 5], tie=[MAROON, GOLDC, (0.9, 0.9, 0.9)][k % 3],
        skin=MEN_SKINS[(k * 2) % 5], hair=HAIR_DK, pose=pose, walking=walking)


def woman_k(cr, k, x, y, s, t, pose="rest"):
    woman(cr, x, y, s, t + k * 0.41, dress=DRESSES[k % len(DRESSES)], skin=MEN_SKINS[(k * 3 + 1) % 5], pose=pose,
          hair=HAIR_DK)


def wj_white(cr, x, y, s, t, **kw):
    man(cr, x, y, s, t, suit=BLACK if False else (0.14, 0.14, 0.16), tie=(0.95, 0.95, 0.95), skin=WJW_SKIN,
        hair=HAIR_DK, **kw)
    mustache(cr, x, head_y(y, s, t), s, w=26)


def coulter(cr, x, y, s, t, **kw):
    man(cr, x, y, s, t + 0.6, suit=(0.32, 0.26, 0.20), tie=GOLDC, skin=COULTER_SKIN, hair=GRAY, **kw)


def j_robert(cr, x, y, s, t, **kw):
    man(cr, x, y, s, t + 0.3, suit=(0.16, 0.16, 0.18), tie=(0.95, 0.95, 0.95), skin=SKIN_LT, hair=GRAY,
        beard=(0.88, 0.88, 0.86), **kw)


def j_hope(cr, x, y, s, t, **kw):
    man(cr, x, y, s, t + 0.2, suit=NAVY, tie=MH_MAROON, skin=HOPE_SKIN, hair=HAIR_DK, **kw)
    mustache(cr, x, head_y(y, s, t + 0.2), s, w=24)


def h_morehouse(cr, x, y, s, t, **kw):
    man(cr, x, y, s, t + 0.9, suit=CHAR, tie=(0.95, 0.95, 0.95), skin=SKIN_LT, hair=(0.55, 0.50, 0.45),
        whiskers=True, **kw)


def mlk(cr, x, y, s, t, cap=0.0, **kw):
    man(cr, x, y, s, t + 0.5, suit=BLACK, tie=MH_MAROON, skin=MLK_SKIN, hair=HAIR_DK, **kw)
    hy = head_y(y, s, t + 0.5)
    mustache(cr, x, hy, s, w=22)
    if cap > 0:
        grad_cap(cr, x, hy - (1 - ease(cap)) * 200 * s, s)


def basement_men(cr, t, start, n=5, x0=600, gap=180, y=1050, s=0.55, walking=False, drift=0.0):
    for k in range(n):
        q = prog(t, start + k * 0.12, 0.4)
        if q > 0:
            man_k(cr, k, x0 + k * gap + drift, y, s * back_out(q), t, walking=walking)


def map_ga(cr, t, p_line):
    """Simple Georgia outline with two dots: Augusta (east) and Atlanta (west)."""
    bg(cr, (0.90, 0.93, 0.96), (0.84, 0.88, 0.92))
    pts = [(620, 120), (1120, 120), (1180, 220), (1330, 520), (1420, 640), (1380, 980), (760, 1000), (700, 760), (640, 420)]
    cr.move_to(*pts[0])
    for p in pts[1:]:
        cr.line_to(*p)
    cr.close_path(); cr.set_source_rgb(0.86, 0.80, 0.66); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    text(cr, "GEORGIA", 1000, 880, 60, (0.45, 0.38, 0.28))
    for (x, y, lbl) in ((1230, 420, "AUGUSTA"), (800, 370, "ATLANTA")):
        cr.arc(x, y, 22, 0, 2 * math.pi); cr.set_source_rgb(*MH_MAROON); cr.fill()
        text(cr, lbl, x, y - 40, 46, TEXT, outline=WHITE)
    arrow(cr, 1200, 430, 835, 380, p_line, col=MH_MAROON)




# ================= EP24 PEOPLE AND PROPS
QUARLES_SKIN = (0.30, 0.20, 0.14)
HAIR_BR = (0.42, 0.30, 0.20)
FB_BLUE = (0.18, 0.28, 0.50)      # Friendship accent colour (neutral blue)
AU_RED = (0.66, 0.12, 0.16)       # Clark Atlanta colours (red, black, gray); no seal
BOX_RED = (0.58, 0.24, 0.18)
RAIL = (0.40, 0.36, 0.34)


def quarles(cr, x, y, s=1.0, t=0.0, pose="rest", pose_to=None, pose_t=0.0, walking=False):
    """Rev. Frank Quarles: stylized pastor, black suit, white tie band, gray hair, glasses (no mouth)."""
    if s <= 0.01:
        return
    man(cr, x, y, s, t, suit=(0.12, 0.12, 0.14), tie=(0.95, 0.95, 0.95), skin=QUARLES_SKIN, hair=GRAY, pose=pose,
        pose_to=pose_to, pose_t=pose_t, walking=walking)
    hy = head_y(y, s, t) if not walking else y + (-385 - abs(math.sin(t * 8)) * 5) * s
    glasses(cr, x, hy, s)


def packard(cr, x, y, s=1.0, t=0.0, pose="rest"):
    """Sophia Packard: stylized older woman, dark dress, gray hair (no mouth)."""
    woman(cr, x, y, s, t, dress=(0.20, 0.20, 0.26), skin=SKIN_LT, hair=GRAY, pose=pose)


def giles(cr, x, y, s=1.0, t=0.0, pose="rest"):
    """Harriet Giles: stylized woman, plum dress, brown hair (no mouth)."""
    woman(cr, x, y, s, t + 1.3, dress=(0.34, 0.20, 0.30), skin=SKIN_LT, hair=HAIR_BR, pose=pose)


def rails(cr, y, x0=0, x1=None):
    x1 = W if x1 is None else x1
    for k in range(int(x0), int(x1), 70):
        cr.rectangle(k, y - 6, 34, 22); cr.set_source_rgb(*WOOD_DK); cr.fill()
    cr.rectangle(x0, y - 12, x1 - x0, 10); cr.set_source_rgb(*RAIL); cr.fill()


def boxcar(cr, x, y, s=1.0, p=1.0, door=0.0, t=0.0, roll=0.0):
    """Wooden railroad boxcar standing on the rail at y (x = centre). door 0..1 slides the door open."""
    if p <= 0:
        return
    k = back_out(p)
    cr.save(); cr.translate(x, y); cr.scale(s * k, s * k)
    for wx in (-300, -200, 200, 300):
        cr.arc(wx, -40, 38, 0, 2 * math.pi); cr.set_source_rgb(0.20, 0.20, 0.22); cr.fill_preserve()
        cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
        a = roll * 6
        cr.move_to(wx, -40); cr.line_to(wx + 30 * math.cos(a), -40 + 30 * math.sin(a))
        cr.set_source_rgb(0.6, 0.6, 0.6); cr.set_line_width(4); cr.stroke()
    cr.rectangle(-380, -90, 760, 24); cr.set_source_rgb(0.22, 0.20, 0.20); cr.fill()
    cr.rectangle(-370, -400, 740, 312); cr.set_source_rgb(*BOX_RED); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    for j in range(1, 12):
        cr.move_to(-370 + j * 62, -400); cr.line_to(-370 + j * 62, -88)
    cr.set_source_rgba(0, 0, 0, 0.18); cr.set_line_width(3); cr.stroke()
    cr.move_to(-390, -400); cr.curve_to(-200, -440, 200, -440, 390, -400); cr.close_path()
    cr.set_source_rgb(0.30, 0.22, 0.18); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    # doorway (dark interior, lamp glow) and sliding door
    cr.rectangle(-110, -360, 220, 272); cr.set_source_rgb(0.98, 0.86, 0.55) if door > 0.05 else cr.set_source_rgb(*BOX_RED)
    cr.fill()
    dx = ease(clamp(door)) * 230
    cr.rectangle(-110 + dx, -370, 220, 290); cr.set_source_rgb(0.50, 0.20, 0.15); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    cr.move_to(-110 + dx, -370); cr.line_to(110 + dx, -80); cr.move_to(110 + dx, -370); cr.line_to(-110 + dx, -80)
    cr.set_source_rgba(0, 0, 0, 0.25); cr.set_line_width(5); cr.stroke()
    cr.restore()


def stadium(cr, x, y, s=1.0, p=1.0):
    """Generic modern stadium silhouette (no logo, no specific landmark)."""
    if p <= 0:
        return
    k = back_out(p)
    cr.save(); cr.translate(x, y); cr.scale(s * k, s * k)
    cr.move_to(-460, 0); cr.line_to(-420, -230); cr.curve_to(-200, -330, 200, -330, 420, -230); cr.line_to(460, 0)
    cr.close_path(); cr.set_source_rgb(0.78, 0.80, 0.84); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    for j in range(7):
        cx = -330 + j * 110
        cr.rectangle(cx - 30, -200, 60, 170); cr.set_source_rgb(0.55, 0.62, 0.72); cr.fill()
    for lx in (-470, 470):
        cr.rectangle(lx - 8, -420, 16, 420); cr.set_source_rgb(0.45, 0.45, 0.48); cr.fill()
        rounded_rect(cr, lx - 50, -460, 100, 46, 8); cr.set_source_rgb(1.0, 0.95, 0.70); cr.fill_preserve()
        cr.set_source_rgb(*INK); cr.set_line_width(3); cr.stroke()
    cr.restore()


def worshippers(cr, t, start, n, x0, gap, y, s, walking=False, drift=0.0):
    for k in range(n):
        q = prog(t, start + k * 0.12, 0.4)
        if q <= 0:
            continue
        if k % 2:
            woman_k(cr, k, x0 + k * gap + drift, y, s * back_out(q), t)
        else:
            man_k(cr, k, x0 + k * gap + drift, y, s * back_out(q), t, walking=walking)


def three_halls(cr, t, starts, y=900, s=0.36, labels=None, cols=None):
    xs = (420, 960, 1500)
    for j, x in enumerate(xs):
        q = prog(t, starts[j], 0.5)
        college_hall(cr, x, y, s, q)
        if labels and q > 0:
            text(cr, labels[j], x, y + 90, 50, cols[j] if cols else TEXT, alpha=clamp(q * 2), outline=WHITE)




# ================= EP25 PROPS AND PEOPLE
WU_GREEN = (0.10, 0.36, 0.22)     # Wilberforce colours (green and gold); no logo or seal
PAYNE_SKIN = (0.40, 0.27, 0.18)
WHITE = (1, 1, 1)
FIRE_O = (1.0, 0.55, 0.12)
FIRE_Y = (1.0, 0.85, 0.25)


def payne(cr, x, y, s=1.0, t=0.0, pose="rest", pose_to=None, pose_t=0.0, walking=False):
    """Bishop Daniel Payne: stylized, black clerical suit, white band, gray hair and side whiskers (no mouth)."""
    if s <= 0.01:
        return
    man(cr, x, y, s, t, suit=(0.10, 0.10, 0.12), tie=(0.96, 0.96, 0.96), skin=PAYNE_SKIN, hair=GRAY, pose=pose,
        pose_to=pose_to, pose_t=pose_t, walking=walking, whiskers=True)


def w_wilberforce(cr, x, y, s=1.0, t=0.0, pose="rest", pose_to=None, pose_t=0.0):
    """William Wilberforce: stylized British gentleman, dark coat, white cravat, gray hair (no mouth)."""
    man(cr, x, y, s, t + 0.7, suit=(0.20, 0.18, 0.26), tie=WHITE, skin=WHITE_SKIN, hair=GRAY, pose=pose,
        pose_to=pose_to, pose_t=pose_t)


def planter(cr, k, x, y, s=1.0, t=0.0, pose="rest"):
    """1860s Southern planter (father): pale suit, wide hat (no mouth)."""
    if s <= 0.01:
        return
    man(cr, x, y, s, t + k * 0.6, suit=(0.82, 0.78, 0.68), tie=(0.25, 0.20, 0.18), skin=WHITE_SKIN, hair=HAIR_DK,
        pose=pose)
    hy = head_y(y, s, t + k * 0.6)
    cr.save(); cr.translate(x, hy); cr.scale(s, s)
    cr.save(); cr.scale(1, 0.22); cr.arc(0, -190, 90, 0, 2 * math.pi); cr.restore()
    cr.set_source_rgb(0.30, 0.24, 0.18); cr.fill()
    cr.rectangle(-46, -86, 92, 46); cr.fill()
    cr.restore()


def lincoln(cr, x, y, s=1.0, t=0.0):
    """Stylized President Lincoln: black suit, beard, stovepipe hat (no mouth)."""
    if s <= 0.01:
        return
    man(cr, x, y, s, t, suit=(0.10, 0.10, 0.12), tie=(0.10, 0.10, 0.12), skin=WHITE_SKIN, hair=BLACK,
        beard=(0.12, 0.10, 0.08))
    hy = head_y(y, s, t)
    cr.save(); cr.translate(x, hy); cr.scale(s, s)
    cr.rectangle(-70, -60, 140, 14); cr.set_source_rgb(0.08, 0.08, 0.10); cr.fill()
    cr.rectangle(-42, -170, 84, 115); cr.fill()
    cr.restore()


def mixed_student(cr, k, x, y, s, t, pose="rest", walking=False):
    """1850s student, light-to-medium brown skin tones (no mouth)."""
    skins = [(0.62, 0.44, 0.30), (0.52, 0.36, 0.24), (0.70, 0.52, 0.38), (0.45, 0.30, 0.20)]
    if k % 2:
        woman(cr, x, y, s, t + k * 0.41, dress=DRESSES[k % len(DRESSES)], skin=skins[k % 4], hair=HAIR_DK, pose=pose,
              walking=walking)
    else:
        man(cr, x, y, s, t + k * 0.37, suit=MEN_COATS[k % 5], tie=[MAROON, GOLDC, WHITE][k % 3], skin=skins[k % 4],
            hair=HAIR_DK, pose=pose, walking=walking)


def students_row(cr, t, start, n, x0, gap, y, s, walking=False, drift=0.0, step=0.1):
    for k in range(n):
        q = prog(t, start + k * step, 0.4)
        if q > 0:
            mixed_student(cr, k, x0 + k * gap + drift, y, s * back_out(q), t, walking=walking)


def flames(cr, x, y, w, h, t, p=1.0):
    """Stylized flames along a base line (x centre, y base)."""
    if p <= 0:
        return
    n = 9
    for j in range(n):
        fx = x - w / 2 + (j + 0.5) * w / n
        hh = h * p * (0.6 + 0.4 * abs(math.sin(t * 5 + j * 1.7)))
        for col, sc in ((FIRE_O, 1.0), (FIRE_Y, 0.55)):
            ww = w / n * 0.75 * sc
            cr.move_to(fx - ww, y); cr.curve_to(fx - ww, y - hh * sc * 0.5, fx - ww * 0.2, y - hh * sc * 0.7,
                                                fx, y - hh * sc)
            cr.curve_to(fx + ww * 0.2, y - hh * sc * 0.7, fx + ww, y - hh * sc * 0.5, fx + ww, y); cr.close_path()
            cr.set_source_rgba(*col, 0.92); cr.fill()


def smoke(cr, x, y, t, p):
    if p <= 0:
        return
    for j in range(6):
        ph = (t * 0.4 + j / 6) % 1
        cr.arc(x + math.sin(j * 2.1 + t) * 120, y - ph * 420, 50 + ph * 90, 0, 2 * math.pi)
        cr.set_source_rgba(0.25, 0.25, 0.28, 0.35 * p * (1 - ph)); cr.fill()


def map_ohio(cr, t, start):
    """Simple Ohio outline with a dot near Xenia (southwest Ohio)."""
    q = prog(t, start, 0.5)
    if q <= 0:
        return
    cr.save(); cr.translate(1400, 560); cr.scale(back_out(q) * 1.1, back_out(q) * 1.1)
    pts = [(-200, -230), (-20, -230), (60, -260), (190, -280), (200, -60), (170, 80), (90, 170), (20, 230),
           (-70, 200), (-150, 230), (-210, 200)]
    cr.move_to(*pts[0])
    for p_ in pts[1:]:
        cr.line_to(*p_)
    cr.close_path(); cr.set_source_rgb(0.86, 0.82, 0.70); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    text(cr, "OHIO", 0, -120, 54, TEXT)
    d = prog(t, start + 0.4, 0.4)
    if d > 0:
        cr.arc(-110, 90, 20 * back_out(d), 0, 2 * math.pi); cr.set_source_rgb(*WU_GREEN); cr.fill_preserve()
        cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
        text(cr, "XENIA", -110, 160, 40, WU_GREEN, alpha=d)
    cr.restore()


def wu_panel(cr, x, y, p, sub="UNIVERSITY", w=640):
    if p <= 0:
        return
    panel(cr, x - w / 2, y, w, 160, WU_GREEN, r=24, alpha=p)
    text(cr, "WILBERFORCE", x, y + 85, 70, WHITE, alpha=p)
    text(cr, sub, x, y + 135, 38, GOLDC, alpha=p)


# ================= SCENES


# ================= EP26 PEOPLE AND PROPS (Howard colours blue/red/white as fills only; no logos or seals)
HU_BLUE = (0.05, 0.20, 0.45)
HU_RED = (0.78, 0.13, 0.18)
TM_SKIN = (0.36, 0.24, 0.16)
TM_DRESS = (0.20, 0.30, 0.52)
TM_DRESS2 = (0.36, 0.16, 0.22)
LOCS_GRAY = (0.72, 0.72, 0.72)
BLUE_EYE = (0.25, 0.50, 0.90)
CURTAIN = (0.62, 0.10, 0.14)


def morrison(cr, x, y, s=1.0, t=0.0, older=False, teacher=False, **kw):
    """Toni Morrison: stylized figure (no mouth, no lips). older=True: gray locs (1990s)."""
    if s <= 0.01:
        return
    hair = LOCS_GRAY if older else HAIR_DK
    dress = (0.12, 0.12, 0.14) if older else (TM_DRESS2 if teacher else TM_DRESS)
    woman(cr, x, y, s, t, dress=dress, skin=TM_SKIN, hair=hair, **kw)
    hy = head_y(y, s, t + 1.7)
    cr.save(); cr.translate(x, hy); cr.scale(s, s)
    if older:   # shoulder-length locs at the sides
        for dx in (-50, -40, 40, 50):
            rounded_rect(cr, dx - 7, -30, 14, 100, 7); cr.set_source_rgb(*LOCS_GRAY); cr.fill()
    else:       # short 1950s curls
        for dx in (-44, 44):
            cr.save(); cr.translate(dx, -14); cr.scale(0.55, 1); cr.arc(0, 0, 24, 0, 2 * math.pi); cr.restore()
        cr.set_source_rgb(*hair); cr.fill()
    cr.restore()


def hu_panel(cr, x, y, p, top="HOWARD", sub="UNIVERSITY", w=640):
    if p <= 0:
        return
    panel(cr, x - w / 2, y, w, 160, HU_BLUE, r=24, alpha=p)
    cr.rectangle(x - w / 2 + 20, y + 146, w - 40, 6); cr.set_source_rgba(*HU_RED, p); cr.fill()
    text(cr, top, x, y + 85, 70, WHITE, alpha=p)
    text(cr, sub, x, y + 135, 38, GOLDC, alpha=p)


def nameplate(cr, x, y, name, p, strike=0.0, col=HU_BLUE, w=560, size=64):
    if p <= 0:
        return
    cr.save(); cr.translate(x, y); k = back_out(p); cr.scale(k, k)
    panel(cr, -w / 2, -70, w, 140, (1, 1, 1), r=20, lw=6)
    rounded_rect(cr, -w / 2, -70, w, 40, 12); cr.set_source_rgb(*col); cr.fill()
    text(cr, "HELLO, MY NAME IS", 0, -40, 24, WHITE)
    text(cr, name, 0, 40, size, TEXT)
    if strike > 0:
        cr.move_to(-w / 2 + 30, 22); cr.line_to(-w / 2 + 30 + (w - 60) * ease(strike), 22)
        cr.set_source_rgb(*RED); cr.set_line_width(10); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    cr.restore()


def medal(cr, x, y, r, p=1.0, t=0.0, label="NOBEL"):
    """Generic gold prize medal (not the real Nobel design): ribbon, gold disc, a laurel ring, a word."""
    if p <= 0:
        return
    cr.save(); cr.translate(x, y); k = back_out(p); cr.scale(k, k)
    for dx, c in ((-28, HU_BLUE), (28, HU_RED)):
        cr.move_to(dx - 26, -r * 2.0); cr.line_to(dx + 26, -r * 2.0); cr.line_to(dx * 0.3 + 18, -r * 0.6)
        cr.line_to(dx * 0.3 - 18, -r * 0.6); cr.close_path(); cr.set_source_rgb(*c); cr.fill()
    cr.arc(0, 0, r, 0, 2 * math.pi); cr.set_source_rgb(*GOLDC); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    cr.arc(0, 0, r * 0.78, 0, 2 * math.pi); cr.set_source_rgb(0.80, 0.58, 0.14); cr.set_line_width(5); cr.stroke()
    for j in range(10):   # laurel leaves
        ang = math.pi * 0.62 + j * 0.17
        for sd in (-1, 1):
            a2 = math.pi / 2 + sd * (ang - math.pi / 2)
            cr.save(); cr.translate(math.cos(a2) * r * 0.66, math.sin(a2) * r * 0.66); cr.rotate(a2)
            cr.scale(1, 0.45); cr.arc(0, 0, r * 0.09, 0, 2 * math.pi); cr.restore()
    cr.set_source_rgb(0.70, 0.50, 0.12); cr.fill()
    text(cr, label, 0, r * 0.12, r * 0.30, (0.45, 0.30, 0.05))
    sh = (t * 0.6) % 2.0
    if sh < 1:
        cr.save(); cr.arc(0, 0, r, 0, 2 * math.pi); cr.clip()
        cr.rectangle(-r + sh * 2 * r - 20, -r, 30, 2 * r); cr.set_source_rgba(1, 1, 1, 0.35); cr.fill(); cr.restore()
    cr.restore()


def novel(cr, x, y, s, title, col, p=1.0, sub=None, rot=0.0):
    """Plain closed book with the title as text (no real cover art)."""
    if p <= 0:
        return
    cr.save(); cr.translate(x, y); cr.rotate(rot); k = s * back_out(p); cr.scale(k, k)
    rounded_rect(cr, -150, -210, 300, 420, 12); cr.set_source_rgb(*col); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    cr.rectangle(-150, -210, 30, 420); cr.set_source_rgba(0, 0, 0, 0.25); cr.fill()
    words = title.split()
    for j, wd in enumerate(words):
        text(cr, wd, 15, -90 + j * 70, 46, WHITE)
    if sub:
        text(cr, sub, 15, 170, 34, GOLDC)
    cr.restore()


def ribbon(cr, x, y, s, label, p, col=GOLDC):
    if p <= 0:
        return
    cr.save(); cr.translate(x, y); k = s * back_out(p); cr.scale(k, k)
    for dx in (-40, 40):
        cr.move_to(dx - 30, 40); cr.line_to(dx + 30, 40); cr.line_to(dx + 20, 190); cr.line_to(dx, 160)
        cr.line_to(dx - 20, 190); cr.close_path(); cr.set_source_rgb(*HU_RED); cr.fill()
    for j in range(16):
        ang = j * math.pi / 8
        cr.line_to(math.cos(ang) * 120, math.sin(ang) * 120)
        cr.line_to(math.cos(ang + math.pi / 16) * 100, math.sin(ang + math.pi / 16) * 100)
    cr.close_path(); cr.set_source_rgb(*col); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    lines = label.split("\n")
    for j, ln in enumerate(lines):
        text(cr, ln, 0, -10 + j * 44 - (len(lines) - 1) * 22 + 14, 36, TEXT)
    cr.restore()


def map_ohio_n(cr, t, start, x=1400, y=560):
    """Simple Ohio outline with a dot at Lorain (north, on Lake Erie)."""
    q = prog(t, start, 0.5)
    if q <= 0:
        return
    cr.save(); cr.translate(x, y); cr.scale(back_out(q) * 1.1, back_out(q) * 1.1)
    cr.rectangle(-260, -380, 520, 110); cr.set_source_rgb(0.62, 0.78, 0.92); cr.fill()
    text(cr, "LAKE ERIE", 60, -305, 34, (0.20, 0.36, 0.60))
    pts = [(-200, -230), (-20, -230), (60, -260), (190, -280), (200, -60), (170, 80), (90, 170), (20, 230),
           (-70, 200), (-150, 230), (-210, 200)]
    cr.move_to(*pts[0])
    for p_ in pts[1:]:
        cr.line_to(*p_)
    cr.close_path(); cr.set_source_rgb(0.86, 0.82, 0.70); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    text(cr, "OHIO", 0, 20, 64, TEXT)
    d = prog(t, start + 0.4, 0.4)
    if d > 0:
        cr.arc(-30, -225, 20 * back_out(d), 0, 2 * math.pi); cr.set_source_rgb(*HU_RED); cr.fill_preserve()
        cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
        text(cr, "LORAIN", -30, -160, 44, HU_RED, alpha=d)
    cr.restore()


def stage(cr, t, open_p=1.0):
    bg(cr, (0.18, 0.12, 0.14), (0.10, 0.07, 0.08))
    cr.rectangle(0, 860, W, 220); cr.set_source_rgb(*WOOD); cr.fill()
    cr.move_to(0, 860); cr.line_to(W, 860); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    g = cairo.RadialGradient(960, 760, 60, 960, 760, 620)
    g.add_color_stop_rgba(0, 1, 0.95, 0.75, 0.45); g.add_color_stop_rgba(1, 1, 0.95, 0.75, 0)
    cr.set_source(g); cr.paint()
    cw = 620 * (1 - 0.6 * ease(open_p))
    for sx in (0, W - cw):
        cr.rectangle(sx, 0, cw, 860); cr.set_source_rgb(*CURTAIN); cr.fill()
        for j in range(6):
            cr.rectangle(sx + j * cw / 6, 0, 6, 860); cr.set_source_rgba(0, 0, 0, 0.25); cr.fill()
    cr.rectangle(0, 0, W, 90); cr.set_source_rgb(*CURTAIN); cr.fill()


def bubble(cr, s, x, y, p, size=44):
    if p <= 0:
        return
    cr.save(); cr.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); cr.set_font_size(size)
    w = cr.text_extents(s).x_advance + 50; cr.restore()
    panel(cr, x - w / 2, y - size - 10, w, size + 40, (1, 1, 1), r=20, lw=4, alpha=p)
    cr.move_to(x - 15, y + 30); cr.line_to(x, y + 60); cr.line_to(x + 15, y + 30); cr.close_path()
    cr.set_source_rgba(1, 1, 1, p); cr.fill()
    text(cr, s, x, y + 4, size, TEXT, alpha=p)


def classroom(cr):
    bg(cr, (0.93, 0.90, 0.84), (0.88, 0.84, 0.76))
    cr.rectangle(0, 880, W, 200); cr.set_source_rgb(*WOOD); cr.fill()


def manuscript(cr, x, y, s=1.0, p=1.0, rot=0.0, lines=6, title=None):
    if p <= 0:
        return
    cr.save(); cr.translate(x, y); cr.rotate(rot); k = s * back_out(p); cr.scale(k, k)
    cr.rectangle(-90, -120, 180, 240); cr.set_source_rgb(*PAPER); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    if title:
        text(cr, title, 0, -78, 20, TEXT)
    for j in range(lines):
        cr.move_to(-65, -40 + j * 26); cr.line_to(65 - (j % 3) * 20, -40 + j * 26)
    cr.set_source_rgba(0, 0, 0, 0.4); cr.set_line_width(4); cr.stroke()
    cr.restore()


def desk(cr, x, y, w=700):
    cr.rectangle(x - w / 2, y, w, 34); cr.set_source_rgb(*WOOD_DK); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    cr.rectangle(x - w / 2 + 20, y + 34, 220, 150); cr.set_source_rgb(*WOOD); cr.fill_preserve(); cr.stroke()
    cr.rectangle(x + w / 2 - 50, y + 34, 24, 150); cr.set_source_rgb(*WOOD_DK); cr.fill()


def dream_girl(cr, x, y, s, t, p=1.0):
    """A young Black girl (stylized, no mouth) with a thought bubble of a blue eye."""
    if p <= 0:
        return
    kid(cr, x, y, s * back_out(p), dress=(0.60, 0.30, 0.42), girl=True, t=t)
    for j, (dx, dy, r) in enumerate(((60, -330, 14), (95, -390, 22))):
        cr.arc(x + dx * s, y + dy * s, r * s, 0, 2 * math.pi); cr.set_source_rgba(1, 1, 1, p); cr.fill_preserve()
        cr.set_source_rgba(*INK, p); cr.set_line_width(3); cr.stroke()
    bx, by = x + 220 * s, y - 520 * s
    cr.save(); cr.translate(bx, by); cr.scale(1.5, 1); cr.arc(0, 0, 110 * s, 0, 2 * math.pi); cr.restore()
    cr.set_source_rgba(1, 1, 1, p); cr.fill_preserve(); cr.set_source_rgba(*INK, p); cr.set_line_width(4); cr.stroke()
    cr.save(); cr.translate(bx, by); cr.scale(1.6, 0.85); cr.arc(0, 0, 50 * s, 0, 2 * math.pi); cr.restore()
    cr.set_source_rgba(1, 1, 1, p); cr.fill_preserve(); cr.set_source_rgba(*INK, p); cr.set_line_width(4); cr.stroke()
    cr.arc(bx, by, 34 * s, 0, 2 * math.pi); cr.set_source_rgba(*BLUE_EYE, p); cr.fill()
    cr.arc(bx, by, 14 * s, 0, 2 * math.pi); cr.set_source_rgba(0, 0, 0, p); cr.fill()


# ================= SCENES


# ================= EP27 PEOPLE AND PROPS (no logos or seals; school names as text only)
LU_ORANGE = (0.90, 0.45, 0.10)    # Lincoln (PA) colours (orange and blue); no logo or seal
LU_BLUE = (0.07, 0.20, 0.45)
HUGHES_SKIN = (0.45, 0.30, 0.20)
LINDSAY_SKIN = (0.93, 0.80, 0.68)
NEWS = (0.94, 0.92, 0.86)
HULL = (0.22, 0.24, 0.30)
CLUB_TOP = (0.10, 0.06, 0.14)
CLUB_BOT = (0.20, 0.10, 0.22)


def hughes(cr, x, y, s=1.0, t=0.0, older=False, busboy=False, **kw):
    """Langston Hughes: stylized young man, light 1920s suit (white jacket as a busboy); older=thin mustache."""
    if busboy:
        suit, tie = (0.96, 0.96, 0.94), (0.10, 0.10, 0.12)
    else:
        suit, tie = ((0.30, 0.28, 0.32) if older else (0.62, 0.55, 0.44)), (0.55, 0.10, 0.14)
    man(cr, x, y, s, t + 0.3, suit=suit, tie=tie, skin=HUGHES_SKIN, hair=HAIR_DK, **kw)
    if older:
        mustache(cr, x, head_y(y, s, t + 0.3), s, w=16)


def lindsay(cr, x, y, s=1.0, t=0.0, **kw):
    """Vachel Lindsay: stylized white man, dark suit, light-brown hair (no mouth)."""
    man(cr, x, y, s, t + 1.1, suit=(0.20, 0.22, 0.28), tie=(0.30, 0.45, 0.30), skin=LINDSAY_SKIN,
        hair=(0.55, 0.42, 0.28), **kw)


def lu_panel(cr, x, y, p, top="LINCOLN", sub="UNIVERSITY", w=700):
    if p <= 0:
        return
    panel(cr, x - w / 2, y, w, 160, LU_BLUE, r=24, alpha=p)
    cr.rectangle(x - w / 2 + 20, y + 146, w - 40, 6); cr.set_source_rgba(*LU_ORANGE, p); cr.fill()
    text(cr, top, x, y + 85, 70, WHITE, alpha=p)
    text(cr, sub, x, y + 135, 36, LU_ORANGE, alpha=p)


def freighter(cr, x, y, s, t, p=1.0):
    """Plain cargo ship (no flags or company marks)."""
    if p <= 0:
        return
    cr.save(); cr.translate(x, y + math.sin(t * 1.6) * 6); cr.rotate(math.sin(t * 1.2) * 0.012); cr.scale(s, s)
    cr.move_to(-520, -120); cr.line_to(520, -120); cr.line_to(440, 40); cr.line_to(-470, 40); cr.close_path()
    cr.set_source_rgb(*HULL); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    cr.rectangle(-500, -100, 990, 18); cr.set_source_rgb(0.70, 0.18, 0.16); cr.fill()
    cr.rectangle(150, -300, 260, 180); cr.set_source_rgb(0.95, 0.94, 0.90); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    for k in range(3):
        cr.rectangle(175 + k * 80, -270, 50, 40); cr.set_source_rgb(0.62, 0.78, 0.92); cr.fill()
    cr.rectangle(250, -400, 70, 100); cr.set_source_rgb(0.20, 0.20, 0.22); cr.fill()
    for k in range(3):
        rounded_rect(cr, -440 + k * 170, -200, 140, 80, 6)
        cr.set_source_rgb(*[(0.70, 0.36, 0.20), (0.30, 0.46, 0.60), (0.55, 0.52, 0.30)][k]); cr.fill_preserve()
        cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    for k in range(3):   # smoke puffs
        ph = (t * 0.5 + k / 3) % 1
        cr.arc(285 - ph * 160, -420 - ph * 160, 26 + 30 * ph, 0, 2 * math.pi)
        cr.set_source_rgba(0.75, 0.75, 0.78, 0.7 * (1 - ph)); cr.fill()
    cr.restore()


def mini_map(cr, x, y, t, start):
    """Simple arrow 'NEW YORK -> AFRICA' over a sea strip."""
    q = prog(t, start, 0.5)
    if q <= 0:
        return
    panel(cr, x - 330, y - 60, 220, 90, (1, 1, 1), r=18, alpha=q)
    text(cr, "NEW YORK", x - 220, y, 34, TEXT, alpha=q)
    panel(cr, x + 130, y - 60, 220, 90, LU_ORANGE, r=18, alpha=q)
    text(cr, "AFRICA", x + 240, y, 40, WHITE, alpha=q)
    arrow(cr, x - 100, y - 15, x + 115, y - 15, prog(t, start + 0.3, 0.6), col=WHITE, lw=12)


def eiffel(cr, x, y, s=1.0, col=(0.45, 0.35, 0.30)):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.move_to(-230, 0); cr.curve_to(-120, -220, -60, -480, -22, -760); cr.line_to(22, -760)
    cr.curve_to(60, -480, 120, -220, 230, 0); cr.line_to(150, 0); cr.curve_to(80, -110, -80, -110, -150, 0); cr.close_path()
    cr.set_source_rgb(*col); cr.fill()
    for yy, w in ((-300, 130), (-520, 70)):
        cr.rectangle(-w, yy, 2 * w, 20); cr.fill()
    cr.move_to(0, -760); cr.line_to(0, -840); cr.set_line_width(8); cr.stroke()
    cr.restore()


def club_lights(cr, t):
    for k in range(9):
        x = 120 + k * 210
        on = 0.5 + 0.5 * math.sin(t * 4 + k)
        cr.arc(x, 120, 18, 0, 2 * math.pi)
        cr.set_source_rgba(*[(1.0, 0.80, 0.30), (0.95, 0.35, 0.45), (0.45, 0.70, 1.0)][k % 3], 0.4 + 0.6 * on); cr.fill()
    cr.move_to(0, 120); cr.line_to(W, 120); cr.set_source_rgba(1, 1, 1, 0.3); cr.set_line_width(3); cr.stroke()


def dining_room(cr):
    bg(cr, (0.95, 0.90, 0.80), (0.90, 0.83, 0.70))
    for k in range(4):   # tall windows
        x = 200 + k * 460
        rounded_rect(cr, x, 140, 200, 420, 90); cr.set_source_rgb(0.80, 0.88, 0.96); cr.fill_preserve()
        cr.set_source_rgb(*WOOD_DK); cr.set_line_width(8); cr.stroke()
    cr.rectangle(0, 860, W, 220); cr.set_source_rgb(0.55, 0.20, 0.20); cr.fill()
    cr.move_to(0, 860); cr.line_to(W, 860); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()


def dining_table(cr, x, y, w=520):
    """Round table with a white cloth (front view)."""
    cr.rectangle(x - w / 2, y, w, 30); cr.set_source_rgb(0.98, 0.98, 0.96); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    cr.move_to(x - w / 2, y + 30); cr.line_to(x - w / 2 + 20, y + 170); cr.line_to(x + w / 2 - 20, y + 170)
    cr.line_to(x + w / 2, y + 30); cr.close_path(); cr.set_source_rgb(0.96, 0.96, 0.93); cr.fill_preserve(); cr.stroke()


def plate(cr, x, y, s=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s * 0.35)
    cr.arc(0, 0, 60, 0, 2 * math.pi); cr.set_source_rgb(1, 1, 1); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke(); cr.restore()


def tray(cr, x, y, s=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.save(); cr.scale(1, 0.25); cr.arc(0, 0, 90, 0, 2 * math.pi); cr.restore()
    cr.set_source_rgb(0.78, 0.78, 0.80); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    for dx in (-40, 30):
        cr.rectangle(dx - 14, -40, 28, 36); cr.set_source_rgb(1, 1, 1); cr.fill_preserve(); cr.stroke()
    cr.restore()


def poem_sheets(cr, x, y, s, p, rot=0.0):
    if p <= 0:
        return
    for j in range(3):
        manuscript(cr, x + j * 18 * s, y - j * 10 * s, 0.5 * s, p, rot=rot + 0.06 * (j - 1), lines=5,
                   title="POEMS" if j == 2 else None)


def newspaper(cr, x, y, s, p, headline, sub=None, rot=-0.04):
    if p <= 0:
        return
    cr.save(); cr.translate(x, y); cr.rotate(rot); k = s * back_out(p); cr.scale(k, k)
    cr.rectangle(-330, -230, 660, 460); cr.set_source_rgb(*NEWS); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    text(cr, "THE DAILY NEWS", 0, -175, 40, TEXT, font="serif")
    cr.move_to(-300, -150); cr.line_to(300, -150); cr.set_line_width(4); cr.stroke()
    lines = headline.split("\n")
    for j, ln in enumerate(lines):
        text(cr, ln, 0, -70 + j * 86, 78, TEXT)
    if sub:
        text(cr, sub, 0, 70 + (len(lines) - 1) * 40, 32, (0.35, 0.30, 0.25), bold=False)
    for j in range(3):
        for c in (-1, 1):
            cr.move_to(c * 300, 130 + j * 28); cr.line_to(c * 20, 130 + j * 28)
    cr.set_source_rgba(0, 0, 0, 0.35); cr.set_line_width(5); cr.stroke()
    cr.restore()


def bookshelf(cr, x, y, w, h, t, start, rows=3):
    cr.rectangle(x - w / 2, y - h, w, h); cr.set_source_rgb(*WOOD_DK); cr.fill()
    cols = [LU_BLUE, LU_ORANGE, (0.40, 0.12, 0.18), (0.22, 0.42, 0.30), (0.50, 0.32, 0.18), PURPLE, (0.20, 0.20, 0.24)]
    rh = h / rows
    for r in range(rows):
        yb = y - r * rh - 14
        cr.rectangle(x - w / 2, yb, w, 14); cr.set_source_rgb(*WOOD); cr.fill()
        n = int((w - 40) / 34)
        for j in range(n):
            q = prog(t, start + (r * n + j) * 0.02, 0.25)
            if q <= 0:
                continue
            bh = rh - 40 - (j * 7 % 3) * 10
            cr.rectangle(x - w / 2 + 20 + j * 34, yb - bh * ease(q), 28, bh * ease(q))
            cr.set_source_rgb(*cols[(j + r * 2) % len(cols)]); cr.fill()


def library_bldg(cr, x, y, s=1.0, p=1.0):
    """Generic modern brick library (no seal, no logo); name sign as text only."""
    if p <= 0:
        return
    cr.save(); cr.translate(x, y); cr.scale(s * back_out(p), s * back_out(p))
    cr.rectangle(-520, -360, 1040, 360); cr.set_source_rgb(0.70, 0.40, 0.30); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    cr.rectangle(-540, -390, 1080, 40); cr.set_source_rgb(0.92, 0.90, 0.86); cr.fill_preserve(); cr.stroke()
    for c in range(8):
        wx = -460 + c * 128
        cr.rectangle(wx, -320, 70, 200); cr.set_source_rgb(0.72, 0.84, 0.94); cr.fill_preserve()
        cr.set_source_rgb(*INK); cr.set_line_width(3); cr.stroke()
    cr.rectangle(-90, -110, 180, 110); cr.set_source_rgb(0.40, 0.50, 0.60); cr.fill_preserve(); cr.stroke()
    cr.restore()


# ================= EP28 PEOPLE AND PROPS (no logos or seals; school names as text only)
MAYS_SKIN = (0.40, 0.27, 0.18)
SC_GARNET = (0.50, 0.10, 0.16)
SC_BLUE = (0.10, 0.24, 0.52)
BATES_GARNET = (0.55, 0.12, 0.18)
COTTON = (0.98, 0.98, 0.96)
SNOW = (0.96, 0.97, 1.0)
FIELD = (0.62, 0.50, 0.32)


def mays(cr, x, y, s=1.0, t=0.0, age="young", **kw):
    """Benjamin Mays, stylized: farm boy (overalls), young man (suit), or older (gray hair, glasses). No mouth."""
    if age == "farm":
        man(cr, x, y, s, t + 0.2, suit=(0.30, 0.40, 0.58), tie=(0.85, 0.80, 0.70), skin=MAYS_SKIN, hair=HAIR_DK, **kw)
    elif age == "old":
        man(cr, x, y, s, t + 0.2, suit=(0.16, 0.16, 0.20), tie=MH_MAROON, skin=MAYS_SKIN, hair=(0.78, 0.78, 0.78), **kw)
        glasses(cr, x, head_y(y, s, t + 0.2), s)
    else:
        man(cr, x, y, s, t + 0.2, suit=(0.24, 0.22, 0.26), tie=SC_GARNET, skin=MAYS_SKIN, hair=HAIR_DK, **kw)


def cotton_plant(cr, x, y, s=1.0, p=1.0):
    if p <= 0:
        return
    k = back_out(p)
    cr.save(); cr.translate(x, y); cr.scale(s * k, s * k)
    cr.move_to(0, 0); cr.line_to(0, -120); cr.move_to(0, -60); cr.line_to(-40, -100); cr.move_to(0, -80); cr.line_to(40, -120)
    cr.set_source_rgb(0.40, 0.30, 0.20); cr.set_line_width(6); cr.stroke()
    for bx, by in ((0, -128), (-42, -106), (42, -126)):
        for dx, dy in ((-9, 0), (9, 0), (0, -9)):
            cr.arc(bx + dx, by + dy, 12, 0, 2 * math.pi); cr.set_source_rgb(*COTTON); cr.fill()
    cr.restore()


def cotton_field(cr, t, start=0.0):
    bg(cr, (0.86, 0.92, 0.98), (0.96, 0.93, 0.86))
    cr.rectangle(0, 760, W, 320); cr.set_source_rgb(*FIELD); cr.fill()
    for r in range(3):
        for c in range(13):
            x = 60 + c * 150 + (75 if r % 2 else 0); y = 840 + r * 90
            cotton_plant(cr, x, y, 0.7 + r * 0.15, prog(t, start + (c + r * 4) * 0.03, 0.4))


def calendar(cr, x, y, t, start, months_on=(10, 11, 0, 1)):
    """12-month strip; only the school months (Nov-Feb) light up."""
    names = "JFMAMJJASOND"
    p = prog(t, start, 0.4)
    if p <= 0:
        return
    panel(cr, x - 640, y - 70, 1280, 200, (1, 1, 1), r=22, alpha=p)
    for k in range(12):
        q = prog(t, start + 0.5 + k * 0.05, 0.3)
        on = k in months_on
        cx = x - 570 + k * 104
        rounded_rect(cr, cx - 42, y - 40, 84, 110, 12)
        col = SC_GARNET if on else (0.86, 0.84, 0.80)
        cr.set_source_rgba(*col, q * p); cr.fill()
        text(cr, names[k], cx, y + 40, 56, WHITE if on else (0.55, 0.52, 0.48), alpha=q * p)


def lectern(cr, x, y, s=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.move_to(-90, -260); cr.line_to(90, -260); cr.line_to(70, 0); cr.line_to(-70, 0); cr.close_path()
    cr.set_source_rgb(*WOOD); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    cr.rectangle(-110, -290, 220, 36); cr.set_source_rgb(*WOOD_DK); cr.fill_preserve(); cr.stroke()
    cr.restore()


def chapel_inside(cr):
    bg(cr, (0.94, 0.90, 0.82), (0.88, 0.82, 0.72))
    for wx in (300, 960, 1620):
        rounded_rect(cr, wx - 70, 120, 140, 300, 70); cr.set_source_rgb(0.80, 0.88, 0.96); cr.fill_preserve()
        cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    cr.rectangle(0, 860, W, 220); cr.set_source_rgb(0.55, 0.42, 0.30); cr.fill()


def pews(cr, t, start, y=1080, n=6, x0=420, gap=220, s=0.42):
    """Seated students seen from behind the last pew: heads and shoulders above a pew back."""
    for k in range(n):
        q = prog(t, start + k * 0.08, 0.4)
        if q > 0:
            man_k(cr, k, x0 + k * gap, y + 120 * s, s * back_out(q), t)
    cr.rectangle(0, y - 150 * s, W, 300); cr.set_source_rgb(*WOOD_DK); cr.fill()
    cr.rectangle(0, y - 150 * s, W, 14); cr.set_source_rgb(*WOOD); cr.fill()


def map_north(cr, x, y, t, start):
    """Simple East Coast sketch: South Carolina to Maine arrow."""
    p = prog(t, start, 0.4)
    if p <= 0:
        return
    panel(cr, x - 260, y - 420, 520, 840, (0.90, 0.94, 0.98), r=24, alpha=p)
    pts = [(-40, 380), (60, 250), (90, 120), (120, 0), (170, -120), (200, -260), (230, -380)]
    cr.move_to(x + pts[0][0] - 120, y + pts[0][1])
    for px, py in pts:
        cr.line_to(x + px - 120, y + py)
    cr.line_to(x + 240, y - 400); cr.line_to(x + 240, y + 400); cr.close_path()
    cr.set_source_rgba(0.80, 0.86, 0.70, p); cr.fill()
    cr.arc(x - 30, y + 300, 18, 0, 2 * math.pi); cr.set_source_rgba(*SC_GARNET, p); cr.fill()
    cr.arc(x + 120, y - 330, 18, 0, 2 * math.pi); cr.set_source_rgba(*BATES_GARNET, p); cr.fill()
    text(cr, "S.C.", x - 120, y + 320, 40, TEXT, alpha=p)
    text(cr, "MAINE", x + 30, y - 360, 40, TEXT, alpha=p)
    arrow(cr, x - 30, y + 270, x + 110, y - 300, prog(t, start + 0.4, 1.0), col=MAROON, lw=12)


def mh_panel(cr, x, y, p, top="MOREHOUSE", sub="COLLEGE", w=700):
    if p <= 0:
        return
    panel(cr, x - w / 2, y, w, 160, MH_MAROON, r=24, alpha=p)
    text(cr, top, x, y + 85, 70, WHITE, alpha=p)
    text(cr, sub, x, y + 135, 36, (0.92, 0.92, 0.92), alpha=p)


# ================= SCENES
def s0(cr, t):  # hook: King called him his spiritual mentor; most never heard his name: Benjamin Mays
    i = 0; a, b = scene_bounds(i)
    ty = beat(i, "Yet most")
    tn = beat(i, "Benjamin Mays")
    if t < ty:
        bg(cr)
        mlk(cr, 620, 1060, 1.1, t, pose="rest", pose_to="open", pose_t=prog(t, a + 0.4, 0.5))
        name_tag(cr, "MARTIN LUTHER KING JR.", None, 620, 50, prog(t, a + 0.1, 0.4), size=50)
        bubble(cr, "MY SPIRITUAL MENTOR", 1300, 420, prog(t, beat(i, "spiritual") - 0.3, 0.4), size=60)
    elif t < tn:
        bg(cr)
        bo(cr, 960, 1050, 0.56, t, pose="shrug", talk=False, brow=0.8, wide=0.7)
        pop_text(cr, "NEVER HEARD HIS NAME?", W / 2, 150, 84, t, ty, color=MAROON, outline=WHITE)
    else:
        lawn(cr)
        mays(cr, 960, 1060, 1.15, t, age="old", pose="rest", pose_to="open", pose_t=prog(t, tn, 0.5))
        name_tag(cr, "BENJAMIN MAYS", "educator", 960, 50, prog(t, tn - 0.1, 0.4), size=64)
    sceneout(cr, t, a, b)


def s1(cr, t):  # cotton farm in rural SC; parents born into slavery; school only four months a year
    i = 1; a, b = scene_bounds(i)
    tp = beat(i, "His parents")
    ts = beat(i, "School for")
    if t < tp:
        cotton_field(cr, t, a)
        house(cr, 1550, 760, 0.7)
        mays(cr, 640, 1060, 0.85, t, age="farm", pose="rest", pose_to="hold", pose_t=prog(t, a + 0.6, 0.5))
        pop_text(cr, "RURAL SOUTH CAROLINA", W / 2, 150, 80, t, beat(i, "South Carolina") - 0.3, color=SC_GARNET, outline=WHITE)
    elif t < ts:
        cotton_field(cr, t, a - 5)
        house(cr, 1550, 760, 0.7)
        man(cr, 520, 1060, 1.0, t + 0.7, suit=(0.36, 0.30, 0.24), tie=(0.85, 0.80, 0.70), skin=(0.30, 0.20, 0.14), hair=GRAY)
        woman(cr, 820, 1060, 1.0, t, dress=(0.40, 0.30, 0.42), skin=(0.34, 0.22, 0.15), hair=HAIR_DK)
        mays(cr, 1100, 1060, 0.62, t, age="farm")
        pop_text(cr, "PARENTS BORN INTO SLAVERY", W / 2, 150, 74, t, tp + 0.2, color=TEXT, outline=WHITE)
    else:
        bg(cr, (0.95, 0.92, 0.84), (0.90, 0.86, 0.76))
        calendar(cr, 960, 560, t, ts)
        pop_text(cr, "SCHOOL: 4 MONTHS A YEAR", W / 2, 200, 84, t, beat(i, "four months") - 0.3, color=SC_GARNET, outline=WHITE)
        mays(cr, 1700, 1060, 0.55, t, age="farm")
    sceneout(cr, t, a, b)


def s2(cr, t):  # kept pushing; high school at SC State, an HBCU; top of his class 1916
    i = 2; a, b = scene_bounds(i)
    tg = beat(i, "and graduated")
    if t < tg:
        lawn(cr)
        college_hall(cr, 1350, 880, 0.6, prog(t, beat(i, "He went") - 0.2, 0.5))
        q = prog(t, a + 0.1, 2.0)
        mays(cr, 160 + 460 * ease(q), 1060, 1.0, t, age="young", walking=0 < q < 1)
        pop_text(cr, "KEPT PUSHING", 420, 220, 80, t, a + 0.1, color=SC_BLUE, outline=WHITE)
        p = prog(t, beat(i, "South Carolina State") - 0.2, 0.4)
        panel(cr, 1350 - 380, 50, 760, 170, SC_GARNET, r=24, alpha=p)
        text(cr, "SOUTH CAROLINA STATE", 1350, 130, 56, WHITE, alpha=p)
        text(cr, "HIGH SCHOOL  -  AN HBCU", 1350, 190, 38, (0.85, 0.90, 1.0), alpha=prog(t, beat(i, "H.") - 0.1, 0.4))
    else:
        lawn(cr)
        college_hall(cr, 1350, 880, 0.55)
        mays(cr, 620, 1060, 1.1, t, age="young", pose="rest", pose_to="open", pose_t=prog(t, tg + 0.2, 0.5))
        grad_cap(cr, 620, head_y(1060, 1.1, t + 0.2) - 10, 1.1)
        pop_text(cr, "TOP OF HIS CLASS", 1350, 160, 80, t, beat(i, "top of") - 0.2, color=SC_BLUE, outline=WHITE)
        pop_text(cr, "1916", 1350, 620, 120, t, beat(i, "nineteen sixteen") - 0.2, color=SC_GARNET, outline=WHITE)
    sceneout(cr, t, a, b)


def s3(cr, t):  # north to Bates College in Maine; prove he could compete; 1920; doctorate University of Chicago
    i = 3; a, b = scene_bounds(i)
    tl = beat(i, "He later")
    tg = beat(i, "He graduated")
    td = beat(i, "and earned")
    if t < tl:
        bg(cr, (0.86, 0.92, 0.98), SNOW)
        map_north(cr, 520, 560, t, a + 0.1)
        college_hall(cr, 1400, 900, 0.55, prog(t, beat(i, "Bates") - 0.3, 0.5))
        p = prog(t, beat(i, "Bates") - 0.2, 0.4)
        panel(cr, 1400 - 320, 50, 640, 160, BATES_GARNET, r=24, alpha=p)
        text(cr, "BATES COLLEGE", 1400, 135, 64, WHITE, alpha=p)
        text(cr, "MAINE", 1400, 190, 36, (0.95, 0.90, 0.88), alpha=prog(t, beat(i, "Maine") - 0.2, 0.4))
    elif t < tg:
        bg(cr, (0.90, 0.93, 0.98), SNOW)
        mays(cr, 960, 1060, 1.1, t, age="young", pose="rest", pose_to="point", pose_t=prog(t, tl + 0.4, 0.4))
        for k, x in enumerate((300, 1620)):
            q = prog(t, tl + 0.2 + k * 0.15, 0.4)
            if q > 0:
                man(cr, x, 1060, 0.8 * back_out(q), t + k, suit=(0.30, 0.30, 0.36), tie=BATES_GARNET,
                    skin=WHITE_SKIN, hair=(0.50, 0.36, 0.22))
        pop_text(cr, "PROVE HE COULD COMPETE", W / 2, 150, 84, t, beat(i, "compete") - 0.4, color=BATES_GARNET, outline=WHITE)
    elif t < td:
        lawn(cr, (0.90, 0.93, 0.98))
        college_hall(cr, 1350, 880, 0.55)
        mays(cr, 620, 1060, 1.1, t, age="young", pose="rest", pose_to="open", pose_t=prog(t, tg + 0.2, 0.5))
        grad_cap(cr, 620, head_y(1060, 1.1, t + 0.2) - 10, 1.1)
        pop_text(cr, "BATES, 1920", 1350, 200, 100, t, beat(i, "nineteen twenty") - 0.2, color=BATES_GARNET, outline=WHITE)
    else:
        bg(cr, (0.95, 0.92, 0.84), (0.90, 0.86, 0.76))
        mays(cr, 520, 1060, 1.1, t, age="young", pose="rest", pose_to="hold", pose_t=prog(t, td, 0.5))
        scroll(cr, 1250, 560, 1.3, prog(t, td + 0.2, 0.5))
        pop_text(cr, "DOCTORATE", 1250, 200, 100, t, beat(i, "doctorate") - 0.2, color=MAROON, outline=WHITE)
        pop_text(cr, "UNIVERSITY OF CHICAGO", 1250, 900, 64, t, beat(i, "University of") - 0.2, color=TEXT, outline=WHITE)
    sceneout(cr, t, a, b)


def s4(cr, t):  # Bo: part nobody tells you; 1940 president of Morehouse; Tuesday chapel; fight segregation, not accept it
    i = 4; a, b = scene_bounds(i)
    tp = beat(i, "In nineteen")
    tc = beat(i, "Every Tuesday")
    tf = beat(i, "and challenged")
    if t < tp:
        bg(cr)
        bo(cr, 960, 1050, 0.56, t, pose="present", talk=False, brow=0.6, wide=0.4)
        pop_text(cr, "THE PART NOBODY TELLS YOU", W / 2, 140, 80, t, a + 0.1, color=MAROON, outline=WHITE)
    elif t < tc:
        lawn(cr)
        college_hall(cr, 1350, 880, 0.6, prog(t, tp, 0.5))
        mays(cr, 560, 1060, 1.1, t, age="young", pose="rest", pose_to="open", pose_t=prog(t, beat(i, "president") - 0.2, 0.5))
        pop_text(cr, "1940", 560, 200, 120, t, tp + 0.2, color=MH_MAROON, outline=WHITE)
        mh_panel(cr, 1350, 50, prog(t, beat(i, "Morehouse") - 0.2, 0.4), sub="PRESIDENT  -  ATLANTA")
    else:
        chapel_inside(cr)
        mays(cr, 960, 860, 0.85, t, age="young", pose="rest", pose_to="point", pose_t=prog(t, tf, 0.4))
        lectern(cr, 960, 900, 0.9)
        pews(cr, t, tc + 0.2, y=1060, n=7, x0=180, gap=260, s=0.55)
        pop_text(cr, "TUESDAY CHAPEL", 440, 520, 60, t, tc + 0.1, color=MH_MAROON, outline=WHITE)
        p = prog(t, beat(i, "segregation") - 0.3, 0.4)
        if p > 0:
            text(cr, "SEGREGATION", 1500, 560, 70, TEXT, alpha=p)
            q = prog(t, beat(i, "not accept") - 0.2, 0.4)
            if q > 0:
                cr.move_to(1260, 540); cr.line_to(1260 + 480 * ease(q), 540)
                cr.set_source_rgb(*RED); cr.set_line_width(14); cr.stroke()
            stamp(cr, "FIGHT IT", 1500, 700, prog(t, beat(i, "fight") - 0.1, 0.4), col=MH_MAROON, size=60)
    sceneout(cr, t, a, b)


def s5(cr, t):  # one student: 15-year-old MLK; Mays mentored him; 1968 eulogy at King's memorial service at Morehouse
    i = 5; a, b = scene_bounds(i)
    tm = beat(i, "Mays mentored")
    te = beat(i, "In nineteen")
    if t < tm:
        chapel_inside(cr)
        mays(cr, 960, 760, 0.6, t, age="young", pose="point")
        lectern(cr, 960, 790, 0.62)
        mlk(cr, 1420, 1060, 0.95, t, pose="rest")
        pews(cr, t, a - 3, y=1060, n=5, x0=180, gap=260, s=0.55)
        name_tag(cr, "MARTIN LUTHER KING JR.", "age 15", 1420, 40, prog(t, beat(i, "fifteen") - 0.3, 0.4), size=52)
    elif t < te:
        office(cr)
        mays(cr, 1300, 1060, 1.05, t, age="young", pose="rest", pose_to="open", pose_t=prog(t, tm, 0.5))
        mlk(cr, 660, 1060, 0.95, t, pose="rest", pose_to="hold", pose_t=prog(t, tm + 0.6, 0.5))
        pop_text(cr, "MENTOR", 1300, 520, 80, t, beat(i, "mentored") - 0.2, color=MH_MAROON, outline=WHITE)
    else:
        lawn(cr, (0.80, 0.84, 0.90))
        college_hall(cr, 1450, 880, 0.5)
        lectern(cr, 760, 1060, 1.0)
        mays(cr, 760, 1010, 0.95, t, age="old", pose="rest", pose_to="sing", pose_t=prog(t, te + 0.6, 0.5))
        lectern(cr, 760, 1080, 1.0)
        pop_text(cr, "1968", 760, 200, 120, t, te + 0.1, color=MH_MAROON, outline=WHITE)
        p = prog(t, beat(i, "eulogy") - 0.2, 0.4)
        panel(cr, 1450 - 360, 60, 720, 170, MH_MAROON, r=24, alpha=p)
        text(cr, "THE EULOGY", 1450, 145, 64, WHITE, alpha=p)
        text(cr, "AT MOREHOUSE", 1450, 205, 40, (0.92, 0.92, 0.92), alpha=prog(t, beat(i, "at Morehouse") - 0.2, 0.4))
    sceneout(cr, t, a, b)


def s6(cr, t):  # 27 years; CTA
    i = 6; a, b = scene_bounds(i)
    tq = beat(i, "Who's")
    if t < tq:
        lawn(cr)
        college_hall(cr, 1350, 880, 0.55)
        mays(cr, 560, 1060, 1.1, t, age="old", pose="rest", pose_to="open", pose_t=prog(t, a + 0.3, 0.5))
        pop_text(cr, "27 YEARS", 1350, 200, 120, t, beat(i, "twenty-seven") - 0.2, color=MH_MAROON, outline=WHITE)
        mh_panel(cr, 1350, 300, prog(t, a + 0.2, 0.4), sub="1940 - 1967")
    else:
        bg(cr)
        bo(cr, 420, 1020, 0.6, t, pose="point", pose_to="wave", pose_t=prog(t, tq + 0.8, 0.5), talk=False)
        text(cr, "Who's the teacher who", 1250, 420, 72, TEXT, alpha=prog(t, tq, 0.4))
        text(cr, "changed your life?", 1250, 515, 72, MH_MAROON, alpha=prog(t, tq, 0.4))
        pop_text(cr, "Tell us in the comments", 1250, 680, 56, t, tq + 0.6)
    k = max(0, (t - (b - 0.8)) / 0.8)
    if k > 0:
        cr.set_source_rgba(*BG, k); cr.paint()
    sceneout(cr, t, a, 1e9)


def thumb_hero(cr, x, y, r):
    """Hero object: a graduation cap."""
    grad_cap(cr, x, y + r * 0.6, r / 70.0)


SCENES = [s0, s1, s2, s3, s4, s5, s6]
