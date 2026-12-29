"""Ep42 scenes: Wilma Rudolph and the Tennessee State Tigerbelles. Leg brace to three golds in Rome (1960);
Coach Ed Temple; no athletic scholarships; Clarksville's first integrated parade. One function per paragraph.
No mouths, no lips. Generic uniforms and medals (no logos, seals or Olympic rings)."""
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
TSU_BLUE = (0.05, 0.22, 0.55)     # Tennessee State colours (blue and white); no logos or seals
TSU_LT = (0.55, 0.70, 0.92)
BRICK = (0.66, 0.30, 0.24)
GRASS = (0.52, 0.68, 0.40)
WHITE = (1, 1, 1)
DRESSES = [(0.30, 0.20, 0.36), (0.20, 0.24, 0.38), (0.36, 0.16, 0.20), (0.22, 0.30, 0.26), (0.28, 0.22, 0.16)]
WHITE_SKINS = [(0.93, 0.80, 0.68), (0.90, 0.76, 0.62), (0.95, 0.84, 0.72)]
BUS_SILVER = (0.80, 0.82, 0.85)
BUS_BLUE = (0.20, 0.36, 0.62)
WHITE_SKIN = (0.93, 0.80, 0.68)
MEN_COATS = [CHAR, NAVY, (0.30, 0.22, 0.16), (0.18, 0.30, 0.26), (0.36, 0.16, 0.20)]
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


def tsu_panel(cr, x, y, p, top="TENNESSEE STATE", sub="UNIVERSITY", w=760):
    if p <= 0:
        return
    panel(cr, x - w / 2, y, w, 160, TSU_BLUE, r=24, alpha=p)
    cr.rectangle(x - w / 2 + 20, y + 146, w - 40, 6); cr.set_source_rgba(1, 1, 1, p); cr.fill()
    text(cr, top, x, y + 85, 66, WHITE, alpha=p)
    text(cr, sub, x, y + 135, 38, TSU_LT, alpha=p)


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


def bus(cr, x, y, s=1.0, t=0.0, riders=0, label="INTERSTATE", burn=0.0, moving=False, driver=True):
    """1960s intercity bus, side view, wheels on y. burn 0..1 darkens it (fire drawn separately)."""
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    jig = math.sin(t * 20) * 2 if moving else 0
    cr.translate(0, jig)
    body = tuple(BUS_SILVER[j] * (1 - 0.65 * burn) for j in range(3))
    stripe = tuple(BUS_BLUE[j] * (1 - 0.6 * burn) for j in range(3))
    rounded_rect(cr, -420, -330, 840, 280, 40); cr.set_source_rgb(*body); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    cr.rectangle(-420, -150, 840, 46); cr.set_source_rgb(*stripe); cr.fill()
    for j in range(7):   # windows
        wx = -370 + j * 100
        rounded_rect(cr, wx, -300, 80, 110, 10)
        cr.set_source_rgb(*((0.35, 0.30, 0.28) if burn > 0.3 else (0.78, 0.90, 0.98))); cr.fill_preserve()
        cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
        if j < riders and burn < 0.3:
            sk = [BLACK, WHITE_SKIN, (0.42, 0.28, 0.19), (0.93, 0.80, 0.68), (0.26, 0.17, 0.12)][j % 5]
            cr.arc(wx + 40, -230, 24, 0, 2 * math.pi); cr.set_source_rgb(*sk); cr.fill()
            cr.rectangle(wx + 14, -206, 52, 16); cr.set_source_rgb(*MEN_COATS[j % 5]); cr.fill()
    if driver and burn < 0.3:   # driver seat window at front (right)
        pass
    rounded_rect(cr, 330, -300, 70, 160, 12); cr.set_source_rgb(*((0.35, 0.30, 0.28) if burn > 0.3 else (0.78, 0.90, 0.98)))
    cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    if label and burn < 0.3:
        text(cr, label, -40, -120, 30, (1, 1, 1))
    for wx in (-260, 260):
        cr.arc(wx, -40, 52, 0, 2 * math.pi); cr.set_source_rgb(*INK); cr.fill()
        cr.arc(wx, -40, 22, 0, 2 * math.pi); cr.set_source_rgb(0.7, 0.7, 0.72); cr.fill()
    cr.restore()


def tag(cr, s, x, y, w, h, p, fill, col, size):
    if p <= 0:
        return
    k = back_out(p)
    cr.save(); cr.translate(x, y); cr.scale(k, k)
    panel(cr, -w / 2, -h / 2, w, h, fill, r=22)
    cr.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); cr.set_font_size(size)
    size = min(size, size * (w - 70) / cr.text_extents(s).x_advance)   # always leave side padding
    text(cr, s, 0, size * 0.36, size, col); cr.restore()


WILMA_SKIN = (0.36, 0.24, 0.16)
TEMPLE_SKIN = (0.44, 0.30, 0.20)
MOM_SKIN = (0.32, 0.21, 0.14)
BELLE_SKINS = [(0.30, 0.20, 0.13), (0.44, 0.30, 0.20), (0.26, 0.17, 0.11), WILMA_SKIN]
USA_NAVY = (0.12, 0.18, 0.40)
CINDER = (0.72, 0.38, 0.26)
DIRT = (0.74, 0.58, 0.40)
BRONZE = (0.72, 0.45, 0.22)


def limb(cr, pts, col, w):
    cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    for ww, c in ((w + 8, INK), (w, col)):
        cr.move_to(*pts[0])
        for q in pts[1:]:
            cr.line_to(*q)
        cr.set_source_rgb(*c); cr.set_line_width(ww); cr.stroke()


