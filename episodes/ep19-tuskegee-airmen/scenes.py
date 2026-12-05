"""Ep19 scenes: the Tuskegee Airmen trained at Tuskegee Institute (1941-2007). One function per paragraph.
People helpers and props carried over from ep18."""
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




# ================= EP19 PEOPLE AND PROPS (no logos, no insignia, no seals; school names as text only)
TU_CRIMSON = (0.62, 0.10, 0.16)   # Tuskegee colours (crimson and gold)
OD = (0.42, 0.40, 0.28)           # olive drab uniform
OD_DK = (0.30, 0.29, 0.20)
LEATHER = (0.45, 0.30, 0.18)
SILVER = (0.78, 0.80, 0.82)
SILVER_DK = (0.55, 0.57, 0.60)
TRAINER_BLUE = (0.20, 0.32, 0.62)
TRAINER_YEL = (0.96, 0.78, 0.22)
TAIL_RED = (0.84, 0.10, 0.10)
SKY_TOP = (0.55, 0.75, 0.95)
SKY_BOT = (0.86, 0.93, 0.99)
ANDERSON_SKIN = (0.38, 0.25, 0.17)
DAVIS_SKIN = (0.50, 0.34, 0.24)
MOTON_SKIN = (0.22, 0.15, 0.11)
ER_SKIN = (0.95, 0.84, 0.74)
TRUMAN_SKIN = (0.93, 0.80, 0.68)
CADET_SKINS = [(0.34, 0.22, 0.15), (0.50, 0.34, 0.22), BLACK, (0.42, 0.28, 0.19), (0.26, 0.17, 0.12)]


def sky(cr, t=0.0, clouds=True):
    bg(cr, SKY_TOP, SKY_BOT)
    if clouds:
        for k, (cx, cy, r) in enumerate(((300, 260, 70), (1500, 200, 90), (1100, 420, 60), (600, 560, 55))):
            x = (cx - t * (20 + k * 8)) % (W + 400) - 200
            for dx, dy, rr in ((0, 0, 1), (-r * 0.9, r * 0.25, 0.7), (r * 0.9, r * 0.25, 0.75)):
                cr.arc(x + dx, cy + dy, r * rr, 0, 2 * math.pi)
            cr.set_source_rgba(1, 1, 1, 0.85); cr.fill()


def airfield(cr, t=0.0, grass=GRASS):
    sky(cr, t)
    cr.rectangle(0, 820, W, 260); cr.set_source_rgb(*grass); cr.fill()
    cr.move_to(0, 1080); cr.line_to(560, 830); cr.line_to(1360, 830); cr.line_to(W, 1080); cr.close_path()
    cr.set_source_rgb(0.55, 0.53, 0.50); cr.fill()
    for k in range(6):
        y0 = 850 + k * 40; w = 8 + k * 4
        cr.rectangle(W / 2 - w / 2, y0, w, 22 + k * 3); cr.set_source_rgb(0.97, 0.97, 0.92); cr.fill()
    cr.move_to(0, 820); cr.line_to(W, 820); cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()


def hangar(cr, x, y, s=1.0, label=None):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.move_to(-260, 0); cr.line_to(-260, -170); cr.curve_to(-200, -300, 200, -300, 260, -170); cr.line_to(260, 0)
    cr.close_path(); cr.set_source_rgb(0.80, 0.74, 0.62); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    cr.rectangle(-170, -190, 340, 190); cr.set_source_rgb(0.30, 0.28, 0.26); cr.fill()
    for k in range(-3, 4):
        cr.move_to(k * 48, -190); cr.line_to(k * 48, 0)
    cr.set_source_rgba(1, 1, 1, 0.2); cr.set_line_width(3); cr.stroke()
    cr.restore()
    if label:
        text(cr, label, x, y - 250 * s, 40 * s, TEXT)


