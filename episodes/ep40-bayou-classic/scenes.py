"""Ep40 scenes: the Bayou Classic, Grambling vs Southern (1974). One function per paragraph."""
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
    k = max(0, (t - (b - 0.2)) / 0.2)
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

def church(cr, x, y, s=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.rectangle(-170, -260, 340, 260); cr.set_source_rgb(0.95, 0.93, 0.88); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    cr.move_to(-190, -260); cr.line_to(0, -380); cr.line_to(190, -260); cr.close_path()
    cr.set_source_rgb(*MAROON); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    cr.rectangle(-40, -500, 80, 140); cr.set_source_rgb(0.95, 0.93, 0.88); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    cr.move_to(-55, -500); cr.line_to(0, -580); cr.line_to(55, -500); cr.close_path()
    cr.set_source_rgb(*MAROON); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    cr.move_to(0, -640); cr.line_to(0, -585); cr.move_to(-18, -620); cr.line_to(18, -620)
    cr.set_line_width(6); cr.stroke()
    for wx in (-110, 110):
        cr.move_to(wx - 26, -110); cr.line_to(wx - 26, -180); cr.curve_to(wx - 26, -215, wx + 26, -215, wx + 26, -180)
        cr.line_to(wx + 26, -110); cr.close_path(); cr.set_source_rgb(0.98, 0.88, 0.60); cr.fill_preserve()
        cr.set_source_rgb(*INK); cr.set_line_width(3); cr.stroke()
    cr.rectangle(-36, -140, 72, 140); cr.set_source_rgb(*WOOD_DK); cr.fill()
    cr.restore()



def lawn(cr, sky=(0.86, 0.92, 0.98)):
    bg(cr, sky, (0.96, 0.93, 0.86))
    cr.rectangle(0, 880, W, 200); cr.set_source_rgb(*GRASS); cr.fill()
    cr.move_to(0, 880); cr.line_to(W, 880); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()


# ---------------- ep12 people and props (no logos, seals or team marks; school names as text only)
FAMU_ORANGE = (0.93, 0.47, 0.13)
FAMU_GREEN = (0.05, 0.42, 0.24)
KU_BLUE = (0.20, 0.30, 0.55)
FOSTER_SKIN = (0.34, 0.22, 0.15)
BAND_SKINS = [(0.36, 0.24, 0.16), (0.26, 0.17, 0.11), (0.46, 0.32, 0.22), (0.32, 0.21, 0.14), (0.40, 0.27, 0.18)]
BRASS = (0.93, 0.76, 0.28)
WHITE_SKINS = [(0.93, 0.80, 0.68), (0.90, 0.76, 0.62), (0.95, 0.84, 0.72)]
FR_BLUE = (0.10, 0.25, 0.60)
FR_RED = (0.85, 0.16, 0.20)


def foster(cr, x, y, s=1.0, t=0.0, pose="rest", baton=False, older=False, walking=False, clarinet=False):
    """William P. Foster: stylized man in a dark suit (no mouth). older = gray hair + glasses."""
    if s <= 0.01:
        return
    hair = GRAY if older else HAIR_DK
    man(cr, x, y, s, t, suit=(0.14, 0.14, 0.18), tie=FAMU_ORANGE if older else MAROON, skin=FOSTER_SKIN,
        hair=hair, pose=pose, walking=walking)
    hy = head_y(y, s, t) if not walking else y + (-385 - abs(math.sin(t * 8)) * 5) * s
    if older:
        glasses(cr, x, hy, s)
    if baton and pose in ("point", "hold"):
        hx, hyy = (175, -360) if pose == "point" else (140, -330)
        wob = math.sin(t * 6) * 0.25
        cr.save(); cr.translate(x + hx * s, y + hyy * s); cr.rotate(-0.9 + wob)
        cr.move_to(0, 0); cr.line_to(0, -110 * s); cr.set_source_rgb(1, 1, 1); cr.set_line_width(8 * s)
        cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke(); cr.restore()
    if clarinet:
        cr.save(); cr.translate(x + 10 * s, y - 250 * s); cr.rotate(0.15)
        cr.rectangle(-8 * s, -60 * s, 16 * s, 190 * s); cr.set_source_rgb(0.08, 0.08, 0.08); cr.fill()
        cr.move_to(-8 * s, 130 * s); cr.line_to(-22 * s, 160 * s); cr.line_to(22 * s, 160 * s); cr.line_to(8 * s, 130 * s)
        cr.close_path(); cr.fill(); cr.restore()


def bandsman(cr, x, y, s, t, k=0, uni=FAMU_GREEN, trim=FAMU_ORANGE, skin=None, step=True, inst="horn", plume=True,
             phase=0.0):
    """Marching band member: shako + plume, uniform, instrument, high-step legs (no mouth)."""
    if s <= 0.01:
        return
    skin = skin or BAND_SKINS[k % len(BAND_SKINS)]
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.save(); cr.scale(1, 0.12); cr.arc(0, 30, 90, 0, 2 * math.pi); cr.restore()
    cr.set_source_rgba(0, 0, 0, 0.12); cr.fill()
    ph = t * 4.2 + phase + k * 0.0
    lift = max(0, math.sin(ph * math.pi)) if step else 0
    lift2 = max(0, -math.sin(ph * math.pi)) if step else 0
    bob = -6 * (lift + lift2)
    cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_join(cairo.LINE_JOIN_ROUND)
    for dx, l in ((-20, lift), (20, lift2)):
        knee = (dx + 40 * l, -95 - 60 * l + bob)
        foot = (dx + 10 * l, -8 - 60 * l)
        for w, c in ((32, INK), (24, uni)):
            cr.move_to(dx, -170 + bob); cr.line_to(*knee); cr.line_to(*foot)
            cr.set_line_width(w); cr.set_source_rgb(*c); cr.stroke()
        cr.save(); cr.translate(foot[0] + 8, foot[1]); cr.scale(1, 0.5); cr.arc(0, 0, 21, math.pi, 2 * math.pi); cr.restore()
        cr.set_source_rgb(1, 1, 1); cr.fill()
    cr.move_to(-54, -325 + bob); cr.line_to(54, -325 + bob); cr.line_to(50, -160 + bob); cr.line_to(-50, -160 + bob)
    cr.close_path(); cr.set_source_rgb(*uni); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    for yy in (-290, -250, -210):
        cr.move_to(-30, yy + bob); cr.line_to(30, yy + bob); cr.set_source_rgb(*trim); cr.set_line_width(8); cr.stroke()
    cr.move_to(-50, -335 + bob); cr.line_to(50, -175 + bob); cr.set_source_rgb(*trim); cr.set_line_width(14); cr.stroke()
    hy = -380 + bob
    cr.rectangle(-13, -345 + bob, 26, 22); cr.set_source_rgb(*skin); cr.fill()
    cr.arc(0, hy, 44, 0, 2 * math.pi); cr.set_source_rgb(*skin); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(3); cr.stroke()
    cr.rectangle(-38, hy - 118, 76, 86); cr.set_source_rgb(*uni); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    cr.rectangle(-44, hy - 38, 88, 12); cr.set_source_rgb(*INK); cr.fill()
    cr.rectangle(-38, hy - 70, 76, 10); cr.set_source_rgb(*trim); cr.fill()
    if plume:
        sw = math.sin(t * 5 + k) * 6
        cr.move_to(0, hy - 118); cr.curve_to(-20 + sw, hy - 150, -10 + sw, hy - 200, 6 + sw, hy - 215)
        cr.curve_to(18 + sw, hy - 190, 14, hy - 150, 0, hy - 118); cr.set_source_rgb(*(trim if uni != FAMU_GREEN else (1, 1, 1)))
        cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(2.5); cr.stroke()
    for dx in (-15, 15):
        cr.arc(dx, hy - 4, 7.5, 0, 2 * math.pi); cr.set_source_rgb(1, 1, 1); cr.fill()
        cr.arc(dx + 1, hy - 3, 3.4, 0, 2 * math.pi); cr.set_source_rgb(*BLACK); cr.fill()
    if inst == "horn":
        cr.move_to(20, hy + 34); cr.line_to(120, hy + 20); cr.set_source_rgb(*BRASS); cr.set_line_width(12); cr.stroke()
        cr.move_to(110, hy - 10); cr.line_to(160, hy - 28); cr.line_to(160, hy + 70); cr.line_to(110, hy + 50); cr.close_path()
        cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(3); cr.stroke()
        cr.arc(30, hy + 70, 14, 0, 2 * math.pi); cr.set_source_rgb(*skin); cr.fill()
    elif inst == "drum":
        cr.save(); cr.translate(0, -215 + bob); cr.scale(1, 0.45); cr.arc(0, 0, 62, 0, 2 * math.pi); cr.restore()
        cr.set_source_rgb(0.95, 0.95, 0.95); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(3); cr.stroke()
        cr.rectangle(-62, -215 + bob, 124, 70); cr.set_source_rgb(*trim); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
        hit = abs(math.sin(t * 8.4 + k))
        for dx in (-30, 30):
            cr.move_to(dx, -240 + bob - 40 * hit); cr.line_to(dx * 0.3, -222 + bob)
            cr.set_source_rgb(0.95, 0.90, 0.80); cr.set_line_width(7); cr.stroke()
    elif inst == "clarinet":
        cr.move_to(0, hy + 30); cr.line_to(20, hy + 170); cr.set_source_rgb(0.08, 0.08, 0.08); cr.set_line_width(14); cr.stroke()
    cr.restore()


def band_block(cr, x0, y0, cols, rows, s, t, dx=110, dy=48, uni=FAMU_GREEN, trim=FAMU_ORANGE, n=None, p=1.0,
               skins=None, step=True):
    """Rows drawn back to front so nearer rows overlap farther ones."""
    count = 0
    total = n if n is not None else cols * rows
    for r in range(rows):
        for c in range(cols):
            idx = r * cols + c
            if idx >= total:
                continue
            pk = clamp(p * total - idx) if p < 1 else 1
            if pk <= 0:
                continue
            k = idx
            inst = "drum" if r == rows - 1 and rows > 1 else ("clarinet" if c % 4 == 1 else "horn")
            sk = skins[k % len(skins)] if skins else None
            sc = s * (0.8 + 0.2 * (r + 1) / rows)
            bandsman(cr, x0 + c * dx + (r % 2) * dx * 0.5, y0 + r * dy, sc * back_out(pk), t, k=k, uni=uni, trim=trim,
                     skin=sk, inst=inst, step=step, phase=(c % 2) * 0.5)
            count += 1
    return count


def eiffel(cr, x, y, s=1.0, col=(0.45, 0.35, 0.30)):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.move_to(-230, 0); cr.curve_to(-120, -220, -60, -480, -22, -760); cr.line_to(22, -760)
    cr.curve_to(60, -480, 120, -220, 230, 0); cr.line_to(150, 0); cr.curve_to(80, -110, -80, -110, -150, 0); cr.close_path()
    cr.set_source_rgb(*col); cr.fill()
    for yy, w in ((-300, 130), (-520, 70)):
        cr.rectangle(-w, yy, 2 * w, 20); cr.fill()
    cr.move_to(0, -760); cr.line_to(0, -840); cr.set_line_width(8); cr.stroke()
    cr.restore()


def tricolor(cr, x, y, w, h, t, p=1.0):
    if p <= 0:
        return
    cr.save(); cr.translate(x, y); cr.scale(back_out(p), back_out(p))
    cr.move_to(0, 0); cr.line_to(0, h * 2.2); cr.set_source_rgb(*INK); cr.set_line_width(8); cr.stroke()
    for k, c in enumerate((FR_BLUE, (1, 1, 1), FR_RED)):
        for j in range(8):
            xx = k * w / 3 + j * w / 24
            wv = math.sin(t * 4 + xx * 0.02) * 8
            cr.rectangle(xx, wv, w / 24 + 1, h); cr.set_source_rgb(*c); cr.fill()
    cr.restore()


def us_flag(cr, x, y, w, h, t, p=1.0):
    if p <= 0:
        return
    cr.save(); cr.translate(x, y); cr.scale(back_out(p), back_out(p))
    cr.move_to(0, 0); cr.line_to(0, h * 2.2); cr.set_source_rgb(*INK); cr.set_line_width(8); cr.stroke()
    for j in range(24):
        xx = j * w / 24; wv = math.sin(t * 4 + xx * 0.02) * 8
        for r in range(7):
            cr.rectangle(xx, wv + r * h / 7, w / 24 + 1, h / 7 / 2 + 0.5); cr.set_source_rgb(0.78, 0.12, 0.16); cr.fill()
            cr.rectangle(xx, wv + r * h / 7 + h / 14, w / 24 + 1, h / 14 + 0.5); cr.set_source_rgb(1, 1, 1); cr.fill()
        if xx < w * 0.42:
            cr.rectangle(xx, wv, w / 24 + 1, h * 0.54); cr.set_source_rgb(0.12, 0.20, 0.45); cr.fill()
    cr.restore()


def gate(cr, x, y, p, label="BAND"):
    """Closed gate in front of a practice field."""
    cr.save(); cr.translate(x, y)
    for k in range(9):
        cr.rectangle(-260 + k * 62, -300, 14, 300); cr.set_source_rgb(0.30, 0.30, 0.34); cr.fill()
    for yy in (-260, -60):
        cr.rectangle(-270, yy, 540, 16); cr.fill()
    cr.restore()


def stadium(cr, t, night=True):
    top = (0.10, 0.12, 0.25) if night else (0.86, 0.91, 0.97)
    bg(cr, top, (0.20, 0.22, 0.32) if night else (0.95, 0.93, 0.88))
    cr.move_to(0, 520); cr.curve_to(500, 380, 1420, 380, W, 520); cr.line_to(W, 760); cr.line_to(0, 760); cr.close_path()
    cr.set_source_rgb(0.28, 0.28, 0.36); cr.fill()
    rnd = random.Random(4)
    for k in range(260):
        xx = rnd.uniform(0, W); yy = rnd.uniform(470, 750)
        if yy < 520 - 140 * math.sin(math.pi * xx / W) + 0:
            continue
        flick = 0.5 + 0.5 * math.sin(t * 6 + k)
        cr.arc(xx, yy, 5, 0, 2 * math.pi); cr.set_source_rgba(1, 1, 0.8, 0.25 + 0.5 * flick * (k % 3 == 0)); cr.fill()
    for lx in (220, 1700):
        cr.rectangle(lx - 6, 160, 12, 360); cr.set_source_rgb(0.5, 0.5, 0.55); cr.fill()
        rounded_rect(cr, lx - 80, 110, 160, 70, 10); cr.set_source_rgb(1, 1, 0.9); cr.fill()
    cr.rectangle(0, 760, W, H - 760); cr.set_source_rgb(0.28, 0.56, 0.30); cr.fill()
    for k in range(10):
        xx = 96 + k * 192
        cr.move_to(xx, 760); cr.line_to(xx - 40, H); cr.set_source_rgba(1, 1, 1, 0.6); cr.set_line_width(5); cr.stroke()


def counter(cr, n, x, y, size, col=MAROON, alpha=1.0):
    text(cr, str(n), x, y, size, col, alpha=alpha, outline=(1, 1, 1))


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
    cr.set_source_rgb(*FAMU_GREEN); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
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


# ---------------- ep33 people and props (no logos, seals or team marks; school names as text only)
SU_BLUE = (0.36, 0.62, 0.86)      # Columbia blue (school color)
SU_GOLD = (0.98, 0.76, 0.18)      # gold (school color)
SU_NAVY = (0.10, 0.16, 0.34)
GREGGS_SKIN = (0.30, 0.20, 0.13)
DAVIS_SKIN = (0.40, 0.27, 0.18)
NOTE_COLS = [SU_GOLD, SU_BLUE, MAROON, (0.95, 0.45, 0.35)]


def band_cap(cr, x, hy, s, crown=SU_NAVY, band=SU_GOLD):
    """Military-style peaked band director's cap (plain: no letter, no emblem)."""
    cr.save(); cr.translate(x, hy); cr.scale(s, s)
    cr.move_to(-58, -30); cr.curve_to(-70, -90, 70, -90, 58, -30); cr.close_path()
    cr.set_source_rgb(*crown); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    cr.rectangle(-52, -42, 104, 16); cr.set_source_rgb(*band); cr.fill()
    cr.save(); cr.translate(0, -24); cr.scale(1, 0.35); cr.arc(0, 0, 54, 0, math.pi); cr.restore()
    cr.set_source_rgb(0.05, 0.05, 0.08); cr.fill()
    cr.restore()


def greggs(cr, x, y, s=1.0, t=0.0, pose="rest", pose_to=None, pose_t=0.0, baton=False, older=False, walking=False):
    """Isaac 'Doc' Greggs: stylized man in a navy director's uniform with gold trim and cap (no mouth)."""
    if s <= 0.01:
        return
    man(cr, x, y, s, t, suit=SU_NAVY, tie=SU_GOLD, skin=GREGGS_SKIN, hair=GRAY if older else HAIR_DK,
        pose=pose, pose_to=pose_to, pose_t=pose_t, walking=walking)
    hy = head_y(y, s, t) if not walking else y + (-385 - abs(math.sin(t * 8)) * 5) * s
    if older:
        glasses(cr, x, hy, s)
    band_cap(cr, x, hy, s)
    # gold shoulder cords
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    for sx in (-1, 1):
        cr.move_to(sx * 50, -325); cr.curve_to(sx * 30, -300, sx * 30, -270, sx * 48, -255)
        cr.set_source_rgb(*SU_GOLD); cr.set_line_width(7); cr.stroke()
    cr.restore()
    pz = pose_to if (pose_to and pose_t > 0.5) else pose
    if baton and pz in ("point", "hold", "open"):
        hx, hyy = {"point": (175, -360), "hold": (140, -330), "open": (150, -320)}[pz]
        wob = math.sin(t * 6) * 0.25
        cr.save(); cr.translate(x + hx * s, y + hyy * s); cr.rotate(-0.9 + wob)
        cr.move_to(0, 0); cr.line_to(0, -120 * s); cr.set_source_rgb(1, 1, 1); cr.set_line_width(8 * s)
        cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke(); cr.restore()


def davis(cr, x, y, s=1.0, t=0.0, pose="rest", baton=False):
    """T. Leroy Davis, first director (1947): stylized man in a 1940s brown suit and bow-tie look (no mouth)."""
    man(cr, x, y, s, t, suit=(0.34, 0.25, 0.18), tie=SU_BLUE, skin=DAVIS_SKIN, hair=HAIR_DK, pose=pose)
    hy = head_y(y, s, t)
    glasses(cr, x, hy, s)
    if baton and pose in ("point", "hold"):
        hx, hyy = (175, -360) if pose == "point" else (140, -330)
        cr.save(); cr.translate(x + hx * s, y + hyy * s); cr.rotate(-0.9 + math.sin(t * 6) * 0.25)
        cr.move_to(0, 0); cr.line_to(0, -110 * s); cr.set_source_rgb(1, 1, 1); cr.set_line_width(8 * s)
        cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke(); cr.restore()


def note(cr, x, y, s, col, alpha=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.save(); cr.rotate(-0.4); cr.scale(1.3, 1); cr.arc(0, 0, 14, 0, 2 * math.pi); cr.restore()
    cr.set_source_rgba(*col, alpha); cr.fill()
    cr.rectangle(14, -70, 6, 70); cr.fill()
    cr.move_to(20, -70); cr.curve_to(40, -55, 44, -40, 34, -22); cr.set_line_width(6); cr.set_source_rgba(*col, alpha); cr.stroke()
    cr.restore()


def notes(cr, x, y, t, n=6, spread=260, rise=320, seed=1, p=1.0):
    if p <= 0:
        return
    rnd = random.Random(seed)
    for k in range(n):
        ph = (t * 0.6 + k / n) % 1.0
        xx = x + rnd.uniform(-spread / 2, spread / 2) + math.sin(t * 2 + k) * 20
        yy = y - ph * rise
        a = min(1, ph * 4) * (1 - ph) * 1.6 * p
        note(cr, xx, yy, 1.1, NOTE_COLS[k % 4], alpha=clamp(a))


def jukebox(cr, x, y, s=1.0, t=0.0, label="TOP 40"):
    """Generic arched jukebox (no brand)."""
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.move_to(-170, 0); cr.line_to(-170, -380); cr.curve_to(-170, -560, 170, -560, 170, -380); cr.line_to(170, 0); cr.close_path()
    cr.set_source_rgb(0.55, 0.22, 0.14); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    glow = 0.6 + 0.4 * math.sin(t * 5)
    cr.move_to(-140, -380); cr.curve_to(-140, -525, 140, -525, 140, -380)
    cr.set_source_rgba(1.0, 0.75, 0.25, glow); cr.set_line_width(18); cr.stroke()
    rounded_rect(cr, -120, -390, 240, 150, 14); cr.set_source_rgb(0.98, 0.93, 0.78); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    for k in range(4):
        cr.rectangle(-100, -370 + k * 34, 200, 18); cr.set_source_rgb(*NOTE_COLS[k]); cr.fill()
    rounded_rect(cr, -120, -220, 240, 190, 14); cr.set_source_rgb(0.25, 0.14, 0.10); cr.fill()
    for k in range(5):
        cr.rectangle(-100, -205 + k * 34, 200, 14); cr.set_source_rgb(0.45, 0.30, 0.20); cr.fill()
    cr.restore()
    text(cr, label, x, y - 470 * s, 40 * s, (1, 1, 1), outline=INK)


def radio(cr, x, y, s=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    rounded_rect(cr, -170, -200, 340, 200, 30); cr.set_source_rgb(0.80, 0.55, 0.30); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    cr.arc(-70, -100, 60, 0, 2 * math.pi); cr.set_source_rgb(0.35, 0.25, 0.18); cr.fill()
    rounded_rect(cr, 20, -160, 120, 50, 8); cr.set_source_rgb(0.98, 0.93, 0.78); cr.fill()
    for k in range(2):
        cr.arc(50 + k * 60, -60, 16, 0, 2 * math.pi); cr.set_source_rgb(*INK); cr.fill()
    cr.move_to(100, -200); cr.line_to(150, -300); cr.set_line_width(5); cr.stroke()
    cr.restore()


def su_field(cr):
    lawn(cr, (0.84, 0.91, 0.98))
    for k in range(10):
        xx = 96 + k * 192
        cr.move_to(xx, 880); cr.line_to(xx - 30, H); cr.set_source_rgba(1, 1, 1, 0.6); cr.set_line_width(5); cr.stroke()


def museum(cr, x, y, s=1.0):
    """Generic modern museum building (stylized, tiered bronze-colored lattice; no logo)."""
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    col = (0.62, 0.42, 0.24)
    for k, (w, h) in enumerate(((560, 150), (640, 150), (720, 150))):
        yy = -150 * (3 - k) - 60
        cr.move_to(-w / 2 + 30, yy + h); cr.line_to(-w / 2, yy); cr.line_to(w / 2, yy); cr.line_to(w / 2 - 30, yy + h); cr.close_path()
        cr.set_source_rgb(*col); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
        for j in range(int(w / 40)):
            xx = -w / 2 + 20 + j * 40
            cr.move_to(xx, yy + 10); cr.line_to(xx, yy + h - 10); cr.set_source_rgba(0.35, 0.22, 0.12, 0.6); cr.set_line_width(4); cr.stroke()
    cr.rectangle(-300, -60, 600, 60); cr.set_source_rgb(0.85, 0.85, 0.85); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    cr.rectangle(-60, -60, 120, 60); cr.set_source_rgb(0.30, 0.40, 0.50); cr.fill()
    cr.restore()


def display_case(cr, x, y, s, t, p=1.0):
    """Glass case on a plinth holding the director's cap."""
    if p <= 0:
        return
    k = back_out(p)
    cr.save(); cr.translate(x, y); cr.scale(s * k, s * k)
    cr.rectangle(-170, -260, 340, 260); cr.set_source_rgb(0.92, 0.90, 0.86); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    cr.rectangle(-150, -560, 300, 300); cr.set_source_rgba(0.80, 0.92, 0.98, 0.45); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    cr.move_to(-120, -540); cr.line_to(-60, -300); cr.set_source_rgba(1, 1, 1, 0.7); cr.set_line_width(8); cr.stroke()
    cr.restore()
    band_cap(cr, x, y - 330 * s * k, 2.0 * s * k)


def plaque(cr, x, y, w, h, l1, l2, p):
    if p <= 0:
        return
    k = back_out(p)
    cr.save(); cr.translate(x, y); cr.scale(k, k)
    rounded_rect(cr, -w / 2, -h / 2, w, h, 20); cr.set_source_rgb(0.55, 0.38, 0.20); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    rounded_rect(cr, -w / 2 + 24, -h / 2 + 24, w - 48, h - 48, 12); cr.set_source_rgb(*SU_GOLD); cr.fill()
    cr.restore()
    text(cr, l1, x, y - h * 0.06 * k, 54 * k, INK)
    text(cr, l2, x, y + h * 0.24 * k, 80 * k, MAROON)


def su_band(cr, x0, y0, cols, rows, s, t, **kw):
    kw.setdefault("uni", SU_BLUE); kw.setdefault("trim", SU_GOLD)
    return band_block(cr, x0, y0, cols, rows, s, t, **kw)


# ---------------- ep40 people and props (no logos, seals or team marks; school names as text only)
GS_BLACK = (0.10, 0.10, 0.11)
GS_GOLD = (0.95, 0.70, 0.10)
ROB_SKIN = (0.38, 0.25, 0.16)
WMS_SKIN = (0.32, 0.21, 0.14)
FIELD = (0.28, 0.56, 0.30)


def football(cr, x, y, s=1.0, rot=0.0):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    cr.move_to(-60, 0); cr.curve_to(-30, -44, 30, -44, 60, 0); cr.curve_to(30, 44, -30, 44, -60, 0); cr.close_path()
    cr.set_source_rgb(0.55, 0.28, 0.13); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    cr.set_source_rgb(1, 1, 1); cr.set_line_width(5)
    cr.move_to(-22, -10); cr.line_to(22, -10)
    for k in (-16, -5, 6, 17):
        cr.move_to(k, -18); cr.line_to(k, -2)
    cr.stroke(); cr.restore()


def player(cr, x, y, s, t, jersey, trim, skin, helmet=True, pose="rest", num=None, ball=False, walking=False, flip=False):
    """Football player: jersey, pads, white pants; helmet has a face bar and no logo. No mouth."""
    if s <= 0.01:
        return
    f = -1 if flip else 1
    cr.save(); cr.translate(x, y); cr.scale(s * f, s)
    cr.save(); cr.scale(1, 0.12); cr.arc(0, 30, 110, 0, 2 * math.pi); cr.restore()
    cr.set_source_rgba(0, 0, 0, 0.15); cr.fill()
    sw = math.sin(t * 8) * 26 if walking else 0
    bob = -abs(math.sin(t * 8)) * 7 if walking else math.sin(t * 2.2) * 2
    cr.set_line_cap(cairo.LINE_CAP_ROUND)
    for dx, d in ((-24, -sw), (24, sw)):
        for w, c in ((44, INK), (35, (0.95, 0.95, 0.93))):
            cr.move_to(dx, -170 + bob); cr.line_to(dx + d * 0.6, -70)
            cr.set_source_rgb(*c); cr.set_line_width(w); cr.stroke()
        cr.move_to(dx + d * 0.6, -62); cr.line_to(dx + d, -10); cr.set_source_rgb(*jersey); cr.set_line_width(26); cr.stroke()
        cr.save(); cr.translate(dx + d + 8, 0); cr.scale(1, 0.5); cr.arc(0, 0, 24, math.pi, 2 * math.pi); cr.restore()
        cr.set_source_rgb(*BLACK); cr.fill()
    pa = {"rest": (((-88, -245), (-74, -170)), ((88, -245), (74, -170))),
          "throw": (((-105, -300), (-150, -350)), ((110, -330), (95, -430))),
          "up": (((-105, -330), (-110, -440)), ((105, -330), (110, -440)))}[pose]
    # arms
    for sx, (e, h) in zip((-62, 62), pa):
        for w, c in ((34, INK), (26, skin)):
            cr.move_to(sx, -305 + bob); cr.line_to(e[0], e[1] + bob); cr.line_to(h[0], h[1] + bob)
            cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.set_source_rgb(*c); cr.set_line_width(w); cr.stroke()
        for w, c in ((52, INK), (43, jersey)):
            cr.move_to(sx, -305 + bob); cr.line_to(sx + (e[0] - sx) * 0.5, -305 + bob + (e[1] + 305) * 0.5)
            cr.set_source_rgb(*c); cr.set_line_width(w); cr.stroke()
    # torso
    cr.move_to(-80, -330 + bob); cr.line_to(80, -330 + bob); cr.line_to(52, -160 + bob); cr.line_to(-52, -160 + bob); cr.close_path()
    cr.set_line_join(cairo.LINE_JOIN_ROUND)
    cr.set_source_rgb(*jersey); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    cr.rectangle(-52, -172 + bob, 104, 14); cr.set_source_rgb(*trim); cr.fill()
    hy = -388 + bob
    cr.arc(0, hy, 48, 0, 2 * math.pi); cr.set_source_rgb(*skin); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    if helmet:
        cr.arc(0, hy - 4, 57, math.pi * 0.93, math.pi * 2.07); cr.line_to(44, hy - 20); cr.line_to(-44, hy - 20); cr.close_path()
        cr.set_source_rgb(*trim); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
        for sx in (-1, 1):
            cr.move_to(sx * 53, hy - 6); cr.line_to(sx * 48, hy + 36); cr.set_source_rgb(*trim); cr.set_line_width(13); cr.stroke()
        cr.move_to(-46, hy + 30); cr.line_to(46, hy + 30); cr.set_source_rgb(0.75, 0.75, 0.78); cr.set_line_width(7); cr.stroke()
    else:
        cr.arc(0, hy, 48, math.pi * 1.05, math.pi * 1.95); cr.set_source_rgb(*HAIR_DK); cr.set_line_width(24); cr.stroke()
    eyes(cr, hy + 2, t, skin, off=0.4 + (x % 7) * 0.3)
    hx, hyy = pa[1][1]
    cr.restore()
    if num:
        text(cr, num, x, y + (-215 + bob) * s, 74 * s, trim)
    if ball:
        football(cr, x + hx * s * f, y + (hyy - 20) * s, 0.75 * s, -0.5)


def robinson(cr, x, y, s, t, pose="rest"):
    """Eddie Robinson: stylized coach in jacket and tie with cap (plain), no mouth."""
    man(cr, x, y, s, t, suit=GS_BLACK, tie=GS_GOLD, skin=ROB_SKIN, hair=HAIR_DK, pose=pose)
    hy = head_y(y, s, t)
    cr.save(); cr.translate(x, hy); cr.scale(s, s)
    cr.arc(0, -14, 50, math.pi, 2 * math.pi); cr.close_path(); cr.set_source_rgb(*GS_GOLD); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    rounded_rect(cr, -10, -22, 80, 13, 6); cr.set_source_rgb(*GS_BLACK); cr.fill()
    cr.restore()


def packed(cr, t, fill=1.0, sky_top=(0.62, 0.78, 0.92), field_y=700):
    """Packed open-air 1974 stadium bowl with a crowd of heads in tiers."""
    bg(cr, sky_top, (0.93, 0.93, 0.88))
    cr.move_to(0, 300); cr.curve_to(500, 180, 1420, 180, W, 300); cr.line_to(W, field_y); cr.line_to(0, field_y); cr.close_path()
    cr.set_source_rgb(0.60, 0.58, 0.58); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    rnd = random.Random(9); cols = [GS_GOLD, GS_BLACK, SU_BLUE, (1, 1, 1), SU_GOLD, MAROON]
    rows = int((field_y - 290) / 38)
    for r in range(rows):
        for c in range(64):
            xx = c * 30.5 + (r % 2) * 15; base = 330 - 105 * math.sin(math.pi * clamp(xx / W))
            yy = base + r * (field_y - 20 - base) / (rows - 1)
            rr = rnd.random(); col = cols[rnd.randrange(6)]; sk = BAND_SKINS[rnd.randrange(5)]
            if rr > fill:
                continue
            j = abs(math.sin(t * 4 + c * 0.6 + r)) * 7
            cr.rectangle(xx - 11, yy - j, 22, 24); cr.set_source_rgb(*col); cr.fill()
            cr.arc(xx, yy - 8 - j, 9, 0, 2 * math.pi); cr.set_source_rgb(*sk); cr.fill()
    cr.rectangle(0, field_y, W, H - field_y); cr.set_source_rgb(*FIELD); cr.fill()
    cr.move_to(0, field_y); cr.line_to(W, field_y); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    for k in range(11):
        xx = k * 192
        cr.move_to(xx, field_y + 4); cr.line_to(xx + (xx - W / 2) * 0.25, H); cr.set_source_rgba(1, 1, 1, 0.6); cr.set_line_width(6); cr.stroke()


LA = [(0, 0), (330, 0), (335, 60), (300, 150), (285, 250), (300, 330), (520, 330), (510, 390), (560, 420), (600, 480),
      (640, 540), (600, 560), (540, 520), (470, 560), (380, 520), (300, 510), (200, 480), (60, 490), (75, 380), (30, 260), (0, 180)]


def louisiana(cr, x, y, s, p=1.0):
    """Simplified outline of Louisiana."""
    if p <= 0:
        return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    for k, (a, b) in enumerate(LA):
        (cr.line_to if k else cr.move_to)(a, b)
    cr.close_path(); cr.set_line_join(cairo.LINE_JOIN_ROUND)
    cr.set_source_rgba(0.98, 0.95, 0.86, p); cr.fill_preserve(); cr.set_source_rgba(*INK, p); cr.set_line_width(5 / s * 1.2); cr.stroke()
    cr.restore()


def pin(cr, x, y, p, col):
    if p <= 0:
        return
    k = back_out(p)
    cr.arc(x, y, 24 * k, 0, 2 * math.pi); cr.set_source_rgb(*col); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()


def dome(cr, x, y, s=1.0):
    """Generic domed stadium (no sign, no sponsor)."""
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.move_to(-420, 0); cr.curve_to(-470, -120, -470, -190, -430, -250); cr.line_to(430, -250)
    cr.curve_to(470, -190, 470, -120, 420, 0); cr.close_path()
    cr.set_source_rgb(0.80, 0.66, 0.42); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    cr.set_line_width(3); cr.set_source_rgba(*INK, 0.35)
    for k in range(-9, 10):
        cr.move_to(k * 45, -245); cr.line_to(k * 43, -5)
    cr.stroke()
    cr.move_to(-430, -250); cr.curve_to(-330, -400, 330, -400, 430, -250); cr.close_path()
    cr.set_source_rgb(0.95, 0.94, 0.90); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    cr.set_line_width(3); cr.set_source_rgba(*INK, 0.3)
    for k in (-240, -120, 0, 120, 240):
        cr.move_to(k, -252); cr.curve_to(k * 0.8, -320, k * 0.5, -350, k * 0.3, -362)
    cr.stroke()
    for k in range(-3, 4):
        cr.rectangle(k * 100 - 20, -60, 40, 60); cr.set_source_rgb(0.30, 0.26, 0.24); cr.fill()
    cr.restore()


def storm(cr, x, y, r, t, a=1.0):
    """Hurricane swirl symbol."""
    cr.save(); cr.translate(x, y); cr.rotate(-t * 2.2)
    cr.set_line_cap(cairo.LINE_CAP_ROUND)
    for arm in range(4):
        for j in range(26):
            u = j / 25; ang = arm * math.pi / 2 + u * 2.6; rr = r * (0.25 + 0.75 * u)
            cr.arc(rr * math.cos(ang), rr * math.sin(ang), r * 0.17 * (1 - 0.75 * u), 0, 2 * math.pi)
            cr.set_source_rgba(0.90, 0.93, 0.98, a); cr.fill()
    cr.arc(0, 0, r * 0.30, 0, 2 * math.pi); cr.set_source_rgba(0.90, 0.93, 0.98, a); cr.fill()
    cr.arc(0, 0, r * 0.13, 0, 2 * math.pi); cr.set_source_rgba(1, 1, 1, a); cr.fill()
    cr.restore()


def crystal(cr, x, y, s, t):
    """Crystal trophy bowl on a wood base (generic shape)."""
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.rectangle(-100, -50, 200, 50); cr.set_source_rgb(*WOOD_DK); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    cr.move_to(-50, -50); cr.line_to(-16, -110); cr.line_to(16, -110); cr.line_to(50, -50); cr.close_path()
    cr.set_source_rgb(0.80, 0.92, 0.98); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    cr.move_to(-110, -280); cr.curve_to(-105, -170, -60, -110, 0, -108); cr.curve_to(60, -110, 105, -170, 110, -280); cr.close_path()
    cr.set_source_rgb(0.84, 0.95, 1.0); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    cr.set_source_rgba(0.40, 0.62, 0.78, 0.8); cr.set_line_width(3)
    for k in range(-3, 4):
        cr.move_to(k * 28, -276); cr.line_to(k * 10 + 22, -128); cr.move_to(k * 28, -276); cr.line_to(k * 10 - 22, -128)
    cr.stroke()
    for k, (a, b) in enumerate(((-80, -300), (70, -230), (10, -170))):
        q = 10 + 12 * abs(math.sin(t * 3 + k * 1.3))
        cr.move_to(a - q, b); cr.line_to(a + q, b); cr.move_to(a, b - q); cr.line_to(a, b + q)
        cr.set_source_rgb(1, 1, 1); cr.set_line_width(6); cr.stroke()
    cr.restore()


def tag(cr, s, x, y, w, h, p, fill, col, size):
    if p <= 0:
        return
    k = back_out(p)
    cr.save(); cr.translate(x, y); cr.scale(k, k)
    panel(cr, -w / 2, -h / 2, w, h, fill, r=22)
    text(cr, s, 0, size * 0.36, size, col); cr.restore()


def gs(cr, x, y, s, t, k=0, **kw):
    player(cr, x, y, s, t, GS_BLACK, GS_GOLD, BAND_SKINS[k % 5], **kw)


def su(cr, x, y, s, t, k=0, **kw):
    player(cr, x, y, s, t, SU_BLUE, SU_GOLD, BAND_SKINS[(k + 2) % 5], **kw)


# ================= SCENES
def s0(cr, t):  # hook: 76,000+ in a New Orleans stadium, 1974; two HBCU teams; neither from New Orleans
    i = 0; a, b = scene_bounds(i)
    tw = beat(i, "to watch two"); tn = beat(i, "And neither")
    packed(cr, t)
    if t < tw:
        run = (t - a) * 60
        for k in range(3):
            gs(cr, 150 + k * 210 + run, 1050, 0.72, t + k * 0.2, k, walking=True)
            su(cr, W - 150 - k * 210 - run, 1050, 0.72, t + k * 0.3, k, walking=True, flip=True)
        if t < beat(i, "more than"):
            tag(cr, "1974", W / 2, 420, 460, 200, prog(t, a + 0.05, 0.35), MAROON, SU_GOLD, 150)
        else:
            n = int(76000 * ease(prog(t, beat(i, "more than"), 1.4)))
            tag(cr, f"{n:,}{'+' if n >= 76000 else ''} FANS", W / 2, 420, 1080, 220, prog(t, beat(i, "more than"), 0.35), MAROON, SU_GOLD, 140)
    else:
        for k in range(3):
            gs(cr, 220 + k * 230, 1050, 0.95, t, k)
            su(cr, W - 220 - k * 230, 1050, 0.95, t, k)
        if t < tn:
            tag(cr, "TWO HBCU TEAMS", W / 2, 330, 1100, 170, prog(t, tw, 0.35), (1, 1, 1), TEXT, 110)
        else:
            tag(cr, "NEITHER FROM NEW ORLEANS", W / 2, 330, 1500, 170, prog(t, tn, 0.35), MAROON, (1, 1, 1), 96)
    sceneout(cr, t, a, b)


def s1(cr, t):  # Grambling north; Southern Baton Rouge; first played 1932; Nov 23 1974 gets the name
    i = 1; a, b = scene_bounds(i)
    t3 = beat(i, "They first"); tb = beat(i, "But on")
    if t < t3:
        bg(cr, (0.80, 0.90, 0.94), (0.70, 0.84, 0.90))
        louisiana(cr, 690, 130, 1.35)
        pg = prog(t, beat(i, "Grambling"), 0.4); ps = prog(t, beat(i, "Southern"), 0.4)
        pin(cr, 690 + 150 * 1.35, 130 + 65 * 1.35, pg, GS_GOLD); pin(cr, 690 + 345 * 1.35, 130 + 365 * 1.35, ps, SU_BLUE)
        pin(cr, 690 + 520 * 1.35, 130 + 440 * 1.35, prog(t, a, 0.3), (0.85, 0.85, 0.85))
        text(cr, "New Orleans", 690 + 520 * 1.35 + 40, 130 + 440 * 1.35 + 14, 44, TEXT, align="left", outline=(1, 1, 1))
        gs(cr, 330, 1040, 1.2 * back_out(pg), t, 0)
        su(cr, 1560, 535, 0.8 * back_out(ps), t, 1)
        tag(cr, "GRAMBLING STATE", 385, 420, 540, 110, pg, GS_BLACK, GS_GOLD, 56)
        tag(cr, "SOUTHERN", 1560, 82, 460, 120, ps, SU_BLUE, (1, 1, 1), 66)
    elif t < tb:
        su_field(cr)
        gs(cr, 520, 1050, 1.35, t, 0); su(cr, 1400, 1050, 1.35, t, 1)
        tag(cr, "FIRST MET", W / 2, 180, 560, 120, prog(t, t3, 0.35), (1, 1, 1), TEXT, 74)
        pop_text(cr, "1932", W / 2, 440, 200, t, beat(i, "nineteen thirty-two"), color=MAROON, outline=(1, 1, 1))
    else:
        packed(cr, t)
        tn = beat(i, "the rivalry")
        gs(cr, 300, 1050, 1.0, t, 0, pose="up"); gs(cr, 560, 1050, 0.95, t, 3)
        su(cr, 1620, 1050, 1.0, t, 1, pose="up"); su(cr, 1360, 1050, 0.95, t, 2)
        tag(cr, "NOVEMBER 23, 1974", W / 2, 150, 1050, 140, prog(t, beat(i, "November"), 0.35), (1, 1, 1), TEXT, 88)
        tag(cr, "THE BAYOU CLASSIC", W / 2, 420, 1400, 220, prog(t, beat(i, "the Bayou"), 0.35), MAROON, SU_GOLD, 130)
    sceneout(cr, t, a, b)


def s2(cr, t):  # Tulane Stadium; Eddie Robinson; freshman QB Doug Williams; 21-0
    i = 2; a, b = scene_bounds(i)
    te = beat(i, "Grambling's coach"); td = beat(i, "His freshman"); tw = beat(i, "Grambling won")
    packed(cr, t)
    if t < te:
        for k in range(3):
            gs(cr, 260 + k * 220, 1050, 0.85, t, k); su(cr, W - 260 - k * 220, 1050, 0.85, t, k)
        football(cr, W / 2, 930 - abs(math.sin(t * 3)) * 60, 1.1, t * 3)
        tag(cr, "TULANE STADIUM", W / 2, 330, 1100, 170, prog(t, beat(i, "Tulane"), 0.35), (1, 1, 1), TEXT, 110)
    elif t < td:
        robinson(cr, 620, 1060, 1.7 * back_out(prog(t, te, 0.4)), t, pose="point")
        name_tag(cr, "Eddie Robinson", "Grambling head coach", 1330, 330, prog(t, beat(i, "Eddie"), 0.35), size=84)
    elif t < tw:
        robinson(cr, 260, 1050, 1.0, t)
        player(cr, 780, 1060, 1.6 * back_out(prog(t, td, 0.4)), t, GS_BLACK, GS_GOLD, WMS_SKIN, helmet=False, pose="throw", ball=True)
        name_tag(cr, "Doug Williams", "freshman quarterback", 1420, 330, prog(t, beat(i, "Doug"), 0.35), size=84)
    else:
        robinson(cr, 300, 1050, 1.0, t, pose="open")
        player(cr, 620, 1050, 1.05, t, GS_BLACK, GS_GOLD, WMS_SKIN, helmet=False, pose="up")
        gs(cr, 1620, 1050, 1.0, t, 3, pose="up"); gs(cr, 1340, 1050, 0.95, t, 2, pose="up")
        p = prog(t, tw, 0.35)
        if p > 0:
            panel(cr, 470, 120, 980, 400, GS_BLACK, r=30, alpha=p)
            text(cr, "GRAMBLING", 720, 230, 62, GS_GOLD, alpha=p); text(cr, "SOUTHERN", 1210, 230, 62, SU_BLUE, alpha=p)
            pop_text(cr, "21", 720, 450, 210, t, beat(i, "twenty-one"), color=(1, 1, 1))
            pop_text(cr, "0", 1210, 450, 210, t, beat(i, "nothing"), color=(1, 1, 1))
    sceneout(cr, t, a, b)


def s3(cr, t):  # Bo: nobody tells you; 1988 Doug Williams first Black QB to start and win a Super Bowl; MVP
    i = 3; a, b = scene_bounds(i)
    t8 = beat(i, "In nineteen eighty-eight"); tm = beat(i, "He was named")
    if t < t8:
        bg(cr); bo(cr, 960, 1050, 0.56, t, pose="think", talk=False, brow=0.6)
        pop_text(cr, "THE PART NOBODY TELLS YOU", W / 2, 140, 84, t, a + 0.15, color=MAROON, outline=(1, 1, 1))
    else:
        packed(cr, t, sky_top=(0.30, 0.42, 0.66))
        c1 = (0.45, 0.10, 0.16)
        up = t >= tm
        player(cr, 480, 1060, 1.65, t, c1, GS_GOLD, WMS_SKIN, helmet=not up, pose="up" if up else "throw", ball=not up)
        if not up:
            tag(cr, "1988", 1330, 190, 460, 180, prog(t, t8, 0.35), (1, 1, 1), MAROON, 140)
            tag(cr, "FIRST BLACK QB", 1300, 420, 940, 150, prog(t, beat(i, "the first Black"), 0.35), MAROON, SU_GOLD, 98)
            tag(cr, "TO START + WIN A SUPER BOWL", 1300, 590, 980, 120, prog(t, beat(i, "start and win"), 0.35), (1, 1, 1), TEXT, 58)
        else:
            name_tag(cr, "Doug Williams", "Grambling State", 1330, 560, 1, size=72)
            panel(cr, 960, 120, 740, 390, (1, 1, 1), r=30, alpha=prog(t, beat(i, "MVP"), 0.2))
            stamp(cr, "MVP", 1330, 400, prog(t, beat(i, "MVP"), 0.3), col=MAROON, size=220, rot=-0.06)
            rnd = random.Random(3)
            for k in range(50):
                xx = rnd.uniform(0, W); yy = (rnd.uniform(0, H) + (t - tm) * 260) % H
                cr.rectangle(xx, yy, 14, 9); cr.set_source_rgb(*rnd.choice([GS_GOLD, (1, 1, 1), SU_BLUE])); cr.fill()
    sceneout(cr, t, a, b)


def s4(cr, t):  # 1975 Superdome; 2005 Katrina -> Houston; back home
    i = 4; a, b = scene_bounds(i)
    tk = beat(i, "After Hurricane"); th = beat(i, "it was played"); tb = beat(i, "Then it")
    if t < tk or t >= tb:
        lawn(cr, (0.70, 0.84, 0.95))
        dome(cr, W / 2, 890, 1.45)
        for k in range(3):
            gs(cr, 170 + k * 150, 1060, 0.55, t + k * 0.2, k, walking=True); su(cr, W - 170 - k * 150, 1060, 0.55, t + k * 0.2, k, walking=True, flip=True)
        if t < tk:
            tag(cr, "1975", 380, 160, 420, 170, prog(t, a + 0.1, 0.35), MAROON, SU_GOLD, 130)
            tag(cr, "THE SUPERDOME", 1220, 160, 980, 170, prog(t, beat(i, "Superdome"), 0.35), (1, 1, 1), TEXT, 108)
        else:
            tag(cr, "BACK HOME", W / 2, 170, 860, 180, prog(t, beat(i, "back home"), 0.35), MAROON, SU_GOLD, 130)
    elif t < th:
        bg(cr, (0.42, 0.46, 0.54), (0.62, 0.64, 0.68))
        cr.rectangle(0, 890, W, 190); cr.set_source_rgb(0.40, 0.45, 0.42); cr.fill()
        dome(cr, W / 2, 890, 1.1)
        rnd = random.Random(2)
        cr.set_source_rgba(0.85, 0.90, 0.98, 0.6); cr.set_line_width(4)
        for k in range(150):
            xx = (rnd.uniform(0, W) - t * 500) % W; yy = (rnd.uniform(0, H) + t * 1100) % H
            cr.move_to(xx, yy); cr.line_to(xx - 18, yy + 42)
        cr.stroke()
        storm(cr, 330, 270, 210, t)
        tag(cr, "KATRINA, 2005", 1200, 200, 980, 170, prog(t, beat(i, "Katrina"), 0.35), (1, 1, 1), TEXT, 110)
    else:
        packed(cr, t, fill=0.8)
        for k in range(3):
            gs(cr, 260 + k * 220, 1050, 0.9, t, k); su(cr, W - 260 - k * 220, 1050, 0.9, t, k)
        tag(cr, "HOUSTON, TEXAS", W / 2, 330, 1140, 180, prog(t, beat(i, "Houston"), 0.35), MAROON, SU_GOLD, 116)
    sceneout(cr, t, a, b)


def s5(cr, t):  # Battle of the Bands the night before; crystal trophy in the Smithsonian NMAAHC
    i = 5; a, b = scene_bounds(i)
    tb = beat(i, "The night before"); tc = beat(i, "The old crystal"); ts = beat(i, "is now in")
    if t < tc:
        stadium(cr, t)
        for k in range(8):   # two bands face off across midfield
            r = k // 4; c = k % 4
            inst = "drum" if c == 1 else "horn"
            bandsman(cr, 150 + c * 200 + r * 60, 900 + r * 145, 0.8, t, k=k, uni=GS_BLACK, trim=GS_GOLD, inst=inst, phase=(k % 2) * 0.5)
            cr.save(); cr.translate(W - (150 + c * 200 + r * 60), 900 + r * 145); cr.scale(-1, 1)
            bandsman(cr, 0, 0, 0.8, t, k=k + 2, uni=SU_BLUE, trim=SU_GOLD, inst=inst, phase=(k % 2) * 0.5); cr.restore()
        notes(cr, W / 2, 660, t, n=10, spread=1500, rise=280, seed=7, p=prog(t, tb, 0.5))
        if t < beat(i, "Battle of"):
            tag(cr, "BIGGER THAN FOOTBALL", W / 2, 190, 1320, 160, prog(t, a + 0.1, 0.35), (1, 1, 1), TEXT, 98)
        else:
            tag(cr, "BATTLE OF THE BANDS", W / 2, 190, 1420, 190, prog(t, beat(i, "Battle of"), 0.35), MAROON, SU_GOLD, 116)
    else:
        bg(cr, (0.92, 0.90, 0.86), (0.85, 0.82, 0.76))
        cr.rectangle(0, 940, W, 140); cr.set_source_rgb(0.70, 0.64, 0.56); cr.fill()
        cr.rectangle(330, 760, 460, 240); cr.set_source_rgb(0.96, 0.95, 0.92); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
        crystal(cr, 560, 760, 1.6, t)
        ps = prog(t, ts, 0.4)
        if ps > 0:
            cr.rectangle(330, 200, 460, 560); cr.set_source_rgba(0.80, 0.92, 0.98, 0.28 * ps); cr.fill_preserve()
            cr.set_source_rgba(*INK, ps); cr.set_line_width(5); cr.stroke()
            panel(cr, 940, 300, 830, 400, (1, 1, 1), r=26, alpha=ps)
            text(cr, "SMITHSONIAN", 1355, 410, 84, MAROON, alpha=ps)
            for k, ln in enumerate(("National Museum of", "African American", "History and Culture")):
                text(cr, ln, 1355, 495 + k * 68, 54, TEXT, alpha=ps, bold=False)
        else:
            pop_text(cr, "CRYSTAL TROPHY", 1350, 520, 96, t, tc, color=MAROON, outline=(1, 1, 1))
    sceneout(cr, t, a, b)


def s6(cr, t):  # 2026: Southern 31-29, 53rd; which side; Bo hosts the CTA
    i = 6; a, b = scene_bounds(i)
    tq = beat(i, "So which")
    if t < tq:
        stadium(cr, t)
        for k in range(3):
            su(cr, 230 + k * 270, 1060, 1.0, t, k, pose="up"); gs(cr, W - 230 - k * 250, 1060, 0.95, t, k)
        p = prog(t, beat(i, "Southern won"), 0.35)
        if p > 0:
            panel(cr, 470, 90, 980, 440, GS_BLACK, r=30, alpha=p)
            text(cr, "53rd BAYOU CLASSIC, 2026", W / 2, 165, 50, (1, 1, 1), alpha=p)
            text(cr, "SOUTHERN", 720, 250, 60, SU_BLUE, alpha=p); text(cr, "GRAMBLING", 1210, 250, 60, GS_GOLD, alpha=p)
            pop_text(cr, "31", 720, 460, 200, t, beat(i, "thirty-one"), color=(1, 1, 1))
            pop_text(cr, "29", 1210, 460, 200, t, beat(i, "twenty-nine"), color=(1, 1, 1))
        sceneout(cr, t, a, b)
        return
    g = cairo.LinearGradient(0, 0, W, 0)
    lb, lg = (0.82, 0.91, 0.98), (0.99, 0.90, 0.66)
    g.add_color_stop_rgb(0, *lb); g.add_color_stop_rgb(0.499, *lb); g.add_color_stop_rgb(0.501, *lg); g.add_color_stop_rgb(1, *lg)
    cr.set_source(g); cr.paint()
    ps = prog(t, beat(i, "Southern, or"), 0.35); pg = prog(t, beat(i, "Grambling?"), 0.35)
    su(cr, 380, 1050, 1.25, t, 1, pose="up" if ps > 0 else "rest"); gs(cr, W - 380, 1050, 1.25, t, 0, pose="up" if pg > 0 else "rest")
    bo(cr, W / 2, 1050, 0.5, t, pose="think", talk=False, brow=0.5)
    tag(cr, "WHICH SIDE ARE YOU ON?", W / 2, 120, 1360, 150, prog(t, tq, 0.35), (1, 1, 1), TEXT, 92)
    tag(cr, "SOUTHERN", 400, 330, 540, 130, ps, SU_NAVY, (1, 1, 1), 82)
    tag(cr, "GRAMBLING", W - 420, 330, 580, 130, pg, GS_BLACK, GS_GOLD, 82)
    k = max(0, (t - (b - 0.8)) / 0.8)
    if k > 0:
        cr.set_source_rgba(*BG, k); cr.paint()
    sceneout(cr, t, a, 1e9)


def thumb_hero(cr, x, y, r):
    football(cr, x, y, r / 62, -0.45)


SCENES = [s0, s1, s2, s3, s4, s5, s6]