def head(cr, hx, hy, t, skin, look=0.0, bow=False, pony=False):
    """Head with short dark hair and eyes (no mouth, no lips)."""
    if pony:
        cr.save(); cr.translate(hx - 52, hy - 8 + math.sin(t * 14) * 5); cr.rotate(0.5)
        cr.scale(1, 0.55); cr.arc(0, 0, 32, 0, 2 * math.pi); cr.restore()
        cr.set_source_rgb(*HAIR_DK); cr.fill()
    cr.arc(hx, hy - 7, 56, 0, 2 * math.pi); cr.set_source_rgb(*HAIR_DK); cr.fill()
    cr.save(); cr.translate(hx + look * 4, hy + 8); cr.scale(1, 0.92); cr.arc(0, 0, 46, 0, 2 * math.pi); cr.restore()
    cr.set_source_rgb(*skin); cr.fill()
    cr.arc(hx, hy - 8, 48, math.pi * 1.05, math.pi * 1.95); cr.set_source_rgb(*HAIR_DK); cr.set_line_width(18); cr.stroke()
    cr.save(); cr.translate(hx + look * 12, 0); eyes(cr, hy + 8, t, skin); cr.restore()
    if bow:
        for sd in (-1, 1):
            cr.move_to(hx + 34, hy - 48); cr.line_to(hx + 34 + sd * 30, hy - 66); cr.line_to(hx + 34 + sd * 30, hy - 30)
            cr.close_path(); cr.set_source_rgb(*RED); cr.fill()


def runner(cr, x, y, s, t, top=TSU_BLUE, shorts=(1, 1, 1), skin=WILMA_SKIN, word=None, baton=False, ph=0.0, reach=False):
    """Sprinter in profile, running to the right."""
    if s <= 0.01:
        return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.save(); cr.scale(1, 0.12); cr.arc(0, 30, 130, 0, 2 * math.pi); cr.restore()
    cr.set_source_rgba(0, 0, 0, 0.15); cr.fill()
    w = t * 13 + ph; cr.translate(0, -abs(math.sin(w)) * 16)
    hip = (-8, -185); sh = (34, -318)

    def leg(p):
        k = math.sin(p); thigh = 0.95 * k + 0.15
        bend = 0.35 + 1.15 * max(0, math.cos(p))
        kn = (hip[0] + math.sin(thigh) * 92, hip[1] + math.cos(thigh) * 92)
        sa = thigh - bend
        ft = (kn[0] + math.sin(sa) * 88, kn[1] + math.cos(sa) * 88)
        limb(cr, [hip, kn, ft], skin, 26)
        cr.save(); cr.translate(*ft); cr.rotate(-sa * 0.6); rounded_rect(cr, -14, -9, 46, 20, 9); cr.restore()
        cr.set_source_rgb(1, 1, 1); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()

    def arm(p, hold):
        k = math.sin(p) * 0.95
        el = (sh[0] + math.sin(k) * 62, sh[1] + 12 + math.cos(k) * 62)
        fa = k + 1.55
        hd = (el[0] + math.sin(fa) * 60, el[1] + math.cos(fa) * 60)
        if hold and reach:
            el = (sh[0] + 60, sh[1] + 15); hd = (sh[0] + 125, sh[1] + 5)
        limb(cr, [(sh[0], sh[1] + 12), el, hd], skin, 20)
        if hold and baton:
            cr.save(); cr.translate(*hd); cr.rotate(0.25)
            cr.rectangle(-12, -8, 84, 17); cr.set_source_rgb(*GOLDC); cr.fill_preserve()
            cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke(); cr.restore()
    arm(w, False); leg(w + math.pi)
    # torso
    cr.move_to(-40, -190); cr.line_to(0, -330); cr.line_to(66, -322); cr.line_to(32, -178); cr.close_path()
    cr.set_source_rgb(*top); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    leg(w)
    cr.move_to(-46, -214); cr.line_to(38, -206); cr.line_to(46, -152); cr.line_to(-44, -148); cr.close_path()
    cr.set_source_rgb(*shorts); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    if word:
        cr.save(); cr.translate(16, -262); cr.rotate(0.2); text(cr, word, 0, 0, 30, (1, 1, 1)); cr.restore()
    limb(cr, [(38, -330), (46, -350)], skin, 20)
    arm(w + math.pi, True)
    head(cr, 58, -392, t, skin, look=1.0, pony=True)
    cr.restore()


ATH = {"rest": ((-78, -258), (-62, -190), (78, -258), (62, -190)),
       "up": ((-100, -350), (-120, -440), (100, -350), (120, -440)),
       "wave": ((-78, -258), (-62, -190), (100, -350), (125, -440)),
       "stop": ((-78, -258), (-50, -225), (95, -280), (130, -370)),
       "ball": ((-78, -250), (-22, -236), (78, -250), (22, -236)),
       "broom": ((-70, -262), (34, -270), (92, -250), (48, -200))}