def biplane(cr, x, y, s=1.0, rot=0.0, t=0.0, body=TRAINER_BLUE, wing=TRAINER_YEL, riders=None):
    """Small open-cockpit trainer, side view, nose to the right. riders = list of (skin, cap) for two cockpits."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    cr.set_line_join(cairo.LINE_JOIN_ROUND)
    # wheels
    for dx in (40,):
        cr.move_to(dx - 20, 40); cr.line_to(dx, 95); cr.line_to(dx + 25, 40)
        cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
        cr.arc(dx, 100, 24, 0, 2 * math.pi); cr.set_source_rgb(*BLACK); cr.fill()
    # lower wing
    rounded_rect(cr, -90, 30, 260, 26, 12); cr.set_source_rgb(*wing); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    # riders' heads behind fuselage edge
    if riders:
        for (skin, cap), cx in zip(riders, (-30, 70)):
            cr.arc(cx, -52, 26, 0, 2 * math.pi); cr.set_source_rgb(*skin); cr.fill()
            cr.arc(cx, -58, 27, math.pi, 2 * math.pi); cr.set_source_rgb(*cap); cr.fill()
            cr.rectangle(cx - 18, -66, 36, 10); cr.set_source_rgb(0.55, 0.75, 0.85); cr.fill()
    # fuselage
    cr.move_to(-260, -40); cr.curve_to(-120, -50, 120, -50, 200, -40); cr.line_to(230, -25); cr.line_to(230, 25)
    cr.curve_to(120, 45, -120, 30, -260, -10); cr.close_path()
    cr.set_source_rgb(*body); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    # tail
    cr.move_to(-250, -38); cr.line_to(-290, -120); cr.line_to(-220, -110); cr.line_to(-190, -42); cr.close_path()
    cr.set_source_rgb(*wing); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    # upper wing + struts
    for sx in (-60, 120):
        cr.move_to(sx, -110); cr.line_to(sx, 30); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    rounded_rect(cr, -100, -130, 280, 26, 12); cr.set_source_rgb(*wing); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    # propeller
    cr.arc(238, 0, 14, 0, 2 * math.pi); cr.set_source_rgb(*SILVER_DK); cr.fill()
    blade = 90 * abs(math.sin(t * 40))
    cr.save(); cr.translate(245, 0); cr.scale(0.25, 1); cr.arc(0, 0, max(blade, 20), 0, 2 * math.pi); cr.restore()
    cr.set_source_rgba(0.3, 0.3, 0.3, 0.35); cr.fill()
    cr.restore()


def fighter(cr, x, y, s=1.0, rot=0.0, t=0.0, tail=TAIL_RED, body=SILVER):
    """Single-engine WWII-style fighter, side view, nose right, plain (no insignia). tail = tail colour."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    cr.set_line_join(cairo.LINE_JOIN_ROUND)
    # fuselage
    cr.move_to(-300, -20); cr.curve_to(-150, -40, 100, -55, 230, -30); cr.line_to(260, -10); cr.line_to(260, 15)
    cr.curve_to(120, 45, -150, 25, -300, 5); cr.close_path()
    cr.set_source_rgb(*body); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    # red nose band
    cr.move_to(215, -33); cr.line_to(260, -10); cr.line_to(260, 15); cr.line_to(215, 30); cr.close_path()
    cr.set_source_rgb(*tail); cr.fill()
    # canopy
    cr.move_to(-20, -46); cr.curve_to(0, -95, 80, -95, 100, -48); cr.close_path()
    cr.set_source_rgb(0.62, 0.82, 0.92); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    # tail fin (coloured)
    cr.move_to(-300, -18); cr.line_to(-320, -120); cr.line_to(-250, -110); cr.line_to(-210, -32); cr.close_path()
    cr.set_source_rgb(*tail); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    # wing
    cr.move_to(-40, 5); cr.line_to(130, 0); cr.line_to(110, 40); cr.line_to(-60, 38); cr.close_path()
    cr.set_source_rgb(*SILVER_DK); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    # prop blur
    cr.save(); cr.translate(268, 2); cr.scale(0.22, 1); cr.arc(0, 0, 85, 0, 2 * math.pi); cr.restore()
    cr.set_source_rgba(0.3, 0.3, 0.3, 0.3 + 0.1 * math.sin(t * 50)); cr.fill()
    cr.restore()


