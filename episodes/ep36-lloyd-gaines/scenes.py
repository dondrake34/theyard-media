"""Ep36 scenes: Lloyd Gaines (Lincoln University of Missouri, Gaines v. Canada 1938, disappeared 1939, honorary degree 2006). One function per paragraph. Helpers copied from ep21."""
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


# ---------------- ep36 props
LU_BLUE = (0.10, 0.20, 0.45)
UNION = (0.16, 0.22, 0.42)
NIGHT = (0.09, 0.12, 0.24)


def soldier(cr, x, y, s, t, k=0):
    """Black Union Army soldier: blue coat, brass buttons, kepi (no mouth)."""
    man(cr, x, y, s, t + k * 0.6, suit=UNION, tie=UNION, skin=(0.30 + 0.03 * k, 0.20, 0.13), hair=HAIR_DK)
    bob = math.sin((t + k * 0.6) * 2.0) * 2
    cr.save(); cr.translate(x, y + bob * s); cr.scale(s, s)
    for j in range(4):
        cr.arc(0, -300 + j * 36, 6, 0, 2 * math.pi); cr.set_source_rgb(*GOLDC); cr.fill()
    cr.move_to(-50, -402); cr.line_to(-40, -452); cr.line_to(36, -458); cr.line_to(50, -402); cr.close_path()
    cr.set_source_rgb(*UNION); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    rounded_rect(cr, -54, -410, 124, 13, 6); cr.set_source_rgb(*BLACK); cr.fill()
    cr.restore()


def hat(cr, x, hy, s):
    """1930s fedora."""
    cr.save(); cr.translate(x, hy); cr.scale(s, s)
    cr.move_to(-42, -30); cr.curve_to(-40, -88, -16, -84, 0, -74); cr.curve_to(16, -84, 40, -88, 42, -30); cr.close_path()
    cr.set_source_rgb(0.42, 0.36, 0.30); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    cr.rectangle(-42, -44, 84, 14); cr.set_source_rgb(*INK); cr.fill()
    cr.save(); cr.scale(1, 0.18); cr.arc(0, -160, 74, 0, 2 * math.pi); cr.restore()
    cr.set_source_rgb(0.42, 0.36, 0.30); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    cr.restore()


def night_street(cr, t):
    bg(cr, NIGHT, (0.20, 0.24, 0.38))
    random.seed(8)
    for k in range(8):
        x = 20 + k * 245; h = 330 + random.randint(0, 220)
        cr.rectangle(x, 880 - h, 225, h); cr.set_source_rgb(0.13, 0.15, 0.26); cr.fill()
        for r in range(4):
            for c in range(3):
                lit = random.random() < 0.35
                cr.rectangle(x + 28 + c * 62, 880 - h + 34 + r * 72, 34, 44)
                cr.set_source_rgb(*((0.93, 0.78, 0.42) if lit else (0.20, 0.23, 0.36))); cr.fill()
    cr.rectangle(0, 880, W, 200); cr.set_source_rgb(0.24, 0.26, 0.34); cr.fill()
    cr.move_to(0, 880); cr.line_to(W, 880); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()


def lamp(cr, x, y):
    g = cairo.RadialGradient(x, y - 640, 10, x, y - 640, 330)
    g.add_color_stop_rgba(0, 1, 0.88, 0.5, 0.55); g.add_color_stop_rgba(1, 1, 0.88, 0.5, 0)
    cr.set_source(g); cr.arc(x, y - 640, 330, 0, 2 * math.pi); cr.fill()
    cr.save(); cr.translate(x, y); cr.scale(1, 0.16)
    cr.arc(0, 0, 250, 0, 2 * math.pi); cr.restore(); cr.set_source_rgba(1, 0.88, 0.5, 0.28); cr.fill()
    cr.rectangle(x - 9, y - 620, 18, 620); cr.set_source_rgb(*BLACK); cr.fill()
    cr.arc(x, y - 645, 36, 0, 2 * math.pi); cr.set_source_rgb(1, 0.90, 0.58); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()


def brownstone(cr, x, y):
    """House with a lit doorway (the fraternity house; no letters or crests)."""
    cr.rectangle(x - 230, y - 560, 460, 560); cr.set_source_rgb(0.46, 0.26, 0.20); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    cr.rectangle(x - 250, y - 590, 500, 40); cr.set_source_rgb(0.34, 0.19, 0.15); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    for wx, wy in ((-150, -500), (0, -500), (150, -500), (-150, -260), (150, -260)):
        cr.rectangle(x + wx - 42, y + wy, 84, 120); cr.set_source_rgb(0.98, 0.84, 0.48); cr.fill_preserve()
        cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
        cr.move_to(x + wx, y + wy); cr.line_to(x + wx, y + wy + 120); cr.stroke()
    cr.rectangle(x - 52, y - 230, 104, 230); cr.set_source_rgb(1.0, 0.90, 0.60); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()


