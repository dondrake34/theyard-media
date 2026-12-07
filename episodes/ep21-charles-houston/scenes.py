"""Ep21 scenes: Charles Hamilton Houston (Amherst, WWI, Harvard Law Review, Howard Law 1929-31, social engineers, Marshall, Gaines 1938, died 1950, Brown 1954). One function per paragraph. Helpers copied from ep09."""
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


# ================= SCENES
def s0(cr, t):  # hook: Marshall won Brown; the planner died 4 years before; built the plan at an HBCU
    i = 0; a, b = scene_bounds(i)
    tm = beat(i, "But the man")
    th = beat(i, "And he built")
    if t < tm:
        court_front(cr)
        marshall(cr, 470, 1050, 1.2 * back_out(prog(t, a + 0.1, 0.45)), t, pose="open" if t > beat(i, "won") else "rest")
        name_tag(cr, "Thurgood Marshall", None, 470, 110, prog(t, a + 0.2, 0.4), size=50)
        pb = prog(t, beat(i, "Brown"), 0.4)
        if pb > 0:
            panel(cr, 880, 120, 840, 140, MAROON, r=24, alpha=pb)
            text(cr, "BROWN v. BOARD · 1954", 1300, 212, 56, GOLDC, alpha=pb)
    elif t < th:
        bg(cr)
        houston(cr, 620, 1050, 1.3 * back_out(prog(t, tm, 0.45)), t, pose="hold")
        scroll(cr, 620 + 150 * 1.3, 1050 - 330 * 1.3 - 40, 0.9, prog(t, beat(i, "plan"), 0.4))
        pop_text(cr, "THE MAN WITH THE PLAN", 1350, 200, 70, t, tm + 0.1, color=MAROON, outline=(1, 1, 1))
        stamp(cr, "DIED 4 YEARS BEFORE", 1350, 560, prog(t, beat(i, "died"), 0.4), col=RED, size=64)
    else:
        street(cr)
        building(cr, 1300, 880, 780, 330, (0.86, 0.80, 0.70), cols=4)
        houston(cr, 480, 1050, 1.2, t, pose="point")
        ph = prog(t, th + 0.1, 0.4)
        if ph > 0:
            panel(cr, 900, 150, 800, 200, HOWARD_BLUE, r=26, alpha=ph)
            text(cr, "HOWARD UNIVERSITY", 1300, 240, 66, (1, 1, 1), alpha=ph)
            text(cr, "Washington, D.C.", 1300, 315, 44, GOLDC, alpha=ph)
        pop_text(cr, "BUILT AT AN HBCU", 1300, 1000, 66, t, beat(i, "H. B. C. U."), color=MAROON, outline=(1, 1, 1))
    sceneout(cr, t, a, b)


def s1(cr, t):  # Charles Hamilton Houston: Amherst valedictorian, WWI Army officer, first Black member Harvard Law Review board
    i = 1; a, b = scene_bounds(i)
    bg(cr, (0.93, 0.93, 0.90), (0.86, 0.86, 0.82))
    cr.rectangle(0, 880, W, 200); cr.set_source_rgb(0.72, 0.62, 0.48); cr.fill()
    houston(cr, 430, 1050, 1.25 * back_out(prog(t, a + 0.1, 0.45)), t,
            pose="point" if t > beat(i, "He was") else "rest")
    name_tag(cr, "Charles Hamilton Houston", "1895–1950", 430, 90, prog(t, beat(i, "Charles"), 0.4), size=44)
    card(cr, 860, 130, 900, 190, "AMHERST · 1915", "valedictorian", prog(t, beat(i, "valedictorian"), 0.4))
    card(cr, 860, 370, 900, 190, "WORLD WAR I", "Army officer", prog(t, beat(i, "Army"), 0.4), col=OLIVE)
    card(cr, 860, 610, 900, 220, "HARVARD LAW REVIEW", "first Black member of its editorial board",
         prog(t, beat(i, "first Black"), 0.4), col=(0.55, 0.08, 0.12))
    sceneout(cr, t, a, b)