def bomber(cr, x, y, s=1.0, t=0.0):
    """Big four-engine bomber silhouette, side view, nose right, plain olive (no insignia)."""
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.move_to(-380, -30); cr.curve_to(-200, -60, 200, -60, 330, -30); cr.curve_to(360, -10, 360, 20, 330, 30)
    cr.curve_to(200, 45, -200, 40, -380, 10); cr.close_path()
    cr.set_source_rgb(*OD); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    cr.move_to(-370, -25); cr.line_to(-400, -170); cr.line_to(-300, -160); cr.line_to(-260, -40); cr.close_path()
    cr.set_source_rgb(*OD_DK); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    cr.move_to(-120, 10); cr.line_to(140, 0); cr.line_to(110, 55); cr.line_to(-150, 55); cr.close_path()
    cr.set_source_rgb(*OD_DK); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    for ex in (-60, 60):
        rounded_rect(cr, ex - 40, 20, 90, 30, 12); cr.set_source_rgb(0.25, 0.25, 0.22); cr.fill()
    cr.arc(330, -5, 18, 0, 2 * math.pi); cr.set_source_rgb(0.62, 0.82, 0.92); cr.fill()
    cr.restore()


def flight_cap(cr, x, hy, s, goggles=True):
    """Leather flying helmet over the head; goggles pushed up on the forehead."""
    cr.save(); cr.translate(x, hy); cr.scale(s, s)
    cr.arc(0, 0, 52, math.pi * 1.0, math.pi * 2.0); cr.close_path(); cr.set_source_rgb(*LEATHER); cr.fill()
    for dx in (-48, 48):
        rounded_rect(cr, dx - 10, -6, 20, 46, 8); cr.set_source_rgb(*LEATHER); cr.fill()
    if goggles:
        rounded_rect(cr, -46, -40, 92, 22, 10); cr.set_source_rgb(0.25, 0.25, 0.25); cr.fill()
        for dx in (-20, 20):
            cr.arc(dx, -29, 10, 0, 2 * math.pi); cr.set_source_rgb(0.62, 0.82, 0.92); cr.fill()
    cr.restore()


def officer_cap(cr, x, hy, s, col=OD):
    cr.save(); cr.translate(x, hy); cr.scale(s, s)
    cr.save(); cr.scale(1, 0.35); cr.arc(0, -150, 62, 0, 2 * math.pi); cr.restore()
    cr.set_source_rgb(*col); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(3); cr.stroke()
    rounded_rect(cr, -50, -56, 100, 20, 6); cr.set_source_rgb(*BLACK); cr.fill()
    cr.restore()


def wings_badge(cr, x, y, s=1.0, p=1.0):
    """Generic silver pilot wings (plain shape, not an official insignia)."""
    if p <= 0:
        return
    cr.save(); cr.translate(x, y); k = s * back_out(p); cr.scale(k, k)
    for sgn in (-1, 1):
        cr.move_to(0, 0)
        cr.curve_to(sgn * 60, -40, sgn * 160, -40, sgn * 200, -20)
        cr.curve_to(sgn * 150, 0, sgn * 90, 20, 0, 20); cr.close_path()
        cr.set_source_rgb(*SILVER); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
        for j in range(3):
            cr.move_to(sgn * (60 + j * 40), -10 - j * 4); cr.line_to(sgn * (80 + j * 40), 8)
        cr.set_source_rgb(*SILVER_DK); cr.set_line_width(3); cr.stroke()
    cr.arc(0, 0, 30, 0, 2 * math.pi); cr.set_source_rgb(*SILVER); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    cr.restore()


