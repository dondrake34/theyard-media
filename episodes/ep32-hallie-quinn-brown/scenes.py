"""Ep32 scenes: Hallie Quinn Brown. Parents had been enslaved; Pittsburgh; Ontario; Wilberforce 1873; taught on plantations
in South Carolina and Mississippi, class of older adults; elocution; dean of Allen University; Tuskegee under Booker T.
Washington; 1893 professor of elocution at Wilberforce; Europe lecture tour raising money; performed for Queen Victoria;
women's clubs; NACW president 1920-1924; Homespun Heroines 1926; Hallie Q. Brown community center, Saint Paul.
Helpers carried over from ep31. No mouths, no lips. Wilberforce colours (green and gold) only; no logos or seals."""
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


def novel(cr, x, y, s, title, col, p=1.0, sub=None, rot=0.0, size=46):
    """Plain closed book with the title as text (no real cover art)."""
    if p <= 0:
        return
    cr.save(); cr.translate(x, y); cr.rotate(rot); k = s * back_out(p); cr.scale(k, k)
    rounded_rect(cr, -150, -210, 300, 420, 12); cr.set_source_rgb(*col); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    cr.rectangle(-150, -210, 30, 420); cr.set_source_rgba(0, 0, 0, 0.25); cr.fill()
    words = title.split()
    for j, wd in enumerate(words):
        text(cr, wd, 15, -90 + j * 70, size, WHITE)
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




# ================= EP30 PROPS AND PEOPLE
TSU_BLUE = (0.05, 0.22, 0.55)     # Tennessee State colours (blue and white); no logos or seals
TSU_LT = (0.55, 0.70, 0.92)
OP_SKIN = (0.40, 0.26, 0.17)
OP_DRESS = (0.82, 0.36, 0.20)     # 1970s orange
OP_DRESS2 = (0.30, 0.18, 0.42)    # later years, purple
VERNON_SKIN = (0.30, 0.20, 0.14)
STUDIO = (0.16, 0.18, 0.24)
ONAIR = (0.85, 0.12, 0.12)


def oprah(cr, x, y, s=1.0, t=0.0, older=False, gown=False, **kw):
    """Oprah Winfrey: stylized figure (no mouth, no lips). Young: round 1970s afro. older: shoulder-length waves."""
    if s <= 0.01:
        return
    hy = head_y(y, s, t + 1.7)
    if not older:   # afro behind the head
        cr.save(); cr.translate(x, hy); cr.scale(s, s)
        cr.arc(0, -12, 78, 0, 2 * math.pi); cr.set_source_rgb(*HAIR_DK); cr.fill()
        cr.restore()
    dress = (0.10, 0.10, 0.14) if gown else (OP_DRESS2 if older else OP_DRESS)
    woman(cr, x, y, s, t, dress=dress, skin=OP_SKIN, hair=HAIR_DK, **kw)
    cr.save(); cr.translate(x, hy); cr.scale(s, s)
    if older:
        for sd in (-1, 1):
            cr.move_to(sd * 30, -46); cr.curve_to(sd * 80, -40, sd * 70, 30, sd * 62, 60)
            cr.line_to(sd * 46, 50); cr.curve_to(sd * 52, 0, sd * 50, -20, sd * 20, -40); cr.close_path()
            cr.set_source_rgb(*HAIR_DK); cr.fill()
        cr.arc(0, -10, 50, math.pi * 1.08, math.pi * 1.92); cr.set_source_rgb(*HAIR_DK); cr.set_line_width(18); cr.stroke()
    else:
        cr.arc(0, -10, 50, math.pi * 1.05, math.pi * 1.95); cr.set_source_rgb(*HAIR_DK); cr.set_line_width(16); cr.stroke()
    cr.restore()


def vernon(cr, x, y, s=1.0, t=0.0, pose="rest", **kw):
    """Her father, Vernon Winfrey: stylized man, mustache (no mouth)."""
    man(cr, x, y, s, t, suit=(0.30, 0.24, 0.18), tie=MAROON, skin=VERNON_SKIN, hair=HAIR_DK, pose=pose, **kw)
    mustache(cr, x, head_y(y, s, t), s)


def professor(cr, x, y, s=1.0, t=0.0, pose="rest", **kw):
    man(cr, x, y, s, t + 0.6, suit=CHAR, tie=TSU_BLUE, skin=(0.34, 0.22, 0.15), hair=GRAY, pose=pose, **kw)
    glasses(cr, x, head_y(y, s, t + 0.6), s)


def tsu_panel(cr, x, y, p, top="TENNESSEE STATE", sub="UNIVERSITY", w=760):
    if p <= 0:
        return
    panel(cr, x - w / 2, y, w, 160, TSU_BLUE, r=24, alpha=p)
    cr.rectangle(x - w / 2 + 20, y + 146, w - 40, 6); cr.set_source_rgba(1, 1, 1, p); cr.fill()
    text(cr, top, x, y + 85, 66, WHITE, alpha=p)
    text(cr, sub, x, y + 135, 38, TSU_LT, alpha=p)


