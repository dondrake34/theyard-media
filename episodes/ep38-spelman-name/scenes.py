"""Ep38 scenes: how Spelman got its name (the Spelman family of Ohio). One function per paragraph."""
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



# ---------------- ep11 people and props (no logos or seals; school names as text only)
STU_SKINS = [(0.36, 0.24, 0.16), (0.26, 0.17, 0.11), (0.46, 0.32, 0.22), (0.32, 0.21, 0.14), (0.40, 0.27, 0.18)]
QUARLES_SKIN = (0.30, 0.20, 0.14)
HAIR_BR = (0.42, 0.30, 0.20)
LAMP = (1.0, 0.85, 0.45)
SPEL_BLUE = (0.16, 0.30, 0.56)


def packard(cr, x, y, s=1.0, t=0.0, pose="rest", walking=False):
    """Sophia Packard: stylized older woman, dark dress, gray hair (no mouth)."""
    woman(cr, x, y, s, t, dress=(0.20, 0.20, 0.26), skin=SKIN_LT, hair=GRAY, pose=pose, walking=walking)


def giles(cr, x, y, s=1.0, t=0.0, pose="rest", walking=False):
    """Harriet Giles: stylized woman, plum dress, brown hair (no mouth)."""
    woman(cr, x, y, s, t + 1.3, dress=(0.34, 0.20, 0.30), skin=SKIN_LT, hair=HAIR_BR, pose=pose, walking=walking)


def quarles(cr, x, y, s=1.0, t=0.0, pose="rest"):
    if s <= 0.01:
        return
    """Rev. Frank Quarles: stylized pastor, black suit, white collar band, glasses (no mouth)."""
    man(cr, x, y, s, t, suit=(0.12, 0.12, 0.14), tie=(0.95, 0.95, 0.95), skin=QUARLES_SKIN, hair=HAIR_DK, pose=pose)
    glasses(cr, x, head_y(y, s, t), s)


def rockefeller(cr, x, y, s=1.0, t=0.0, pose="rest", walking=False):
    if s <= 0.01:
        return
    """John D. Rockefeller (1880s): stylized man, gray suit, mustache (no mouth)."""
    man(cr, x, y, s, t, suit=(0.30, 0.30, 0.34), tie=(0.12, 0.12, 0.14), skin=SKIN_LT, hair=HAIR_BR, pose=pose,
        walking=walking)
    hy = head_y(y, s, t) if not walking else y + (-385 - abs(math.sin(t * 8)) * 5) * s
    mustache(cr, x, hy, s, col=HAIR_BR, w=24)


def laura(cr, x, y, s=1.0, t=0.0, pose="rest"):
    woman(cr, x, y, s, t + 0.6, dress=SPEL_BLUE, skin=SKIN_LT, hair=HAIR_DK, pose=pose)


def student_w(cr, x, y, s, t, k, pose="rest", walking=False):
    woman(cr, x, y, s, t + k * 0.7, dress=DRESSES[k % len(DRESSES)], skin=STU_SKINS[k % len(STU_SKINS)], pose=pose,
          walking=walking)


def girl(cr, x, y, s, t, walking=False):
    if s <= 0.01:
        return
    kid(cr, x, y, s, dress=(0.60, 0.30, 0.36), girl=True, t=t, walking=walking)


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


def doc(cr, x, y, p, title="DEBT", stamp_p=0.0, rot=-0.05):
    if p <= 0:
        return
    k = back_out(p)
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(k, k)
    rounded_rect(cr, -170, -220, 340, 440, 10); cr.set_source_rgb(*PAPER); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    text(cr, title, 0, -140, 58, TEXT)
    cr.set_source_rgba(*INK, 0.35); cr.set_line_width(4)
    for r in range(6):
        cr.move_to(-120, -80 + r * 46); cr.line_to(120 - (r % 3) * 30, -80 + r * 46); cr.stroke()
    cr.restore()
    stamp(cr, "PAID", x, y + 30, stamp_p, col=(0.15, 0.50, 0.25), size=90, rot=-0.2)