def gold_medal(cr, x, y, r, p=1.0, t=0.0):
    if p <= 0:
        return
    cr.save(); cr.translate(x, y); k = back_out(p); cr.scale(k, k)
    for dx, c in ((-28, TU_CRIMSON), (28, NAVY)):
        cr.move_to(dx - 26, -r * 2.0); cr.line_to(dx + 26, -r * 2.0); cr.line_to(dx * 0.3 + 18, -r * 0.6)
        cr.line_to(dx * 0.3 - 18, -r * 0.6); cr.close_path(); cr.set_source_rgb(*c); cr.fill()
    cr.arc(0, 0, r, 0, 2 * math.pi); cr.set_source_rgb(*GOLDC); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    cr.arc(0, 0, r * 0.78, 0, 2 * math.pi); cr.set_source_rgb(0.80, 0.58, 0.14); cr.set_line_width(5); cr.stroke()
    text(cr, "2007", 0, r * 0.16, r * 0.42, (0.45, 0.30, 0.05))
    sh = (t * 0.6) % 2.0
    if sh < 1:
        cr.save(); cr.arc(0, 0, r, 0, 2 * math.pi); cr.clip()
        cr.rectangle(-r + sh * 2 * r - 20, -r, 30, 2 * r); cr.set_source_rgba(1, 1, 1, 0.35); cr.fill(); cr.restore()
    cr.restore()


def order_doc(cr, x, y, s=1.0, p=1.0, title="EQUAL TREATMENT"):
    if p <= 0:
        return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.rectangle(-170, -220, 340, 440); cr.set_source_rgba(*PAPER, p); cr.fill_preserve()
    cr.set_source_rgba(*INK, p); cr.set_line_width(5); cr.stroke()
    text(cr, "ORDER", 0, -150, 44, TEXT, alpha=p)
    text(cr, title, 0, -95, 30, MAROON, alpha=p)
    for k in range(5):
        cr.move_to(-120, -40 + k * 40); cr.line_to(120 - (k % 2) * 40, -40 + k * 40)
    cr.set_source_rgba(0.6, 0.6, 0.6, p); cr.set_line_width(5); cr.stroke()
    cr.restore()


def aviator(cr, k, x, y, s, t, pose="rest", walking=False, cap=True):
    """Generic Black cadet/pilot in olive uniform with leather flying helmet (no mouth)."""
    man(cr, x, y, s, t + k * 0.37, suit=OD, tie=OD_DK, skin=CADET_SKINS[k % 5], hair=HAIR_DK, pose=pose,
        walking=walking)
    if cap:
        flight_cap(cr, x, head_y(y, s, t + k * 0.37), s)


def anderson(cr, x, y, s, t, **kw):
    man(cr, x, y, s, t + 0.4, suit=LEATHER, tie=OD_DK, skin=ANDERSON_SKIN, hair=HAIR_DK, **kw)
    hy = head_y(y, s, t + 0.4)
    mustache(cr, x, hy, s, w=22)
    flight_cap(cr, x, hy, s)


def b_davis(cr, x, y, s, t, cap=True, **kw):
    man(cr, x, y, s, t + 0.2, suit=OD, tie=OD_DK, skin=DAVIS_SKIN, hair=HAIR_DK, **kw)
    if cap:
        officer_cap(cr, x, head_y(y, s, t + 0.2), s)


def r_moton(cr, x, y, s, t, **kw):
    man(cr, x, y, s, t + 0.7, suit=CHAR, tie=TU_CRIMSON, skin=MOTON_SKIN, hair=GRAY, **kw)


def e_roosevelt(cr, x, y, s, t, **kw):
    woman(cr, x, y, s, t + 0.3, dress=(0.22, 0.26, 0.40), skin=ER_SKIN, hair=(0.50, 0.40, 0.30), **kw)
    # simple brimmed hat
    hy = y + (-380 + math.sin((t + 0.3) * 2.0) * 2.5) * s
    cr.save(); cr.translate(x, hy); cr.scale(s, s)
    cr.save(); cr.scale(1, 0.28); cr.arc(0, -150, 80, 0, 2 * math.pi); cr.restore()
    cr.set_source_rgb(0.20, 0.20, 0.26); cr.fill()
    cr.arc(0, -42, 40, math.pi, 2 * math.pi); cr.close_path(); cr.set_source_rgb(0.20, 0.20, 0.26); cr.fill()
    cr.restore()


