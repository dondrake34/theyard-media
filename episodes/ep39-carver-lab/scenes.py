"""Ep39 scenes: George Washington Carver built his first Tuskegee lab from the trash pile. Helpers copied from ep38."""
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


def cotton_field(cr, t, start=0.0):
    bg(cr, (0.86, 0.92, 0.98), (0.96, 0.93, 0.86))
    cr.rectangle(0, 760, W, 320); cr.set_source_rgb(*FIELD); cr.fill()
    for r in range(3):
        for c in range(13):
            x = 60 + c * 150 + (75 if r % 2 else 0); y = 840 + r * 90
            cotton_plant(cr, x, y, 0.7 + r * 0.15, prog(t, start + (c + r * 4) * 0.03, 0.4))




# ---------------- ep39 people and props (no logos or seals)
CARV_SKIN = (0.28, 0.18, 0.12)
BTW_SKIN = (0.42, 0.29, 0.20)
TWEED = (0.42, 0.44, 0.34)
LAB_BLUE = (0.62, 0.80, 0.86)
GLASS = [(0.62, 0.80, 0.72), (0.70, 0.52, 0.30), (0.66, 0.80, 0.90), (0.78, 0.86, 0.70)]
SOIL = (0.46, 0.31, 0.20)


def stache(cr, x, hy, s, col):
    """Two drooping mustache lobes tight under the nose, so it reads as hair and never as a mouth."""
    cr.save(); cr.translate(x, hy); cr.scale(s, s)
    for d in (-1, 1):
        cr.move_to(0, 9); cr.curve_to(d * 10, 5, d * 21, 12, d * 27, 26); cr.curve_to(d * 17, 23, d * 8, 22, 0, 17); cr.close_path()
    cr.set_source_rgb(*col); cr.fill(); cr.restore()


def carver(cr, x, y, s=1.0, t=0.0, pose="rest", pose_to=None, pose_t=0.0, walking=False, old=False):
    """George Washington Carver: stylized man, tweed suit, mustache, flower in his lapel (no mouth)."""
    if s <= 0.01:
        return
    hair = GRAY if old else HAIR_DK
    man(cr, x, y, s, t, suit=TWEED, tie=(0.36, 0.16, 0.18), skin=CARV_SKIN, hair=hair, pose=pose, pose_to=pose_to,
        pose_t=pose_t, walking=walking)
    bob = -abs(math.sin(t * 8)) * 5 if walking else math.sin(t * 2.0) * 2
    stache(cr, x, y + (-385 + bob) * s, s, (0.55, 0.53, 0.52) if old else HAIR_DK)
    fx, fy = x + 36 * s, y + (-292 + bob) * s
    for k in range(5):
        an = k * 2 * math.pi / 5
        cr.arc(fx + math.cos(an) * 8 * s, fy + math.sin(an) * 8 * s, 6.5 * s, 0, 2 * math.pi)
        cr.set_source_rgb(0.96, 0.52, 0.58); cr.fill()
    cr.arc(fx, fy, 5 * s, 0, 2 * math.pi); cr.set_source_rgb(*GOLDC); cr.fill()


def washington(cr, x, y, s=1.0, t=0.0, pose="rest"):
    if s <= 0.01:
        return
    man(cr, x, y, s, t, suit=(0.18, 0.18, 0.22), tie=(0.12, 0.12, 0.14), skin=BTW_SKIN, hair=HAIR_DK, pose=pose)
    stache(cr, x, head_y(y, s, t), s, HAIR_DK)


def student(cr, x, y, s, t, k, pose="rest", walking=False):
    if k % 2:
        student_w(cr, x, y, s, t, k, pose=pose, walking=walking)
    else:
        man(cr, x, y, s, t, suit=COATS[k % 4], tie=(0.75, 0.70, 0.60), skin=STU_SKINS[k % 4], hair=HAIR_DK,
            pose=pose, walking=walking)


def bottle(cr, x, y, s=1.0, k=0, rot=0.0, liquid=0.0):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    def shape():
        cr.move_to(-26, 0); cr.line_to(-26, -80); cr.curve_to(-26, -100, -10, -100, -10, -120); cr.line_to(-10, -145)
        cr.line_to(10, -145); cr.line_to(10, -120); cr.curve_to(10, -100, 26, -100, 26, -80); cr.line_to(26, 0); cr.close_path()
    shape(); cr.set_source_rgb(*GLASS[k % 4]); cr.fill()
    if liquid > 0:
        cr.rectangle(-26, -78 * liquid, 52, 78 * liquid); cr.set_source_rgb(*[(0.90, 0.45, 0.25), (0.35, 0.60, 0.35), (0.35, 0.45, 0.80)][k % 3]); cr.fill()
    shape(); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    cr.move_to(-15, -72); cr.line_to(-15, -18); cr.set_source_rgba(1, 1, 1, 0.7); cr.set_line_width(6); cr.stroke()
    cr.restore()