def postage(cr, x, y, s, p, rot=0.1):
    """A plain 1930s three-cent postage stamp."""
    if p <= 0:
        return
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s * back_out(p), s * back_out(p))
    cr.rectangle(-100, -125, 200, 250); cr.set_source_rgb(1, 1, 1); cr.fill()
    for k in range(9):
        for yy in (-125, 125):
            cr.arc(-100 + k * 25, yy, 8, 0, 2 * math.pi); cr.set_source_rgb(*NIGHT); cr.fill()
    for k in range(11):
        for xx in (-100, 100):
            cr.arc(xx, -125 + k * 25, 8, 0, 2 * math.pi); cr.set_source_rgb(*NIGHT); cr.fill()
    cr.rectangle(-76, -100, 152, 200); cr.set_source_rgb(0.45, 0.25, 0.52); cr.fill()
    text(cr, "3¢", 0, 20, 84, (1, 1, 1)); text(cr, "POSTAGE", 0, 78, 28, (1, 1, 1))
    cr.restore()


def outline_man(cr, x, y, s, alpha):
    """Dashed empty outline where Gaines stood."""
    if alpha <= 0:
        return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.set_source_rgba(1, 0.92, 0.65, alpha); cr.set_line_width(7); cr.set_dash([20, 14])
    cr.arc(0, -385, 48, 0, 2 * math.pi); cr.stroke()
    cr.move_to(-58, -330); cr.line_to(58, -330); cr.line_to(76, -175); cr.line_to(46, -160); cr.line_to(42, 0)
    cr.line_to(-42, 0); cr.line_to(-46, -160); cr.line_to(-76, -175); cr.close_path(); cr.stroke()
    cr.set_dash([]); cr.restore()