def truman(cr, x, y, s, t, **kw):
    man(cr, x, y, s, t + 0.8, suit=(0.24, 0.26, 0.30), tie=NAVY, skin=TRUMAN_SKIN, hair=GRAY, **kw)
    glasses(cr, x, head_y(y, s, t + 0.8), s)


# ================= SCENES
def s0(cr, t):  # hook: 1941, the Army would not let Black Americans fly its planes; an HBCU in Alabama set out to change that
    i = 0; a, b = scene_bounds(i)
    th = beat(i, "An H.")
    if t < th:
        airfield(cr, t)
        fighter(cr, 1250, 640, 0.9, t=t, tail=SILVER_DK)
        for k in range(3):
            q = prog(t, a + 0.4 + k * 0.15, 0.4)
            if q > 0:
                aviator(cr, k, 330 + k * 200, 1040, 0.55 * back_out(q), t, cap=False)
        pop_text(cr, "1941", 330, 170, 130, t, a + 0.1, color=TU_CRIMSON, outline=WHITE)
        stamp(cr, "NOT ALLOWED", 1250, 380, prog(t, beat(i, "would not"), 0.4), col=RED, size=80)
    else:
        lawn(cr)
        college_hall(cr, 1360, 880, 0.7, 1.0)
        for k in range(3):
            q = prog(t, th + k * 0.15, 0.4)
            if q > 0:
                aviator(cr, k, 330 + k * 200, 1040, 0.55 * back_out(q), t, pose="rest", cap=False)
        pq = prog(t, beat(i, "Alabama"), 0.4)
        if pq > 0:
            panel(cr, 980, 90, 760, 170, TU_CRIMSON, r=24, alpha=pq)
            text(cr, "AN HBCU IN ALABAMA", 1360, 180, 58, WHITE, alpha=pq)
            text(cr, "set out to change that", 1360, 235, 38, GOLDC, alpha=pq)
    sceneout(cr, t, a, b)


def s1(cr, t):  # Tuskegee Institute won a contract to train Black pilots; students and workers helped build Moton Field, named for Robert Russa Moton
    i = 1; a, b = scene_bounds(i)
    tb = beat(i, "Its students")
    tm = beat(i, "named")
    if t < tb:
        lawn(cr)
        college_hall(cr, 600, 880, 0.7, 1.0)
        pop_text(cr, "TUSKEGEE INSTITUTE", 600, 150, 66, t, a + 0.1, color=TU_CRIMSON, outline=WHITE)
        pq = prog(t, beat(i, "contract"), 0.4)
        if pq > 0:
            order_doc(cr, 1400, 520, 1.0, pq, title="ARMY CONTRACT")
        pop_text(cr, "TRAIN BLACK PILOTS", 1400, 880, 56, t, beat(i, "train"), color=TEXT, outline=WHITE)
    elif t < tm:
        airfield(cr, t)
        bp = prog(t, tb, 3.0)
        hangar(cr, 1450, 820, 0.9 * min(1, bp * 1.5))
        for k in range(5):
            q = prog(t, tb + k * 0.15, 0.4)
            if q > 0:
                man_k(cr, k, 240 + k * 170, 1040, 0.5 * back_out(q), t,
                      pose="hold" if (k + int(t * 2)) % 2 else "rest")
        pq = prog(t, beat(i, "Moton Field"), 0.4)
        if pq > 0:
            panel(cr, 1150, 110, 600, 130, TU_CRIMSON, r=24, alpha=pq)
            text(cr, "MOTON FIELD", 1450, 200, 64, WHITE, alpha=pq)
    else:
        bg(cr, (0.96, 0.93, 0.86), (0.92, 0.87, 0.78))
        r_moton(cr, 640, 1060, 1.35, t, pose="rest", pose_to="open", pose_t=prog(t, tm + 0.4, 0.5))
        name_tag(cr, "ROBERT RUSSA MOTON", "Tuskegee's 2nd president", 640, 60, prog(t, beat(i, "Robert"), 0.4), size=50)
        pop_text(cr, "MOTON FIELD", 1420, 300, 80, t, tm, color=TU_CRIMSON, outline=WHITE)
        hangar(cr, 1420, 880, 0.75)
    sceneout(cr, t, a, b)


