"""Ep43 scenes: NC Central: James E. Shepard, pharmacist, Durham 1910; sold 1915, Olivia Sage gift; state 1923; fire 1925; first state-supported liberal arts college for Black students; d. 1947. Helpers copied from ep38."""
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
    cr.set_source_rgb(*MAROON); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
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


# ================= EP43 PEOPLE AND PROPS (school colours maroon and gray; no logos or seals)
SHEP_SKIN = (0.46, 0.31, 0.21)
BRONZE = (0.45, 0.33, 0.20)
BRONZE_DK = (0.30, 0.21, 0.13)
NC_GRAY = (0.62, 0.63, 0.66)
CLASS_MEN = [(0.40, 0.10, 0.15), (0.40, 0.41, 0.45), CHAR, NAVY]


def shepard(cr, x, y, s=1.0, t=0.0, older=False, coat=None, **kw):
    """James E. Shepard: stylized man, dark three-piece suit, maroon tie, short hair (no mouth)."""
    if s <= 0.01:
        return
    man(cr, x, y, s, t, suit=coat or (0.17, 0.17, 0.21), tie=MAROON, skin=SHEP_SKIN, hair=GRAY if older else HAIR_DK, **kw)


def sage(cr, x, y, s=1.0, t=0.0, **kw):
    """Olivia Sage: stylized older white woman, black dress, gray hair (no mouth)."""
    woman(cr, x, y, s, t + 0.8, dress=(0.16, 0.15, 0.19), skin=SKIN_LT, hair=GRAY, **kw)


