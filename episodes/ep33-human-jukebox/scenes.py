"""Ep33 scenes: Southern University's Human Jukebox and Isaac "Doc" Greggs. One function per paragraph."""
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


# ================= SCENES
def s0(cr, t):  # hook: a band that plays this week's hits; Southern University, Baton Rouge; the Human Jukebox
    i = 0; a, b = scene_bounds(i)
    ts = beat(i, "At Southern")
    tj = beat(i, "they call it")
    if t < ts:
        bg(cr)
        radio(cr, 560, 760, 1.4)
        notes(cr, 560, 480, t, n=7, spread=300, rise=300, seed=2)
        su_band(cr, 1050, 820, 5, 2, 0.5, t, dx=150, dy=110, p=prog(t, beat(i, "marching band"), 1.0))
        pop_text(cr, "THIS WEEK'S HITS?", 560, 190, 84, t, beat(i, "the hits"), color=MAROON, outline=(1, 1, 1))
    else:
        su_field(cr)
        su_band(cr, 120, 720, 12, 3, 0.45, t, dx=150, dy=100)
        if t > tj:
            notes(cr, W / 2, 620, t, n=9, spread=1400, rise=300, seed=5, p=prog(t, tj, 0.5))
        ps = prog(t, ts, 0.4)
        if ps > 0:
            panel(cr, 460, 60, 1000, 140, SU_BLUE, r=24, alpha=ps)
            text(cr, "SOUTHERN UNIVERSITY", W / 2, 155, 72, (1, 1, 1), alpha=ps, outline=INK)
        pop_text(cr, "BATON ROUGE, LOUISIANA", W / 2, 285, 56, t, beat(i, "Baton Rouge"), color=TEXT, outline=(1, 1, 1))
        pc = prog(t, beat(i, "Human Jukebox"), 0.45)
        if pc > 0:
            panel(cr, 470, 330, 980, 140, MAROON, r=24, alpha=pc)
            text(cr, "THE HUMAN JUKEBOX", W / 2, 425, 74, SU_GOLD, alpha=pc)
    sceneout(cr, t, a, b)


def s1(cr, t):  # 1947: started by first director T. Leroy Davis; the legend grew with Isaac Greggs
    i = 1; a, b = scene_bounds(i)
    tg = beat(i, "But the legend")
    if t < tg:
        su_field(cr)
        davis(cr, 470, 1050, 1.25 * back_out(prog(t, a + 0.1, 0.5)), t, pose="point", baton=True)
        su_band(cr, 900, 840, 6, 2, 0.55, t, dx=150, dy=110, p=prog(t, beat(i, "started"), 1.0), step=False)
        pop_text(cr, "1947", 1350, 180, 130, t, a + 0.1, color=MAROON, outline=(1, 1, 1))
        name_tag(cr, "T. Leroy Davis", "first director", 470, 80, prog(t, beat(i, "T. Leroy"), 0.4), size=56)
    else:
        bg(cr)
        greggs(cr, W / 2, 1050, 1.5 * back_out(prog(t, tg + 0.2, 0.5)), t, pose="rest")
        pop_text(cr, "THE LEGEND GREW", W / 2, 150, 80, t, tg, color=MAROON, outline=(1, 1, 1))
        name_tag(cr, "Isaac Greggs", "", W / 2 + 560, 420, prog(t, beat(i, "Isaac"), 0.4), size=64)
    sceneout(cr, t, a, b)


def s2(cr, t):  # 1969: Greggs took over; known as Doc; led it 36 years
    i = 2; a, b = scene_bounds(i)
    td = beat(i, "People knew")
    ty = beat(i, "He would lead")
    if t < td:
        su_field(cr)
        greggs(cr, 520, 1050, 1.3, t, pose="rest", pose_to="point", pose_t=prog(t, beat(i, "took over"), 0.5), baton=True)
        su_band(cr, 950, 840, 6, 2, 0.55, t, dx=150, dy=110)
        pop_text(cr, "1969", 1330, 180, 130, t, a + 0.1, color=MAROON, outline=(1, 1, 1))
        pop_text(cr, "TAKES OVER THE BAND", 1330, 320, 60, t, beat(i, "took over"), color=TEXT, outline=(1, 1, 1))
    elif t < ty:
        bg(cr)
        greggs(cr, 620, 1050, 1.45, t, pose="open", baton=True)
        stamp(cr, "\u201cDOC\u201d", 1340, 450, prog(t, beat(i, "Doc"), 0.4), col=MAROON, size=150, rot=-0.06)
    else:
        su_field(cr)
        greggs(cr, 420, 1050, 1.25, t, pose="point", baton=True)
        su_band(cr, 820, 820, 7, 2, 0.5, t, dx=150, dy=110)
        pp = prog(t, beat(i, "thirty-six"), 1.0)
        if pp > 0:
            counter(cr, int(round(36 * ease(pp))), 1300, 300, 200, col=MAROON)
            pop_text(cr, "YEARS", 1300, 400, 80, t, beat(i, "thirty-six"), color=TEXT, outline=(1, 1, 1))
    sceneout(cr, t, a, b)


