"""Ep44 scenes: Lewis Adams, the formerly enslaved tradesman who traded votes for a school (Tuskegee). Helpers copied from ep43; Adams, Washington and the shanty from ep10."""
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


# ================= EP44 PEOPLE AND PROPS (no logos or seals; school names as text only)
BTW_SKIN = (0.42, 0.29, 0.20)     # Washington
ADAMS_SKIN = (0.30, 0.20, 0.14)   # Lewis Adams
TIN = (0.72, 0.75, 0.79)
LEATHER = (0.55, 0.32, 0.18)
DK = (0.12, 0.10, 0.10)
CROWD = [(0.36, 0.26, 0.18), NAVY, CHAR, (0.30, 0.36, 0.26)]

def washington(cr, x, y, s=1.0, t=0.0, pose="rest", pose_to=None, pose_t=0.0, walking=False, prop=None):
    """Booker T. Washington: stylized man, dark suit, short mustache (no mouth)."""
    man(cr, x, y, s, t, suit=(0.18, 0.18, 0.22), tie=(0.12, 0.12, 0.14), skin=BTW_SKIN, hair=HAIR_DK,
        pose=pose, pose_to=pose_to, pose_t=pose_t, walking=walking, prop=prop)
    hy = head_y(y, s, t) if not walking else y + (-385 - abs(math.sin(t * 8)) * 5) * s
    mustache(cr, x, hy, s, w=20)


def office_wall(cr):
    bg(cr, (0.93, 0.90, 0.84), (0.88, 0.83, 0.74))
    cr.rectangle(0, 880, W, 200); cr.set_source_rgb(0.55, 0.42, 0.30); cr.fill()
    cr.move_to(0, 880); cr.line_to(W, 880); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()



def broken_chain(cr, x, y, s, p):
    if p <= 0:
        return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    sep = 60 * ease(p)
    for side in (-1, 1):
        for k in range(3):
            cx = side * (sep + 50 + k * 70)
            cr.save(); cr.translate(cx, 0); cr.scale(1.4 if k % 2 == 0 else 1, 0.8 if k % 2 == 0 else 1.2)
            cr.arc(0, 0, 26, 0, 2 * math.pi); cr.restore()
            cr.set_source_rgb(0.45, 0.45, 0.50); cr.set_line_width(14); cr.stroke()
    cr.restore()