def jar(cr, x, y, s=1.0, k=0, rot=0.0, liquid=0.0):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    rounded_rect(cr, -42, -100, 84, 100, 14); cr.set_source_rgb(*GLASS[(k + 2) % 4]); cr.fill()
    if liquid > 0:
        rounded_rect(cr, -42, -85 * liquid, 84, 85 * liquid, 12); cr.set_source_rgb(*[(0.80, 0.62, 0.25), (0.62, 0.35, 0.22)][k % 2]); cr.fill()
    rounded_rect(cr, -42, -100, 84, 100, 14); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    cr.rectangle(-36, -120, 72, 20); cr.set_source_rgb(0.62, 0.62, 0.64); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    cr.restore()


def pot(cr, x, y, s=1.0, rot=0.0):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    cr.set_source_rgb(*INK); cr.set_line_width(8); cr.arc(0, -84, 62, math.pi, 2 * math.pi); cr.stroke()
    cr.move_to(-74, -84); cr.curve_to(-80, 10, 80, 10, 74, -84); cr.close_path()
    cr.set_source_rgb(0.34, 0.35, 0.38); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    cr.restore()


def pan(cr, x, y, s=1.0, rot=0.0):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    cr.move_to(64, -26); cr.line_to(170, -40); cr.set_source_rgb(*INK); cr.set_line_width(14); cr.stroke()
    cr.move_to(-72, -34); cr.line_to(-54, 0); cr.line_to(54, 0); cr.line_to(72, -34); cr.close_path()
    cr.set_source_rgb(0.48, 0.49, 0.52); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    cr.restore()