def s3(cr, t):  # Bo: part nobody tells you; nickname came in the Greggs years; plays the top 40 hits live on the field
    i = 3; a, b = scene_bounds(i)
    tn = beat(i, "The famous")
    tw = beat(i, "Why a jukebox")
    tb = beat(i, "Because")
    tl = beat(i, "live,")
    if t < tn:
        bg(cr)
        bo(cr, 960, 1050, 0.56, t, pose="think", talk=False, brow=0.6)
        pop_text(cr, "THE PART NOBODY TELLS YOU", W / 2, 140, 84, t, a + 0.15, color=MAROON, outline=(1, 1, 1))
    elif t < tw:
        bg(cr)
        greggs(cr, 560, 1050, 1.35, t, pose="hold", baton=True)
        ps = prog(t, tn, 0.4)
        if ps > 0:
            panel(cr, 980, 330, 760, 260, MAROON, r=26, alpha=ps)
            text(cr, "THE NICKNAME", 1360, 430, 64, (1, 1, 1), alpha=ps)
            text(cr, "THE DOC GREGGS YEARS", 1360, 530, 54, SU_GOLD, alpha=ps)
    elif t < tl:
        bg(cr)
        jukebox(cr, 560, 1000, 1.25 * back_out(prog(t, tw, 0.5)), t, label="TOP 40")
        notes(cr, 560, 380, t, n=6, spread=300, rise=250, seed=3, p=prog(t, tw, 0.4))
        pop_text(cr, "WHY A JUKEBOX?", 1330, 260, 84, t, tw, color=MAROON, outline=(1, 1, 1))
        pop_text(cr, "TOP 40 HITS", 1330, 480, 110, t, beat(i, "top forty"), color=SU_BLUE, outline=INK)
        pop_text(cr, "OF THE DAY", 1330, 600, 70, t, beat(i, "of the day"), color=TEXT, outline=(1, 1, 1))
    else:
        su_field(cr)
        greggs(cr, 280, 1050, 1.0, t, pose="point", baton=True)
        for k in range(5):
            bandsman(cr, 620 + k * 270, 1050, 0.95, t, k=k, uni=SU_BLUE, trim=SU_GOLD,
                     inst="drum" if k == 2 else "horn", phase=(k % 2) * 0.5)
        notes(cr, 1160, 560, t, n=10, spread=1200, rise=330, seed=7)
        pop_text(cr, "LIVE", 900, 170, 100, t, tl, color=MAROON, outline=(1, 1, 1))
        pop_text(cr, "HORNS + DRUMS", 1420, 170, 84, t, beat(i, "horns"), color=SU_BLUE, outline=INK)
    sceneout(cr, t, a, b)


def s4(cr, t):  # Super Bowls and Sugar Bowls; presidential inaugural parades
    i = 4; a, b = scene_bounds(i)
    tm = beat(i, "and marched")
    if t < tm:
        stadium(cr, t)
        su_band(cr, 120, 800, 14, 3, 0.4, t, dx=125, dy=90)
        greggs(cr, 1780, 1060, 0.7, t, pose="point", baton=True)
        ps = prog(t, beat(i, "Super Bowls"), 0.4)
        if ps > 0:
            panel(cr, 560, 120, 800, 130, (1, 1, 1), r=24, alpha=ps)
            text(cr, "SUPER BOWLS", W / 2, 210, 80, TEXT, alpha=ps)
        pg = prog(t, beat(i, "Sugar Bowls"), 0.4)
        if pg > 0:
            panel(cr, 560, 280, 800, 130, SU_GOLD, r=24, alpha=pg)
            text(cr, "SUGAR BOWLS", W / 2, 370, 80, INK, alpha=pg)
    else:
        bg(cr, (0.84, 0.90, 0.98), (0.95, 0.93, 0.88))
        capitol(cr, 1450, 820, 1.0)
        cr.rectangle(0, 820, W, H - 820); cr.set_source_rgb(0.72, 0.70, 0.66); cr.fill()
        cr.move_to(0, 820); cr.line_to(W, 820); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
        us_flag(cr, 160, 120, 280, 160, t, prog(t, tm, 0.5))
        off = (t - tm) * 170
        su_band(cr, -900 + off, 930, 9, 2, 0.5, t, dx=130, dy=95)
        greggs(cr, 300 + off, 1060, 0.7, t, pose="point", baton=True, walking=False)
        ps = prog(t, beat(i, "presidential"), 0.4)
        if ps > 0:
            panel(cr, 520, 60, 1060, 150, MAROON, r=24, alpha=ps)
            text(cr, "PRESIDENTIAL", 1050, 125, 52, (1, 1, 1), alpha=ps)
            text(cr, "INAUGURAL PARADES", 1050, 190, 62, SU_GOLD, alpha=ps)
    sceneout(cr, t, a, b)