def shut_door(cr, x, y, s=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.rectangle(-150, -470, 300, 470); cr.set_source_rgb(*WOOD2); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(8); cr.stroke()
    for sx in (-120, 14):
        for sy in (-440, -220):
            cr.rectangle(sx, sy, 106, 190); cr.set_source_rgba(0, 0, 0, 0.18); cr.fill()
    cr.move_to(0, -470); cr.line_to(0, 0); cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    for dx in (-16, 16):
        cr.arc(dx, -225, 9, 0, 2 * math.pi); cr.set_source_rgb(*GOLDC); cr.fill()
    cr.restore()


def paper_stamp(cr, s, x, y, p):
    """Red stamp on a white slip so it reads over a dark door."""
    if p <= 0:
        return
    cr.save(); cr.translate(x, y - 27); cr.rotate(-0.08); panel(cr, -430, -85, 860, 170, (1, 1, 1), r=16, alpha=min(1, p * 1.5)); cr.restore()
    stamp(cr, s, x, y + 8, p, col=RED, size=96)


def justice(cr, x, y, s, t):
    """Generic robed justice behind the bench."""
    man(cr, x, y, s, t, suit=ROBE, tie=(0.95, 0.95, 0.95), skin=SKIN_LT, hair=(0.75, 0.75, 0.75))


# ================= SCENES
def s0(cr, t):  # hook: HBCU graduate beat Mizzou at the Supreme Court; three months later he vanished
    i = 0; a, b = scene_bounds(i)
    tv = beat(i, "Three months")
    if t < tv:
        court_front(cr)
        gaines(cr, 470, 1050, 1.35, t, pose="open" if t > beat(i, "beat the") else "rest")
        pop_text(cr, "1938", 470, 210, 170, t, a + 0.05, color=MAROON, outline=(1, 1, 1))
        pop_text(cr, "HBCU GRADUATE", 470, 330, 66, t, beat(i, "H. B. C. U."), color=TEXT, outline=(1, 1, 1))
        stamp(cr, "HE WON", 1300, 640, prog(t, beat(i, "beat the"), 0.4), col=(0.15, 0.50, 0.25), size=120)
        ps = prog(t, beat(i, "University of"), 0.4)
        if ps > 0:
            panel(cr, 840, 60, 920, 120, MAROON, r=24, alpha=ps)
            text(cr, "v. UNIVERSITY OF MISSOURI", 1300, 140, 54, GOLDC, alpha=ps)
    else:
        night_street(cr, t); lamp(cr, 1250, 1000)
        pv = prog(t, beat(i, "vanished"), 0.3)
        if pv < 1:
            cr.push_group(); gaines(cr, 960, 1050, 1.35, t); cr.pop_group_to_source(); cr.paint_with_alpha(1 - pv)
        outline_man(cr, 960, 1050, 1.35, pv)
        pop_text(cr, "3 MONTHS LATER...", 960, 190, 110, t, tv, color=GOLDC, outline=INK)
    sceneout(cr, t, a, b)


def s1(cr, t):  # Lloyd Gaines; graduated from Lincoln University (Jefferson City, MO), started by Black soldiers after the Civil War
    i = 1; a, b = scene_bounds(i)
    ts = beat(i, "a school started")
    street(cr)
    building(cr, 1300, 880, 780, 330, BRICK, cols=4)
    ph = prog(t, beat(i, "Lincoln"), 0.4)
    if ph > 0:
        panel(cr, 880, 110, 840, 210, LU_BLUE, r=26, alpha=ph)
        text(cr, "LINCOLN UNIVERSITY", 1300, 205, 66, (1, 1, 1), alpha=ph)
        text(cr, "Jefferson City, Missouri", 1300, 280, 44, GOLDC, alpha=ph)
    gx = 470 - 200 * ease(prog(t, ts, 0.7))
    gaines(cr, gx, 1050, 1.25, t, pose="hold" if t > beat(i, "graduated") else "rest")
    if t > beat(i, "graduated"):
        grad_cap(cr, gx, head_y(1050, 1.25, t), 1.25)
        diploma(cr, gx + 175, 1050 - 330 * 1.25 - 20, 0.8, prog(t, beat(i, "graduated"), 0.4))
    if t < ts:
        name_tag(cr, "Lloyd Gaines", None, 470, 150, prog(t, beat(i, "Lloyd"), 0.4), size=70)
    else:
        for k in range(4):
            q = prog(t, ts + k * 0.15, 0.4)
            if q > 0:
                soldier(cr, 760 + k * 270, 1050, 0.95 * back_out(q), t, k)
        pop_text(cr, "STARTED BY BLACK SOLDIERS", 1200, 430, 66, t, beat(i, "Black soldiers"), color=MAROON, outline=(1, 1, 1))
    sceneout(cr, t, a, b)


def s2(cr, t):  # wanted to be a lawyer; Mizzou law turned him away because he was Black; Houston took the case
    i = 2; a, b = scene_bounds(i)
    tb = beat(i, "But the"); th = beat(i, "So Charles")
    if t < tb:
        classroom(cr)
        for k in range(12):
            cr.rectangle(980 + k * 60, 330 + (k % 3) * 14, 50, 250 - (k % 3) * 14)
            cr.set_source_rgb(*[MAROON, LU_BLUE, (0.20, 0.36, 0.26), WOOD_DK][k % 4]); cr.fill_preserve()
            cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
        cr.rectangle(940, 580, 800, 26); cr.set_source_rgb(*WOOD2); cr.fill()
        gaines(cr, 560, 1050, 1.35, t, pose="open")
        gavel(cr, 1340, 720, 0.8, rot=-0.6)
        pop_text(cr, "HIS DREAM: LAWYER", 1250, 210, 78, t, beat(i, "lawyer") - 0.2, color=MAROON, outline=(1, 1, 1))
    elif t < th:
        street(cr)
        columned(cr, 1280, 880, 900, 560, ncol=8, label="UNIVERSITY OF MISSOURI · LAW")
        shut_door(cr, 1280, 850, 0.85)
        gaines(cr, 480, 1050, 1.3, t)
        paper_stamp(cr, "TURNED AWAY", 1280, 640, prog(t, beat(i, "turned"), 0.4))
        pop_text(cr, "BECAUSE HE WAS BLACK", 960, 160, 86, t, beat(i, "because"), color=MAROON, outline=(1, 1, 1))
    else:
        bg(cr)
        cr.rectangle(0, 880, W, 200); cr.set_source_rgb(0.80, 0.78, 0.74); cr.fill()
        q = prog(t, beat(i, "all the way"), 0.5)
        if q > 0:
            capitol(cr, 1440, 880, 0.85 * back_out(q))
            pop_text(cr, "TO WASHINGTON", 1440, 330, 66, t, beat(i, "Washington"), color=MAROON, outline=(1, 1, 1))
        houston(cr, 380, 1050, 1.25 * back_out(prog(t, th, 0.45)), t, pose="point")
        gaines(cr, 790, 1050, 1.2, t)
        name_tag(cr, "Charles Hamilton Houston", "civil rights lawyer", 470, 200, prog(t, th + 0.2, 0.4), size=50)
    sceneout(cr, t, a, b)


def s3(cr, t):  # Dec 12, 1938: ruling for Gaines; admit him or give an equal law school in state
    i = 3; a, b = scene_bounds(i)
    tm = beat(i, "Missouri had")
    if t < tm:
        courtroom(cr)
        for k in range(8):  # eight justices sat (one vacancy)
            justice(cr, 760 + k * 145, 790, 0.72, t + k * 0.5)
        rounded_rect(cr, 680, 620, 1180, 260, 12); cr.set_source_rgb(*WOOD2); cr.fill_preserve()
        cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
        gaines(cr, 370, 1050, 1.25, t, pose="open" if t > beat(i, "ruled") else "rest")
        pop_text(cr, "DECEMBER 12, 1938", 960, 170, 100, t, beat(i, "December"), color=MAROON, outline=(1, 1, 1))
        stamp(cr, "RULED FOR GAINES", 1270, 780, prog(t, beat(i, "ruled"), 0.4), col=GOLDC, size=84, rot=-0.03)
    else:
        bg(cr)
        ground(cr, 900)
        gaines(cr, 960, 1050, 1.25, t, pose="open")
        text(cr, "MISSOURI HAD TO...", 960, 170, 84, MAROON, alpha=prog(t, tm, 0.3), outline=(1, 1, 1))
        card(cr, 90, 330, 600, 260, "1. LET HIM IN", "to the state's law school", prog(t, beat(i, "let him"), 0.4))
        card(cr, 1230, 330, 600, 260, "2. EQUAL SCHOOL", "inside Missouri", prog(t, beat(i, "or give"), 0.4), col=LU_BLUE)
    sceneout(cr, t, a, b)


def s4(cr, t):  # Bo: part nobody tells you; Missouri didn't let him in; separate Black law school in an old beauty college
    i = 4; a, b = scene_bounds(i)
    tm = beat(i, "Missouri didn't"); tl = beat(i, "Lawmakers")
    if t < tm:
        bg(cr)
        bo(cr, 960, 1050, 0.56, t, pose="think", talk=False, brow=0.6)
        pop_text(cr, "THE PART NOBODY TELLS YOU", W / 2, 140, 84, t, a + 0.15, color=MAROON, outline=(1, 1, 1))
    elif t < tl:
        street(cr)
        columned(cr, 1280, 880, 900, 560, ncol=8, label="UNIVERSITY OF MISSOURI · LAW")
        shut_door(cr, 1280, 850, 0.85)
        gaines(cr, 480, 1050, 1.3, t)
        paper_stamp(cr, "STILL CLOSED", 1280, 640, prog(t, tm + 0.3, 0.4))
    else:
        street(cr)
        building(cr, 1180, 880, 900, 380, (0.88, 0.80, 0.70), cols=6)
        pl = prog(t, tl + 0.2, 0.4)
        if pl > 0:
            panel(cr, 700, 60, 960, 190, LU_BLUE, r=26, alpha=pl)
            text(cr, "A SEPARATE LAW SCHOOL", 1180, 145, 64, (1, 1, 1), alpha=pl)
            text(cr, "for Black students only", 1180, 215, 44, GOLDC, alpha=pl)
        for k in range(3):  # its students
            man(cr, 250 + k * 260, 1050, 0.95, t + k, suit=COATS[k], skin=(0.32 + 0.04 * k, 0.22, 0.14), hair=HAIR_DK,
                pose="hold" if k == 1 else "rest", prop="ledger" if k == 1 else None)
        pb = prog(t, beat(i, "old beauty"), 0.4)
        if pb > 0:
            panel(cr, 960, 910, 860, 140, (1, 1, 1), r=22, alpha=pb)
            text(cr, "in an old BEAUTY COLLEGE", 1390, 970, 52, MAROON, alpha=pb)
            text(cr, "St. Louis, 1939", 1390, 1025, 40, TEXT, alpha=pb)
    sceneout(cr, t, a, b)


def s5(cr, t):  # Gaines gone; March 19, 1939 left a Chicago fraternity house, reportedly for stamps; never seen again; unproven
    i = 5; a, b = scene_bounds(i)
    to = beat(i, "On March"); tn = beat(i, "He was never"); tt = beat(i, "There are")
    night_street(cr, t)
    if t < to:
        lamp(cr, 1250, 1000)
        outline_man(cr, 960, 1050, 1.35, prog(t, a + 0.1, 0.5))
        pop_text(cr, "GAINES WAS GONE", 960, 190, 110, t, beat(i, "Gaines"), color=GOLDC, outline=INK)
    elif t < tn:
        brownstone(cr, 330, 900); lamp(cr, 1560, 1010)
        k = clamp((t - beat(i, "he left")) / max(0.1, tn - beat(i, "he left")))
        gx = 480 + 780 * k
        walking = 0 < k < 1
        man(cr, gx, 1050, 1.15, t, suit=(0.20, 0.28, 0.46), tie=(0.85, 0.85, 0.85), skin=GAINES_SKIN, hair=HAIR_DK, walking=walking)
        hat(cr, gx, 1050 + (-385 - (abs(math.sin(t * 8)) * 5 if walking else -math.sin(t * 2) * 2)) * 1.15, 1.15)
        pop_text(cr, "MARCH 19, 1939", 1150, 170, 110, t, beat(i, "March"), color=GOLDC, outline=INK)
        pop_text(cr, "CHICAGO", 1150, 280, 74, t, beat(i, "Chicago"), color=(1, 1, 1), outline=INK)
        postage(cr, 760, 470, 1.0, prog(t, beat(i, "some stamps"), 0.4))
    else:
        lamp(cr, 1250, 1000)
        outline_man(cr, 960, 1050, 1.35, 1)
        if t < tt:
            pop_text(cr, "NEVER SEEN AGAIN", 960, 190, 120, t, tn + 0.2, color=GOLDC, outline=INK)
        else:
            text(cr, "?", 480, 640, 330, GOLDC, alpha=0.9 * prog(t, tt, 0.4), scale=1 + 0.04 * math.sin(t * 3))
            text(cr, "?", 1480, 560, 330, GOLDC, alpha=0.9 * prog(t, tt + 0.3, 0.4), scale=1 + 0.04 * math.sin(t * 3 + 1))
            pop_text(cr, "NOTHING PROVEN", 960, 190, 120, t, beat(i, "nobody"), color=(1, 1, 1), outline=INK)
    sceneout(cr, t, a, b)


def s6(cr, t):  # 2006 honorary degree; CTA with Bo
    i = 6; a, b = scene_bounds(i)
    th = beat(i, "Had you")
    if t < th:
        street(cr)
        columned(cr, 1300, 880, 900, 560, ncol=8, label="UNIVERSITY OF MISSOURI · LAW")
        gaines(cr, 500, 1050, 1.3, t, pose="hold" if t > beat(i, "gave") else "rest")
        pop_text(cr, "2006", 500, 210, 150, t, a + 0.3, color=MAROON, outline=(1, 1, 1))
        if t > beat(i, "gave"):
            grad_cap(cr, 500, head_y(1050, 1.3, t), 1.3)
            diploma(cr, 500 + 182, 1050 - 330 * 1.3 - 20, 0.9, prog(t, beat(i, "gave"), 0.4))
        stamp(cr, "HONORARY DEGREE", 1300, 640, prog(t, beat(i, "honorary"), 0.4), col=(0.15, 0.50, 0.25), size=84)
    else:
        bg(cr)
        bo(cr, 420, 1020, 0.6, t, pose="point", pose_to="wave", pose_t=prog(t, th + 1.2, 0.5), talk=False)
        gaines(cr, 1660, 1050, 0.95, t)
        pop_text(cr, "LLOYD GAINES", 1130, 230, 110, t, th, color=MAROON, outline=GOLDC)
        text(cr, "Had you ever heard", 1130, 420, 70, TEXT, alpha=prog(t, th, 0.4))
        text(cr, "his name before today?", 1130, 510, 66, MAROON, alpha=prog(t, th, 0.4))
        pop_text(cr, "Tell us in the comments", 1080, 700, 52, t, th + 0.6)
    k = max(0, (t - (b - 0.8)) / 0.8)
    if k > 0:
        cr.set_source_rgba(*BG, k); cr.paint()
    sceneout(cr, t, a, 1e9)


def thumb_hero(cr, x, y, r):
    """Hero object: the empty dashed outline of a man in a glowing circle."""
    cr.arc(x, y, r, 0, 2 * math.pi); cr.set_source_rgb(*NIGHT); cr.fill_preserve()
    cr.set_source_rgb(*GOLDC); cr.set_line_width(r * 0.06); cr.stroke()
    outline_man(cr, x, y + r * 0.86, r / 262.0, 1.0)
    text(cr, "?", x, y + r * 0.50, r * 0.75, GOLDC)


SCENES = [s0, s1, s2, s3, s4, s5, s6]