def shanty(cr, x, y, s=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.move_to(-240, 0); cr.line_to(-240, -230); cr.line_to(250, -250); cr.line_to(240, 0); cr.close_path()
    cr.set_source_rgb(0.60, 0.50, 0.38); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    for k in range(-200, 240, 48):
        cr.move_to(k, -2); cr.line_to(k + 2, -235); cr.set_line_width(2.5); cr.set_source_rgba(*INK, 0.5); cr.stroke()
    cr.move_to(-280, -220); cr.line_to(0, -330); cr.line_to(290, -240); cr.close_path()
    cr.set_source_rgb(0.42, 0.36, 0.32); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    for hx, hy in ((-120, -275), (90, -282), (180, -258)):   # holes in the roof
        cr.arc(hx, hy, 12, 0, 2 * math.pi); cr.set_source_rgb(0.15, 0.12, 0.10); cr.fill()
    cr.rectangle(-40, -150, 80, 150); cr.set_source_rgb(0.30, 0.22, 0.16); cr.fill()
    cr.restore()


def adams(cr, x, y, s=1.0, t=0.0, young=False, apron=False, **kw):
    """Lewis Adams: stylized man, brown coat, green tie, gray whiskers when older (no mouth)."""
    if s <= 0.01:
        return
    man(cr, x, y, s, t, suit=(0.36, 0.26, 0.18), tie=(0.20, 0.40, 0.26), skin=ADAMS_SKIN,
        hair=HAIR_DK if young else GRAY, whiskers=not young, **kw)
    if apron:
        cr.save(); cr.translate(x, y + math.sin(t * 2.0) * 2 * s); cr.scale(s, s)
        rounded_rect(cr, -40, -262, 80, 170, 12); cr.set_source_rgb(0.80, 0.66, 0.46); cr.fill_preserve()
        cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke(); cr.restore()


def foster(cr, x, y, s=1.0, t=0.0, **kw):
    """W. F. Foster: stylized white politician, dark blue suit, brown hair, mustache (no mouth)."""
    if s <= 0.01:
        return
    man(cr, x, y, s, t + 0.7, suit=(0.18, 0.24, 0.40), tie=(0.12, 0.12, 0.14), skin=SKIN_LT, hair=HAIR_BR, **kw)
    mustache(cr, x, head_y(y, s, t + 0.7), s, col=HAIR_BR, w=22)


def pupil(cr, x, y, s, t, k, **kw):
    if s <= 0.01:
        return
    if k % 2:
        man(cr, x, y, s, t + k * 0.6, suit=CROWD[k // 2 % 4], tie=(0.85, 0.85, 0.85), skin=STU_SKINS[k % 5], hair=HAIR_DK, **kw)
    else:
        woman(cr, x, y, s, t + k * 0.6, dress=DRESSES[k // 2 % 5], skin=STU_SKINS[k % 5], **kw)


def cup(cr, x, y, s=1.0):
    """Tin cup, origin at base centre."""
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.arc(52, -48, 24, 0, 2 * math.pi); cr.set_source_rgb(*INK); cr.set_line_width(16); cr.stroke()
    cr.arc(52, -48, 24, 0, 2 * math.pi); cr.set_source_rgb(*TIN); cr.set_line_width(8); cr.stroke()
    cr.move_to(-50, -100); cr.line_to(50, -100); cr.line_to(44, 0); cr.line_to(-44, 0); cr.close_path()
    cr.set_source_rgb(*TIN); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    cr.rectangle(-32, -90, 12, 78); cr.set_source_rgba(1, 1, 1, 0.55); cr.fill()
    cr.restore()


def collar(cr, x, y, s=1.0):
    """Horse collar (harness), origin at base centre."""
    cr.save(); cr.translate(x, y - 78 * s); cr.scale(s, s)
    for w, c in ((38, INK), (28, LEATHER)):
        cr.save(); cr.scale(0.72, 1); cr.arc(0, 0, 60, 0, 2 * math.pi); cr.restore()
        cr.set_source_rgb(*c); cr.set_line_width(w); cr.stroke()
    for dx in (-44, 44):
        cr.arc(dx, 10, 9, 0, 2 * math.pi); cr.set_source_rgb(*GOLDC); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(3); cr.stroke()
    cr.restore()


def shoe(cr, x, y, s=1.0):
    """Leather boot, origin at base centre."""
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.move_to(-55, -120); cr.line_to(5, -120); cr.line_to(10, -62); cr.curve_to(40, -56, 78, -46, 80, -14)
    cr.line_to(-55, -14); cr.close_path(); cr.set_source_rgb(*LEATHER); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    cr.rectangle(-60, -14, 145, 14); cr.set_source_rgb(*DK); cr.fill()
    cr.set_source_rgb(*PAPER); cr.set_line_width(4)
    for k in range(3):
        cr.move_to(-16, -104 + k * 18); cr.line_to(8, -98 + k * 18); cr.stroke()
    cr.restore()


GOODS = (cup, collar, shoe)


def bench(cr, y=900):
    cr.rectangle(0, y, W, H - y); cr.set_source_rgb(*WOOD); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    cr.set_source_rgba(*INK, 0.25); cr.set_line_width(3)
    for k in (1, 2):
        cr.move_to(0, y + k * 60); cr.line_to(W, y + k * 60); cr.stroke()


def workshop(cr):
    """Shop interior: plank wall with a shelf of finished tin and leather goods."""
    bg(cr, (0.86, 0.74, 0.56), (0.76, 0.62, 0.44))
    cr.set_source_rgba(*INK, 0.16); cr.set_line_width(4)
    for k in range(1, 14):
        cr.move_to(k * 140, 0); cr.line_to(k * 140, H); cr.stroke()
    for k in range(10):
        GOODS[k % 3](cr, 150 + k * 182, 400, 0.85)
    cr.rectangle(0, 400, W, 20); cr.set_source_rgb(*WOOD_DK); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()


def shop(cr, x, y, s=1.0, label="TIN SHOP"):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.rectangle(-280, -330, 560, 330); cr.set_source_rgb(0.74, 0.58, 0.40); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    cr.rectangle(-300, -450, 600, 130); cr.set_source_rgb(*MAROON); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    text(cr, label, 0, -358, 82, GOLDC)
    cr.rectangle(-50, -210, 100, 210); cr.set_source_rgb(*WOOD_DK); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    for wx in (-170, 170):
        cr.rectangle(wx - 75, -240, 150, 130); cr.set_source_rgb(0.98, 0.90, 0.66); cr.fill_preserve()
        cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    cup(cr, -180, -114, 0.75); shoe(cr, 165, -114, 0.75)
    cr.restore()


def bubble(cr, x, y, w, h, p, tx, side=-1):
    """Thought/speech panel with a tail towards the speaker; (x, y) is its centre."""
    if p <= 0:
        return
    k = back_out(p)
    cr.save(); cr.translate(x, y); cr.scale(k, k)
    cr.move_to(side * w * 0.22, h / 2 - 6); cr.line_to(side * w * 0.40, h / 2 + 80); cr.line_to(side * w * 0.38, h / 2 - 6); cr.close_path()
    cr.set_source_rgb(1, 1, 1); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    panel(cr, -w / 2, -h / 2, w, h, (1, 1, 1), r=36, lw=6)
    if tx:
        text(cr, tx, 0, 30, 84, TEXT)
    cr.restore()


def schoolhouse(cr, x, y, s=1.0, p=1.0):
    """Small wooden school with a bell (generic)."""
    if p <= 0:
        return
    k = s * back_out(p)
    cr.save(); cr.translate(x, y); cr.scale(k, k)
    cr.rectangle(-190, -200, 380, 200); cr.set_source_rgb(0.95, 0.90, 0.78); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    cr.move_to(-220, -200); cr.line_to(0, -310); cr.line_to(220, -200); cr.close_path()
    cr.set_source_rgb(*MAROON); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    cr.rectangle(-32, -370, 64, 70); cr.set_source_rgb(0.95, 0.90, 0.78); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    cr.arc(0, -330, 16, 0, 2 * math.pi); cr.set_source_rgb(*GOLDC); cr.fill()
    cr.rectangle(-34, -120, 68, 120); cr.set_source_rgb(*WOOD_DK); cr.fill()
    for wx in (-120, 120):
        cr.rectangle(wx - 32, -150, 64, 72); cr.set_source_rgb(0.98, 0.85, 0.50); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    cr.restore()


def ballot_box(cr, x, y, s, t, start):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    q = ((t - start) * 0.9) % 1 if t > start else 0
    if t > start:
        cr.rectangle(-45, -300 + 110 * ease(q), 90, 120); cr.set_source_rgb(1, 1, 1); cr.fill_preserve()
        cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    cr.rectangle(-140, -190, 280, 190); cr.set_source_rgb(*WOOD); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    cr.rectangle(-70, -196, 140, 12); cr.set_source_rgb(*DK); cr.fill()
    text(cr, "VOTES", 0, -72, 70, DK)
    cr.restore()


# ================= SCENES
def s0(cr, t):  # hook: politician wants votes; name your price; money? a school
    i = 0; a, b = scene_bounds(i)
    tn = beat(i, "So he"); tm = beat(i, "Adams could"); ts = beat(i, "He asked")
    street(cr)
    foster(cr, 420, 1055, 1.5, t, pose="hold")
    adams(cr, 1480, 1055, 1.5, t, pose="rest" if t < ts else "open")
    if t < tn:
        ballot_box(cr, 950, 880, 1.35, t, a)
        text(cr, "HE WANTED BLACK VOTES", W / 2, 180, 118, MAROON, outline=(1, 1, 1))
    elif t < tm:
        bubble(cr, 790, 190, 830, 200, prog(t, beat(i, "to name") - 0.15, 0.3), "NAME YOUR PRICE.")
        name_tag(cr, "Lewis Adams", None, 1480, 270, prog(t, beat(i, "Lewis"), 0.3), size=70)
    elif t < ts:
        for k, (x, y) in enumerate(((950, 560), (890, 690), (1010, 810))):
            money(cr, x, y, "$$$", prog(t, tm + 0.15 + k * 0.15, 0.3), w=460, h=200)
        pop_text(cr, "MONEY?", 950, 260, 150, t, beat(i, "money") - 0.1, color=MAROON, outline=(1, 1, 1))
    else:
        schoolhouse(cr, 950, 885, 1.45, prog(t, ts, 0.4))
        pop_text(cr, "A SCHOOL.", 950, 230, 170, t, beat(i, "a school") - 0.05, color=MAROON, outline=(1, 1, 1))
    sceneout(cr, t, a, b)


def s1(cr, t):  # born enslaved 1842; no schooling, reads and writes; three trades
    i = 1; a, b = scene_bounds(i)
    th = beat(i, "He had"); tt = beat(i, "And he")
    if t < th:
        bg(cr, (0.98, 0.84, 0.66), (0.96, 0.92, 0.82))
        cr.rectangle(0, 880, W, 200); cr.set_source_rgb(0.62, 0.48, 0.34); cr.fill()
        house(cr, 1480, 885, 1.1)
        man(cr, 640, 1045, 1.0, t, suit=(0.50, 0.40, 0.28), tie=(0.50, 0.40, 0.28), skin=ADAMS_SKIN, hair=HAIR_DK)
        pop_text(cr, "1842", 1080, 260, 190, t, beat(i, "eighteen") - 0.1, color=MAROON, outline=(1, 1, 1))
        pop_text(cr, "BORN ENSLAVED", 1080, 390, 96, t, beat(i, "slavery") - 0.1, color=TEXT, outline=(1, 1, 1))
    elif t < tt:
        office_wall(cr)
        adams(cr, 480, 1055, 1.5, t, young=True, pose="hold")
        cr.save(); cr.translate(705, 520); cr.rotate(-0.1); cr.rectangle(-95, -70, 190, 140); cr.set_source_rgb(*PAPER); cr.fill_preserve()
        cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
        for k in range(4):
            cr.move_to(-70, -40 + k * 28); cr.line_to(70 - (k % 2) * 30, -40 + k * 28); cr.set_line_width(4); cr.stroke()
        cr.restore()
        blackboard(cr, 1300, 470, 860, 480)
        text(cr, "SCHOOLING: NONE", 1300, 410, 82, (0.95, 0.95, 0.90), alpha=prog(t, beat(i, "no formal"), 0.3))
        text(cr, "COULD READ + WRITE", 1300, 580, 72, GOLDC, alpha=prog(t, beat(i, "read"), 0.3))
    else:
        workshop(cr)
        adams(cr, 330, 1075, 1.45, t, young=True, apron=True, pose="point")
        bench(cr)
        for k, (ph, lb) in enumerate((("tinsmith", "TIN"), ("harness", "HARNESS"), ("and shoemaker", "SHOES"))):
            p = back_out(prog(t, beat(i, ph) - 0.1, 0.35))
            if p > 0.01:
                GOODS[k](cr, 830 + k * 400, 900, 2.6 * p)
                text(cr, lb, 830 + k * 400, 1010, 82, (1, 1, 1), outline=INK)
    sceneout(cr, t, a, b)


def s2(cr, t):  # shop in town, taught others; leader; candidate had to listen
    i = 2; a, b = scene_bounds(i)
    tt = beat(i, "and taught"); tl = beat(i, "He became"); tw = beat(i, "When he")
    if t < tt:
        street(cr)
        shop(cr, 1230, 885, 1.5, "L. ADAMS")
        adams(cr, 430, 1055, 1.5, t, young=True, pose="open")
        pop_text(cr, "HIS OWN SHOP", 455, 250, 78, t, beat(i, "opened"), color=MAROON, outline=(1, 1, 1))
    elif t < tl:
        workshop(cr)
        adams(cr, 420, 1075, 1.45, t, young=True, apron=True, pose="hold")
        for k in range(4):
            pupil(cr, 900 + k * 260, 1075, 1.12, t, k * 2 + 1, pose="hold" if k % 2 else "rest")
        bench(cr, 930)
        for k in range(5):
            GOODS[k % 3](cr, 660 + k * 265, 932, 1.15)
        pop_text(cr, "TEACHING HIS TRADES", W / 2, 190, 110, t, tt + 0.1, color=MAROON, outline=(1, 1, 1))
    else:
        lawn(cr)
        church(cr, 1640, 880, 0.95)
        adams(cr, W / 2, 985, 1.55, t, pose="open")
        for k in range(8):
            x = 130 + k * 237
            if t >= tw and k > 5:
                continue
            pupil(cr, x, 1075, 0.72 if 2 < k < 5 else 0.95, t, k)
        if t < tw:
            pop_text(cr, "A LEADER", 520, 220, 150, t, beat(i, "leader") - 0.1, color=MAROON, outline=(1, 1, 1))
        else:
            foster(cr, 1640, 1062, 1.2 * back_out(prog(t, beat(i, "a candidate") - 0.1, 0.35)), t)
            pop_text(cr, "CANDIDATES LISTENED", W / 2, 190, 116, t, beat(i, "a candidate"), color=MAROON, outline=(1, 1, 1))
    sceneout(cr, t, a, b)


def s3(cr, t):  # c. 1880 W. F. Foster, former Confederate colonel, state senate; the deal
    i = 3; a, b = scene_bounds(i)
    td = beat(i, "The deal")
    if t < td:
        lawn(cr)
        capitol(cr, 1330, 880, 1.05)
        foster(cr, 480, 1055, 1.55, t, pose="open")
        pop_text(cr, "AROUND 1880", 1330, 210, 110, t, a + 0.15, color=MAROON, outline=(1, 1, 1))
        q = beat(i, "a former") - 0.1
        name_tag(cr, "W. F. Foster", "ex-Confederate colonel" if t > q else None, 480, 130, prog(t, beat(i, "W. F."), 0.3), size=68)
        pop_text(cr, "FOR STATE SENATE", 1330, 1010, 90, t, beat(i, "running"), color=(1, 1, 1), outline=INK)
    else:
        office_wall(cr)
        foster(cr, 330, 1055, 1.45, t, pose="hold")
        adams(cr, 1590, 1055, 1.45, t, pose="open")
        ballot_box(cr, 720, 880, 1.15, t, beat(i, "Black"))
        q = prog(t, beat(i, "in return") - 0.1, 0.4)
        schoolhouse(cr, 1200, 880, 1.0, q)
        text(cr, "=", 960, 800, 150, MAROON, alpha=q)
        pop_text(cr, "THE DEAL", W / 2, 200, 150, t, td, color=MAROON, outline=(1, 1, 1))
        pop_text(cr, "VOTES FOR A SCHOOL", W / 2, 340, 96, t, beat(i, "a school") - 0.1, color=TEXT, outline=(1, 1, 1))
    sceneout(cr, t, a, b)


def s4(cr, t):  # Foster won; $2,000 a year for teachers
    i = 4; a, b = scene_bounds(i)
    ta = beat(i, "And Alabama")
    lawn(cr)
    capitol(cr, 960, 880, 1.15)
    foster(cr, 330, 1055, 1.35, t, pose="open")
    adams(cr, 1600, 1055, 1.35, t, pose="rest" if t < ta else "hold")
    if t < ta:
        pop_text(cr, "FOSTER WON", W / 2, 210, 160, t, a + 0.15, color=MAROON, outline=(1, 1, 1))
    else:
        money(cr, 960, 640, "$2,000", prog(t, beat(i, "two") - 0.1, 0.35), w=720, h=310)
        pop_text(cr, "EVERY YEAR", W / 2, 190, 130, t, beat(i, "a year") - 0.1, color=MAROON, outline=(1, 1, 1))
        pop_text(cr, "TO PAY TEACHERS", W / 2, 1015, 96, t, beat(i, "to pay"), color=(1, 1, 1), outline=INK)
    sceneout(cr, t, a, b)


def s5(cr, t):  # Bo; 1881 Washington arrives, Adams on first board; 1890 tin shop to campus
    i = 5; a, b = scene_bounds(i)
    tw = beat(i, "When Booker"); t9 = beat(i, "In eighteen"); tt = beat(i, "and taught")
    if t < tw:
        bg(cr)
        bo(cr, 960, 1050, 0.56, t, pose="think", talk=False, brow=0.6)
        pop_text(cr, "THE PART MOST PEOPLE", W / 2, 130, 84, t, a + 0.15, color=MAROON, outline=(1, 1, 1))
        pop_text(cr, "NEVER HEAR", W / 2, 225, 84, t, a + 0.35, color=MAROON, outline=(1, 1, 1))
    elif t < t9:
        lawn(cr)
        shanty(cr, 960, 885, 1.35)
        x = 60 + 400 * ease(prog(t, tw, 1.4))
        washington(cr, x, 1055, 1.45, t, walking=t < tw + 1.4)
        name_tag(cr, "Booker T. Washington", None, 480, 330, prog(t, tw + 0.5, 0.3), size=58)
        adams(cr, 1480, 1055, 1.45, t, pose="open")
        name_tag(cr, "Lewis Adams", "first board" if t > beat(i, "on its") else None, 1480, 290, prog(t, beat(i, "Adams"), 0.3), size=66)
        pop_text(cr, "1881", W / 2, 230, 180, t, beat(i, "eighteen eighty-one") - 0.1, color=MAROON, outline=(1, 1, 1))
    elif t < tt:
        lawn(cr)
        college_hall(cr, 1540, 880, 0.75)
        q = ease(prog(t, t9 + 0.6, 1.8))
        shop(cr, 200 + 640 * q, 885, 1.1)
        adams(cr, 1240, 1055, 1.35, t, pose="open")
        pop_text(cr, "1890", 560, 230, 180, t, t9 + 0.1, color=MAROON, outline=(1, 1, 1))
        pop_text(cr, "SHOP MOVES TO CAMPUS", 640, 345, 80, t, beat(i, "onto"), color=TEXT, outline=(1, 1, 1))
    else:
        workshop(cr)
        adams(cr, 420, 1075, 1.45, t, apron=True, pose="hold")
        for k in range(4):
            pupil(cr, 900 + k * 260, 1075, 1.12, t, k, pose="hold" if k % 2 else "rest")
        bench(cr, 930)
        for k in range(5):
            cup(cr, 650 + k * 260, 932, 1.15)
        pop_text(cr, "TEACHER: LEWIS ADAMS", W / 2, 190, 110, t, tt, color=MAROON, outline=(1, 1, 1))
    sceneout(cr, t, a, b)


def s6(cr, t):  # today Tuskegee University; could have taken money; built an HBCU; CTA
    i = 6; a, b = scene_bounds(i)
    to = beat(i, "One man"); th = beat(i, "He built"); tq = beat(i, "So if")
    if t < tq:
        lawn(cr)
        college_hall(cr, 1330, 880, 1.0)
        adams(cr, 430, 1055, 1.6, t, pose="rest" if t < th else "open")
        for k in range(4):
            pupil(cr, 850 + k * 280, 1065, 0.72, t, k)
        if t < to:
            q = prog(t, beat(i, "Tuskegee"), 0.3)
            if q > 0:
                panel(cr, 760, 60, 1090, 270, MAROON, r=24, lw=7, alpha=q)
                text(cr, "TUSKEGEE", 1305, 180, 110, (1, 1, 1), alpha=q)
                text(cr, "UNIVERSITY", 1305, 285, 92, GOLDC, alpha=q)
        elif t < th:
            money(cr, 1000, 600, "$$$", prog(t, beat(i, "the money") - 0.5, 0.3), w=560, h=240)
            x_p = prog(t, beat(i, "the money"), 0.3)
            if x_p > 0:
                cr.set_source_rgba(*RED, x_p); cr.set_line_width(34); cr.set_line_cap(cairo.LINE_CAP_ROUND)
                cr.move_to(840, 480); cr.line_to(1160, 720); cr.move_to(1160, 480); cr.line_to(840, 720); cr.stroke()
        else:
            pop_text(cr, "HE BUILT AN HBCU", 1200, 220, 116, t, th, color=MAROON, outline=(1, 1, 1))
        sceneout(cr, t, a, 1e9)
        return
    bg(cr)
    bo(cr, 420, 1020, 0.6, t, pose="point", pose_to="wave", pose_t=prog(t, tq + 2.6, 0.5), talk=False)
    text(cr, "ONE thing for", 1250, 420, 96, TEXT, alpha=prog(t, tq, 0.4))
    text(cr, "your community.", 1250, 540, 96, TEXT, alpha=prog(t, beat(i, "for one"), 0.4))
    text(cr, "What do you ask for?", 1250, 690, 88, MAROON, alpha=prog(t, beat(i, "what would"), 0.4))


def thumb_hero(cr, x, y, r):
    """Hero object: a schoolhouse with a price tag."""
    schoolhouse(cr, x, y + r * 0.85, r / 200)
    k = r / 300
    cr.save(); cr.translate(x + r * 0.62, y + r * 0.62); cr.rotate(0.16); cr.scale(k, k)
    panel(cr, -190, -85, 380, 170, GOLDC, r=24, lw=10)
    text(cr, "PRICE?", 10, 34, 92, DK)
    cr.restore()


SCENES = [s0, s1, s2, s3, s4, s5, s6]
