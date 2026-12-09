"""Ep23 scenes: Mordecai Wyatt Johnson (Howard president 1926-1960; 1928 charter amendment; Spingarn Medal; hired Houston; Gandhi talk heard by King). Helpers copied from ep21."""
from lib import *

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

MAN_POSES = {  # (elbow, hand) per side (viewer-left, viewer-right), relative to feet
    "rest":  (((-62, -250), (-58, -175)), ((62, -250), (58, -175))),
    "hold":  (((-62, -250), (-58, -175)), ((95, -265), (140, -330))),
    "open":  (((-95, -270), (-150, -320)), ((95, -270), (150, -320))),
    "sing":  (((-70, -250), (-30, -235)), ((70, -250), (30, -235))),   # hands clasped at chest
    "point": (((-62, -250), (-58, -175)), ((110, -300), (175, -360))),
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


# ---------------- ep09 props (no logos or seals; school names as text only)
TM_SKIN = (0.40, 0.27, 0.18)       # Marshall: medium brown
HOU_SKIN = (0.36, 0.24, 0.16)      # Houston
MUR_SKIN = (0.30, 0.20, 0.13)      # Donald Murray
HAIR_DK = (0.10, 0.08, 0.07)
LINCOLN_ORANGE = (0.90, 0.45, 0.10)
LINCOLN_BLUE = (0.10, 0.20, 0.45)
HOWARD_BLUE = (0.05, 0.16, 0.38)
HOWARD_RED = (0.78, 0.10, 0.16)
STONE = (0.93, 0.92, 0.88)
ROBE = (0.06, 0.06, 0.07)
WOOD2 = (0.50, 0.33, 0.20)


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


def marshall(cr, x, y, s=1.0, t=0.0, pose="rest", pose_to=None, pose_t=0.0, cap=False, robe=False,
             walking=False, prop=None):
    """Thurgood Marshall: stylized tall man, gray suit, thin mustache (no mouth)."""
    suit = ROBE if robe else (0.30, 0.32, 0.38)
    man(cr, x, y, s, t, suit=suit, tie=(0.70, 0.12, 0.16) if not robe else (0.95, 0.95, 0.95), skin=TM_SKIN,
        hair=HAIR_DK, pose=pose, pose_to=pose_to, pose_t=pose_t, walking=walking, prop=prop)
    hy = head_y(y, s, t) if not walking else y + (-385 - abs(math.sin(t * 8)) * 5) * s
    mustache(cr, x, hy, s)
    if cap:
        grad_cap(cr, x, hy, s)
    if robe:  # long judicial robe flaring to the floor
        cr.save(); cr.translate(x, y); cr.scale(s, s)
        cr.move_to(-60, -320); cr.line_to(-95, -6); cr.line_to(95, -6); cr.line_to(60, -320); cr.close_path()
        cr.set_source_rgba(*ROBE, 0.92); cr.fill()
        cr.restore()


def houston(cr, x, y, s=1.0, t=0.0, pose="rest", pose_to=None, pose_t=0.0):
    """Charles Hamilton Houston: stylized man, dark suit, round glasses, mustache (no mouth)."""
    man(cr, x, y, s, t, suit=(0.14, 0.14, 0.18), tie=GOLDC, skin=HOU_SKIN, hair=HAIR_DK,
        pose=pose, pose_to=pose_to, pose_t=pose_t)
    hy = head_y(y, s, t)
    glasses(cr, x, hy, s)
    mustache(cr, x, hy, s, w=18)


def murray(cr, x, y, s=1.0, t=0.0, pose="rest", walking=False):
    """Donald Murray: stylized young man, brown suit (no mouth)."""
    man(cr, x, y, s, t, suit=(0.36, 0.26, 0.18), tie=(0.15, 0.30, 0.55), skin=MUR_SKIN, hair=HAIR_DK,
        pose=pose, walking=walking)


def row_houses(cr):
    bg(cr, (0.82, 0.88, 0.96), (0.96, 0.92, 0.84))
    for k in range(7):
        x = -40 + k * 290
        h = 420 + (k % 3) * 40
        cr.rectangle(x, 880 - h, 280, h); cr.set_source_rgb(*BRICK); cr.fill_preserve()
        cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
        for r in range(3):
            for c in range(2):
                cr.rectangle(x + 50 + c * 120, 880 - h + 50 + r * 120, 64, 80)
                cr.set_source_rgb(0.95, 0.90, 0.72); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(3); cr.stroke()
        for st in range(3):  # Baltimore white marble steps
            cr.rectangle(x + 100 - st * 10, 880 - (st + 1) * 14, 80 + st * 20, 14)
            cr.set_source_rgb(0.97, 0.97, 0.95); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(2); cr.stroke()
    cr.rectangle(0, 880, W, 200); cr.set_source_rgb(0.70, 0.68, 0.64); cr.fill()
    cr.move_to(0, 880); cr.line_to(W, 880); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()


def street(cr, sky=(0.84, 0.90, 0.97)):
    bg(cr, sky, (0.96, 0.93, 0.86))
    cr.rectangle(0, 880, W, 200); cr.set_source_rgb(0.72, 0.70, 0.66); cr.fill()
    cr.move_to(0, 880); cr.line_to(W, 880); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()


def columned(cr, x, y, w, h, color=STONE, ncol=6, label=None, label_col=TEXT, pediment=True):
    """Classical columned building (law school / court). label is plain text on the frieze."""
    cr.save()
    cr.rectangle(x - w / 2 - 30, y - 30, w + 60, 30); cr.set_source_rgb(*color); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    cr.rectangle(x - w / 2, y - h, w, h - 30); cr.set_source_rgb(*[c * 0.92 for c in color]); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.stroke()
    cw = w / (ncol * 2 - 1)
    for k in range(ncol):
        cx = x - w / 2 + k * 2 * cw
        cr.rectangle(cx, y - h + 70, cw, h - 100); cr.set_source_rgb(*color); cr.fill_preserve()
        cr.set_source_rgb(*INK); cr.set_line_width(3); cr.stroke()
    cr.rectangle(x - w / 2 - 20, y - h, w + 40, 70); cr.set_source_rgb(*color); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    if pediment:
        cr.move_to(x - w / 2 - 30, y - h); cr.line_to(x, y - h - 120); cr.line_to(x + w / 2 + 30, y - h); cr.close_path()
        cr.set_source_rgb(*color); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    cr.restore()
    if label:
        text(cr, label, x, y - h + 50, 36, label_col)


def gavel(cr, x, y, s=1.0, rot=-0.5):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    rounded_rect(cr, -14, -20, 28, 260, 12); cr.set_source_rgb(*WOOD2); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    rounded_rect(cr, -110, -90, 220, 90, 26); cr.set_source_rgb(*WOOD2); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.stroke()
    for dx in (-70, 70):
        cr.rectangle(dx - 8, -90, 16, 90); cr.set_source_rgb(*GOLDC); cr.fill()
    cr.restore()


def diploma(cr, x, y, s=1.0, p=1.0):
    if p <= 0:
        return
    k = back_out(p)
    cr.save(); cr.translate(x, y); cr.scale(s * k, s * k); cr.rotate(-0.25)
    rounded_rect(cr, -110, -26, 220, 52, 26); cr.set_source_rgb(*PAPER); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    cr.rectangle(-12, -28, 24, 56); cr.set_source_rgb(*RED); cr.fill()
    cr.restore()


def courtroom(cr):
    bg(cr, (0.90, 0.86, 0.80), (0.84, 0.78, 0.70))
    for k in range(0, W, 240):  # wood panelling
        cr.rectangle(k + 20, 200, 200, 560); cr.set_source_rgba(*WOOD2, 0.25); cr.fill()
    cr.rectangle(0, 880, W, 200); cr.set_source_rgb(0.55, 0.40, 0.28); cr.fill()
    cr.move_to(0, 880); cr.line_to(W, 880); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()


def counsel_table(cr, x, y, w=900):
    rounded_rect(cr, x - w / 2, y - 200, w, 36, 8); cr.set_source_rgb(*WOOD2); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    cr.rectangle(x - w / 2 + 30, y - 164, 26, 164); cr.rectangle(x + w / 2 - 56, y - 164, 26, 164)
    cr.set_source_rgb(*WOOD2); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()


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


OLIVE = (0.36, 0.38, 0.22)
GAINES_SKIN = (0.33, 0.22, 0.15)
CHALK = (0.16, 0.30, 0.24)
CHALK_TX = (0.95, 0.95, 0.90)


def gaines(cr, x, y, s=1.0, t=0.0, pose="rest", walking=False):
    """Lloyd Gaines: stylized young man, blue suit (no mouth)."""
    man(cr, x, y, s, t, suit=(0.20, 0.28, 0.46), tie=(0.85, 0.85, 0.85), skin=GAINES_SKIN, hair=HAIR_DK,
        pose=pose, walking=walking)


def card(cr, x, y, w, h, top, sub, p, col=MAROON, tcol=GOLDC):
    if p <= 0:
        return
    k = back_out(p)
    cr.save(); cr.translate(x + w / 2, y + h / 2); cr.scale(k, k); cr.translate(-(x + w / 2), -(y + h / 2))
    panel(cr, x, y, w, h, col, r=22, alpha=min(1, p * 2))
    text(cr, top, x + w / 2, y + h * 0.46, 50, tcol, alpha=min(1, p * 2))
    text(cr, sub, x + w / 2, y + h * 0.80, 34, (1, 1, 1), alpha=min(1, p * 2))
    cr.restore()


def scroll(cr, x, y, s, p, label="THE PLAN"):
    if p <= 0:
        return
    cr.save(); cr.translate(x, y); cr.scale(s * back_out(p), s * back_out(p)); cr.rotate(-0.06)
    rounded_rect(cr, -150, -110, 300, 220, 12); cr.set_source_rgb(*PAPER); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    for k in range(4):
        cr.move_to(-110, -20 + k * 32); cr.line_to(110 - (k % 2) * 50, -20 + k * 32)
        cr.set_source_rgba(*INK, 0.5); cr.set_line_width(5); cr.stroke()
    text(cr, label, 0, -50, 40, MAROON)
    cr.restore()


def chalkboard(cr, x, y, w, h, p=1.0):
    if p <= 0:
        return
    panel(cr, x - 14, y - 14, w + 28, h + 28, WOOD2, r=12, lw=5, alpha=p)
    panel(cr, x, y, w, h, CHALK, r=6, lw=3, alpha=p)


def classroom(cr):
    bg(cr, (0.93, 0.92, 0.88), (0.87, 0.85, 0.80))
    cr.rectangle(0, 880, W, 200); cr.set_source_rgb(0.62, 0.48, 0.34); cr.fill()
    cr.move_to(0, 880); cr.line_to(W, 880); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()


def court_front(cr, label="SUPREME COURT"):
    bg(cr, (0.84, 0.90, 0.98), (0.95, 0.93, 0.88))
    cr.rectangle(0, 880, W, 200); cr.set_source_rgb(0.80, 0.78, 0.74); cr.fill()
    columned(cr, 1300, 880, 900, 560, ncol=8, label=label)




# ---------------- ep23 people and props (stylized figures, no mouths, no logos or seals)
MWJ_SKIN = (0.33, 0.22, 0.14)      # Mordecai Wyatt Johnson
MLK_SKIN = (0.38, 0.25, 0.16)      # young Martin Luther King Jr.
GRAY_HAIR = (0.55, 0.55, 0.55)
PODIUM = (0.50, 0.33, 0.20)


def johnson(cr, x, y, s=1.0, t=0.0, pose="rest", pose_to=None, pose_t=0.0, gray=False, walking=False):
    """Mordecai Wyatt Johnson: stylized man, charcoal three-piece look, maroon tie (no mouth)."""
    man(cr, x, y, s, t, suit=(0.18, 0.18, 0.22), tie=MAROON, skin=MWJ_SKIN, hair=GRAY_HAIR if gray else HAIR_DK,
        pose=pose, pose_to=pose_to, pose_t=pose_t, walking=walking)


def king(cr, x, y, s=1.0, t=0.0, pose="rest", prop=None):
    """Young Martin Luther King Jr. (seminary years): slim, brown suit, thin mustache (no mouth)."""
    man(cr, x, y, s, t, suit=(0.34, 0.26, 0.20), tie=(0.20, 0.30, 0.50), skin=MLK_SKIN, hair=HAIR_DK, pose=pose,
        prop=prop)
    mustache(cr, x, head_y(y, s, t), s, w=20)


def podium(cr, x, y, s=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.move_to(-95, 0); cr.line_to(-75, -230); cr.line_to(75, -230); cr.line_to(95, 0); cr.close_path()
    cr.set_source_rgb(*PODIUM); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    rounded_rect(cr, -105, -250, 210, 30, 8); cr.set_source_rgb(*WOOD_DK); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.stroke()
    cr.restore()


def hall(cr):
    """Lecture hall interior: warm walls, tall windows, wooden floor."""
    bg(cr, (0.94, 0.90, 0.82), (0.88, 0.82, 0.72))
    for k in range(4):
        x = 160 + k * 470
        rounded_rect(cr, x, 140, 170, 420, 80); cr.set_source_rgb(0.80, 0.88, 0.95); cr.fill_preserve()
        cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
        cr.move_to(x + 85, 140); cr.line_to(x + 85, 560); cr.stroke()
    cr.rectangle(0, 880, W, 200); cr.set_source_rgb(0.58, 0.42, 0.28); cr.fill()
    cr.move_to(0, 880); cr.line_to(W, 880); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()


def chair_back(cr, x, y, s=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    rounded_rect(cr, -80, -150, 160, 150, 14); cr.set_source_rgb(*WOOD2); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    cr.restore()


def medal(cr, x, y, r, p, label="SPINGARN"):
    if p <= 0:
        return
    k = back_out(p)
    cr.save(); cr.translate(x, y); cr.scale(k, k)
    for dx, col in ((-30, (0.15, 0.30, 0.60)), (30, MAROON)):  # ribbon
        cr.move_to(dx - 26, -r - 160); cr.line_to(dx + 26, -r - 160); cr.line_to(dx * 0.3 + 18, -r + 10)
        cr.line_to(dx * 0.3 - 18, -r + 10); cr.close_path(); cr.set_source_rgb(*col); cr.fill()
    cr.arc(0, 0, r, 0, 2 * math.pi); cr.set_source_rgb(*GOLDC); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    cr.arc(0, 0, r * 0.78, 0, 2 * math.pi); cr.set_source_rgb(*GOLD_DK); cr.set_line_width(4); cr.stroke()
    text(cr, label, 0, 12, r * 0.30, MAROON_DK)
    cr.restore()


def book(cr, x, y, w, h, title, col, rot=0.0, p=1.0):
    if p <= 0:
        return
    cr.save(); cr.translate(x, y); cr.rotate(rot); k = back_out(p); cr.scale(k, k)
    rounded_rect(cr, -w / 2, -h / 2, w, h, 8); cr.set_source_rgb(*col); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    cr.rectangle(-w / 2 + 12, -h / 2, 10, h); cr.set_source_rgba(0, 0, 0, 0.25); cr.fill()
    text(cr, title, 8, 14, min(40, w * 0.16), GOLDC)
    cr.restore()


def plane(cr, x, y, s=1.0, rot=0.0):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    rounded_rect(cr, -90, -14, 180, 28, 14); cr.set_source_rgb(0.95, 0.95, 0.97); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    cr.move_to(-10, 0); cr.line_to(-40, -70); cr.line_to(10, -70); cr.line_to(30, 0); cr.close_path()
    cr.set_source_rgb(*MAROON); cr.fill()
    cr.move_to(-10, 0); cr.line_to(-40, 70); cr.line_to(10, 70); cr.line_to(30, 0); cr.close_path(); cr.fill()
    cr.move_to(-90, 0); cr.line_to(-110, -40); cr.line_to(-75, -10); cr.close_path(); cr.fill()
    cr.restore()


def howard_front(cr):
    street(cr)
    building(cr, 1320, 880, 820, 360, (0.80, 0.46, 0.36), cols=4)


# ================= SCENES
def s0(cr, t):  # hook: a talk on Gandhi pointed King toward nonviolence; the speaker ran an HBCU
    i = 0; a, b = scene_bounds(i)
    tm = beat(i, "The man who")
    hall(cr)
    johnson(cr, 430, 1000, 1.15, t, pose="open")
    podium(cr, 430 + 150, 1000, 1.0)
    pg = prog(t, beat(i, "Gandhi"), 0.4)
    if pg > 0:
        panel(cr, 820, 110, 1000, 150, MAROON, r=26, alpha=pg)
        text(cr, "GANDHI · NONVIOLENCE", 1320, 210, 66, GOLDC, alpha=pg)
    if t < tm:
        pk = prog(t, beat(i, "Martin"), 0.45)
        if pk > 0:
            king(cr, 1400, 1060, 1.0 * back_out(pk), t, pose="rest")
            chair_back(cr, 1400, 1090, 1.0)
            name_tag(cr, "Martin Luther King Jr.", "in the audience", 1400, 330, pk, size=46)
    else:
        for k, xx in enumerate((1100, 1400, 1700)):
            chair_back(cr, xx, 1090, 0.9)
        pop_text(cr, "THE SPEAKER?", 1320, 420, 86, t, tm + 0.05, color=MAROON, outline=(1, 1, 1))
        pop_text(cr, "AN HBCU PRESIDENT", 1320, 560, 86, t, beat(i, "running"), color=MAROON, outline=GOLDC)
    sceneout(cr, t, a, b)


def s1(cr, t):  # Mordecai Wyatt Johnson: Paris, Tennessee; Atlanta Baptist College = Morehouse
    i = 1; a, b = scene_bounds(i)
    bg(cr, (0.93, 0.93, 0.90), (0.86, 0.86, 0.82))
    cr.rectangle(0, 880, W, 200); cr.set_source_rgb(0.72, 0.62, 0.48); cr.fill()
    johnson(cr, 430, 1050, 1.25 * back_out(prog(t, a + 0.1, 0.45)), t,
            pose="point" if t > beat(i, "Born") else "rest")
    name_tag(cr, "Mordecai Wyatt Johnson", "Howard president 1926–1960", 430, 90, prog(t, beat(i, "Mordecai"), 0.4), size=44)
    card(cr, 860, 220, 900, 200, "PARIS, TENNESSEE", "where he was born", prog(t, beat(i, "Paris"), 0.4), col=HOWARD_BLUE)
    card(cr, 860, 500, 900, 230, "ATLANTA BAPTIST COLLEGE", "today: Morehouse College", prog(t, beat(i, "Atlanta"), 0.4))
    stamp(cr, "MOREHOUSE", 1310, 830, prog(t, beat(i, "Morehouse"), 0.4), col=MAROON, size=60)
    sceneout(cr, t, a, b)


def s2(cr, t):  # 1926 trustees elect him unanimously; first Black president of Howard
    i = 2; a, b = scene_bounds(i)
    tf = beat(i, "He became")
    howard_front(cr)
    ph = prog(t, a + 0.2, 0.4)
    if ph > 0:
        panel(cr, 920, 110, 800, 180, HOWARD_BLUE, r=26, alpha=ph)
        text(cr, "HOWARD UNIVERSITY", 1320, 195, 64, (1, 1, 1), alpha=ph)
        text(cr, "Washington, D.C.", 1320, 260, 42, GOLDC, alpha=ph)
    pop_text(cr, "1926", 420, 170, 130, t, beat(i, "nineteen twenty"), color=MAROON, outline=(1, 1, 1))
    if t < tf:
        pt = prog(t, beat(i, "trustees"), 0.4)
        for k, xx in enumerate((300, 560, 820)):
            up = prog(t, beat(i, "unanimously") + 0.12 * k, 0.4)
            man(cr, xx, 1060, 0.8 * back_out(pt) if pt > 0 else 0.001, t + k, suit=COATS[k % len(COATS)],
                skin=(0.95, 0.82, 0.70) if k == 1 else (0.36 + 0.05 * k, 0.24, 0.16), hair=GRAY,
                pose="rest", pose_to="point", pose_t=up)
        stamp(cr, "UNANIMOUS", 1320, 410, prog(t, beat(i, "unanimously"), 0.4), col=(0.15, 0.50, 0.25), size=80)
    else:
        johnson(cr, 520, 1050, 1.2 * back_out(prog(t, tf, 0.45)), t, pose="open")
        stamp(cr, "FIRST BLACK PRESIDENT", 1320, 410, prog(t, beat(i, "first Black"), 0.4), col=MAROON, size=58)
    sceneout(cr, t, a, b)


def s3(cr, t):  # Bo: part nobody tells you; 1928 Congress amends charter for yearly funding; Spingarn Medal
    i = 3; a, b = scene_bounds(i)
    tc = beat(i, "In nineteen")
    tj = beat(i, "Johnson pushed")
    if t < tc:
        bg(cr)
        bo(cr, 960, 1050, 0.56, t, pose="think", talk=False, brow=0.6)
        pop_text(cr, "THE PART NOBODY TELLS YOU", W / 2, 140, 84, t, a + 0.15, color=MAROON, outline=(1, 1, 1))
    elif t < tj:
        bg(cr, (0.84, 0.90, 0.98), (0.95, 0.93, 0.88))
        cr.rectangle(0, 880, W, 200); cr.set_source_rgb(0.62, 0.72, 0.50); cr.fill()
        capitol(cr, 520, 880, 1.2)
        pop_text(cr, "1928", 520, 170, 120, t, tc, color=MAROON, outline=(1, 1, 1))
        pop_text(cr, "CONGRESS", 520, 290, 70, t, beat(i, "Congress"), color=HOWARD_BLUE, outline=(1, 1, 1))
        scroll(cr, 1380, 450, 1.25, prog(t, beat(i, "charter"), 0.4), label="HOWARD CHARTER")
        stamp(cr, "YEARLY FEDERAL FUNDING", 1380, 760, prog(t, beat(i, "yearly"), 0.4), col=(0.15, 0.50, 0.25), size=56)
    else:
        bg(cr)
        johnson(cr, 480, 1050, 1.2, t, pose="hold")
        name_tag(cr, "Mordecai Wyatt Johnson", None, 480, 90, prog(t, tj, 0.4), size=44)
        pn = prog(t, beat(i, "N. A. A. C. P."), 0.4)
        if pn > 0:
            panel(cr, 960, 110, 760, 130, MAROON, r=24, alpha=pn)
            text(cr, "NAACP AWARD · 1929", 1340, 196, 54, GOLDC, alpha=pn)
        medal(cr, 1340, 640, 190, prog(t, beat(i, "Spingarn"), 0.45))
    sceneout(cr, t, a, b)


def s4(cr, t):  # brings in Charles Hamilton Houston to rebuild the law school; it trained Thurgood Marshall
    i = 4; a, b = scene_bounds(i)
    tl = beat(i, "That law school")
    street(cr)
    columned(cr, 1350, 880, 760, 430, ncol=6, label="HOWARD LAW")
    johnson(cr, 260, 1050, 1.0, t, pose="point")
    ph = prog(t, beat(i, "Charles"), 0.45)
    if ph > 0:
        houston(cr, 620, 1050, 1.1 * back_out(ph), t, pose="hold")
        name_tag(cr, "Charles Hamilton Houston", "law school leader, 1929", 560, 90, ph, size=44)
    pop_text(cr, "REBUILD IT", 1350, 990, 70, t, beat(i, "rebuild"), color=MAROON, outline=(1, 1, 1))
    pm = prog(t, beat(i, "Thurgood"), 0.45)
    if pm > 0:
        marshall(cr, 1000, 1050, 1.05 * back_out(pm), t, pose="hold", prop="ledger")
        name_tag(cr, "Thurgood Marshall", "trained here", 1000, 330, pm, size=44)
    elif t > tl:
        arrow(cr, 760, 700, 940, 700, prog(t, tl, 0.5))
    sceneout(cr, t, a, b)


def s5(cr, t):  # back from India; Philadelphia talk on Gandhi; King in the audience; bought books on Gandhi
    i = 5; a, b = scene_bounds(i)
    tp = beat(i, "spoke in Philadelphia")
    tk = beat(i, "In the audience")
    tq = beat(i, "King called")
    if t < tp:
        bg(cr, (0.84, 0.90, 0.98), (0.95, 0.92, 0.86))
        pp = prog(t, beat(i, "came back"), 2.6)
        x0, y0, x1, y1 = 1500, 520, 420, 520
        cr.set_dash([22, 16]); cr.set_source_rgba(*MAROON, 0.5); cr.set_line_width(7)
        cr.move_to(x0, y0); cr.curve_to(1200, 220, 700, 220, x1, y1); cr.stroke(); cr.set_dash([])
        card(cr, 1300, 600, 420, 170, "INDIA", "the trip", prog(t, a + 0.3, 0.4), col=(0.85, 0.45, 0.10))
        card(cr, 200, 600, 460, 170, "U.S.", "coming home", prog(t, a + 0.1, 0.4), col=HOWARD_BLUE)
        u = ease(pp); mx = (1 - u) ** 3 * x0 + 3 * (1 - u) ** 2 * u * 1200 + 3 * (1 - u) * u ** 2 * 700 + u ** 3 * x1
        my = (1 - u) ** 3 * y0 + 3 * (1 - u) ** 2 * u * 220 + 3 * (1 - u) * u ** 2 * 220 + u ** 3 * y1
        plane(cr, mx, my - 30, 1.0, rot=math.pi)
        johnson(cr, 960, 1050, 0.85, t, pose="rest", gray=True)
        text(cr, "YEARS LATER", 960, 150, 70, TEXT, alpha=prog(t, a + 0.1, 0.4), outline=(1, 1, 1))
    else:
        hall(cr)
        johnson(cr, 380, 1000, 1.0, t, pose="open", gray=True)
        podium(cr, 520, 1000, 0.9)
        pp = prog(t, tp, 0.4)
        if pp > 0:
            panel(cr, 760, 90, 1060, 130, MAROON, r=24, alpha=pp)
            text(cr, "PHILADELPHIA · GANDHI'S NONVIOLENCE", 1290, 175, 46, GOLDC, alpha=pp)
        pk = prog(t, tk, 0.45)
        if pk > 0:
            king(cr, 1250, 1060, 1.0 * back_out(pk), t, pose="hold" if t > beat(i, "bought") else "rest",
                 prop="ledger" if t > beat(i, "bought") else None)
            name_tag(cr, "Martin Luther King Jr.", "seminary student", 1250, 260, pk * (1 - prog(t, tq, 0.3)), size=44)
        pq = prog(t, tq, 0.4)
        if pq > 0:
            panel(cr, 840, 240, 860, 170, (1, 1, 1), r=24, alpha=pq)
            text(cr, "“profound and", 1270, 310, 54, MAROON, alpha=pq)
            text(cr, "electrifying”", 1270, 380, 54, MAROON, alpha=pq)
        for k in range(3):
            book(cr, 1640, 820 - k * 70, 280, 64, "GANDHI", (HOWARD_BLUE, MAROON, (0.22, 0.30, 0.26))[k],
                 rot=0.04 * (k - 1), p=prog(t, beat(i, "books") + 0.15 * k, 0.4))
    sceneout(cr, t, a, b)


def s6(cr, t):  # 34 years, until 1960; outro CTA with Bo
    i = 6; a, b = scene_bounds(i)
    tw = beat(i, "Which")
    if t < tw:
        howard_front(cr)
        johnson(cr, 520, 1050, 1.25, t, pose="open", gray=True)
        pop_text(cr, "34 YEARS", 1320, 200, 120, t, beat(i, "thirty-four"), color=MAROON, outline=GOLDC)
        pop_text(cr, "1926–1960", 1320, 340, 80, t, beat(i, "until"), color=HOWARD_BLUE, outline=(1, 1, 1))
    else:
        bg(cr)
        bo(cr, 420, 1020, 0.6, t, pose="point", pose_to="wave", pose_t=prog(t, tw + 1.2, 0.5), talk=False)
        pop_text(cr, "HOWARD → KING", 1250, 220, 84, t, tw, color=MAROON, outline=GOLDC)
        text(cr, "Which HBCU president", 1250, 420, 70, TEXT, alpha=prog(t, tw, 0.4))
        text(cr, "should we cover next?", 1250, 510, 66, MAROON, alpha=prog(t, tw, 0.4))
        pop_text(cr, "Tell us in the comments", 1250, 680, 56, t, tw + 0.6)
    k = max(0, (t - (b - 0.8)) / 0.8)
    if k > 0:
        cr.set_source_rgba(*BG, k); cr.paint()
    sceneout(cr, t, a, 1e9)


def thumb_hero(cr, x, y, r):
    """Hero object: a gold medal."""
    medal(cr, x, y + r * 0.25, r * 0.75, 1.0, label="1929")


SCENES = [s0, s1, s2, s3, s4, s5, s6]