def athlete(cr, x, y, s, t, top=TSU_BLUE, shorts=(1, 1, 1), skin=WILMA_SKIN, pose="rest", word=None, medals=0,
            medal_col=GOLDC, off=0.0, prop=None):
    """Standing athlete, front view."""
    if s <= 0.01:
        return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.save(); cr.scale(1, 0.12); cr.arc(0, 30, 110, 0, 2 * math.pi); cr.restore()
    cr.set_source_rgba(0, 0, 0, 0.14); cr.fill()
    bob = math.sin(t * 2.2 + off) * 3
    for dx in (-24, 24):
        limb(cr, [(dx, -165 + bob), (dx * 1.15, -14)], skin, 25)
        cr.save(); cr.translate(dx * 1.3, -2); cr.scale(1, 0.55); cr.arc(0, 0, 25, math.pi, 2 * math.pi); cr.restore()
        cr.close_path(); cr.set_source_rgb(1, 1, 1); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    cr.move_to(-50, -205 + bob); cr.line_to(50, -205 + bob); cr.line_to(56, -140 + bob); cr.line_to(4, -140 + bob)
    cr.line_to(0, -160 + bob); cr.line_to(-4, -140 + bob); cr.line_to(-56, -140 + bob); cr.close_path()
    cr.set_source_rgb(*shorts); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    limb(cr, [(0, -330 + bob), (0, -350 + bob)], skin, 22)
    cr.move_to(-54, -326 + bob); cr.line_to(-22, -336 + bob); cr.curve_to(-14, -312 + bob, 14, -312 + bob, 22, -336 + bob)
    cr.line_to(54, -326 + bob); cr.line_to(47, -200 + bob); cr.line_to(-47, -200 + bob); cr.close_path()
    cr.set_source_rgb(*top); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    if word:
        text(cr, word, 0, -248 + bob, 34, (1, 1, 1) if sum(top) < 2 else TSU_BLUE)
    if prop == "broom":
        limb(cr, [(20, -330 + bob), (62, -40)], WOOD, 9)
        cr.move_to(48, -46); cr.line_to(78, -46); cr.line_to(104, 0); cr.line_to(34, 0); cr.close_path()
        cr.set_source_rgb(*GOLDC); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    e1, h1, e2, h2 = ATH[pose]
    wv = math.sin(t * 8) * 14 if pose == "wave" else 0
    limb(cr, [(-54, -314 + bob), (e1[0], e1[1] + bob), (h1[0], h1[1] + bob)], skin, 20)
    limb(cr, [(54, -314 + bob), (e2[0], e2[1] + bob), (h2[0] + wv, h2[1] + bob)], skin, 20)
    if pose == "ball":
        cr.arc(0, -222 + bob, 38, 0, 2 * math.pi); cr.set_source_rgb(0.90, 0.48, 0.16); cr.fill_preserve()
        cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
        cr.move_to(-38, -222 + bob); cr.line_to(38, -222 + bob); cr.move_to(0, -260 + bob); cr.line_to(0, -184 + bob); cr.stroke()
    for m in range(medals):
        mx = (m - (medals - 1) / 2) * 36
        cr.move_to(mx * 0.4 - 16, -330 + bob); cr.line_to(mx, -262 + bob); cr.line_to(mx * 0.4 + 16, -330 + bob)
        cr.set_source_rgb(*RED); cr.set_line_width(6); cr.stroke()
        cr.arc(mx, -246 + bob, 18, 0, 2 * math.pi); cr.set_source_rgb(*medal_col); cr.fill_preserve()
        cr.set_source_rgb(*INK); cr.set_line_width(3); cr.stroke()
    head(cr, 0, -388 + bob, t + off, skin)
    cr.restore()


def belles(cr, x0, y, gap, s, t, start, n=4, **kw):
    for k in range(n):
        athlete(cr, x0 + k * gap, y, s * back_out(prog(t, start + 0.12 * k, 0.4)), t, skin=BELLE_SKINS[k % 4], off=k * 1.3, **kw)


def little_wilma(cr, x, y, s, t, brace=True, glow=0.0):
    """Wilma as a small girl; metal brace on her left leg (viewer's right)."""
    if s <= 0.01:
        return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.save(); cr.scale(1, 0.12); cr.arc(0, 30, 90, 0, 2 * math.pi); cr.restore()
    cr.set_source_rgba(0, 0, 0, 0.14); cr.fill()
    bob = math.sin(t * 2) * 2
    for dx in (-22, 24):
        limb(cr, [(dx, -120), (dx, -12)], WILMA_SKIN, 20)
        cr.save(); cr.translate(dx, 0); cr.scale(1, 0.6); cr.arc(0, 0, 22, math.pi, 2 * math.pi); cr.close_path(); cr.restore()
        cr.set_source_rgb(0.40, 0.24, 0.14); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    if brace:
        if glow > 0:
            cr.save(); cr.translate(24, -62); cr.scale(0.62, 1); cr.arc(0, 0, 74, 0, 2 * math.pi); cr.restore()
            cr.set_source_rgba(1, 0.82, 0.2, 0.35 * glow); cr.fill()
        for dx in (7, 41):
            limb(cr, [(dx, -112), (dx, -8)], (0.72, 0.74, 0.78), 6)
        for yy in (-98, -62, -28):
            cr.rectangle(3, yy - 6, 42, 12); cr.set_source_rgb(0.45, 0.28, 0.16); cr.fill_preserve()
            cr.set_source_rgb(*INK); cr.set_line_width(3); cr.stroke()
    cr.move_to(-62, -108 + bob); cr.line_to(-32, -250 + bob); cr.line_to(32, -250 + bob); cr.line_to(62, -108 + bob); cr.close_path()
    cr.set_source_rgb(0.93, 0.75, 0.36); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    limb(cr, [(-34, -238 + bob), (-64, -180 + bob), (-58, -130 + bob)], WILMA_SKIN, 16)
    limb(cr, [(34, -238 + bob), (64, -180 + bob), (58, -130 + bob)], WILMA_SKIN, 16)
    head(cr, 0, -302 + bob, t, WILMA_SKIN, bow=True)
    cr.restore()


def mother(cr, x, y, s, t, **kw):
    woman(cr, x, y, s, t, dress=(0.30, 0.42, 0.50), skin=MOM_SKIN, hair=HAIR_DK, **kw)


def temple(cr, x, y, s, t, **kw):
    """Coach Ed Temple: jacket and tie, short hair, stopwatch."""
    if s <= 0.01:
        return
    man(cr, x, y, s, t, suit=(0.22, 0.32, 0.52), tie=(0.95, 0.95, 0.95), skin=TEMPLE_SKIN, hair=HAIR_DK, **kw)
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.arc(-26, -225, 15, 0, 2 * math.pi); cr.set_source_rgb(0.85, 0.86, 0.88); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    cr.move_to(-26, -225); cr.line_to(-26, -235); cr.stroke(); cr.restore()