def s2(cr, t):  # 1929 took charge of Howard's law school; raised standards; 1931 fully accredited
    i = 2; a, b = scene_bounds(i)
    street(cr)
    building(cr, 1300, 880, 780, 330, (0.86, 0.80, 0.70), cols=4)
    pw = prog(t, a + 0.1, 1.3)
    houston(cr, 260 + 300 * ease(pw), 1050, 1.15, t, pose="hold" if pw >= 1 else "rest")
    pop_text(cr, "1929", 420, 170, 130, t, beat(i, "nineteen twenty"), color=MAROON, outline=(1, 1, 1))
    ph = prog(t, beat(i, "Howard"), 0.4)
    if ph > 0:
        panel(cr, 900, 150, 800, 200, HOWARD_BLUE, r=26, alpha=ph)
        text(cr, "HOWARD UNIVERSITY", 1300, 240, 66, (1, 1, 1), alpha=ph)
        text(cr, "SCHOOL OF LAW", 1300, 315, 46, GOLDC, alpha=ph)
    pr = prog(t, beat(i, "raised"), 0.8)
    if pr > 0 and t < beat(i, "by nineteen"):
        panel(cr, 960, 390, 680, 100, (1, 1, 1), r=20, alpha=min(1, pr * 2))
        text(cr, "HIGHER STANDARDS ↑", 1300, 458, 50, (0.15, 0.50, 0.25), alpha=min(1, pr * 2))
    stamp(cr, "ACCREDITED 1931", 1300, 640, prog(t, beat(i, "by nineteen"), 0.4), col=(0.15, 0.50, 0.25), size=74)
    sceneout(cr, t, a, b)


def s3(cr, t):  # social engineer or parasite; one of those students: Thurgood Marshall
    i = 3; a, b = scene_bounds(i)
    classroom(cr)
    tm = beat(i, "One of those")
    pc = prog(t, a + 0.1, 0.4)
    chalkboard(cr, 700, 110, 1100, 390, pc)
    houston(cr, 400, 1050, 1.2, t, pose="point")
    pe = prog(t, beat(i, "social engineer"), 0.4)
    text(cr, "A LAWYER IS EITHER...", 1250, 200, 50, CHALK_TX, alpha=pc)
    text(cr, "A SOCIAL ENGINEER", 1250, 310, 70, GOLDC, alpha=pe)
    pp = prog(t, beat(i, "parasite"), 0.4)
    text(cr, "or a parasite on society", 1250, 420, 48, CHALK_TX, alpha=pp)
    if pp > 0:
        cr.move_to(1000, 405); cr.line_to(1000 + 500 * ease(prog(t, beat(i, "parasite") + 0.5, 0.4)), 405)
        cr.set_source_rgba(*RED, pp); cr.set_line_width(7); cr.stroke()
    if t < tm:
        for k, xx in enumerate((1000, 1300, 1600)):  # students at desks (from behind)
            man(cr, xx, 1080, 0.65, t + k, suit=COATS[k % len(COATS)], skin=(0.34 + 0.04 * k, 0.23, 0.15), hair=HAIR_DK)
    else:
        marshall(cr, 1420, 1050, 0.95 * back_out(prog(t, tm, 0.45)), t, pose="hold", prop="ledger")
        name_tag(cr, "Thurgood Marshall", "his student", 1420, 530, prog(t, beat(i, "Thurgood"), 0.4), size=44)
    sceneout(cr, t, a, b)


def s4(cr, t):  # Bo: part nobody tells you; one step at a time: law and grad schools; 1938 Gaines case won
    i = 4; a, b = scene_bounds(i)
    th = beat(i, "Houston didn't")
    t38 = beat(i, "In nineteen")
    if t < th:
        bg(cr)
        bo(cr, 960, 1050, 0.56, t, pose="think", talk=False, brow=0.6)
        pop_text(cr, "THE PART NOBODY TELLS YOU", W / 2, 140, 84, t, a + 0.15, color=MAROON, outline=(1, 1, 1))
    elif t < t38:
        classroom(cr)
        houston(cr, 330, 1050, 1.1, t, pose="point")
        pop_text(cr, "NOT ALL AT ONCE", 1150, 140, 74, t, th + 0.1, color=MAROON, outline=(1, 1, 1))
        steps = [("LAW SCHOOLS", "law and"), ("GRAD SCHOOLS", "graduate")]
        po = prog(t, th + 0.3, 0.5)
        for k in range(2):  # faint staircase outline: one step at a time
            x0 = 700 + k * 480; y0 = 760 - k * 200
            cr.rectangle(x0, y0, 440, 880 - y0); cr.set_source_rgba(*HOWARD_BLUE, 0.35 * po)
            cr.set_dash([18, 12]); cr.set_line_width(6); cr.stroke(); cr.set_dash([])
        for k, (lab, ph_) in enumerate(steps):
            p = prog(t, beat(i, ph_), 0.4)
            if p > 0:
                x0 = 700 + k * 480; y0 = 760 - k * 200
                cr.rectangle(x0, y0, 440, 880 - y0); cr.set_source_rgba(*HOWARD_BLUE, p); cr.fill()
                text(cr, lab, x0 + 220, y0 + 70, 46, (1, 1, 1), alpha=p)
        stamp(cr, "NOTHING EQUAL", 1150, 330, prog(t, beat(i, "nothing equal"), 0.4), col=RED, size=62)
    else:
        court_front(cr)
        houston(cr, 330, 1050, 1.1, t, pose="point")
        pg = prog(t, beat(i, "Lloyd"), 0.45)
        if pg > 0:
            gaines(cr, 650, 1050, 1.0 * back_out(pg), t)
            name_tag(cr, "Lloyd Gaines", "student, Missouri", 650, 470, pg, size=40)
        pop_text(cr, "1938", 330, 170, 120, t, beat(i, "nineteen"), color=MAROON, outline=(1, 1, 1))
        pc = prog(t, beat(i, "case"), 0.4)
        if pc > 0:
            panel(cr, 880, 110, 840, 130, MAROON, r=24, alpha=pc)
            text(cr, "GAINES v. CANADA", 1300, 196, 56, GOLDC, alpha=pc)
        stamp(cr, "WON", 1300, 640, prog(t, beat(i, "and won"), 0.4), col=(0.15, 0.50, 0.25), size=110)
    sceneout(cr, t, a, b)