def tv_set(cr, x, y, s=1.0, p=1.0, screen=None, t=0.0):
    """1970s wood-cabinet TV. screen(cr) draws inside a 360x250 box centred at 0,0."""
    if p <= 0:
        return
    cr.save(); cr.translate(x, y); k = s * back_out(p); cr.scale(k, k)
    for dx in (-60, 60):
        cr.move_to(dx * 0.4, -170); cr.line_to(dx * 1.6, -290)
    cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    rounded_rect(cr, -250, -170, 500, 340, 30); cr.set_source_rgb(*WOOD); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    rounded_rect(cr, -210, -135, 360, 270, 40); cr.set_source_rgb(0.20, 0.24, 0.26); cr.fill()
    cr.save(); rounded_rect(cr, -200, -125, 340, 250, 36); cr.clip()
    cr.translate(-30, 0)
    if screen:
        screen(cr)
    else:
        cr.rectangle(-200, -140, 400, 280); cr.set_source_rgb(0.55, 0.62, 0.66); cr.fill()
    cr.restore()
    for j in range(2):
        cr.arc(200, -60 + j * 80, 20, 0, 2 * math.pi); cr.set_source_rgb(*WOOD_DK); cr.fill()
    cr.restore()


def mic(cr, x, y, s=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.rectangle(-6, 0, 12, 140); cr.set_source_rgb(0.30, 0.30, 0.32); cr.fill()
    rounded_rect(cr, -34, -90, 68, 110, 30); cr.set_source_rgb(0.62, 0.62, 0.66); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    for j in range(5):
        cr.move_to(-24, -70 + j * 18); cr.line_to(24, -70 + j * 18)
    cr.set_source_rgba(0, 0, 0, 0.35); cr.set_line_width(3); cr.stroke()
    cr.restore()


def onair(cr, x, y, t, p=1.0, label="ON AIR"):
    if p <= 0:
        return
    lit = 0.6 + 0.4 * (math.sin(t * 6) > -0.3)
    panel(cr, x - 160, y - 55, 320, 110, (0.25, 0.06, 0.06), r=18, alpha=p)
    text(cr, label, x, y + 22, 62, (1.0, 0.30 * lit + 0.2, 0.25), alpha=p * lit)


def phone(cr, x, y, s=1.0, t=0.0, ring=0.0):
    cr.save(); cr.translate(x, y)
    if ring > 0:
        cr.rotate(math.sin(t * 40) * 0.08 * ring)
    cr.scale(s, s)
    cr.move_to(-120, 60); cr.line_to(-90, -40); cr.line_to(90, -40); cr.line_to(120, 60); cr.close_path()
    cr.set_source_rgb(0.12, 0.12, 0.14); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    cr.arc(0, 10, 38, 0, 2 * math.pi); cr.set_source_rgb(0.85, 0.85, 0.85); cr.fill()
    rounded_rect(cr, -140, -90, 280, 50, 25); cr.set_source_rgb(0.12, 0.12, 0.14); cr.fill()
    cr.restore()
    if ring > 0:
        for j in range(3):
            r = 150 + j * 40 + (t * 120) % 40
            cr.arc(x, y - 20, r * s, -2.4, -0.7); cr.set_source_rgba(*ONAIR, 0.6 * ring); cr.set_line_width(6); cr.stroke()


def news_desk(cr, x, y, w=1100, label="EVENING NEWS"):
    cr.rectangle(x - w / 2, y, w, 200); cr.set_source_rgb(*TSU_BLUE); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    cr.rectangle(x - w / 2, y, w, 26); cr.set_source_rgb(0.85, 0.85, 0.88); cr.fill()
    text(cr, label, x, y + 130, 64, WHITE)


def studio(cr):
    bg(cr, STUDIO, (0.10, 0.11, 0.15))
    for j in range(6):
        cr.arc(260 + j * 280, 60, 30, 0, 2 * math.pi); cr.set_source_rgba(1, 0.95, 0.75, 0.8); cr.fill()
    g = cairo.RadialGradient(960, 620, 80, 960, 620, 760)
    g.add_color_stop_rgba(0, 0.45, 0.55, 0.75, 0.55); g.add_color_stop_rgba(1, 0.45, 0.55, 0.75, 0)
    cr.set_source(g); cr.paint()


def camera(cr, x, y, s=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    for dx in (-80, 0, 80):
        cr.move_to(0, -60); cr.line_to(dx, 120)
    cr.set_source_rgb(*INK); cr.set_line_width(10); cr.stroke()
    rounded_rect(cr, -110, -200, 220, 140, 14); cr.set_source_rgb(0.30, 0.30, 0.34); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    cr.rectangle(-190, -170, 80, 80); cr.set_source_rgb(0.18, 0.18, 0.2); cr.fill()
    cr.arc(80, -180, 10, 0, 2 * math.pi); cr.set_source_rgb(*ONAIR); cr.fill()
    cr.restore()


def trophy(cr, x, y, s=1.0, p=1.0):
    if p <= 0:
        return
    cr.save(); cr.translate(x, y); k = s * back_out(p); cr.scale(k, k)
    cr.rectangle(-60, 40, 120, 40); cr.set_source_rgb(*WOOD_DK); cr.fill()
    cr.rectangle(-14, -10, 28, 50); cr.set_source_rgb(*GOLDC); cr.fill()
    cr.move_to(-80, -140); cr.line_to(80, -140); cr.curve_to(80, -40, 30, -10, 0, -10); cr.curve_to(-30, -10, -80, -40, -80, -140)
    cr.close_path(); cr.set_source_rgb(*GOLDC); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    for sd in (-1, 1):
        cr.arc(sd * 92, -100, 28, 0, 2 * math.pi); cr.set_source_rgb(*INK); cr.set_line_width(8); cr.stroke()
    cr.restore()


def podium(cr, x, y, s=1.0, col=TSU_BLUE):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.move_to(-110, -220); cr.line_to(110, -220); cr.line_to(85, 0); cr.line_to(-85, 0); cr.close_path()
    cr.set_source_rgb(*col); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    cr.rectangle(-130, -250, 260, 34); cr.set_source_rgb(*WOOD); cr.fill_preserve(); cr.stroke()
    cr.restore()
    mic(cr, x + 30 * s, y - 330 * s, 0.6 * s)


def credit_bar(cr, x, y, w, p_fill, p_show, t):
    """Degree progress bar that stops one notch short."""
    if p_show <= 0:
        return
    n = 20
    panel(cr, x - w / 2 - 20, y - 70, w + 40, 140, WHITE, r=20, alpha=p_show)
    cw = w / n
    filled = int(round((n - 1) * ease(p_fill)))
    for j in range(n):
        if j < filled:
            col = TSU_BLUE
        else:
            col = (0.85, 0.85, 0.85)
        rounded_rect(cr, x - w / 2 + j * cw + 4, y - 40, cw - 8, 80, 8)
        cr.set_source_rgba(*col, p_show); cr.fill()
    if p_fill >= 1:
        bl = 0.5 + 0.5 * math.sin(t * 8)
        rounded_rect(cr, x - w / 2 + (n - 1) * cw + 4, y - 40, cw - 8, 80, 8)
        cr.set_source_rgba(*RED, bl); cr.set_line_width(6); cr.stroke()


def diploma(cr, x, y, s=1.0, p=1.0, rot=-0.05):
    if p <= 0:
        return
    cr.save(); cr.translate(x, y); cr.rotate(rot); k = s * back_out(p); cr.scale(k, k)
    cr.rectangle(-220, -150, 440, 300); cr.set_source_rgb(*PAPER); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    cr.rectangle(-200, -130, 400, 260); cr.set_source_rgb(*TSU_BLUE); cr.set_line_width(4); cr.stroke()
    text(cr, "DEGREE", 0, -50, 56, TSU_BLUE)
    for j in range(3):
        cr.move_to(-140, 10 + j * 30); cr.line_to(140, 10 + j * 30)
    cr.set_source_rgba(0, 0, 0, 0.3); cr.set_line_width(4); cr.stroke()
    cr.arc(140, 100, 36, 0, 2 * math.pi); cr.set_source_rgb(*GOLDC); cr.fill()
    cr.restore()


def tape(cr, x, y, s=1.0, p=1.0, label="SHOW", rot=0.0):
    """Generic video cassette (no brand)."""
    if p <= 0:
        return
    cr.save(); cr.translate(x, y); cr.rotate(rot); k = s * back_out(p); cr.scale(k, k)
    rounded_rect(cr, -150, -90, 300, 180, 12); cr.set_source_rgb(0.12, 0.12, 0.14); cr.fill()
    rounded_rect(cr, -110, -70, 220, 60, 6); cr.set_source_rgb(*PAPER); cr.fill()
    text(cr, label, 0, -28, 36, TEXT)
    for dx in (-60, 60):
        cr.arc(dx, 40, 26, 0, 2 * math.pi); cr.set_source_rgb(0.85, 0.85, 0.85); cr.fill()
    cr.restore()


def audience(cr, t, y, n=9, s=0.42, start=0.0):
    for k in range(n):
        q = prog(t, start + k * 0.05, 0.4)
        if q <= 0:
            continue
        x = 140 + k * 205; sk = s * back_out(q); tk = t + k * 0.41 if k % 2 else t + k * 0.37
        if k % 2:
            woman_k(cr, k, x, y, sk, t)
        else:
            man_k(cr, k, x, y, sk, t)
        grad_cap(cr, x, head_y(y, sk, tk), sk)


def tv_oprah_screen(t):
    def f(cr):
        cr.rectangle(-200, -140, 400, 280); cr.set_source_rgb(0.30, 0.40, 0.58); cr.fill()
        cr.save(); cr.translate(0, 0)
        oprah(cr, 0, 270, 0.55, t, pose="rest")
        cr.restore()
    return f




# ================= EP31 PEOPLE AND PROPS
JAG_SKIN = (0.34, 0.22, 0.15)
CW_SKIN = (0.58, 0.42, 0.30)
KH_SKIN = (0.40, 0.27, 0.18)
SPEL_LT = (0.62, 0.76, 0.92)
SEPIA = (0.80, 0.68, 0.50)
JAG_DRESS = (0.20, 0.24, 0.40)
CW_DRESS = (0.30, 0.20, 0.36)


def granderson(cr, x, y, s, t, cap=False, **kw):
    """Jane Anna Granderson: stylized young woman, navy dress (no mouth)."""
    if s <= 0.01:
        return
    woman(cr, x, y, s, t + 0.3, dress=JAG_DRESS, skin=JAG_SKIN, hair=HAIR_DK, **kw)
    if cap:
        grad_cap(cr, x, head_y(y, s, t + 0.3), s)


def claudia(cr, x, y, s, t, cap=False, **kw):
    """Claudia White: stylized young woman, plum dress, lighter brown skin (no mouth)."""
    if s <= 0.01:
        return
    woman(cr, x, y, s, t + 1.1, dress=CW_DRESS, skin=CW_SKIN, hair=HAIR_DK, **kw)
    if cap:
        grad_cap(cr, x, head_y(y, s, t + 1.1), s)


def harreld(cr, x, y, s, t, **kw):
    """Kemper Harreld: stylized music professor, mustache (no mouth)."""
    man(cr, x, y, s, t + 0.8, suit=NAVY, tie=SPEL_BLUE, skin=KH_SKIN, hair=HAIR_DK, **kw)
    mustache(cr, x, head_y(y, s, t + 0.8), s, w=22)


def note(cr, x, y, s=1.0, alpha=1.0):
    if alpha <= 0:
        return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.save(); cr.translate(0, 0); cr.rotate(-0.4); cr.scale(1.3, 1); cr.arc(0, 0, 18, 0, 2 * math.pi); cr.restore()
    cr.set_source_rgba(*INK, alpha); cr.fill()
    cr.rectangle(18, -90, 7, 90); cr.fill()
    cr.move_to(25, -90); cr.curve_to(50, -70, 60, -50, 40, -30); cr.set_line_width(7); cr.stroke()
    cr.restore()


def sign(cr, s1, s2, x, y, p, w=820, col=SPEL_BLUE):
    if p <= 0:
        return
    k = back_out(p)
    cr.save(); cr.translate(x, y); cr.scale(k, k)
    panel(cr, -w / 2, -80, w, 160 if s2 else 110, col, r=18, lw=5)
    text(cr, s1, 0, -4 if s2 else 2, 58, WHITE)
    if s2:
        text(cr, s2, 0, 58, 40, SPEL_LT)
    cr.restore()


def diploma2(cr, x, y, s=1.0, p=1.0, rot=-0.05, label="DEGREE", col=SPEL_BLUE, size=56):
    if p <= 0:
        return
    cr.save(); cr.translate(x, y); cr.rotate(rot); k = s * back_out(p); cr.scale(k, k)
    cr.rectangle(-220, -150, 440, 300); cr.set_source_rgb(*PAPER); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    cr.rectangle(-200, -130, 400, 260); cr.set_source_rgb(*col); cr.set_line_width(4); cr.stroke()
    text(cr, label, 0, -50, size, col)
    for j in range(3):
        cr.move_to(-140, 10 + j * 30); cr.line_to(140, 10 + j * 30)
    cr.set_source_rgba(0, 0, 0, 0.3); cr.set_line_width(4); cr.stroke()
    cr.arc(140, 100, 36, 0, 2 * math.pi); cr.set_source_rgb(*GOLDC); cr.fill()
    cr.restore()


def counter_box(cr, x, y, n, label, p):
    if p <= 0:
        return
    panel(cr, x - 270, y - 150, 540, 300, WHITE, r=24, alpha=p)
    text(cr, str(n), x, y + 30, 150, RED, alpha=p)
    text(cr, label, x, y + 115, 44, TEXT, alpha=p)


def portrait(cr, x, y, s, t, p=1.0):
    """Sepia-toned framed portrait of the two graduates (stylized figures, not a photo)."""
    if p <= 0:
        return
    k = back_out(p)
    cr.save(); cr.translate(x, y); cr.scale(s * k, s * k)
    rounded_rect(cr, -330, -420, 660, 760, 12); cr.set_source_rgb(*WOOD_DK); cr.fill()
    cr.rectangle(-290, -380, 580, 680); cr.set_source_rgb(*SEPIA); cr.fill()
    cr.save(); cr.rectangle(-290, -380, 580, 680); cr.clip()
    woman(cr, -120, 360, 0.95, 0.0, dress=(0.36, 0.28, 0.20), skin=(0.46, 0.34, 0.24), hair=(0.22, 0.16, 0.10))
    woman(cr, 120, 360, 0.95, 0.0, dress=(0.40, 0.31, 0.22), skin=(0.60, 0.46, 0.33), hair=(0.22, 0.16, 0.10))
    cr.restore()
    cr.set_source_rgba(0.45, 0.32, 0.18, 0.18); cr.rectangle(-290, -380, 580, 680); cr.fill()
    cr.restore()


def door(cr, x, y, s, open_p, t):
    """Big doorway with a light behind it; open_p swings the door open."""
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.rectangle(-180, -520, 360, 520); cr.set_source_rgb(1.0, 0.94, 0.72); cr.fill()
    g = cairo.RadialGradient(0, -260, 20, 0, -260, 520)
    g.add_color_stop_rgba(0, 1, 0.95, 0.7, 0.6 * open_p); g.add_color_stop_rgba(1, 1, 0.9, 0.6, 0)
    cr.set_source(g); cr.rectangle(-700, -800, 1400, 900); cr.fill()
    w = 360 * (1 - 0.85 * ease(open_p))
    cr.rectangle(-180, -520, w, 520); cr.set_source_rgb(*SPEL_BLUE); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    cr.rectangle(-200, -545, 400, 545); cr.set_source_rgb(*INK); cr.set_line_width(14); cr.stroke()
    cr.restore()


def two_halls(cr, t, p1, p2, p_arrow):
    lawn(cr)
    college_hall(cr, 520, 880, 0.62, p1)
    college_hall(cr, 1400, 880, 0.62, p2)
    sign(cr, "SPELMAN", "WOMEN", 520, 140, p1, w=480)
    sign(cr, "ATLANTA BAPTIST", "COLLEGE (MEN)", 1400, 140, p2, w=560, col=MH_MAROON)
    if p_arrow > 0:
        arrow(cr, 820, 560, 1100, 560, p_arrow, col=GOLDC)
        arrow(cr, 1100, 640, 820, 640, p_arrow, col=GOLDC)


# ================= SCENES
# ================= EP32 PEOPLE AND PROPS
HQB_SKIN = (0.30, 0.20, 0.14)
HQB_DRESS = (0.12, 0.34, 0.24)
HQB_DRESS2 = (0.30, 0.16, 0.30)
QV_DRESS = (0.12, 0.12, 0.14)
NACW_PURPLE = (0.36, 0.20, 0.46)


def hallie(cr, x, y, s, t, cap=False, older=False, **kw):
    """Hallie Quinn Brown: stylized woman, green dress (no mouth, no lips). older=True: gray hair, plum dress."""
    if s <= 0.01:
        return
    woman(cr, x, y, s, t + 0.6, dress=HQB_DRESS2 if older else HQB_DRESS, skin=HQB_SKIN,
          hair=(0.62, 0.62, 0.62) if older else HAIR_DK, **kw)
    if cap:
        grad_cap(cr, x, head_y(y, s, t + 0.6), s)


def queen(cr, x, y, s, t, **kw):
    """Queen Victoria: stylized older woman in black with a white veil and small crown (no mouth)."""
    if s <= 0.01:
        return
    woman(cr, x, y, s, t + 1.3, dress=QV_DRESS, skin=SKIN_LT, hair=(0.55, 0.52, 0.50), crown=True, veil=True, **kw)


def throne(cr, x, y, s=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    rounded_rect(cr, -120, -520, 240, 520, 30); cr.set_source_rgb(0.55, 0.10, 0.16); cr.fill_preserve()
    cr.set_source_rgb(*GOLDC); cr.set_line_width(10); cr.stroke()
    cr.restore()


def route(cr, t, stops, start, step=0.7, y=560):
    """Stops: list of (x, label). Dots appear in order with a dashed line between them."""
    for j, (x, lab) in enumerate(stops):
        q = prog(t, start + j * step, 0.4)
        if q <= 0:
            continue
        if j > 0:
            x0 = stops[j - 1][0]
            cr.move_to(x0, y); cr.line_to(x0 + (x - x0) * ease(q), y)
            cr.set_source_rgb(*INK); cr.set_line_width(8); cr.set_dash([24, 16]); cr.stroke(); cr.set_dash([])
        cr.arc(x, y, 30 * back_out(q), 0, 2 * math.pi); cr.set_source_rgb(*WU_GREEN); cr.fill_preserve()
        cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
        text(cr, lab, x, y + 110, 52, TEXT, alpha=q)


def cabin_school(cr, x, y, s=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.rectangle(-260, -260, 520, 260); cr.set_source_rgb(*WOOD); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    for j in range(1, 6):
        cr.move_to(-260, -260 + j * 43); cr.line_to(260, -260 + j * 43)
    cr.set_source_rgb(*WOOD_DK); cr.set_line_width(3); cr.stroke()
    cr.move_to(-300, -260); cr.line_to(0, -400); cr.line_to(300, -260); cr.close_path()
    cr.set_source_rgb(*WOOD_DK); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    cr.rectangle(-50, -150, 100, 150); cr.set_source_rgb(0.25, 0.18, 0.12); cr.fill()
    cr.restore()


def cotton_rows(cr, y=900):
    for r in range(3):
        yy = y + 40 + r * 50
        for k in range(22):
            cr.arc(40 + k * 90 + (r % 2) * 45, yy, 12, 0, 2 * math.pi)
            cr.set_source_rgb(0.97, 0.97, 0.95); cr.fill()


def ship(cr, x, y, s, t):
    cr.save(); cr.translate(x, y + math.sin(t * 2.0) * 8); cr.scale(s, s)
    cr.move_to(-320, -60); cr.line_to(320, -60); cr.line_to(250, 40); cr.line_to(-250, 40); cr.close_path()
    cr.set_source_rgb(0.18, 0.18, 0.22); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    cr.rectangle(-200, -130, 360, 70); cr.set_source_rgb(0.95, 0.94, 0.90); cr.fill_preserve(); cr.stroke()
    for j, xx in enumerate((-110, 40)):
        cr.rectangle(xx, -250, 60, 120); cr.set_source_rgb(*RED); cr.fill_preserve(); cr.stroke()
        q = (t * 0.6 + j * 0.5) % 1.0
        cr.arc(xx + 30 + q * 60, -280 - q * 120, 26 + q * 30, 0, 2 * math.pi)
        cr.set_source_rgba(0.85, 0.85, 0.85, 0.7 * (1 - q)); cr.fill()
    cr.restore()


def club_banner(cr, x, y, p, l1, l2, w=1100):
    if p <= 0:
        return
    k = back_out(p)
    cr.save(); cr.translate(x, y); cr.scale(k, k)
    panel(cr, -w / 2, -90, w, 190, NACW_PURPLE, r=20)
    text(cr, l1, 0, -10, 52, WHITE)
    text(cr, l2, 0, 60, 52, GOLDC)
    cr.restore()


def center_bldg(cr, x, y, s, p):
    if p <= 0:
        return
    k = back_out(p)
    cr.save(); cr.translate(x, y); cr.scale(s * k, s * k)
    cr.rectangle(-420, -360, 840, 360); cr.set_source_rgb(*BRICK); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    for r in range(2):
        for c in range(5):
            if r == 1 and c == 2:
                continue
            cr.rectangle(-360 + c * 150, -320 + r * 150, 90, 100); cr.set_source_rgb(0.80, 0.90, 0.98); cr.fill_preserve()
            cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    cr.rectangle(-60, -150, 120, 150); cr.set_source_rgb(*WOOD_DK); cr.fill_preserve(); cr.stroke()
    panel(cr, -330, -470, 660, 100, WHITE, r=14)
    text(cr, "HALLIE Q. BROWN", 0, -405, 54, WU_GREEN)
    cr.restore()


# ================= SCENES
def s0(cr, t):  # hook: parents had been enslaved; later performed for Queen Victoria; story runs through an HBCU in Ohio
    i = 0; a, b = scene_bounds(i)
    ty = beat(i, "Years later")
    to = beat(i, "And her")
    if t < ty:
        bg(cr, (0.93, 0.90, 0.84), (0.86, 0.80, 0.70))
        man(cr, 760, 1060, 1.0, t, suit=CLOTHES[0], tie=CLOTHES[0], skin=SKINS[1], hair=HAIR_DK)
        woman(cr, 1160, 1060, 1.0, t, dress=CLOTHES[4], skin=SKINS[3], hair=HAIR_DK)
        pop_text(cr, "HER PARENTS", 960, 150, 90, t, a + 0.1, color=TEXT, outline=WHITE)
        stamp(cr, "HAD BEEN ENSLAVED", 960, 300, prog(t, beat(i, "enslaved") - 0.1, 0.4), col=RED, size=64)
    elif t < to:
        stage(cr, t, 1.0)
        throne(cr, 1450, 860, 0.8)
        queen(cr, 1450, 1000, 0.9, t)
        hallie(cr, 640, 1040, 1.15, t, pose="rest", pose_to="open", pose_t=prog(t, beat(i, "perform"), 0.5))
        name_tag(cr, "HALLIE QUINN", "BROWN", 640, 110, prog(t, beat(i, "Hallie"), 0.4), size=54)
        name_tag(cr, "QUEEN", "VICTORIA", 1450, 110, prog(t, beat(i, "Queen") - 0.1, 0.4), size=54)
    else:
        lawn(cr)
        map_ohio(cr, t, to)
        wu_panel(cr, 560, 300, prog(t, to + 0.3, 0.4))
        pop_text(cr, "AN HBCU IN OHIO", 560, 560, 72, t, beat(i, "H.") - 0.1, color=WU_GREEN, outline=WHITE)
        hallie(cr, 560, 1060, 0.7, t, walking=True)
    sceneout(cr, t, a, b)


def s1(cr, t):  # born Pittsburgh; family moved to Ontario, Canada; enrolled at Wilberforce; graduated 1873
    i = 1; a, b = scene_bounds(i)
    tg = beat(i, "She graduated")
    if t < tg:
        bg(cr, (0.88, 0.92, 0.97), (0.94, 0.92, 0.86))
        stops = [(360, "PITTSBURGH"), (960, "ONTARIO"), (1560, "WILBERFORCE")]
        q0 = beat(i, "Pittsburgh") - 0.2; q1 = beat(i, "Ontario") - 0.2; q2 = beat(i, "Wilberforce") - 0.2
        route(cr, t, stops[:1], q0, y=380)
        if t > q1:
            route(cr, t, stops[:2], q1 - 0.7, y=380)
        if t > q2:
            route(cr, t, stops, q2 - 1.4, y=380)
        hx = 360 if t < q1 else (960 if t < q2 else 1560)
        hallie(cr, hx, 1060, 0.85, t, walking=True)
        text(cr, "CANADA", 960, 560, 40, TEXT, alpha=prog(t, beat(i, "Canada") - 0.2, 0.4))
    else:
        lawn(cr)
        college_hall(cr, 1300, 880, 0.7)
        hallie(cr, 640, 1060, 1.15, t, cap=True, pose="rest", pose_to="hold", pose_t=prog(t, tg, 0.5))
        pop_text(cr, "1873", 1300, 140, 150, t, beat(i, "eighteen") - 0.1, color=WU_GREEN, outline=WHITE)
        pop_text(cr, "GRADUATE", 1300, 290, 72, t, tg, color=GOLDC, outline=INK)
    sceneout(cr, t, a, b)


def s2(cr, t):  # went South to teach on plantations in SC and Mississippi; class of older adults, read the Bible
    i = 2; a, b = scene_bounds(i)
    te = beat(i, "She even")
    if t < te:
        day_ground(cr)
        cabin_school(cr, 1250, 900, 1.0)
        hallie(cr, 560, 1060, 1.0, t, pose="rest", pose_to="point", pose_t=prog(t, beat(i, "teach"), 0.5))
        for k in range(3):
            child(cr, k, 1000 + k * 230, 1060, 1.0 * back_out(prog(t, beat(i, "plantations") + k * 0.15, 0.4)), t)
        sign(cr, "SOUTH CAROLINA", "MISSISSIPPI", 560, 110, prog(t, beat(i, "South Carolina") - 0.2, 0.4), w=700,
             col=WU_GREEN)
    else:
        classroom(cr)
        blackboard(cr, 960, 230, 640, 220, None)
        text(cr, "READ", 960, 270, 110, WHITE, alpha=prog(t, beat(i, "read") - 0.2, 0.4))
        hallie(cr, 360, 1060, 1.0, t, pose="point")
        for k in range(3):
            x = 900 + k * 330
            q = prog(t, te + k * 0.15, 0.4)
            if q > 0:
                if k == 1:
                    woman(cr, x, 1060, 0.85 * back_out(q), t + k, dress=CLOTHES[k], skin=SKINS[k + 1],
                          hair=(0.68, 0.68, 0.68), pose="hold")
                else:
                    man(cr, x, 1060, 0.85 * back_out(q), t + k, suit=CLOTHES[k], tie=CLOTHES[k], skin=SKINS[k + 1],
                        hair=(0.68, 0.68, 0.68), pose="hold")
                book(cr, x + 70, 790, 0.4 * q)
        pop_text(cr, "OLDER ADULTS", 1230, 470, 64, t, beat(i, "older") - 0.1, color=WU_GREEN, outline=WHITE)
        pop_text(cr, "THE BIBLE", 1230, 560, 56, t, beat(i, "Bible") - 0.2, color=GOLDC, outline=INK)
    sceneout(cr, t, a, b)


def s3(cr, t):  # Bo: part nobody tells you; elocution, the art of public speaking; famous speaker; Allen dean; Tuskegee
    i = 3; a, b = scene_bounds(i)
    tt = beat(i, "She trained")
    td = beat(i, "She served")
    if t < tt:
        bg(cr)
        bo(cr, 960, 1050, 0.56, t, pose="present", talk=False, brow=0.6, wide=0.4)
        pop_text(cr, "THE PART NOBODY TELLS YOU", W / 2, 140, 80, t, a + 0.1, color=MAROON, outline=WHITE)
    elif t < td:
        stage(cr, t, 1.0)
        podium(cr, 960, 1000, 0.9, col=WU_GREEN)
        hallie(cr, 960, 860, 0.9, t, pose="rest", pose_to="open", pose_t=prog(t, tt + 0.3, 0.5))
        pop_text(cr, "ELOCUTION", 960, 170, 110, t, beat(i, "elocution") - 0.2, color=GOLDC, outline=INK)
        pop_text(cr, "= THE ART OF PUBLIC SPEAKING", 960, 290, 56, t, beat(i, "art") - 0.2, color=WHITE, outline=INK)
    else:
        tw = beat(i, "then worked")
        lawn(cr)
        if t < tw:
            college_hall(cr, 1300, 880, 0.7)
            hallie(cr, 600, 1060, 1.05, t, pose="hold")
            sign(cr, "DEAN", "ALLEN UNIVERSITY", 1300, 110, prog(t, beat(i, "dean") - 0.2, 0.4), w=700, col=WU_GREEN)
        else:
            hallie(cr, 640, 1060, 1.05, t, pose="rest", pose_to="open", pose_t=prog(t, tw, 0.5))
            washington(cr, 1280, 1060, 1.05, t, pose="rest", pose_to="open", pose_t=prog(t, beat(i, "Booker"), 0.5))
            sign(cr, "TUSKEGEE", "", 960, 110, prog(t, beat(i, "Tuskegee") - 0.2, 0.4), w=640, col=AT_BLUE)
            name_tag(cr, "BOOKER T.", "WASHINGTON", 1280, 270, prog(t, beat(i, "Booker") - 0.1, 0.4), size=48)
    sceneout(cr, t, a, b)


def s4(cr, t):  # 1893 professor of elocution at Wilberforce; sailed to Europe lecturing to raise money; Queen Victoria
    i = 4; a, b = scene_bounds(i)
    ts = beat(i, "Then she")
    tq = beat(i, "Along the way")
    if t < ts:
        classroom(cr)
        blackboard(cr, 1250, 260, 700, 260, None)
        text(cr, "ELOCUTION", 1250, 300, 84, WHITE, alpha=prog(t, beat(i, "elocution") - 0.3, 0.4))
        hallie(cr, 560, 1060, 1.05, t, pose="point")
        wu_panel(cr, 560, 90, prog(t, beat(i, "Wilberforce") - 0.2, 0.4), sub="PROFESSOR, 1893")
        for k in range(3):
            student(cr, k, 1000 + k * 260, 1060, 0.85, t)
    elif t < tq:
        bg(cr, (0.80, 0.88, 0.97), (0.90, 0.94, 0.98))
        waves(cr, 820, t)
        ship(cr, 380 + (t - ts) * 160, 800, 0.9, t)
        pop_text(cr, "TO EUROPE", 1350, 200, 96, t, beat(i, "Europe") - 0.2, color=WU_GREEN, outline=WHITE)
        sign(cr, "RAISING MONEY", "FOR WILBERFORCE", 1350, 380, prog(t, beat(i, "raise money") - 0.2, 0.4), w=700,
             col=WU_GREEN)
    else:
        stage(cr, t, 1.0)
        throne(cr, 1400, 860, 0.8)
        queen(cr, 1400, 1000, 0.9, t, pose="rest", pose_to="open", pose_t=prog(t, tq + 1.2, 0.5))
        hallie(cr, 640, 1040, 1.1, t, pose="open")
        name_tag(cr, "QUEEN", "VICTORIA", 1400, 110, prog(t, beat(i, "Queen") - 0.1, 0.4), size=54)
    sceneout(cr, t, a, b)


def s5(cr, t):  # helped build Black women's clubs; 1920 to 1924 led the National Association of Colored Women
    i = 5; a, b = scene_bounds(i)
    tf = beat(i, "From")
    if t < tf:
        bg(cr, (0.93, 0.90, 0.84), (0.88, 0.83, 0.74))
        hallie(cr, 960, 1060, 1.0, t, older=True, pose="open")
        for k in range(4):
            x = [260, 500, 1420, 1660][k]
            q = prog(t, beat(i, "movement") - 0.3 + k * 0.12, 0.4)
            if q > 0:
                woman_k(cr, k, x, 1060, 0.78 * back_out(q), t)
        pop_text(cr, "BLACK WOMEN'S CLUBS", 960, 170, 80, t, beat(i, "clubs") - 0.3, color=NACW_PURPLE, outline=WHITE)
    else:
        bg(cr)
        club_banner(cr, 960, 170, prog(t, beat(i, "National") - 0.2, 0.5), "NATIONAL ASSOCIATION", "OF COLORED WOMEN")
        hallie(cr, 960, 1060, 1.0, t, older=True, pose="rest", pose_to="open", pose_t=prog(t, beat(i, "led"), 0.5))
        ribbon(cr, 1350, 760, 1.0, "PRESIDENT", prog(t, beat(i, "led") - 0.1, 0.5), col=GOLDC)
        pop_text(cr, "1920", 360, 560, 120, t, tf + 0.1, color=NACW_PURPLE, outline=WHITE)
        pop_text(cr, "1924", 1560, 560, 120, t, beat(i, "to nineteen") + 0.1, color=NACW_PURPLE, outline=WHITE)
    sceneout(cr, t, a, b)


def s6(cr, t):  # 1926 Homespun Heroines; community center in Saint Paul still carries her name; CTA
    i = 6; a, b = scene_bounds(i)
    tc = beat(i, "A community")
    tq = beat(i, "Which")
    if t < tc:
        bg(cr, (0.92, 0.94, 0.98), (0.84, 0.88, 0.95))
        hallie(cr, 560, 1060, 1.05, t, older=True, pose="hold")
        novel(cr, 1300, 600, 1.4, "HOMESPUN HEROINES", NACW_PURPLE, prog(t, beat(i, "Homespun") - 0.2, 0.5), size=38)
        pop_text(cr, "1926", 1300, 150, 130, t, beat(i, "nineteen") - 0.1, color=WU_GREEN, outline=WHITE)
    elif t < tq:
        street(cr)
        center_bldg(cr, 1200, 880, 1.0, prog(t, tc, 0.6))
        hallie(cr, 380, 1060, 0.95, t, older=True, pose="open")
        sign(cr, "SAINT PAUL,", "MINNESOTA", 1200, 110, prog(t, beat(i, "Saint") - 0.2, 0.4), w=700, col=WU_GREEN)
    else:
        bg(cr)
        bo(cr, 420, 1020, 0.6, t, pose="point", pose_to="wave", pose_t=prog(t, tq + 0.8, 0.5), talk=False)
        text(cr, "Which HBCU legend", 1250, 420, 72, TEXT, alpha=prog(t, tq, 0.4))
        text(cr, "should we cover next?", 1250, 515, 66, WU_GREEN, alpha=prog(t, tq, 0.4))
        pop_text(cr, "Tell us in the comments", 1250, 680, 56, t, tq + 0.6)
    k = max(0, (t - (b - 0.8)) / 0.8)
    if k > 0:
        cr.set_source_rgba(*BG, k); cr.paint()
    sceneout(cr, t, a, 1e9)


def thumb_hero(cr, x, y, r):
    """Hero object: a crown (Queen Victoria)."""
    cr.save(); cr.translate(x, y); s = r / 120; cr.scale(s, s)
    cr.move_to(-110, 60); cr.line_to(-110, -60); cr.line_to(-55, 0); cr.line_to(0, -90)
    cr.line_to(55, 0); cr.line_to(110, -60); cr.line_to(110, 60); cr.close_path()
    cr.set_source_rgb(*GOLDC); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(8); cr.stroke()
    cr.restore()


SCENES = [s0, s1, s2, s3, s4, s5, s6]