def track(cr, t, scroll=0.0, sky=((0.55, 0.76, 0.93), (0.93, 0.94, 0.90)), surf=CINDER, crowd=True, y0=640):
    bg(cr, *sky)
    if crowd:
        cr.rectangle(0, 330, W, y0 - 330 - 40); cr.set_source_rgb(0.62, 0.60, 0.62); cr.fill()
        rnd = random.Random(5); cols = [MAROON, TSU_BLUE, GOLDC, (1, 1, 1), (0.4, 0.55, 0.4), (0.85, 0.45, 0.35)]
        for r in range(6):
            for c in range(56):
                xx = c * 36 + (r % 2) * 18; yy = 362 + r * 40 - abs(math.sin(t * 5 + c * 0.7 + r)) * 7
                cr.rectangle(xx - 12, yy + 4, 24, 24); cr.set_source_rgb(*cols[rnd.randrange(6)]); cr.fill()
                cr.arc(xx, yy - 4, 11, 0, 2 * math.pi)
                cr.set_source_rgb(*(BELLE_SKINS + WHITE_SKINS)[rnd.randrange(7)]); cr.fill()
    cr.rectangle(0, y0 - 50, W, 60); cr.set_source_rgb(*GRASS); cr.fill()
    cr.rectangle(0, y0, W, H - y0); cr.set_source_rgb(*surf); cr.fill()
    cr.move_to(0, y0); cr.line_to(W, y0); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    if crowd:
        for yy in (y0 + 110, y0 + 240, y0 + 370):
            cr.move_to(0, yy); cr.line_to(W, yy); cr.set_source_rgba(1, 1, 1, 0.75); cr.set_line_width(6); cr.stroke()
    if scroll:
        for k in range(9):
            xx = W - ((t * scroll + k * 260) % (W + 260))
            cr.move_to(xx, y0 + 40 + (k * 97) % 360); cr.rel_line_to(130, 0)
            cr.set_source_rgba(1, 1, 1, 0.35); cr.set_line_width(7); cr.stroke()


def gold_medal(cr, x, y, r, p, t, label="1ST", col=GOLDC):
    if p <= 0:
        return
    k = back_out(p); cr.save(); cr.translate(x, y); cr.scale(k, k)
    for sd, c in ((-1, USA_NAVY), (1, RED)):
        cr.move_to(sd * r * 0.75, -r * 1.75); cr.line_to(sd * r * 0.2, -r * 1.75); cr.line_to(-sd * r * 0.12, -r * 0.7)
        cr.line_to(sd * r * 0.3, -r * 0.7); cr.close_path(); cr.set_source_rgb(*c); cr.fill()
    cr.arc(0, 0, r, 0, 2 * math.pi); cr.set_source_rgb(*col); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    dk = tuple(v * 0.72 for v in col)
    cr.arc(0, 0, r * 0.8, 0, 2 * math.pi); cr.set_source_rgb(*dk); cr.set_line_width(r * 0.05); cr.stroke()
    text(cr, label, 0, r * 0.2, r * (0.62 if len(label) <= 3 else 0.5), (0.32, 0.18, 0.05))
    cr.restore()


def colosseum(cr, x, y, s=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s); col = (0.86, 0.76, 0.60)
    cr.move_to(-420, 0); cr.line_to(-400, -330); cr.line_to(120, -330); cr.line_to(180, -230); cr.line_to(400, -215)
    cr.line_to(420, 0); cr.close_path(); cr.set_source_rgb(*col); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    for r in range(3):
        for c in range(11):
            xx = -350 + c * 70; yy = -20 - r * 105
            if r == 2 and xx > 100:
                continue
            cr.move_to(xx - 20, yy); cr.line_to(xx - 20, yy - 45); cr.arc(xx, yy - 45, 20, math.pi, 2 * math.pi)
            cr.line_to(xx + 20, yy); cr.close_path(); cr.set_source_rgb(0.42, 0.32, 0.24); cr.fill()
    cr.restore()