def trash_pile(cr, x, y, s=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.move_to(-360, 0); cr.curve_to(-270, -170, -110, -250, 10, -230); cr.curve_to(150, -250, 290, -140, 360, 0); cr.close_path()
    cr.set_source_rgb(0.58, 0.52, 0.42); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    crate(cr, -180, -20, 120, 80); pot(cr, 150, -20, 0.9, 0.25); pan(cr, -30, -40, 0.9, -0.3)
    bottle(cr, -90, -120, 0.8, 0, -0.7); bottle(cr, 60, -120, 0.85, 1, 0.5); bottle(cr, 250, -20, 0.8, 2, 0.9)
    jar(cr, -10, -140, 0.8, 0, -0.2); jar(cr, -270, -10, 0.75, 1, -0.4); jar(cr, 150, -120, 0.7, 2, 0.4)
    cr.restore()


def lab_room(cr):
    bg(cr, (0.90, 0.90, 0.84), (0.84, 0.82, 0.74))
    cr.rectangle(0, 880, W, 200); cr.set_source_rgb(0.62, 0.48, 0.34); cr.fill()
    cr.move_to(0, 880); cr.line_to(W, 880); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    cr.rectangle(1500, 230, 260, 300); cr.set_source_rgb(0.72, 0.87, 0.95); cr.fill_preserve()
    cr.set_source_rgb(*WOOD_DK); cr.set_line_width(16); cr.stroke()
    cr.move_to(1630, 230); cr.line_to(1630, 530); cr.move_to(1500, 380); cr.line_to(1760, 380); cr.set_line_width(8); cr.stroke()


def table(cr, x, y, w, h=230):
    for dx in (-w / 2 + 40, w / 2 - 40):
        cr.rectangle(x + dx - 16, y, 32, h); cr.set_source_rgb(*WOOD_DK); cr.fill_preserve()
        cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    cr.rectangle(x - w / 2, y - 14, w, 34); cr.set_source_rgb(*WOOD); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()


def bubbles(cr, x, y, t, k=0):
    for j in range(4):
        p = (t * 0.6 + j * 0.25 + k * 0.13) % 1
        cr.arc(x + math.sin(p * 7 + j) * 12, y - p * 110, 5 + 6 * p, 0, 2 * math.pi)
        cr.set_source_rgba(0.35, 0.55, 0.65, 0.8 * (1 - p)); cr.set_line_width(4); cr.stroke()


def lab_kit(cr, x, y, t, p=1.0, live=True):
    """The salvaged lab on a table top at y; pieces pop in with p 0..1."""
    items = [(-380, "jar", 0), (-250, "bottle", 0), (-130, "pot", 0), (20, "bottle", 1), (130, "jar", 1), (260, "bottle", 2), (380, "pan", 0)]
    for n, (dx, kind, k) in enumerate(items):
        q = back_out(clamp(p * len(items) - n))
        if q <= 0.01:
            continue
        lq = 0.7 if live else 0
        if kind == "jar":
            jar(cr, x + dx, y, 1.15 * q, k, liquid=lq)
        elif kind == "bottle":
            bottle(cr, x + dx, y, 1.2 * q, k, liquid=lq)
        elif kind == "pot":
            pot(cr, x + dx, y, 0.95 * q)
        else:
            pan(cr, x + dx - 30, y, 0.8 * q)
        if live and kind == "bottle":
            bubbles(cr, x + dx, y - 185, t, k)


def farm(cr, color=SOIL, sky=(0.86, 0.92, 0.98)):
    bg(cr, sky, (0.96, 0.93, 0.86))
    cr.rectangle(0, 620, W, H - 620); cr.set_source_rgb(*color); cr.fill()
    cr.move_to(0, 620); cr.line_to(W, 620); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    cr.set_source_rgba(0, 0, 0, 0.18); cr.set_line_width(12)
    for k in range(-9, 10):
        cr.move_to(W / 2 + k * 70, 624); cr.line_to(W / 2 + k * 260, H)
    cr.stroke()


def cotton_plant(cr, x, y, s=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.set_source_rgb(0.42, 0.34, 0.20); cr.set_line_width(8); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    cr.move_to(0, 0); cr.line_to(0, -120); cr.move_to(0, -50); cr.line_to(-44, -96); cr.move_to(0, -60); cr.line_to(44, -106); cr.stroke()
    for bx, by in ((0, -134), (-48, -106), (48, -116)):
        for dx, dy in ((-10, 0), (10, 0), (0, -10)):
            cr.arc(bx + dx, by + dy, 14, 0, 2 * math.pi); cr.set_source_rgb(0.99, 0.99, 0.97); cr.fill()
    cr.restore()


def leaf(cr, x, y, r, rot, col):
    cr.save(); cr.translate(x, y); cr.rotate(rot)
    cr.move_to(0, 0); cr.curve_to(r * 0.5, -r * 0.55, r, -r * 0.35, r * 1.3, 0); cr.curve_to(r, r * 0.35, r * 0.5, r * 0.55, 0, 0)
    cr.close_path(); cr.set_source_rgb(*col); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(3); cr.stroke(); cr.restore()


def crop(cr, x, y, kind, p, label):
    """Crop card: soil line at y with the plant above and the food below."""
    if p <= 0:
        return
    k = back_out(p)
    cr.save(); cr.translate(x, y); cr.scale(k, k)
    panel(cr, -235, -300, 470, 640, (1, 1, 1), r=30)
    cr.save(); rounded_rect(cr, -232, -297, 464, 634, 28); cr.clip()
    cr.rectangle(-235, 0, 470, 235); cr.set_source_rgb(*SOIL); cr.fill(); cr.restore()
    cr.move_to(0, 6); cr.line_to(0, -130); cr.set_source_rgb(0.24, 0.42, 0.20); cr.set_line_width(10); cr.stroke()
    g = (0.36, 0.60, 0.30)
    for yy, r in ((-20, 74), (-70, 70), (-120, 58)):
        leaf(cr, 0, yy, r, -0.45, g); leaf(cr, 0, yy, r, math.pi + 0.45, g)
    if kind == "cowpea":
        for dx, an in ((-96, 0.25), (96, -0.25)):
            cr.save(); cr.translate(dx, -215); cr.rotate(an)
            rounded_rect(cr, -86, -20, 172, 40, 20); cr.set_source_rgb(0.62, 0.74, 0.36); cr.fill_preserve()
            cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
            for q in range(4):
                cr.arc(-54 + q * 36, 0, 13, 0, 2 * math.pi); cr.set_source_rgb(0.97, 0.93, 0.80); cr.fill()
                cr.arc(-50 + q * 36, 0, 5, 0, 2 * math.pi); cr.set_source_rgb(*INK); cr.fill()
            cr.restore()
        cr.set_source_rgb(0.86, 0.74, 0.56); cr.set_line_width(6)
        for q in (-1, 0, 1):
            cr.move_to(0, 4); cr.curve_to(q * 30, 60, q * 80, 80, q * 90, 170); cr.stroke()
            for w in (0.45, 0.75, 1.0):
                cr.arc(q * 90 * w * w + (6 if q == 0 else 0), 170 * w, 9, 0, 2 * math.pi); cr.fill()
    elif kind == "sweet":
        for dx, dy, an in ((-85, 100, 0.5), (90, 110, -0.5), (0, 160, 0.05)):
            cr.save(); cr.translate(dx, dy); cr.rotate(an); cr.scale(1, 0.46); cr.arc(0, 0, 84, 0, 2 * math.pi); cr.restore()
            cr.set_source_rgb(0.84, 0.44, 0.26); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    else:
        for dx, dy, an in ((-120, 90, 0.5), (0, 150, 0.0), (120, 90, -0.5)):
            peanut(cr, dx, dy, 0.62, an)
    text(cr, label, 0, 308, 52 if len(label) < 9 else 46, MAROON)
    cr.restore()


def peanut(cr, x, y, s=1.0, rot=0.0):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    cr.move_to(-100, 0); cr.curve_to(-105, -62, -40, -66, 0, -36); cr.curve_to(40, -66, 105, -62, 100, 0)
    cr.curve_to(105, 62, 40, 66, 0, 36); cr.curve_to(-40, 66, -105, 62, -100, 0); cr.close_path()
    cr.set_source_rgb(0.86, 0.68, 0.42); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    cr.set_source_rgba(0.45, 0.30, 0.14, 0.7); cr.set_line_width(4)
    for dx in (-66, -40, 40, 66):
        cr.move_to(dx, -28); cr.line_to(dx, 28)
    cr.stroke(); cr.restore()


def pb_jar(cr, x, y, s=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    rounded_rect(cr, -130, -280, 260, 280, 34); cr.set_source_rgb(0.76, 0.52, 0.28); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(8); cr.stroke()
    rounded_rect(cr, -140, -340, 280, 66, 14); cr.set_source_rgb(*MAROON); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    cr.rectangle(-126, -215, 252, 135); cr.set_source_rgb(*PAPER); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    text(cr, "PEANUT", 0, -155, 52, TEXT); text(cr, "BUTTER", 0, -100, 52, TEXT)
    cr.restore()


def wheel(cr, x, y, r, ang):
    cr.arc(x, y, r, 0, 2 * math.pi); cr.set_source_rgb(*WOOD_DK); cr.set_line_width(16); cr.stroke()
    cr.set_line_width(8)
    for k in range(8):
        a = ang + k * math.pi / 4
        cr.move_to(x, y); cr.line_to(x + math.cos(a) * r, y + math.sin(a) * r)
    cr.stroke(); cr.arc(x, y, r * 0.2, 0, 2 * math.pi); cr.set_source_rgb(*GOLDC); cr.fill()


def mule(cr, x, y, s, t, walking=True):
    """Simple mule facing right."""
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    c = (0.46, 0.36, 0.28); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    for k, dx in enumerate((-120, -84, 74, 110)):
        sw = math.sin(t * 6 + k * 1.6) * 22 if walking else 0
        cr.move_to(dx, -120); cr.line_to(dx + sw, -6); cr.set_source_rgb(*INK); cr.set_line_width(32); cr.stroke()
        cr.move_to(dx, -120); cr.line_to(dx + sw, -6); cr.set_source_rgb(*c); cr.set_line_width(24); cr.stroke()
    cr.move_to(-150, -190); cr.curve_to(-196, -160, -180, -120, -186, -90); cr.set_source_rgb(*INK); cr.set_line_width(9); cr.stroke()
    cr.move_to(120, -200); cr.line_to(196, -300); cr.set_source_rgb(*INK); cr.set_line_width(76); cr.stroke()
    cr.save(); cr.translate(-5, -170); cr.scale(1, 0.44); cr.arc(0, 0, 160, 0, 2 * math.pi); cr.restore()
    cr.set_source_rgb(*c); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    cr.move_to(120, -200); cr.line_to(196, -300); cr.set_source_rgb(*c); cr.set_line_width(66); cr.stroke()
    for dx in (176, 204):
        cr.move_to(dx, -330); cr.line_to(dx - 12, -396); cr.set_source_rgb(*INK); cr.set_line_width(26); cr.stroke()
        cr.move_to(dx, -330); cr.line_to(dx - 12, -394); cr.set_source_rgb(*c); cr.set_line_width(17); cr.stroke()
    cr.save(); cr.translate(232, -290); cr.rotate(0.5); cr.scale(1, 0.5); cr.arc(0, 0, 74, 0, 2 * math.pi); cr.restore()
    cr.set_source_rgb(*c); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    cr.arc(222, -308, 7, 0, 2 * math.pi); cr.set_source_rgb(*BLACK); cr.fill()
    cr.restore()


def school_wagon(cr, x, y, s, t, moving=True, team=True):
    """The movable school: an open farm wagon with tools and jars, pulled by a mule."""
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    ang = t * 1.8 if moving else 0.2
    cr.move_to(260, -120); cr.line_to(560 if team else 400, -150 if team else -30); cr.set_source_rgb(*WOOD_DK); cr.set_line_width(12); cr.stroke()
    for dx in (-200, 200):  # canopy posts
        cr.rectangle(dx - 8, -480, 16, 260); cr.set_source_rgb(*WOOD_DK); cr.fill()
    rounded_rect(cr, -300, -520, 600, 60, 26); cr.set_source_rgb(*PAPER); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    for n, dx in enumerate((-140, -60, 30)):
        (jar if n % 2 else bottle)(cr, dx, -232, 0.95, n, liquid=0.6)
    pot(cr, 130, -232, 0.8)
    cr.rectangle(-290, -235, 580, 125); cr.set_source_rgb(0.24, 0.44, 0.30); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    text(cr, "FARM SCHOOL", 0, -152, 66, (1, 1, 1))
    wheel(cr, -190, -72, 72, ang); wheel(cr, 190, -72, 72, ang)
    if team:
        mule(cr, 700, 0, 0.92, t, walking=moving)
    cr.restore()


def farmer(cr, x, y, s, t, k):
    if k % 2:
        student_w(cr, x, y, s, t, k)
    else:
        man(cr, x, y, s, t, suit=(0.34, 0.42, 0.56), tie=(0.34, 0.42, 0.56), skin=STU_SKINS[k % 4])
        hy = head_y(y, s, t)
        cr.save(); cr.translate(x, hy - 40 * s); cr.scale(s, s)
        cr.save(); cr.scale(1, 0.14); cr.arc(0, 0, 88, 0, 2 * math.pi); cr.restore(); cr.set_source_rgb(0.88, 0.74, 0.44); cr.fill()
        rounded_rect(cr, -42, -48, 84, 48, 18); cr.fill(); cr.restore()


# ---------------- scenes
def s0(cr, t):  # hook: famous scientist, first HBCU lab out of trash
    i = 0; a, b = scene_bounds(i)
    tb = beat(i, "built his")
    lawn(cr)
    pt = prog(t, beat(i, "out of trash"), 0.4)
    if t < tb:
        carver(cr, 480, 1050, 1.55, t)
        trash_pile(cr, 1330, 1030, 1.15)
        pop_text(cr, "FAMOUS SCIENTIST", 1240, 250, 104, t, a - 0.3, color=MAROON, outline=(1, 1, 1))
    else:
        trash_pile(cr, 1330, 1030, 1.15)
        carver(cr, 480, 1050, 1.55, t, pose="rest", pose_to="point", pose_t=prog(t, tb, 0.4))
        pop_text(cr, "HIS FIRST LAB:", 1290, 230, 110, t, tb, color=TEXT, outline=(1, 1, 1))
        if pt > 0:
            pop_text(cr, "TRASH", 1290, 460, 220, t, beat(i, "out of trash"), color=RED, outline=(1, 1, 1))
    sceneout(cr, t, a, b)


def s1(cr, t):  # born into slavery in Missouri; Kansas college accepted by mail, turned him away
    i = 1; a, b = scene_bounds(i)
    tc = beat(i, "A college"); ts = beat(i, "Then he"); tb = beat(i, "and they turned")
    if t < tc:
        farm(cr, (0.56, 0.66, 0.40))
        shed_x = 1420
        house(cr, shed_x, 700, 0.95)
        man(cr, 560, 1000, 1.0, t, suit=(0.62, 0.52, 0.40), tie=(0.62, 0.52, 0.40), skin=CARV_SKIN, hair=HAIR_DK)
        name_tag(cr, "George Washington Carver", "born into slavery", 640, 330, prog(t, a + 0.1, 0.35), size=60)
        pop_text(cr, "MISSOURI", 1420, 880, 100, t, beat(i, "Missouri"), color=MAROON, outline=(1, 1, 1))
    else:
        lawn(cr)
        college_hall(cr, 1330, 880, 1.02)
        if t < ts:
            carver(cr, 420, 1050, 1.35, t, pose="hold")
            envelope(cr, 420 + 140 * 1.35, 1050 - 370 * 1.35, 1.35, -0.1)
            pop_text(cr, "KANSAS COLLEGE", 1330, 150, 90, t, tc + 0.2, color=TEXT, outline=(1, 1, 1))
            stamp(cr, "ACCEPTED", 1330, 650, prog(t, beat(i, "accepted"), 0.3), col=(0.10, 0.45, 0.22), size=130)
        else:
            pw = prog(t, ts, 1.4)
            if t < tb:
                carver(cr, 420 + 380 * ease(pw), 1050, 1.35, t, walking=pw < 1)
            else:
                q = prog(t, tb + 0.5, 2.4)
                carver(cr, 800 - 330 * ease(q), 1050, 1.35, t, walking=0 < q < 1)
            man(cr, 1330, 1040, 1.15, t, suit=CHAR, skin=SKIN_LT, hair=GRAY, pose="open" if t > tb else "rest")
            pop_text(cr, "KANSAS COLLEGE", 1330, 150, 90, t, a - 1, color=TEXT, outline=(1, 1, 1))
            stamp(cr, "TURNED AWAY", 700, 330, prog(t, beat(i, "turned him"), 0.3), size=110)
    sceneout(cr, t, a, b)


def s2(cr, t):  # first Black student, then faculty, at Iowa State; 1896 Washington brings him to Tuskegee
    i = 2; a, b = scene_bounds(i)
    tf = beat(i, "then its"); ty = beat(i, "In eighteen")
    if t < tf:
        lawn(cr); college_hall(cr, 1340, 880, 0.95)
        q = prog(t, a, 1.4)
        carver(cr, 120 + 420 * ease(q), 1050, 1.35, t, walking=q < 1)
        pop_text(cr, "IOWA STATE", 1340, 170, 120, t, beat(i, "Iowa"), color=MAROON, outline=(1, 1, 1))
        name_tag(cr, "First Black student", None, 560, 290, prog(t, beat(i, "first Black student"), 0.35), size=66)
    elif t < ty:
        lab_room(cr); blackboard(cr, 960, 420, 860, 400, None)
        for k in range(3):
            leaf(cr, 960, 560 - k * 80, 120, -0.5, (0.50, 0.72, 0.44)); leaf(cr, 960, 560 - k * 80, 120, math.pi + 0.5, (0.50, 0.72, 0.44))
        carver(cr, 330, 1050, 1.35, t, pose="point")
        for k in range(4):
            man(cr, 850 + k * 250, 1065, 0.62, t + k, suit=COATS[k], skin=SKIN_LT, hair=HAIR_DK)
        name_tag(cr, "First Black faculty member", None, 960, 60, prog(t, tf, 0.35), size=66)
    else:
        lawn(cr); college_hall(cr, W / 2, 880, 0.9)
        washington(cr, 420, 1050, 1.35, t, pose="open")
        q = prog(t, beat(i, "brought him"), 1.4)
        carver(cr, 2050 - 550 * ease(q), 1050, 1.35, t, walking=0 < q < 1)
        pop_text(cr, "1896", W / 2, 200, 150, t, ty, color=MAROON, outline=(1, 1, 1))
        name_tag(cr, "Booker T. Washington", None, 420, 380, prog(t, beat(i, "Booker"), 0.35), size=54)
        name_tag(cr, "Carver", None, 1500, 380, prog(t, beat(i, "Tuskegee"), 0.35), size=54)
        pt = prog(t, beat(i, "Tuskegee"), 0.35)
        if pt > 0:
            panel(cr, 640, 740, 640, 130, MAROON, r=22, alpha=pt); text(cr, "TUSKEGEE", W / 2, 832, 92, GOLDC, alpha=pt)
    sceneout(cr, t, a, b)


def s3(cr, t):  # no laboratory; trash pile; he and his students turned bottles, jars, pots, pans into equipment
    i = 3; a, b = scene_bounds(i)
    tg = beat(i, "So he"); th = beat(i, "He and his")
    if t < tg:
        lab_room(cr); table(cr, 1160, 770, 780)
        carver(cr, 460, 1050, 1.4, t, pose="open")
        stamp(cr, "NO LAB", 1060, 540, prog(t, beat(i, "no laboratory"), 0.3), size=190)
    elif t < th:
        lawn(cr); trash_pile(cr, 1330, 1020, 1.3)
        q = prog(t, tg, 1.2)
        carver(cr, 150 + 450 * ease(q), 1050, 1.4, t, walking=q < 1, pose="hold" if q >= 1 else "rest")
        if q >= 1:
            bottle(cr, 600 + 140 * 1.4, 1050 - 315 * 1.4, 1.2, 0)
        pop_text(cr, "THE TRASH PILE", 1230, 260, 130, t, beat(i, "the trash"), color=MAROON, outline=(1, 1, 1))
    else:
        lab_room(cr)
        for k, x in enumerate((1420, 1570, 1720)):
            student(cr, x, 1050, 1.05, t, k)
        carver(cr, 220, 1050, 1.35, t, pose="point")
        p0 = beat(i, "old bottles"); p1 = beat(i, "into lab")
        table(cr, 860, 770, 960)
        lab_kit(cr, 840, 756, t, clamp((t - p0) / max(0.5, p1 - p0)), live=t > p1)
        pop_text(cr, "JUNK", 700, 250, 130, t, p0, color=TEXT, outline=(1, 1, 1))
        if t > p1:
            pop_text(cr, "= LAB", 1090, 250, 130, t, p1, color=(0.10, 0.45, 0.22), outline=(1, 1, 1))
    sceneout(cr, t, a, b)


def s4(cr, t):  # soil worn out by cotton; cowpeas, sweet potatoes, peanuts
    i = 4; a, b = scene_bounds(i)
    tc = beat(i, "Years of"); ts = beat(i, "So he")
    if t < ts:
        farm(cr, (0.70, 0.58, 0.44) if t > tc else SOIL)
        w = prog(t, beat(i, "worn it"), 0.8)
        for r, (yy, sc) in enumerate(((730, 0.8), (880, 1.15))):
            for k in range(7):
                cotton_plant(cr, 760 + k * 180 + r * 30, yy, sc * (1 - 0.35 * w))
        carver(cr, 380, 1040, 1.35, t, pose="hold" if t < tc else "open")
        if t < tc:
            jar(cr, 380 + 140 * 1.35, 1040 - 310 * 1.35, 0.9, 1, liquid=0.8)
        pop_text(cr, "THE SOIL" if t < tc else "TOO MUCH COTTON", 1190, 240, 104, t, a + 0.2 if t < tc else tc, color=TEXT, outline=(1, 1, 1))
        stamp(cr, "WORN OUT", 1200, 470, prog(t, beat(i, "worn it"), 0.3), size=140)
    else:
        farm(cr)
        carver(cr, 215, 1045, 1.2, t, pose="point", pose_to="rest", pose_t=prog(t, beat(i, "cowpeas"), 0.3))
        pop_text(cr, "PLANT THESE", 1130, 170, 110, t, ts + 0.1, color=MAROON, outline=(1, 1, 1))
        crop(cr, 600, 560, "cowpea", prog(t, beat(i, "cowpeas"), 0.4), "COWPEAS")
        crop(cr, 1085, 560, "sweet", prog(t, beat(i, "sweet"), 0.4), "SWEET POTATOES")
        crop(cr, 1570, 560, "peanut", prog(t, beat(i, "peanuts"), 0.4), "PEANUTS")
        if t < beat(i, "cowpeas"):
            farmer(cr, 900, 1050, 1.1, t, 0); farmer(cr, 1200, 1050, 1.1, t, 1); farmer(cr, 1500, 1050, 1.1, t, 2)
    sceneout(cr, t, a, b)


def s5(cr, t):  # 1906 movable school; Carver designed, students built
    i = 5; a, b = scene_bounds(i)
    tn = beat(i, "In nineteen"); td = beat(i, "Carver designed")
    if t < tn:
        farm(cr, (0.60, 0.68, 0.42))
        for k in range(4):
            farmer(cr, 900 + k * 250, 1040, 1.05, t, k)
        carver(cr, 380, 1045, 1.35, t, pose="open")
        pop_text(cr, "CAN'T COME TO SCHOOL?", W / 2, 180, 100, t, a + 0.1, color=TEXT, outline=(1, 1, 1))
        pop_text(cr, "SCHOOL COMES TO YOU", W / 2, 320, 100, t, beat(i, "Tuskegee went"), color=MAROON, outline=(1, 1, 1))
    elif t < td:
        farm(cr, (0.60, 0.68, 0.42))
        cr.rectangle(0, 860, W, 150); cr.set_source_rgb(0.80, 0.68, 0.50); cr.fill()
        q = clamp((t - tn) / (td - tn))
        school_wagon(cr, 250 + 560 * q, 980, 1.0, t)
        carver(cr, 250 + 560 * q, 750, 0.62, t)
        pop_text(cr, "1906", 380, 230, 160, t, tn + 0.1, color=MAROON, outline=(1, 1, 1))
        pop_text(cr, "CLASSROOM ON WHEELS", 1240, 220, 84, t, beat(i, "classroom"), color=TEXT, outline=(1, 1, 1))
    else:
        lawn(cr)
        school_wagon(cr, 860, 1010, 1.15, t, moving=False, team=False)
        carver(cr, 270, 1050, 1.25, t, pose="point")
        name_tag(cr, "Designed by Carver", None, 440, 190, prog(t, td, 0.35), size=62)
        ps = prog(t, beat(i, "and students"), 0.35)
        for k in range(2):
            student(cr, 1450 + k * 230, 1050, 1.25 * back_out(ps) + 0.001, t, k)
        name_tag(cr, "Built by students", None, 1500, 190, ps, size=62)
    sceneout(cr, t, a, b)


def s6(cr, t):  # Bo; not peanut butter; 47 years at Tuskegee, d. 1943; CTA
    i = 6; a, b = scene_bounds(i)
    tn = beat(i, "Carver didn't"); tw = beat(i, "What he did"); tq = beat(i, "What did you")
    if t < tn:
        bg(cr)
        bo(cr, 960, 1050, 0.56, t, pose="think", talk=False, brow=0.6)
        pop_text(cr, "THE PART NOBODY TELLS YOU", W / 2, 140, 84, t, a + 0.15, color=MAROON, outline=(1, 1, 1))
    elif t < tw:
        bg(cr); ground(cr, 900)
        carver(cr, 520, 1040, 1.5, t, old=True, pose="open")
        pb_jar(cr, 1320, 960, 1.45)
        stamp(cr, "NOT HIS INVENTION", 1250, 300, prog(t, beat(i, "peanut butter"), 0.35), size=86, rot=-0.05)
    elif t < tq:
        lawn(cr); college_hall(cr, 1330, 880, 0.78)
        carver(cr, 480, 1050, 1.5, t, old=True)
        n = int(round(47 * ease(prog(t, tw + 0.4, max(0.6, beat(i, "years at") - tw - 0.4)))))
        text(cr, f"{n} YEARS", 1330, 200, 150, MAROON, outline=(1, 1, 1))
        pt = prog(t, beat(i, "Tuskegee"), 0.35)
        if pt > 0:
            panel(cr, 1010, 740, 640, 130, MAROON, r=22, alpha=pt); text(cr, "TUSKEGEE", 1330, 832, 92, GOLDC, alpha=pt)
        pop_text(cr, "1896 - 1943", 1330, 320, 84, t, beat(i, "until"), color=TEXT, outline=(1, 1, 1))
    else:
        bg(cr)
        bo(cr, 420, 1020, 0.6, t, pose="point", pose_to="wave", pose_t=prog(t, tq + 1.4, 0.5), talk=False)
        text(cr, "What did you learn", 1250, 450, 90, TEXT, alpha=prog(t, tq, 0.4))
        text(cr, "about Carver in school?", 1250, 570, 78, MAROON, alpha=prog(t, tq, 0.4))
        sceneout(cr, t, a, 1e9)
        return
    sceneout(cr, t, a, b)


def thumb_hero(cr, x, y, r):
    """Hero object: a salvaged bottle bubbling like lab glass, beside an old jar."""
    k = r / 210
    jar(cr, x + 85 * k, y + 150 * k, 1.75 * k, 1, 0.12, liquid=0.7)
    bottle(cr, x - 65 * k, y + 160 * k, 2.3 * k, 1, -0.08, liquid=0.8)


SCENES = [s0, s1, s2, s3, s4, s5, s6]