def s2(cr, t):  # spring 1941: Eleanor Roosevelt climbed into a small plane; pilot Charles "Chief" Anderson; show Black pilots could fly
    i = 2; a, b = scene_bounds(i)
    tp = beat(i, "Her pilot")
    tw = beat(i, "She wanted")
    if t < tp:
        airfield(cr, t)
        biplane(cr, 1250, 760, 1.0, t=t * 0.3)
        q = prog(t, a + 0.1, 0.5)
        e_roosevelt(cr, 520 + 200 * prog(t, beat(i, "climbed"), 1.2), 1040, 0.85 * back_out(q), t,
                    walking=prog(t, beat(i, "climbed"), 1.2) < 1 and t > beat(i, "climbed"))
        name_tag(cr, "ELEANOR ROOSEVELT", "First Lady", 520, 60, prog(t, beat(i, "Eleanor"), 0.4), size=50)
        pop_text(cr, "SPRING 1941", 1500, 200, 70, t, a + 0.2, color=TU_CRIMSON, outline=WHITE)
    elif t < tw:
        bg(cr, (0.96, 0.93, 0.86), (0.92, 0.87, 0.78))
        anderson(cr, 640, 1060, 1.35, t, pose="rest", pose_to="point", pose_t=prog(t, tp + 0.5, 0.5))
        name_tag(cr, 'CHARLES "CHIEF" ANDERSON', "chief flight instructor", 640, 60, prog(t, beat(i, "Charles"), 0.4), size=46)
        biplane(cr, 1450, 520, 0.8, t=t, riders=[(ER_SKIN, (0.20, 0.20, 0.26)), (ANDERSON_SKIN, LEATHER)])
    else:
        sky(cr, t)
        fly = clamp((t - tw) / max(0.1, b - tw))
        biplane(cr, 300 + fly * 1300, 620 - fly * 200, 1.0, rot=-0.10, t=t,
                riders=[(ER_SKIN, (0.20, 0.20, 0.26)), (ANDERSON_SKIN, LEATHER)])
        pq = prog(t, beat(i, "could fly"), 0.4)
        if pq > 0:
            panel(cr, 560, 820, 800, 150, TU_CRIMSON, r=24, alpha=pq)
            text(cr, "BLACK PILOTS CAN FLY", 960, 915, 60, WHITE, alpha=pq)
    sceneout(cr, t, a, b)


def s3(cr, t):  # March 1942 first five cadets earned wings; Benjamin O. Davis Jr.; 1943 led the 99th Fighter Squadron into combat
    i = 3; a, b = scene_bounds(i)
    td = beat(i, "One of them")
    tc = beat(i, "In nineteen forty-three")
    if t < td:
        airfield(cr, t)
        for k in range(5):
            q = prog(t, a + 0.3 + k * 0.15, 0.4)
            if q > 0:
                aviator(cr, k, 400 + k * 280, 1040, 0.55 * back_out(q), t, cap=False)
                wings_badge(cr, 400 + k * 280, 1040 - 300 * 0.55, 0.12, prog(t, beat(i, "wings") + k * 0.1, 0.4))
        pop_text(cr, "MARCH 1942", 960, 150, 90, t, a + 0.1, color=TU_CRIMSON, outline=WHITE)
        pop_text(cr, "FIRST 5 PILOTS", 960, 260, 60, t, beat(i, "first five"), color=TEXT, outline=WHITE)
        wings_badge(cr, 960, 420, 0.9, prog(t, beat(i, "wings"), 0.5))
    elif t < tc:
        bg(cr, (0.96, 0.93, 0.86), (0.92, 0.87, 0.78))
        b_davis(cr, 640, 1060, 1.35, t, pose="rest", pose_to="hold", pose_t=prog(t, td + 0.6, 0.5))
        name_tag(cr, "BENJAMIN O. DAVIS JR.", "first class, 1942", 640, 60, prog(t, beat(i, "Benjamin"), 0.4), size=50)
        wings_badge(cr, 1400, 400, 0.9, prog(t, td, 0.5))
    else:
        sky(cr, t)
        for k in range(3):
            fx = ((t - tc) * 260 + k * 700) % 2300 - 200
            fighter(cr, fx, 220 + k * 170, 0.55, t=t, tail=SILVER_DK)
        q = prog(t, tc, 0.4)
        b_davis(cr, 300, 1070, 0.75 * back_out(q), t, pose="point")
        pq = prog(t, beat(i, "ninety-ninth"), 0.4)
        if pq > 0:
            panel(cr, 900, 820, 900, 150, NAVY, r=24, alpha=pq)
            text(cr, "99th FIGHTER SQUADRON", 1350, 905, 56, WHITE, alpha=pq)
            text(cr, "into combat, 1943", 1350, 950, 34, GOLDC, alpha=pq)
    sceneout(cr, t, a, b)