def wagon(cr, x, y, s, t):
    """1950s station wagon: Coach Temple driving, Tigerbelles in the back (moving right)."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); cr.translate(0, math.sin(t * 18) * 2)
    cr.move_to(-440, -190); cr.line_to(-400, -360); cr.line_to(170, -360); cr.line_to(270, -190); cr.close_path()
    cr.set_source_rgb(0.86, 0.93, 0.97); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(8); cr.stroke()
    for k, xx in enumerate((-340, -225, -110, 110)):
        sk = TEMPLE_SKIN if k == 3 else BELLE_SKINS[k]
        cr.arc(xx, -272, 47, 0, 2 * math.pi); cr.set_source_rgb(*HAIR_DK); cr.fill()
        cr.save(); cr.translate(xx + 5, -260); cr.scale(1, 0.92); cr.arc(0, 0, 39, 0, 2 * math.pi); cr.restore()
        cr.set_source_rgb(*sk); cr.fill()
        cr.save(); cr.translate(xx + 12, 0); eyes(cr, -260, t + k, sk); cr.restore()
    for xx in (-20, ):
        cr.move_to(xx, -360); cr.line_to(xx, -190); cr.set_source_rgb(*INK); cr.set_line_width(10); cr.stroke()
    rounded_rect(cr, -460, -200, 940, 145, 34); cr.set_source_rgb(*TSU_BLUE); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(8); cr.stroke()
    cr.rectangle(-430, -165, 660, 60); cr.set_source_rgb(*BROWN_LT); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    cr.arc(452, -140, 20, 0, 2 * math.pi); cr.set_source_rgb(1, 0.95, 0.6); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    for wx in (-280, 290):
        cr.arc(wx, -50, 66, 0, 2 * math.pi); cr.set_source_rgb(*INK); cr.fill()
        cr.arc(wx, -50, 32, 0, 2 * math.pi); cr.set_source_rgb(0.9, 0.9, 0.9); cr.fill()
        for j in range(3):
            an = t * 9 + j * 2.1; cr.move_to(wx, -50); cr.line_to(wx + math.cos(an) * 30, -50 + math.sin(an) * 30)
        cr.set_source_rgb(0.5, 0.5, 0.5); cr.set_line_width(5); cr.stroke()
    cr.restore()


def convertible(cr, x, y, s, t):
    """Parade car with Wilma riding up on the back seat, waving, medals on."""
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.move_to(170, -190); cr.line_to(120, -300); cr.set_source_rgb(*INK); cr.set_line_width(10); cr.stroke()
    cr.restore()
    cr.save(); cr.rectangle(0, 0, W, y - 100 * s); cr.clip()
    man(cr, x + 60 * s, y - 40 * s, 0.85 * s, t, suit=NAVY, skin=BELLE_SKINS[1], hair=HAIR_DK)   # driver
    cr.restore()
    athlete(cr, x - 200 * s, y - 100 * s, 1.0 * s, t, top=(1, 1, 1), shorts=(1, 1, 1), pose="wave", medals=3)
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    rounded_rect(cr, -430, -200, 860, 150, 44); cr.set_source_rgb(0.80, 0.20, 0.20); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(8); cr.stroke()
    cr.rectangle(-410, -132, 820, 12); cr.set_source_rgb(1, 1, 1); cr.fill()
    for wx in (-270, 270):
        cr.arc(wx, -48, 62, 0, 2 * math.pi); cr.set_source_rgb(*INK); cr.fill()
        cr.arc(wx, -48, 30, 0, 2 * math.pi); cr.set_source_rgb(0.92, 0.92, 0.92); cr.fill()
    cr.restore()


def townsfolk(cr, t, y, s, n=11, x0=130, gap=166, p0=0.0):
    """Black and white neighbours side by side on the pavement."""
    sk = [BELLE_SKINS[0], WHITE_SKINS[0], BELLE_SKINS[1], WHITE_SKINS[1], BELLE_SKINS[2], WHITE_SKINS[2]]
    for k in range(n):
        kk = s * back_out(prog(t, p0 + 0.05 * k, 0.35)); yy = y - abs(math.sin(t * 5 + k * 1.1)) * 10
        if k % 3 == 1:
            woman(cr, x0 + k * gap, yy, kk, t + k, dress=DRESSES[k % 5], skin=sk[k % 6], hair=HAIR_DK if k % 2 == 0 else (0.45, 0.30, 0.16), pose="open")
        else:
            man(cr, x0 + k * gap, yy, kk, t + k, suit=[NAVY, (0.42, 0.30, 0.20), CHAR, (0.30, 0.42, 0.34)][k % 4], skin=sk[k % 6],
                hair=HAIR_DK if k % 2 == 0 else (0.45, 0.30, 0.16), pose="point" if k % 2 else "open")


def shops(cr):
    street(cr)
    for k, c in enumerate([(0.80, 0.52, 0.42), (0.88, 0.80, 0.62), (0.62, 0.70, 0.66), (0.80, 0.62, 0.50), (0.70, 0.50, 0.44), (0.86, 0.78, 0.66)]):
        x = k * 325; h = 420 + (k * 67) % 130
        cr.rectangle(x, 880 - h, 325, h); cr.set_source_rgb(*c); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
        for j in range(3):
            cr.rectangle(x + 35 + j * 95, 880 - h + 50, 62, 90); cr.set_source_rgb(0.72, 0.84, 0.92); cr.fill_preserve()
            cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
        cr.rectangle(x + 30, 700, 265, 180); cr.set_source_rgb(0.60, 0.75, 0.84); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()


def bunting(cr, y=60):
    for k in range(20):
        x = k * 100; cr.move_to(x, y); cr.line_to(x + 90, y); cr.line_to(x + 45, y + 80); cr.close_path()
        cr.set_source_rgb(*[RED, (1, 1, 1), USA_NAVY][k % 3]); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(3); cr.stroke()


# ------------------------------------------------------------------ scenes
def s0(cr, t):  # hook: 1960, fastest woman in the world, once needed a brace; Wilma Rudolph; ran for an HBCU in Nashville
    i = 0; a, b = scene_bounds(i)
    tb = beat(i, "someone who once"); tn = beat(i, "Her name"); th = beat(i, "and she ran")
    if t < tb:
        track(cr, t, scroll=1500)
        runner(cr, 640 + 260 * ease(prog(t, 0, 3.5)), 1020, 1.5, t, top=USA_NAVY, word="USA")
        tag(cr, "1960", 1610, 150, 380, 170, 1.0, MAROON, (1, 1, 1), 124)
        tag(cr, "FASTEST WOMAN ALIVE", 770, 150, 1240, 150, prog(t, beat(i, "fastest"), 0.3), GOLDC, INK, 100)
    elif t < tn:
        bg(cr); ground(cr, 930)
        little_wilma(cr, 620, 1010, 2.25, t, glow=0.5 + 0.5 * math.sin(t * 6))
        tag(cr, "LEG BRACE", 1330, 470, 760, 190, prog(t, beat(i, "brace") - 0.25, 0.35), MAROON, (1, 1, 1), 124)
        arrow_p = prog(t, beat(i, "brace"), 0.35)
        if arrow_p > 0:
            cr.move_to(1180, 590); cr.curve_to(1100, 800, 960, 860, 1180 - 420 * ease(arrow_p), 590 + 280 * ease(arrow_p))
            cr.set_source_rgb(*MAROON); cr.set_line_width(14); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    else:
        track(cr, t)
        athlete(cr, 560, 1050, 1.95, t, top=TSU_BLUE if t > th else USA_NAVY, word="TSU" if t > th else "USA", pose="wave")
        tag(cr, "WILMA RUDOLPH", 1300, 330, 940, 170, prog(t, beat(i, "Wilma"), 0.35), MAROON, GOLDC, 110)
        tag(cr, "HBCU", 1300, 560, 560, 190, prog(t, beat(i, "H. B. C. U."), 0.35), TSU_BLUE, (1, 1, 1), 150)
        tag(cr, "NASHVILLE", 1300, 760, 640, 130, prog(t, beat(i, "Nashville"), 0.3), (1, 1, 1), TEXT, 90)
    sceneout(cr, t, a if a > 0 else -1, b)


def s1(cr, t):  # 20th of 22 children, Clarksville; polio, left leg; segregated bus to treatment, week after week
    i = 1; a, b = scene_bounds(i)
    tp = beat(i, "As a little"); tw = beat(i, "Week after")
    if t < tp:
        bg(cr); ground(cr, 560, (0.80, 0.86, 0.70))
        for k in range(22):
            r, c = divmod(k, 11); p = prog(t, a + 0.1 + 0.05 * k, 0.3); hot = k == 19
            kid(cr, 200 + c * 152, 610 + r * 330, 1.15 * back_out(p) * (1.18 if hot and t > beat(i, "twentieth") else 1), girl=k % 2 == 1,
                dress=GOLDC if hot else [(0.42, 0.50, 0.62), (0.62, 0.44, 0.40), (0.46, 0.58, 0.46)][k % 3], t=t)
        p = prog(t, beat(i, "twentieth"), 0.35)
        if p > 0:
            text(cr, "No. 20", 200 + 8 * 152, 1050, 76, MAROON, alpha=p, outline=(1, 1, 1))
        tag(cr, "22 CHILDREN", 640, 180, 900, 170, prog(t, beat(i, "twenty-two"), 0.35), MAROON, (1, 1, 1), 120)
        tag(cr, "CLARKSVILLE, TN", 1450, 180, 640, 120, prog(t, beat(i, "Clarksville"), 0.35), (1, 1, 1), TEXT, 68)
    elif t < tw:
        bg(cr); ground(cr, 930)
        mother(cr, 420, 1010, 1.75, t, pose="hold")
        little_wilma(cr, 800, 1020, 1.75, t, glow=0.5 + 0.5 * math.sin(t * 6))
        tag(cr, "POLIO", 1400, 400, 620, 200, prog(t, beat(i, "polio"), 0.35), RED, (1, 1, 1), 150)
        tag(cr, "LEFT LEG WEAKENED", 1400, 620, 760, 130, prog(t, beat(i, "weakened"), 0.35), (1, 1, 1), TEXT, 66)
    else:
        bg(cr, (0.72, 0.86, 0.95), (0.95, 0.93, 0.86))
        for k in range(6):
            xx = W + 150 - ((t * 330 + k * 400) % (W + 500))
            cr.rectangle(xx - 14, 560, 28, 180); cr.set_source_rgb(*WOOD_DK); cr.fill()
            cr.arc(xx, 520, 100, 0, 2 * math.pi); cr.set_source_rgb(0.42, 0.58, 0.36); cr.fill()
        cr.rectangle(0, 740, W, 340); cr.set_source_rgb(0.40, 0.40, 0.42); cr.fill()
        for k in range(9):
            xx = W + 100 - ((t * 700 + k * 260) % (W + 340)); cr.rectangle(xx, 985, 130, 14); cr.set_source_rgb(1, 1, 1); cr.fill()
        bus(cr, 900, 950, 1.75, t, riders=0, label="", moving=True)
        for wx, sk, r, bw in ((-330, MOM_SKIN, 28, False), (-230, WILMA_SKIN, 23, True)):  # back of a segregated bus
            cx, cy = 900 + wx * 1.75, 950 - 226 * 1.75
            cr.arc(cx, cy - 6, r * 1.95, 0, 2 * math.pi); cr.set_source_rgb(*HAIR_DK); cr.fill()
            cr.arc(cx, cy + 8, r * 1.55, 0, 2 * math.pi); cr.set_source_rgb(*sk); cr.fill()
            cr.save(); cr.translate(cx + 6, cy + 8); cr.scale(1.15, 1.15); eyes(cr, 0, t, sk); cr.restore()
            if bw:
                cr.arc(cx + 30, cy - 36, 13, 0, 2 * math.pi); cr.set_source_rgb(*RED); cr.fill()
        tag(cr, "WEEK AFTER WEEK", 960, 105, 1160, 150, prog(t, tw, 0.35), MAROON, (1, 1, 1), 112)
        tag(cr, "SEGREGATED BUS", 960, 262, 820, 110, prog(t, beat(i, "segregated"), 0.35), (1, 1, 1), RED, 74)
    sceneout(cr, t, a, b)


def s2(cr, t):  # spotted in high school by Ed Temple, TSU; trains with the Tigerbelles; bronze at sixteen
    i = 2; a, b = scene_bounds(i)
    tt = beat(i, "She began"); tm = beat(i, "At sixteen")
    if t < tt:
        bg(cr, (0.96, 0.90, 0.78), (0.90, 0.80, 0.62)); ground(cr, 860, (0.82, 0.62, 0.38))
        cr.rectangle(130, 230, 190, 140); cr.set_source_rgb(1, 1, 1); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
        cr.save(); cr.translate(225, 385); cr.scale(1, 0.3); cr.arc(0, 0, 62, 0, 2 * math.pi); cr.restore()
        cr.set_source_rgb(0.90, 0.40, 0.12); cr.set_line_width(12); cr.stroke()
        athlete(cr, 600, 1020, 1.65, t, top=MAROON, shorts=MAROON, pose="ball")
        pt = prog(t, beat(i, "Ed Temple") - 0.3, 0.45)
        temple(cr, 1370, 1020, 1.75 * back_out(pt), t, pose="rest", pose_to="point", pose_t=0)
        name_tag(cr, "COACH ED TEMPLE", "", 1410, 95, prog(t, beat(i, "Ed Temple"), 0.35), size=60)
        tsu_panel(cr, 690, 60, prog(t, beat(i, "Tennessee State"), 0.4), w=700)
    elif t < tm:
        track(cr, t, surf=DIRT, crowd=False, y0=560)
        temple(cr, 270, 1030, 1.25, t, pose="hold")
        for k in range(4):
            runner(cr, 640 + k * 330, 1010 - (k % 2) * 60, 1.12 * back_out(prog(t, tt + 0.1 * k, 0.4)), t, skin=BELLE_SKINS[k], ph=k * 0.9, word="TSU")
        tag(cr, "TIGERBELLES", 960, 230, 1200, 210, prog(t, beat(i, "the Tigerbelles"), 0.35), TSU_BLUE, (1, 1, 1), 160)
    else:
        track(cr, t)
        cr.rectangle(330, 900, 460, 180); cr.set_source_rgb(1, 1, 1); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
        text(cr, "3", 560, 1040, 130, BRONZE)
        athlete(cr, 560, 900, 1.45, t, top=USA_NAVY, word=None, medals=1, medal_col=BRONZE, pose="wave")
        tag(cr, "AGE 16", 1330, 200, 640, 180, prog(t, tm, 0.35), MAROON, (1, 1, 1), 136)
        gold_medal(cr, 1330, 680, 180, prog(t, beat(i, "bronze"), 0.4), t, label="1956", col=BRONZE)
    sceneout(cr, t, a, b)


def s3(cr, t):  # Bo; no athletic scholarships; campus jobs; coach's own station wagon
    i = 3; a, b = scene_bounds(i)
    tn = beat(i, "The Tigerbelles"); tj = beat(i, "They worked"); tc = beat(i, "And Coach")
    if t < tn:
        bg(cr)
        bo(cr, 960, 1050, 0.56, t, pose="think", talk=False, brow=0.6)
        pop_text(cr, "THE PART NOBODY TELLS YOU", W / 2, 140, 84, t, a + 0.1, color=MAROON, outline=(1, 1, 1))
    elif t < tj:
        track(cr, t, surf=DIRT, crowd=False, y0=640)
        belles(cr, 380, 1040, 385, 1.4, t, tn, word="TSU")
        tag(cr, "ATHLETIC SCHOLARSHIPS", 960, 150, 1420, 150, prog(t, beat(i, "no athletic"), 0.3), (1, 1, 1), TEXT, 100)
        stamp(cr, "ZERO", 960, 330, prog(t, beat(i, "scholarships"), 0.25), size=130)
    elif t < tc:
        bg(cr, (0.94, 0.92, 0.86), (0.88, 0.84, 0.76)); ground(cr, 860, (0.78, 0.66, 0.50))
        for k in range(4):
            cr.rectangle(180 + k * 420, 300, 260, 300); cr.set_source_rgb(0.74, 0.87, 0.95); cr.fill_preserve()
            cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
        swing = math.sin(t * 5) * 30
        for k, x in enumerate((420, 960, 1500)):
            athlete(cr, x + swing * (1 if k % 2 else -1), 1030, 1.6 * back_out(prog(t, tj + 0.12 * k, 0.4)), t, top=(1, 1, 1),
                    shorts=TSU_BLUE, skin=[WILMA_SKIN, BELLE_SKINS[1], BELLE_SKINS[2]][k], pose="broom", prop="broom", off=k)
        tag(cr, "CAMPUS JOBS", 960, 170, 960, 180, prog(t, beat(i, "campus"), 0.35), MAROON, (1, 1, 1), 128)
    else:
        bg(cr, (0.72, 0.86, 0.95), (0.95, 0.93, 0.86))
        for k in range(5):
            xx = W + 200 - ((t * 380 + k * 480) % (W + 520))
            cr.arc(xx, 760, 240, math.pi, 0); cr.set_source_rgb(0.56, 0.70, 0.44); cr.fill()
        cr.rectangle(0, 760, W, 320); cr.set_source_rgb(0.40, 0.40, 0.42); cr.fill()
        for k in range(9):
            xx = W + 100 - ((t * 800 + k * 260) % (W + 340)); cr.rectangle(xx, 1020, 130, 14); cr.set_source_rgb(1, 1, 1); cr.fill()
        wagon(cr, 930 - 900 * (1 - ease(prog(t, tc, 0.7))), 980, 1.5, t)
        tag(cr, "COACH'S OWN CAR", 960, 190, 1180, 170, prog(t, beat(i, "his own"), 0.35), MAROON, (1, 1, 1), 116)
    sceneout(cr, t, a, b)


def s4(cr, t):  # Rome: 100, 200, relay all Tigerbelles; shaky handoff; runs the leader down; three golds
    i = 4; a, b = scene_bounds(i)
    t1 = beat(i, "Wilma won"); t2 = beat(i, "Then the two"); tr = beat(i, "In the relay"); th = beat(i, "A shaky"); tw = beat(i, "but Wilma"); tg = beat(i, "Three gold")
    if t < t1:
        bg(cr, (0.98, 0.80, 0.56), (0.98, 0.92, 0.80)); ground(cr, 900, (0.84, 0.74, 0.56))
        colosseum(cr, 1220, 900, 1.35)
        athlete(cr, 380, 1040, 1.5, t, top=USA_NAVY, word="USA")
        tag(cr, "ROME 1960", 960, 190, 1000, 210, prog(t, beat(i, "Rome") - 0.1, 0.3), MAROON, GOLDC, 160)
    elif t < tr:
        track(cr, t, scroll=1700)
        for k in range(2):
            runner(cr, 330 - 90 * k, 900 + k * 150, 1.15, t, top=[(0.90, 0.90, 0.90), (0.35, 0.55, 0.40)][k], skin=WHITE_SKINS[k], ph=1 + k)
        runner(cr, 800, 1010, 1.55, t, top=USA_NAVY, word="USA")
        gold_medal(cr, 1290, 300, 130, prog(t, beat(i, "one hundred"), 0.35), t, label="100M")
        gold_medal(cr, 1620, 300, 130, prog(t, beat(i, "two hundred"), 0.35), t, label="200M")
    elif t < th:
        track(cr, t)
        belles(cr, 380, 1050, 385, 1.4, t, tr, top=USA_NAVY, word="USA")
        tag(cr, "ALL FOUR: TIGERBELLES", 960, 200, 1460, 170, prog(t, beat(i, "all four"), 0.35), TSU_BLUE, (1, 1, 1), 110)
    elif t < tg:
        track(cr, t, scroll=1900)
        lead = ease(prog(t, tw + 0.2, max(0.8, tg - tw - 0.7)))
        xw = 560 + 760 * lead; xg = 1230 - 420 * lead
        runner(cr, xg, 850, 1.2, t, top=(0.92, 0.92, 0.92), shorts=(0.15, 0.15, 0.15), skin=WHITE_SKINS[0], baton=True, ph=1.4)
        if t < tw:
            runner(cr, xw - 330, 1030, 1.35, t, top=USA_NAVY, skin=BELLE_SKINS[1], baton=True, reach=True, ph=0.6)
            tag(cr, "SHAKY HANDOFF", 700, 180, 980, 170, prog(t, beat(i, "shaky"), 0.3), RED, (1, 1, 1), 112)
        else:
            tag(cr, "SHE CATCHES HER", 960, 180, 1160, 170, prog(t, beat(i, "ran the"), 0.3), GOLDC, INK, 118)
        runner(cr, xw, 1030, 1.45, t, top=USA_NAVY, word="USA", baton=t >= tw)
    else:
        track(cr, t)
        athlete(cr, 480, 1050, 1.75, t, top=USA_NAVY, medals=3, pose="up")
        for k, l in enumerate(("100M", "200M", "RELAY")):
            gold_medal(cr, 980 + k * 325, 650, 145, prog(t, tg + 0.15 * k, 0.35), t, label=l)
        tag(cr, "3 GOLD MEDALS", 1300, 240, 980, 180, prog(t, tg, 0.35), MAROON, GOLDC, 122)
    sceneout(cr, t, a, b)


def s5(cr, t):  # Clarksville parade; refuses a segregated one; first integrated events in town
    i = 5; a, b = scene_bounds(i)
    tr = beat(i, "Wilma refused"); ts = beat(i, "So the parade")
    if t < tr:
        shops(cr); bunting(cr, 30)
        athlete(cr, 420, 1050, 1.5, t, top=USA_NAVY, medals=3)
        tag(cr, "CLARKSVILLE, TENNESSEE", 1130, 260, 1260, 150, prog(t, beat(i, "Clarksville"), 0.35), MAROON, GOLDC, 92)
        tag(cr, "PARADE FOR WILMA", 1180, 640, 1040, 160, prog(t, beat(i, "planned"), 0.35), (1, 1, 1), TEXT, 100)
    elif t < ts:
        bg(cr); ground(cr, 930)
        athlete(cr, 480, 1040, 1.95, t, top=USA_NAVY, medals=3, pose="stop")
        tag(cr, "SEGREGATED PARADE", 1310, 380, 920, 160, prog(t, tr, 0.35), (1, 1, 1), TEXT, 82)
        stamp(cr, "NO", 1310, 690, prog(t, beat(i, "segregated"), 0.25), size=240)
    else:
        shops(cr); bunting(cr, 30)
        townsfolk(cr, t, 850, 0.82, p0=ts)
        convertible(cr, 960 - 700 * (1 - ease(prog(t, ts, 1.3))), 1060, 1.1, t)
        tag(cr, "FIRST INTEGRATED EVENTS", 960, 210, 1420, 160, prog(t, beat(i, "first integrated"), 0.35), MAROON, GOLDC, 100)
        tag(cr, "IN TOWN HISTORY", 960, 350, 800, 110, prog(t, beat(i, "town's"), 0.3), (1, 1, 1), TEXT, 78)
        rnd = random.Random(3)
        for k in range(60):
            cr.rectangle((rnd.uniform(0, W) + math.sin(t * 2 + k) * 30) % W, (rnd.uniform(0, H) + t * 170) % H, 14, 9)
            cr.set_source_rgb(*[RED, GOLDC, USA_NAVY, (1, 1, 1)][k % 4]); cr.fill()
    sceneout(cr, t, a, b)


def s6(cr, t):  # degree 1963; CTA with Bo
    i = 6; a, b = scene_bounds(i)
    tq = beat(i, "Which")
    if t < tq:
        bg(cr, (0.86, 0.92, 0.98), (0.96, 0.95, 0.90)); ground(cr, 900, GRASS)
        building(cr, 1430, 900, 620, 380, (0.76, 0.46, 0.36), cols=5)
        woman(cr, 520, 1040, 1.75, t, dress=TSU_BLUE, skin=WILMA_SKIN, hair=HAIR_DK, pose="hold")
        grad_cap(cr, 520, head_y(1040, 1.75, t) + 8, 1.75)
        diploma(cr, 1040, 620, 0.85, prog(t, beat(i, "degree"), 0.4))
        tag(cr, "CLASS OF 1963", 1290, 200, 960, 180, prog(t, beat(i, "nineteen sixty-three"), 0.35), TSU_BLUE, (1, 1, 1), 122)
    else:
        bg(cr)
        bo(cr, 420, 1020, 0.6, t, pose="point", pose_to="wave", pose_t=prog(t, tq + 1.2, 0.5), talk=False)
        text(cr, "Which Tennessee", 1220, 380, 104, TEXT, alpha=prog(t, tq, 0.4))
        text(cr, "State legend", 1220, 510, 104, TSU_BLUE, alpha=prog(t, tq, 0.4))
        text(cr, "is next?", 1220, 640, 104, TEXT, alpha=prog(t, tq, 0.4))
        pop_text(cr, "Tell us below", 1220, 790, 66, t, tq + 0.8, color=MAROON)
        sceneout(cr, t, a, 1e9)
        return
    sceneout(cr, t, a, b)


def thumb_hero(cr, x, y, r):
    """Hero object: one gold medal."""
    gold_medal(cr, x, y + r * 0.2, r * 0.78, 1.0, 0.0, label="1960")


SCENES = [s0, s1, s2, s3, s4, s5, s6]