def s5(cr, t):  # died 1950 at 54; four years later his former student won Brown; segregation in public schools struck down
    i = 5; a, b = scene_bounds(i)
    tf = beat(i, "Four years")
    if t < tf:
        bg(cr, (0.88, 0.88, 0.90), (0.80, 0.80, 0.84))
        houston(cr, 760, 1050, 1.25, t, pose="rest")
        cr.set_source_rgba(0.88, 0.88, 0.90, 0.25); cr.paint()
        pop_text(cr, "1950", 1400, 300, 150, t, beat(i, "nineteen"), color=TEXT, outline=(1, 1, 1))
        pop_text(cr, "AGE 54", 1400, 470, 80, t, beat(i, "fifty-four"), color=MAROON, outline=(1, 1, 1))
    else:
        court_front(cr)
        marshall(cr, 470, 1050, 1.2 * back_out(prog(t, tf, 0.45)), t, pose="open" if t > beat(i, "Supreme") else "point")
        name_tag(cr, "Thurgood Marshall", "Houston's former student", 470, 90, prog(t, beat(i, "former"), 0.4), size=44)
        pop_text(cr, "1954", 1300, 170, 120, t, tf + 0.1, color=MAROON, outline=(1, 1, 1))
        pb = prog(t, beat(i, "won Brown"), 0.4)
        if pb > 0:
            panel(cr, 880, 260, 840, 130, MAROON, r=24, alpha=pb)
            text(cr, "BROWN v. BOARD", 1300, 345, 58, GOLDC, alpha=pb)
        ps = prog(t, beat(i, "struck"), 0.4)
        if ps > 0:
            panel(cr, 880, 560, 840, 200, (1, 1, 1), r=24, alpha=ps)
            text(cr, "SEGREGATED PUBLIC SCHOOLS:", 1300, 640, 44, TEXT, alpha=ps)
            stamp(cr, "STRUCK DOWN", 1300, 720, prog(t, beat(i, "segregation"), 0.4), col=RED, size=62, rot=-0.03)
    sceneout(cr, t, a, b)


def s6(cr, t):  # "the man who killed Jim Crow"; outro CTA with Bo
    i = 6; a, b = scene_bounds(i)
    tw = beat(i, "Which")
    bg(cr)
    if t < tw:
        houston(cr, 560, 1050, 1.3, t, pose="open")
        text(cr, "SOME CALL HIM", 1350, 260, 60, TEXT, alpha=prog(t, a + 0.1, 0.4), outline=(1, 1, 1))
        pop_text(cr, "THE MAN WHO", 1350, 400, 90, t, beat(i, "the man"), color=MAROON, outline=GOLDC)
        pop_text(cr, "KILLED JIM CROW", 1350, 520, 90, t, beat(i, "killed"), color=MAROON, outline=GOLDC)
    else:
        bo(cr, 420, 1020, 0.6, t, pose="point", pose_to="wave", pose_t=prog(t, tw + 1.2, 0.5), talk=False)
        pop_text(cr, "HOWARD LAW →", 1250, 200, 84, t, tw, color=MAROON, outline=GOLDC)
        pop_text(cr, "BROWN v. BOARD", 1250, 310, 84, t, tw + 0.2, color=MAROON, outline=GOLDC)
        text(cr, "Which HBCU legend", 1250, 480, 70, TEXT, alpha=prog(t, tw, 0.4))
        text(cr, "should we cover next?", 1250, 570, 66, MAROON, alpha=prog(t, tw, 0.4))
        pop_text(cr, "Tell us in the comments", 1250, 730, 56, t, tw + 0.6)
    k = max(0, (t - (b - 0.8)) / 0.8)
    if k > 0:
        cr.set_source_rgba(*BG, k); cr.paint()
    sceneout(cr, t, a, 1e9)


def thumb_hero(cr, x, y, r):
    """Hero object: a judge's gavel."""
    gavel(cr, x + r * 0.1, y + r * 0.2, r / 200.0, rot=-0.6)


SCENES = [s0, s1, s2, s3, s4, s5, s6]