def s4(cr, t):  # 332nd Fighter Group painted tails red, guarded American bombers over Europe; the Red Tails
    i = 4; a, b = scene_bounds(i)
    tp = beat(i, "they painted")
    tg = beat(i, "guarded")
    if t < tp:
        airfield(cr, t)
        fighter(cr, 1200, 680, 1.0, t=0, tail=SILVER_DK)
        for k in range(3):
            q = prog(t, a + 0.2 + k * 0.15, 0.4)
            if q > 0:
                aviator(cr, k + 1, 260 + k * 190, 1040, 0.55 * back_out(q), t)
        pop_text(cr, "332nd FIGHTER GROUP", 960, 150, 72, t, a + 0.1, color=NAVY, outline=WHITE)
    elif t < tg:
        airfield(cr, t)
        p = prog(t, tp, 1.2)
        col = tuple(SILVER_DK[j] + (TAIL_RED[j] - SILVER_DK[j]) * p for j in range(3))
        fighter(cr, 1100, 680, 1.15, t=0, tail=col)
        aviator(cr, 2, 470, 1040, 0.6, t, pose="point")
        pop_text(cr, "TAILS PAINTED RED", 960, 150, 72, t, beat(i, "red") - 0.1, color=TAIL_RED, outline=WHITE)
    else:
        sky(cr, t)
        dx = math.sin(t * 0.7) * 30
        bomber(cr, 1050 + dx, 560, 0.9, t)
        for k, (fx, fy) in enumerate(((560, 300), (1550, 330), (520, 820), (1580, 840))):
            fighter(cr, fx + dx + math.sin(t * 1.3 + k) * 12, fy + math.cos(t * 1.1 + k) * 10, 0.45, t=t)
        pq = prog(t, beat(i, "Red Tails"), 0.4)
        if pq > 0:
            panel(cr, 610, 60, 700, 150, TAIL_RED, r=24, alpha=pq)
            text(cr, "THE RED TAILS", 960, 160, 76, WHITE, alpha=pq)
        pop_text(cr, "OVER EUROPE", 960, 1010, 56, t, beat(i, "Europe") - 0.1, color=TEXT, outline=WHITE)
    sceneout(cr, t, a, b)