def pupil(cr, x, y, s, t, k, **kw):
    if s <= 0.01:
        return
    if k % 2:
        man(cr, x, y, s, t + k * 0.6, suit=CLASS_MEN[k // 2 % 4], tie=(0.85, 0.85, 0.85), skin=STU_SKINS[k % 5], hair=HAIR_DK, **kw)
    else:
        woman(cr, x, y, s, t + k * 0.6, dress=(MAROON, NC_GRAY, DRESSES[1])[k // 2 % 3], skin=STU_SKINS[k % 5], **kw)


def flame(cr, x, y, s, t, k=0, p=1.0):
    if p <= 0:
        return
    cr.save(); cr.translate(x, y); cr.scale(s, s * ease(clamp(p)))
    for j, col in enumerate(((0.92, 0.32, 0.08), (1.0, 0.62, 0.15), (1.0, 0.90, 0.50))):
        f = 1 + 0.12 * math.sin(t * 9 + j + k * 1.7); hh = (260 - j * 75) * f; ww = 80 - j * 22
        lean = 14 * math.sin(t * 5 + k)
        cr.move_to(-ww, 0); cr.curve_to(-ww * 1.1, -hh * 0.45, -18, -hh * 0.6, lean, -hh)
        cr.curve_to(22, -hh * 0.6, ww * 1.1, -hh * 0.45, ww, 0); cr.close_path()
        cr.set_source_rgb(*col); cr.fill()
    cr.restore()


def smoke(cr, x, y, t, k=0, a=0.5):
    for j in range(5):
        q = (t * 0.22 + j / 5 + k * 0.13) % 1
        cr.arc(x + 60 * q + 18 * math.sin(t + j), y - q * 380, 30 + 60 * q, 0, 2 * math.pi)
        cr.set_source_rgba(0.35, 0.33, 0.35, a * (1 - q)); cr.fill()


def frame_hall(cr, x, y, s=1.0, col=(0.90, 0.86, 0.76), char=0.0):
    """Generic wooden school building; char darkens it as it burns."""
    d = 1 - 0.55 * char
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.rectangle(-220, -290, 440, 290); cr.set_source_rgb(*(c * d for c in col)); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    cr.move_to(-250, -290); cr.line_to(0, -400); cr.line_to(250, -290); cr.close_path()
    cr.set_source_rgb(*(c * d for c in MAROON)); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    for r in range(2):
        for c in (-150, -50, 50, 150):
            if r and abs(c) == 50:
                continue
            cr.rectangle(c - 26, -255 + r * 130, 52, 78)
            cr.set_source_rgb(*((1.0, 0.55, 0.15) if char > 0.2 else (0.98, 0.90, 0.66))); cr.fill_preserve()
            cr.set_source_rgb(*INK); cr.set_line_width(3); cr.stroke()
    cr.rectangle(-40, -125, 80, 125); cr.set_source_rgb(*WOOD_DK); cr.fill()
    cr.restore()


def burning(cr, t, start, y=880):
    """Night campus, three buildings catching fire one after another."""
    night_bg(cr)
    for k, x in enumerate((330, 960, 1590)):
        p = clamp((t - start - k * 0.35) / 0.7)
        frame_hall(cr, x, y, 1.0, char=p)
        if p > 0:
            smoke(cr, x, y - 420, t, k)
            for j, dx in enumerate((-160, -55, 60, 165)):
                flame(cr, x + dx, y - (280 if j % 2 else 330), 0.85, t, k * 4 + j, p)
            flame(cr, x - 100, y - 125, 0.5, t, k + 9, p); flame(cr, x + 105, y - 125, 0.5, t, k + 5, p)
            g = cairo.RadialGradient(x, y - 250, 40, x, y - 250, 520)
            g.add_color_stop_rgba(0, 1, 0.5, 0.1, 0.28 * p); g.add_color_stop_rgba(1, 1, 0.5, 0.1, 0)
            cr.set_source(g); cr.paint()


def sale_sign(cr, x, y, p, sold):
    if p <= 0:
        return
    k = back_out(p)
    cr.save(); cr.translate(x, y); cr.scale(k, k)
    cr.rectangle(-12, 0, 24, 330); cr.set_source_rgb(*WOOD_DK); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    panel(cr, -230, -130, 460, 230, PAPER, r=14, lw=7)
    text(cr, "FOR SALE", 0, 15, 86, TEXT, alpha=1 - 0.88 * clamp(sold))
    cr.restore()
    stamp(cr, "SOLD", x, y + 25, sold, size=150, rot=-0.14)


def pharmacy(cr, t):
    bg(cr, (0.95, 0.92, 0.84), (0.88, 0.82, 0.70))
    cols = [(0.62, 0.80, 0.72), (0.70, 0.45, 0.25), (0.50, 0.64, 0.82), (0.80, 0.72, 0.42), (0.60, 0.30, 0.34)]
    for r in range(3):
        yy = 330 + r * 190
        for c in range(17):
            x = 70 + c * 112; h = 80 + (c * 7 + r * 5) % 3 * 16
            rounded_rect(cr, x - 28, yy - h, 56, h, 10); cr.set_source_rgb(*cols[(c + r * 2) % 5]); cr.fill_preserve()
            cr.set_source_rgb(*INK); cr.set_line_width(3); cr.stroke()
            cr.rectangle(x - 12, yy - h - 18, 24, 18); cr.set_source_rgb(*WOOD_DK); cr.fill()
            cr.rectangle(x - 20, yy - h * 0.62, 40, 26); cr.set_source_rgb(*PAPER); cr.fill()
        cr.rectangle(0, yy, W, 18); cr.set_source_rgb(*WOOD_DK); cr.fill()


def mortar(cr, x, y, s, t):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.save(); cr.translate(0, -110); cr.rotate(0.35 + 0.18 * math.sin(t * 5)); rounded_rect(cr, -12, -130, 24, 170, 12)
    cr.set_source_rgb(0.85, 0.83, 0.78); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke(); cr.restore()
    cr.move_to(-90, -110); cr.curve_to(-85, -20, -50, -20, -45, 0); cr.line_to(45, 0); cr.curve_to(50, -20, 85, -20, 90, -110)
    cr.close_path(); cr.set_source_rgb(0.95, 0.94, 0.90); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    cr.restore()


def train(cr, x, y, s, t):
    """Simple passenger coach; origin at rail level, centre."""
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    rounded_rect(cr, -420, -300, 840, 240, 20); cr.set_source_rgb(0.24, 0.34, 0.28); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    rounded_rect(cr, -440, -325, 880, 36, 14); cr.set_source_rgb(*WOOD_DK); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    for k in range(6):
        rounded_rect(cr, -385 + k * 132, -255, 100, 95, 10); cr.set_source_rgb(0.98, 0.90, 0.66); cr.fill_preserve()
        cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    for wx in (-300, -190, 190, 300):
        cr.save(); cr.translate(wx, -34); cr.rotate(x / 34 / s)
        cr.arc(0, 0, 36, 0, 2 * math.pi); cr.set_source_rgb(0.30, 0.30, 0.32); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
        cr.move_to(-30, 0); cr.line_to(30, 0); cr.move_to(0, -30); cr.line_to(0, 30); cr.stroke(); cr.restore()
    cr.restore()


def bronze_shepard(cr, x, y, s, p=1.0):
    """Statue of Shepard: same simple figure in one bronze tone on a stone base."""
    if p <= 0:
        return
    k = s * back_out(p)
    cr.save(); cr.translate(x, y); cr.scale(k, k)
    cr.rectangle(-130, -150, 260, 150); cr.set_source_rgb(0.80, 0.78, 0.74); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    text(cr, "SHEPARD", 0, -60, 46, BRONZE_DK)
    man(cr, 0, -152, 1.0, 0.0, suit=BRONZE, tie=BRONZE_DK, skin=BRONZE, hair=BRONZE_DK)
    cr.restore()


# ================= SCENES
def s0(cr, t):  # hook: sold; ten years later fire destroys three buildings; same man leading both times
    i = 0; a, b = scene_bounds(i)
    tf = beat(i, "Ten years"); tm = beat(i, "And the same")
    if t < tf:
        lawn(cr)
        frame_hall(cr, 1330, 880, 1.35)
        shepard(cr, 330, 1055, 1.3, t)
        sale_sign(cr, 830, 690, 1.0, prog(t, beat(i, "sold") - 0.1, 0.3))
        text(cr, "THIS HBCU", 1300, 165, 120, MAROON, outline=(1, 1, 1))
    elif t < tm:
        burning(cr, t, beat(i, "fire") - 0.3)
        pop_text(cr, "10 YEARS LATER", W / 2, 200, 120, t, tf + 0.1, color=GOLDC, outline=INK)
        pop_text(cr, "3 BUILDINGS GONE", W / 2, 1015, 100, t, beat(i, "three"), color=(1, 1, 1), outline=INK)
    else:
        lawn(cr)
        shepard(cr, W / 2, 1060, 1.75, t, pose="open")
        sale_sign(cr, 380, 690, 1.0, 1.0)
        frame_hall(cr, 1540, 880, 1.0, char=1.0)
        for j, dx in enumerate((-150, 0, 150)):
            flame(cr, 1540 + dx, 590, 0.8, t, j)
        pop_text(cr, "SAME LEADER", W / 2, 190, 130, t, beat(i, "same"), color=MAROON, outline=(1, 1, 1))
    sceneout(cr, t, a, b)


def s1(cr, t):  # James E. Shepard, pharmacist; 1910 Durham; ministers and teachers; the long name
    i = 1; a, b = scene_bounds(i)
    t1 = beat(i, "In nineteen"); tn = beat(i, "It had")
    if t < t1:
        pharmacy(cr, t)
        shepard(cr, 720, 1010, 1.5, t, coat=(0.93, 0.93, 0.92))
        cr.rectangle(0, 900, W, 180); cr.set_source_rgb(*WOOD); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
        mortar(cr, 1130, 905, 1.3, t)
        name_tag(cr, "James E. Shepard", "pharmacist" if t > beat(i, "pharmacist") else None, 1340, 470, prog(t, beat(i, "James"), 0.3), size=76)
    elif t < tn:
        lawn(cr)
        frame_hall(cr, 1420, 880, 1.25)
        shepard(cr, 470, 1055, 1.35, t, pose="open")
        for k in range(5):
            pupil(cr, 860 + k * 215, 1062, 0.68 * back_out(prog(t, beat(i, "to train") + k * 0.1, 0.35)), t, k)
        pop_text(cr, "1910", 800, 230, 170, t, t1 + 0.1, color=MAROON, outline=(1, 1, 1))
        pop_text(cr, "DURHAM, N.C.", 800, 350, 84, t, beat(i, "Durham"), color=TEXT, outline=(1, 1, 1))
    else:
        lawn(cr)
        bw = prog(t, beat(i, "the National"), 0.4)
        if bw > 0:
            k = back_out(bw)
            cr.save(); cr.translate(1130, 440); cr.scale(k, k)
            for px in (-520, 520):
                cr.rectangle(px - 14, 0, 28, 480); cr.set_source_rgb(*WOOD_DK); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
            panel(cr, -660, -270, 1320, 560, MAROON, r=20, lw=8)
            for ln, yy, ph in (("NATIONAL RELIGIOUS", -120, "National"), ("TRAINING SCHOOL", 40, "Training"), ("AND CHAUTAUQUA", 200, "and Chautauqua")):
                text(cr, ln, 0, yy, 108, GOLDC if ph == "Training" else (1, 1, 1), alpha=prog(t, beat(i, ph), 0.25))
            cr.restore()
        shepard(cr, 260, 1055, 1.35, t, pose="hold")
    sceneout(cr, t, a, b)


def s2(cr, t):  # traveled the country asking for donations; money short; 1915 sold; Olivia Sage's gift
    i = 2; a, b = scene_bounds(i)
    tm = beat(i, "But money"); ts = beat(i, "In nineteen"); tg = beat(i, "A gift")
    if t < tm:
        bg(cr, (0.80, 0.90, 0.98), (0.96, 0.93, 0.86))
        for k in range(6):
            hx = (k * 480 - t * 60) % 2880 - 480
            cr.save(); cr.translate(hx, 800); cr.scale(1, 0.42); cr.arc(0, 0, 420, 0, 2 * math.pi); cr.restore()
            cr.set_source_rgb(0.60, 0.74, 0.50); cr.fill()
        cr.rectangle(0, 790, W, 290); cr.set_source_rgb(*GRASS); cr.fill()
        cr.rectangle(0, 800, W, 14); cr.set_source_rgb(0.35, 0.33, 0.32); cr.fill()
        train(cr, 300 + 320 * (t - a), 800, 1.15, t)
        shepard(cr, 620, 1060, 1.2, t, pose="open")
        for k, dn in enumerate((CHAR, (0.30, 0.22, 0.16))):
            man(cr, 1080 + k * 280, 1060, 1.05, t + k, suit=dn, skin=(SKIN_LT, STU_SKINS[1])[k], hair=(HAIR_BR, HAIR_DK)[k], pose="hold")
        pop_text(cr, "ASKING FOR DONATIONS", W / 2, 190, 96, t, beat(i, "asking"), color=MAROON, outline=(1, 1, 1))
    elif t < ts:
        office_wall(cr)
        shepard(cr, 520, 1055, 1.45, t, pose="shrug" if "shrug" in MAN_POSES else "open")
        doc(cr, 1080, 560, prog(t, tm, 0.35), "BILLS"); doc(cr, 1420, 600, prog(t, tm + 0.25, 0.35), "BILLS", rot=0.09)
        pop_text(cr, "MONEY: ALWAYS SHORT", W / 2, 190, 100, t, beat(i, "always"), color=RED, outline=(1, 1, 1))
    elif t < tg:
        lawn(cr)
        frame_hall(cr, 1380, 880, 1.3)
        shepard(cr, 330, 1055, 1.3, t)
        sale_sign(cr, 850, 690, prog(t, ts, 0.3), prog(t, beat(i, "sold") - 0.05, 0.3))
        pop_text(cr, "1915", 640, 250, 170, t, ts + 0.1, color=MAROON, outline=(1, 1, 1))
    else:
        lawn(cr)
        frame_hall(cr, 1000, 880, 1.05)
        sage(cr, 560, 1055, 1.35, t, pose="hold")
        shepard(cr, 1480, 1055, 1.35, t, pose="open")
        q = ease(prog(t, beat(i, "helped") - 0.4, 1.2))
        envelope(cr, 760 + 500 * q, 590 - 120 * math.sin(q * math.pi), 1.7, rot=-0.1 + 0.2 * q)
        name_tag(cr, "Olivia Sage", "New York philanthropist", 560, 210, prog(t, beat(i, "Olivia") - 0.6, 0.3), size=64)
        pop_text(cr, "STILL OPEN", 1400, 280, 110, t, beat(i, "keep"), color=(0.15, 0.45, 0.22), outline=(1, 1, 1))
    sceneout(cr, t, a, b)


def office_wall(cr):
    bg(cr, (0.93, 0.90, 0.84), (0.88, 0.83, 0.74))
    cr.rectangle(0, 880, W, 200); cr.set_source_rgb(0.55, 0.42, 0.30); cr.fill()
    cr.move_to(0, 880); cr.line_to(W, 880); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()


def s3(cr, t):  # 1923 state takes over, teachers; Shepard stays; 1925 fire
    i = 3; a, b = scene_bounds(i)
    tt = beat(i, "to train"); tf = beat(i, "Then,")
    if t < tt:
        lawn(cr)
        capitol(cr, 1240, 880, 1.15)
        shepard(cr, 400, 1055, 1.35, t)
        pop_text(cr, "1923", 420, 250, 170, t, a + 0.15, color=MAROON, outline=(1, 1, 1))
        pop_text(cr, "THE STATE STEPS IN", 1240, 1020, 84, t, beat(i, "the state"), color=(1, 1, 1), outline=INK)
    elif t < tf:
        office_wall(cr)
        blackboard(cr, 1180, 430, 1080, 440)
        text(cr, "TEACHER TRAINING", 1180, 420, 96, (0.95, 0.95, 0.90))
        pop_text(cr, "SHEPARD: STILL IN CHARGE", 1180, 550, 66, t, beat(i, "Shepard"), color=GOLDC)
        shepard(cr, 380, 1055, 1.4, t, pose="point")
        for k in range(5):
            pupil(cr, 760 + k * 240, 1065, 0.66, t, k)
    else:
        burning(cr, t, beat(i, "came") - 1.0)
        shepard(cr, W / 2, 1062, 0.95, t)
        pop_text(cr, "1925", W / 2, 230, 180, t, beat(i, "in nineteen twenty-five"), color=GOLDC, outline=INK)
    sceneout(cr, t, a, b)


def s4(cr, t):  # Bo; same year, new: first state-supported liberal arts college for Black students in the country
    i = 4; a, b = scene_bounds(i)
    tn = beat(i, "That same"); tf = beat(i, "the first")
    if t < tn:
        bg(cr)
        bo(cr, 960, 1050, 0.56, t, pose="think", talk=False, brow=0.6)
        pop_text(cr, "THE PART MOST PEOPLE", W / 2, 130, 84, t, a + 0.15, color=MAROON, outline=(1, 1, 1))
        pop_text(cr, "NEVER HEAR", W / 2, 225, 84, t, a + 0.35, color=MAROON, outline=(1, 1, 1))
    else:
        lawn(cr)
        college_hall(cr, W / 2, 880, 0.85, prog(t, tn, 0.45))
        shepard(cr, 330, 1058, 1.25, t, pose="open")
        for k in range(6):
            pupil(cr, 640 + k * 215, 1064, 0.72 * back_out(prog(t, beat(i, "for Black") - 0.5 + k * 0.08, 0.35)), t, k)
        if t < tf:
            pop_text(cr, "SAME YEAR: 1925", W / 2, 190, 120, t, tn + 0.1, color=MAROON, outline=(1, 1, 1))
        else:
            q = prog(t, tf, 0.3)
            panel(cr, 210, 50, 1500, 260, MAROON, r=24, lw=7, alpha=q)
            text(cr, "FIRST IN THE COUNTRY", W / 2, 165, 104, GOLDC, alpha=q)
            text(cr, "state-supported liberal arts college for Black students", W / 2, 262, 50, (1, 1, 1), alpha=prog(t, beat(i, "state-supported"), 0.3))
    sceneout(cr, t, a, b)


def s5(cr, t):  # led it until 1947; statue on campus; NCCU
    i = 5; a, b = scene_bounds(i)
    ts = beat(i, "Today"); tn = beat(i, "and the school")
    if t < ts:
        lawn(cr, sky=(0.98, 0.88, 0.74))
        college_hall(cr, 1330, 880, 0.95)
        shepard(cr, 480, 1055, 1.5, t, older=True, pose="hold")
        pop_text(cr, "1910 - 1947", 960, 190, 140, t, beat(i, "nineteen"), color=MAROON, outline=(1, 1, 1))
        name_tag(cr, "James E. Shepard", "founder and president", 1300, 910, prog(t, a + 0.3, 0.3), size=56)
    else:
        lawn(cr)
        college_hall(cr, 1400, 880, 0.85)
        bronze_shepard(cr, 520, 1040, 1.3, prog(t, ts + 0.1, 0.45))
        for k in range(4):
            pupil(cr, 960 + k * 250, 1062, 0.75, t, k)
        q = prog(t, beat(i, "North"), 0.35)
        if q > 0:
            panel(cr, 730, 60, 1070, 270, MAROON, r=24, lw=7, alpha=q)
            text(cr, "NORTH CAROLINA", 1265, 170, 88, (1, 1, 1), alpha=q)
            text(cr, "CENTRAL UNIVERSITY", 1265, 280, 88, GOLDC, alpha=q)
    sceneout(cr, t, a, b)


def s6(cr, t):  # Eagles roll call; CTA
    i = 6; a, b = scene_bounds(i)
    tq = beat(i, "And which")
    if t < tq:
        lawn(cr)
        for k in range(8):
            pupil(cr, 150 + k * 232, 1050 - 90 * (k % 2), 0.95, t, k, pose="open")
        pop_text(cr, "EAGLES,", W / 2, 220, 170, t, a + 0.1, color=MAROON, outline=(1, 1, 1))
        pop_text(cr, "WHERE YOU AT?", W / 2, 390, 130, t, beat(i, "where"), color=TEXT, outline=(1, 1, 1))
        pop_text(cr, "CLASS OF ____", W / 2, 520, 96, t, beat(i, "what year"), color=MAROON, outline=(1, 1, 1))
        sceneout(cr, t, a, 1e9)
        return
    bg(cr)
    bo(cr, 420, 1020, 0.6, t, pose="point", pose_to="wave", pose_t=prog(t, tq + 1.4, 0.5), talk=False)
    text(cr, "Which HBCU should", 1250, 450, 90, TEXT, alpha=prog(t, tq, 0.4))
    text(cr, "we cover next?", 1250, 570, 96, MAROON, alpha=prog(t, tq, 0.4))


def thumb_hero(cr, x, y, r):
    """Hero object: a FOR SALE sign stamped SOLD."""
    cr.save(); cr.translate(x, y); k = r / 300; cr.scale(k, k)
    cr.rectangle(-22, 0, 44, 330); cr.set_source_rgb(*WOOD_DK); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(8); cr.stroke()
    panel(cr, -330, -220, 660, 370, PAPER, r=26, lw=12)
    text(cr, "COLLEGE", 0, -110, 100, TEXT)
    cr.restore()
    stamp(cr, "SOLD", x, y + r * 0.24, 1.0, size=r * 0.58, rot=-0.1)


SCENES = [s0, s1, s2, s3, s4, s5, s6]