def barracks(cr, x, y, s=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.rectangle(-260, -170, 520, 170); cr.set_source_rgb(0.70, 0.62, 0.50); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    cr.move_to(-285, -170); cr.line_to(0, -250); cr.line_to(285, -170); cr.close_path()
    cr.set_source_rgb(0.40, 0.36, 0.34); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    for wx in (-190, -95, 95, 190):
        cr.rectangle(wx - 24, -130, 48, 56); cr.set_source_rgb(0.98, 0.90, 0.66); cr.fill_preserve()
        cr.set_source_rgb(*INK); cr.set_line_width(3); cr.stroke()
    cr.rectangle(-30, -110, 60, 110); cr.set_source_rgb(*WOOD_DK); cr.fill()
    cr.restore()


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



HARVEY_SUIT = (0.22, 0.22, 0.26)
CHAPEL_BR = (0.70, 0.36, 0.28)


def harvey(cr, x, y, s=1.0, t=0.0, pose="rest"):
    """Harvey Spelman: stylized older man, dark suit, gray whiskers (no mouth)."""
    man(cr, x, y, s, t, suit=HARVEY_SUIT, tie=(0.12, 0.12, 0.14), skin=SKIN_LT, hair=GRAY, whiskers=True, pose=pose)


def mrs_spelman(cr, x, y, s=1.0, t=0.0, pose="rest"):
    """Lucy Henry Spelman (the mother): gray hair, dark plum dress (no mouth)."""
    woman(cr, x, y, s, t + 0.4, dress=(0.26, 0.22, 0.28), skin=SKIN_LT, hair=GRAY, pose=pose)


def lucy(cr, x, y, s=1.0, t=0.0, pose="rest"):
    """Lucy Spelman (Laura's sister): green dress, brown hair (no mouth)."""
    woman(cr, x, y, s, t + 1.1, dress=(0.20, 0.38, 0.30), skin=SKIN_LT, hair=HAIR_BR, pose=pose)


def sign_board(cr, l1, l2, x, y, w, h, p, col=SPEL_BLUE, size=60):
    """Wooden school sign on two posts; (x, y) is the centre of the board."""
    if p <= 0:
        return
    k = back_out(p)
    cr.save(); cr.translate(x, y); cr.scale(k, k)
    for px in (-w / 2 + 50, w / 2 - 50):
        cr.rectangle(px - 12, 0, 24, 930 - y); cr.set_source_rgb(*WOOD_DK); cr.fill_preserve()
        cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    panel(cr, -w / 2, -h / 2, w, h, col, r=16, lw=7)
    text(cr, l1, 0, (-h * 0.02 if l2 else size * 0.35), size, (1, 1, 1))
    if l2:
        text(cr, l2, 0, h * 0.32, size, GOLDC)
    cr.restore()


def ohio_house(cr, x, y, s=1.0, t=0.0):
    """Night house with one lit window (safe house)."""
    house(cr, x, y, s, door_open=0.6, glow=0.8 + 0.2 * math.sin(t * 5))


def night_bg(cr):
    bg(cr, (0.10, 0.13, 0.28), (0.24, 0.28, 0.46))
    random.seed(8)
    for _ in range(60):
        cr.arc(random.uniform(0, W), random.uniform(0, 520), random.uniform(1.5, 4), 0, 2 * math.pi)
        cr.set_source_rgba(1, 1, 0.9, 0.8); cr.fill()
    cr.rectangle(0, 880, W, 200); cr.set_source_rgb(0.20, 0.28, 0.22); cr.fill()
    cr.move_to(0, 880); cr.line_to(W, 880); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()


def chapel(cr, x, y, s=1.0, p=1.0):
    """Generic brick chapel with six white columns and a pediment (not a portrait of the real building)."""
    if p <= 0:
        return
    k = back_out(p)
    cr.save(); cr.translate(x, y); cr.scale(s * k, s * k)
    cr.rectangle(-360, -330, 720, 330); cr.set_source_rgb(*CHAPEL_BR); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    cr.rectangle(-70, -190, 140, 190); cr.set_source_rgb(*WOOD_DK); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    for c in range(6):
        cx = -300 + c * 120
        cr.rectangle(cx - 18, -330, 36, 330); cr.set_source_rgb(0.97, 0.96, 0.92); cr.fill_preserve()
        cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    cr.move_to(-400, -330); cr.line_to(0, -480); cr.line_to(400, -330); cr.close_path()
    cr.set_source_rgb(0.97, 0.96, 0.92); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    cr.rectangle(-400, 0, 800, 22); cr.set_source_rgb(0.85, 0.83, 0.78); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    cr.restore()


# ================= SCENES
def s0(cr, t):  # hook: who was Spelman? not the founders; an Ohio family that fought slavery
    i = 0; a, b = scene_bounds(i)
    tn = beat(i, "isn't named"); tf = beat(i, "It's named")
    lawn(cr)
    if t < tn:
        college_hall(cr, 1330, 880, 0.88)
        bo(cr, 380, 1050, 0.5, t, pose="think", talk=False, brow=0.8, wide=0.6)
        pop_text(cr, "WHO WAS", 1330, 130, 80, t, a - 0.3, color=TEXT, outline=(1, 1, 1))
        pop_text(cr, "SPELMAN?", 1330, 270, 140, t, a - 0.1, color=MAROON, outline=(1, 1, 1))
        for k in range(3):
            student_w(cr, 960 + k * 370, 1060, 0.55, t, k)
    elif t < tf:
        packard(cr, 700, 1050, 1.2, t); giles(cr, 1200, 1050, 1.2, t)
        name_tag(cr, "Sophia Packard", "founder", 700, 330, 1.0, size=46)
        name_tag(cr, "Harriet Giles", "founder", 1200, 330, 1.0, size=46)
        stamp(cr, "NOT THEM", W / 2, 230, prog(t, tn + 0.35, 0.3), size=110, rot=-0.05)
    else:
        for k, (fn, x) in enumerate(((harvey, 420), (mrs_spelman, 760), (laura, 1120), (lucy, 1480))):
            fn(cr, x, 1050, 1.2 * back_out(prog(t, tf + 0.12 * k, 0.4)), t)
        pop_text(cr, "THE SPELMANS OF OHIO", W / 2, 200, 100, t, beat(i, "a family"), color=MAROON, outline=(1, 1, 1))
        stamp(cr, "FOUGHT SLAVERY", W / 2, 380, prog(t, beat(i, "fought slavery"), 0.3), col=MAROON, size=76, rot=-0.03)
    sceneout(cr, t, a, b)


def s1(cr, t):  # 1881 Atlanta Baptist Female Seminary; Packard and Giles; church basement; almost no money
    i = 1; a, b = scene_bounds(i)
    ts = beat(i, "Sophia")
    if t < ts:
        lawn(cr)
        church(cr, 420, 880, 0.95)
        pop_text(cr, "1881", 1230, 210, 150, t, beat(i, "eighteen"), color=MAROON, outline=(1, 1, 1))
        sign_board(cr, "ATLANTA BAPTIST", "FEMALE SEMINARY", 1230, 520, 960, 280, prog(t, beat(i, "Atlanta"), 0.45), size=88)
        for k in range(4):
            student_w(cr, 850 + k * 250, 1065, 0.55, t, k)
    else:
        church_basement(cr, W / 2, 440, 1.45, lamp=1.0, t=t)
        packard(cr, 560, 1045, 0.95, t, pose="open"); giles(cr, 830, 1045, 0.95, t)
        for k in range(5):
            student_w(cr, 1130 + k * 115, 1050, 0.6, t, k)
        name_tag(cr, "Packard & Giles", None, 480, 60, prog(t, ts, 0.4), size=56)
        stamp(cr, "ALMOST NO MONEY", 1470, 190, prog(t, beat(i, "almost no"), 0.35), size=58, rot=-0.04)
    sceneout(cr, t, a, b)


def s2(cr, t):  # 1882 Ohio; met John D. Rockefeller; pledged $250
    i = 2; a, b = scene_bounds(i)
    tm = beat(i, "There,")
    street(cr, (0.86, 0.88, 0.94))
    church(cr, 1600, 880, 0.8)
    pw = prog(t, a, 1.6)
    packard(cr, -100 + 420 * ease(pw), 1050, 1.1, t, walking=pw < 1, pose="open" if pw >= 1 else "rest")
    giles(cr, -380 + 420 * ease(pw) + 540, 1050, 1.1, t, walking=pw < 1)
    if t < tm:
        pop_text(cr, "1882", 1000, 230, 150, t, a + 0.3, color=MAROON, outline=(1, 1, 1))
        pop_text(cr, "OFF TO OHIO", 1000, 370, 84, t, beat(i, "Ohio"), color=TEXT, outline=(1, 1, 1))
    else:
        pr = prog(t, tm, 0.45)
        rockefeller(cr, 1130, 1050, 1.2 * back_out(pr), t, pose="hold" if t > beat(i, "He pledged") else "rest")
        name_tag(cr, "John D. Rockefeller", None, 1130, 380, prog(t, beat(i, "John"), 0.35), size=56)
        money(cr, 1130, 210, "$250", prog(t, beat(i, "two hundred"), 0.4), w=460, h=220)
    sceneout(cr, t, a, b)


def s3(cr, t):  # April 1884 visit with Laura and Lucy; debt on the property paid
    i = 3; a, b = scene_bounds(i)
    tp = beat(i, "He was so")
    lawn(cr)
    if t < tp:
        barracks(cr, 1560, 880, 0.95)
        pr = prog(t, a, 1.6)
        rockefeller(cr, -120 + 520 * ease(pr), 1050, 1.15, t, walking=pr < 1)
        pl = prog(t, beat(i, "His wife"), 0.4); pu = prog(t, beat(i, "and so did"), 0.4)
        laura(cr, 760, 1050, 1.15 * back_out(pl), t); lucy(cr, 1110, 1050, 1.15 * back_out(pu), t)
        name_tag(cr, "Laura", "his wife", 760, 400, prog(t, beat(i, "Laura"), 0.3), size=54)
        name_tag(cr, "Lucy", "her sister", 1110, 400, prog(t, beat(i, "Lucy"), 0.3), size=54)
        pop_text(cr, "APRIL 1884", 960, 200, 130, t, a + 0.15, color=MAROON, outline=(1, 1, 1))
        for k in range(3):
            student_w(cr, 1380 + k * 170, 1065, 0.6, t, k)
    else:
        rockefeller(cr, 460, 1050, 1.25, t, pose="point")
        laura(cr, 1390, 1050, 1.15, t); lucy(cr, 1690, 1050, 1.15, t)
        doc(cr, 960, 560, prog(t, tp + 0.2, 0.4), "DEBT", stamp_p=prog(t, beat(i, "paid off"), 0.35))
        pop_text(cr, "THE SCHOOL'S DEBT: GONE", W / 2, 190, 86, t, beat(i, "the debt"), color=MAROON, outline=(1, 1, 1))
    sceneout(cr, t, a, b)


def s4(cr, t):  # the new name: not Rockefeller, Spelman; Laura's maiden name; schoolteacher in Cleveland
    i = 4; a, b = scene_bounds(i)
    tn = beat(i, "Not Rockefeller."); ts = beat(i, "Spelman."); tl = beat(i, "It was Laura's"); tt = beat(i, "Before she")
    if t < tl:
        lawn(cr)
        packard(cr, 230, 1050, 1.0, t); giles(cr, 1690, 1050, 1.0, t)
        if t < tn:
            sign_board(cr, "A NEW NAME", None, W / 2, 480, 1000, 280, prog(t, a + 0.1, 0.4), size=110)
        elif t < ts:
            sign_board(cr, "ROCKEFELLER", None, W / 2, 480, 1000, 280, 1.0, size=110)
            rockefeller(cr, 520, 1060, 0.75, t)
            stamp(cr, "NOT HIM", 1020, 790, prog(t, tn + 0.3, 0.25), size=130, rot=-0.06)
        else:
            sign_board(cr, "SPELMAN", "SEMINARY", W / 2, 480, 1000, 320, prog(t, ts - 0.05, 0.4), size=120)
        pop_text(cr, "1884", W / 2, 220, 130, t, a + 0.1, color=MAROON, outline=(1, 1, 1))
    elif t < tt:
        lawn(cr)
        laura(cr, 480, 1050, 1.35, t, pose="open")
        text(cr, "LAURA", 1240, 330, 110, TEXT, alpha=prog(t, tl, 0.3), outline=(1, 1, 1))
        pop_text(cr, "SPELMAN", 1240, 500, 170, t, tl + 0.3, color=MAROON, outline=(1, 1, 1))
        pop_text(cr, "her maiden name", 1240, 620, 70, t, beat(i, "maiden"), color=TEXT, outline=(1, 1, 1))
    else:
        bg(cr, (0.93, 0.92, 0.88), (0.87, 0.85, 0.80))
        cr.rectangle(0, 880, W, 200); cr.set_source_rgb(0.62, 0.48, 0.34); cr.fill()
        cr.move_to(0, 880); cr.line_to(W, 880); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
        blackboard(cr, 1200, 440, 1000, 420, None)
        text(cr, "MISS SPELMAN", 1200, 420, 100, (0.95, 0.95, 0.90))
        text(cr, "Cleveland, Ohio", 1200, 540, 66, (0.95, 0.95, 0.90), bold=False)
        laura(cr, 440, 1050, 1.3, t, pose="point")
        for k in range(4):
            fig = woman if k % 2 == 0 else man
            kw = {"dress": DRESSES[k]} if k % 2 == 0 else {"suit": COATS[k]}
            sk = STU_SKINS[2] if k == 2 else SKIN_LT
            fig(cr, 860 + k * 230, 1060, 0.58, t + k * 0.7, skin=sk, hair=(HAIR_BR, HAIR_DK, BLACK, HAIR_BR)[k], **kw)
    sceneout(cr, t, a, b)


def s5(cr, t):  # Bo: part nobody tells you; her parents, antislavery activists; reportedly Underground Railroad stop
    i = 5; a, b = scene_bounds(i)
    tn = beat(i, "The name honored"); th = beat(i, "and their home")
    if t < tn:
        bg(cr)
        bo(cr, 960, 1050, 0.56, t, pose="think", talk=False, brow=0.6)
        pop_text(cr, "THE PART NOBODY TELLS YOU", W / 2, 140, 84, t, a + 0.15, color=MAROON, outline=(1, 1, 1))
    elif t < th:
        lawn(cr)
        pp = prog(t, tn, 0.4)
        harvey(cr, 660, 1050, 1.3 * back_out(pp), t); mrs_spelman(cr, 1260, 1050, 1.3 * back_out(pp), t)
        name_tag(cr, "Harvey Spelman", "her father", 660, 350, prog(t, beat(i, "Harvey"), 0.3), size=52)
        name_tag(cr, "Lucy Spelman", "her mother", 1260, 350, prog(t, beat(i, "Lucy"), 0.3), size=52)
        stamp(cr, "ANTISLAVERY ACTIVISTS", W / 2, 220, prog(t, beat(i, "antislavery"), 0.35), col=MAROON, size=84, rot=-0.03)
    else:
        night_bg(cr)
        ohio_house(cr, 1130, 900, 1.35, t)
        harvey(cr, 1480, 1050, 0.95, t); mrs_spelman(cr, 1690, 1050, 0.9, t)
        pw = prog(t, th + 0.2, 3.6)
        for k in range(3):
            fx = 0 + k * 180 + 330 * ease(pw)
            if k == 1:
                man(cr, fx, 1055, 0.88, t, suit=COATS[2], tie=(0.75, 0.70, 0.60), skin=STU_SKINS[0], walking=pw < 1)
            else:
                student_w(cr, fx, 1055, 0.85, t, k + 1, walking=pw < 1)
        pop_text(cr, "UNDERGROUND RAILROAD", 620, 200, 78, t, beat(i, "Underground"), color=GOLDC, outline=INK)
        pop_text(cr, "reportedly a stop", 620, 300, 56, t, beat(i, "reportedly"), color=(1, 1, 1), outline=INK)
    sceneout(cr, t, a, b)


def s6(cr, t):  # 1924 Spelman College; 1927 Sisters Chapel, named for Laura and Lucy; CTA
    i = 6; a, b = scene_bounds(i)
    tc = beat(i, "Three years"); tq = beat(i, "Which")
    if t < tc:
        lawn(cr)
        college_hall(cr, W / 2, 880, 1.0)
        pop_text(cr, "1924", 330, 220, 130, t, a + 0.2, color=MAROON, outline=(1, 1, 1))
        ps = prog(t, beat(i, "Spelman College"), 0.35)
        if ps > 0:
            panel(cr, 460, 760, 1000, 150, MAROON, r=24, alpha=ps)
            text(cr, "SPELMAN COLLEGE", W / 2, 862, 92, GOLDC, alpha=ps)
        for k in range(6):
            student_w(cr, (120, 270, 420, 1500, 1650, 1800)[k], 1060, 0.62, t, k)
    elif t < tq:
        lawn(cr)
        chapel(cr, W / 2, 880, 1.1, prog(t, tc, 0.45))
        pop_text(cr, "1927", 270, 200, 130, t, tc + 0.1, color=MAROON, outline=(1, 1, 1))
        pop_text(cr, "SISTERS CHAPEL", 1040, 270, 110, t, beat(i, "Sisters"), color=MAROON, outline=(1, 1, 1))
        pl = prog(t, beat(i, "Laura"), 0.35); pu = prog(t, beat(i, "Lucy"), 0.35)
        laura(cr, 330, 1055, 1.15 * back_out(pl), t); lucy(cr, 1590, 1055, 1.15 * back_out(pu), t)
        name_tag(cr, "Laura", None, 330, 430, pl, size=60); name_tag(cr, "Lucy", None, 1590, 430, pu, size=60)
    else:
        bg(cr)
        bo(cr, 420, 1020, 0.6, t, pose="point", pose_to="wave", pose_t=prog(t, tq + 1.4, 0.5), talk=False)
        text(cr, "Which HBCU name", 1250, 450, 90, TEXT, alpha=prog(t, tq, 0.4))
        text(cr, "should we explain next?", 1250, 570, 80, MAROON, alpha=prog(t, tq, 0.4))
        sceneout(cr, t, a, 1e9)
        return
    sceneout(cr, t, a, b)


def thumb_hero(cr, x, y, r):
    """Hero object: the school sign with a question mark."""
    cr.save(); cr.translate(x, y); k = r / 300; cr.scale(k, k)
    for px in (-200, 200):
        cr.rectangle(px - 20, 0, 40, 330); cr.set_source_rgb(*WOOD_DK); cr.fill_preserve()
        cr.set_source_rgb(*INK); cr.set_line_width(8); cr.stroke()
    panel(cr, -330, -230, 660, 380, SPEL_BLUE, r=30, lw=12)
    text(cr, "SPELMAN", 0, -80, 118, (1, 1, 1))
    text(cr, "?", 0, 120, 210, GOLDC)
    cr.restore()


SCENES = [s0, s1, s2, s3, s4, s5, s6]