def s5(cr, t):  # Bo: part nobody tells you; nearly 1,000 pilots; 1948 Truman equal-treatment order; 1954 Davis first Black Air Force general
    i = 5; a, b = scene_bounds(i)
    tn = beat(i, "Nearly")
    tt = beat(i, "In nineteen forty-eight")
    td = beat(i, "And in")
    if t < tn:
        bg(cr)
        bo(cr, 960, 1050, 0.56, t, pose="think", talk=False, brow=0.6)
        pop_text(cr, "THE PART NOBODY TELLS YOU", W / 2, 140, 84, t, a + 0.15, color=MAROON, outline=WHITE)
    elif t < tt:
        airfield(cr, t)
        n = int(30 * prog(t, tn, 1.5))
        for k in range(n):
            col, row = k % 10, k // 10
            aviator(cr, k, 260 + col * 155 + row * 40, 1060 - row * 90, 0.30 - row * 0.03, t)
        pq = prog(t, tn + 0.2, 0.4)
        if pq > 0:
            panel(cr, 560, 80, 800, 170, TU_CRIMSON, r=24, alpha=pq)
            text(cr, "~1,000 PILOTS", 960, 180, 80, WHITE, alpha=pq)
            text(cr, "trained at Tuskegee", 960, 232, 36, GOLDC, alpha=pq)
    elif t < td:
        bg(cr, (0.92, 0.90, 0.86), (0.86, 0.82, 0.74))
        truman(cr, 620, 1060, 1.3, t, pose="rest", pose_to="write", pose_t=prog(t, beat(i, "ordered"), 0.5))
        name_tag(cr, "PRESIDENT HARRY TRUMAN", "1948", 620, 60, prog(t, beat(i, "Truman"), 0.4), size=48)
        order_doc(cr, 1400, 560, 1.0, prog(t, beat(i, "ordered"), 0.5))
        pop_text(cr, "ARMED FORCES", 1400, 880, 56, t, beat(i, "armed"), color=TEXT, outline=WHITE)
    else:
        bg(cr, (0.88, 0.92, 0.98), (0.80, 0.86, 0.94))
        b_davis(cr, 640, 1060, 1.35, t, pose="rest", pose_to="open", pose_t=prog(t, beat(i, "first Black"), 0.5))
        name_tag(cr, "BENJAMIN O. DAVIS JR.", "first Black Air Force general", 640, 60, prog(t, td, 0.4), size=48)
        pop_text(cr, "1954", 1400, 300, 140, t, beat(i, "fifty-four") - 0.2, color=NAVY, outline=WHITE)
        sq = prog(t, beat(i, "general"), 0.4)
        if sq > 0:
            cr.save(); cr.translate(1400, 520); k = back_out(sq); cr.scale(k, k)
            pts = []
            for j in range(10):
                r = 70 if j % 2 == 0 else 28; ang = -math.pi / 2 + j * math.pi / 5
                pts.append((r * math.cos(ang), r * math.sin(ang)))
            cr.move_to(*pts[0])
            for p in pts[1:]:
                cr.line_to(*p)
            cr.close_path(); cr.set_source_rgb(*SILVER); cr.fill_preserve()
            cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke(); cr.restore()
    sceneout(cr, t, a, b)


def s6(cr, t):  # 2007 Congressional Gold Medal; CTA
    i = 6; a, b = scene_bounds(i)
    tq = beat(i, "Which")
    if t < tq:
        bg(cr, (0.96, 0.93, 0.86), (0.92, 0.87, 0.78))
        capitol(cr, 1450, 900, 0.7)
        for k in range(4):
            q = prog(t, a + 0.3 + k * 0.15, 0.4)
            if q > 0:
                aviator(cr, k, 220 + k * 170, 1050, 0.5 * back_out(q), t, cap=False)
        gold_medal(cr, 1000, 520, 150, prog(t, beat(i, "Congressional"), 0.6), t)
        pop_text(cr, "CONGRESSIONAL GOLD MEDAL", W / 2, 120, 66, t, beat(i, "Congressional"), color=TEXT, outline=WHITE)
    else:
        bg(cr)
        bo(cr, 420, 1020, 0.6, t, pose="point", pose_to="wave", pose_t=prog(t, tq + 0.8, 0.5), talk=False)
        text(cr, "Which HBCU legend", 1250, 420, 70, TEXT, alpha=prog(t, tq, 0.4))
        text(cr, "should we cover next?", 1250, 515, 66, TU_CRIMSON, alpha=prog(t, tq, 0.4))
        pop_text(cr, "Tell us in the comments", 1250, 680, 56, t, tq + 0.6)
    k = max(0, (t - (b - 0.8)) / 0.8)
    if k > 0:
        cr.set_source_rgba(*BG, k); cr.paint()
    sceneout(cr, t, a, 1e9)


def thumb_hero(cr, x, y, r):
    """Hero object: a red-tailed fighter."""
    fighter(cr, x, y, r / 330, rot=-0.12, t=0.0)


SCENES = [s0, s1, s2, s3, s4, s5, s6]