def s5(cr, t):  # retired 2005; Louisiana Black History Hall of Fame 2013; died the next year at 85
    i = 5; a, b = scene_bounds(i)
    th = beat(i, "In twenty thirteen")
    td = beat(i, "He died")
    bg(cr)
    greggs(cr, 520, 1050, 1.35, t, pose="rest" if t < th else "open", older=True)
    if t < th:
        stamp(cr, "RETIRED 2005", 1330, 420, prog(t, beat(i, "retired"), 0.4), col=MAROON, size=96, rot=-0.06)
    elif t < td:
        plaque(cr, 1330, 450, 820, 380, "LOUISIANA BLACK HISTORY", "HALL OF FAME", prog(t, th, 0.5))
        pop_text(cr, "2013", 1330, 150, 120, t, th, color=MAROON, outline=(1, 1, 1))
    else:
        pd = prog(t, td, 0.6)
        if pd > 0:
            panel(cr, 960, 300, 760, 300, (1, 1, 1), r=26, alpha=pd)
            text(cr, "DIED 2014", 1340, 420, 84, TEXT, alpha=pd)
            text(cr, "AGE 85", 1340, 530, 76, MAROON, alpha=pd)
    sceneout(cr, t, a, b)


def s6(cr, t):  # his hat in the Smithsonian NMAAHC collection; CTA
    i = 6; a, b = scene_bounds(i)
    tq = beat(i, "Which")
    tc = beat(i, "is in the collection")
    if t < tq:
        if t < tc:
            bg(cr, (0.86, 0.92, 0.98), (0.95, 0.93, 0.88))
            museum(cr, 1350, 900, 0.95)
            cr.rectangle(0, 900, W, H - 900); cr.set_source_rgb(0.78, 0.76, 0.70); cr.fill()
            greggs(cr, 480, 1050, 1.2, t, pose="hold", older=True)
            pop_text(cr, "HIS DIRECTOR'S CAP", 480, 150, 64, t, beat(i, "hats"), color=MAROON, outline=(1, 1, 1))
        else:
            bg(cr, (0.92, 0.90, 0.86), (0.85, 0.82, 0.76))
            display_case(cr, 620, 1000, 1.25, t, prog(t, tc, 0.5))
            ps = prog(t, beat(i, "Smithsonian"), 0.4)
            if ps > 0:
                panel(cr, 1000, 300, 820, 360, (1, 1, 1), r=26, alpha=ps)
                text(cr, "SMITHSONIAN", 1410, 400, 70, TEXT, alpha=ps)
                text(cr, "National Museum of", 1410, 480, 46, TEXT, alpha=ps, bold=False)
                text(cr, "African American", 1410, 540, 46, TEXT, alpha=ps, bold=False)
                text(cr, "History and Culture", 1410, 600, 46, TEXT, alpha=ps, bold=False)
    else:
        bg(cr)
        bo(cr, 420, 1020, 0.6, t, pose="point", pose_to="wave", pose_t=prog(t, tq + 1.0, 0.5), talk=False)
        text(cr, "Which HBCU band", 1250, 420, 76, TEXT, alpha=prog(t, tq, 0.4))
        text(cr, "should we cover next?", 1250, 520, 70, MAROON, alpha=prog(t, tq, 0.4))
        pop_text(cr, "Tell us in the comments", 1250, 680, 56, t, tq + 0.8)
        k = max(0, (t - (b - 0.8)) / 0.8)
        if k > 0:
            cr.set_source_rgba(*BG, k); cr.paint()
        sceneout(cr, t, a, 1e9)
        return
    sceneout(cr, t, a, b)


def thumb_hero(cr, x, y, r):
    """Hero object: a band director's cap over a gold note."""
    cr.save(); cr.translate(x, y)
    note(cr, r * 0.45, r * 0.5, r / 60, SU_GOLD)
    cr.restore()
    band_cap(cr, x - r * 0.1, y + r * 0.2, r / 70)


SCENES = [s0, s1, s2, s3, s4, s5, s6]
