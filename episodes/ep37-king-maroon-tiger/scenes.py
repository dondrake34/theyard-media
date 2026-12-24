"""Ep37 scenes: King's 1947 Maroon Tiger essay, "The Purpose of Education" (Morehouse)."""
from lib import *

NAVY = (0.16, 0.20, 0.34)
GRAY = (0.80, 0.80, 0.80)
SKIN_LT = (0.93, 0.80, 0.68)
RED = (0.78, 0.14, 0.14)
PAPER = (0.98, 0.95, 0.86)
HAIR_DK = (0.10, 0.08, 0.07)
WOOD2 = (0.50, 0.33, 0.20)
CHALK = (0.16, 0.30, 0.24)
CHALK_TX = (0.95, 0.95, 0.90)
BRICK = (0.66, 0.30, 0.24)
GRASS = (0.52, 0.68, 0.40)
FISK_BLUE = (0.18, 0.30, 0.58)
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


def grad_cap(cr, x, hy, s):
    cr.save(); cr.translate(x, hy); cr.scale(s, s)
    cr.move_to(-72, -56); cr.line_to(0, -84); cr.line_to(72, -56); cr.line_to(0, -30); cr.close_path()
    cr.set_source_rgb(*BLACK); cr.fill()
    cr.move_to(56, -54); cr.line_to(64, -12); cr.set_source_rgb(*GOLDC); cr.set_line_width(4); cr.stroke()
    cr.restore()


def head_y(y, s, t):
    return y + (-385 + math.sin(t * 2.0) * 2) * s


def glasses(cr, x, hy, s):
    cr.save(); cr.translate(x, hy); cr.scale(s, s)
    cr.set_source_rgb(*INK); cr.set_line_width(4)
    for dx in (-16, 16):
        cr.arc(dx, -4, 13, 0, 2 * math.pi); cr.stroke()
    cr.move_to(-3, -4); cr.line_to(3, -4); cr.stroke()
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


def chalkboard(cr, x, y, w, h, p=1.0):
    if p <= 0:
        return
    panel(cr, x - 14, y - 14, w + 28, h + 28, WOOD2, r=12, lw=5, alpha=p)
    panel(cr, x, y, w, h, CHALK, r=6, lw=3, alpha=p)


def classroom(cr):
    bg(cr, (0.93, 0.92, 0.88), (0.87, 0.85, 0.80))
    cr.rectangle(0, 880, W, 200); cr.set_source_rgb(0.62, 0.48, 0.34); cr.fill()
    cr.move_to(0, 880); cr.line_to(W, 880); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()


def campus(cr, cx, gy, s=1.0, label=True, dusk=0.0):
    """Brick college hall with columns and a clock tower (generic, no real building or seal)."""
    cr.save(); cr.translate(cx, gy); cr.scale(s, s)
    brick = (0.66 - 0.25 * dusk, 0.30 - 0.12 * dusk, 0.24 - 0.08 * dusk)
    cr.rectangle(-330, -330, 660, 330); cr.set_source_rgb(*brick); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    cr.rectangle(-60, -470, 120, 140); cr.set_source_rgb(*brick); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    cr.move_to(-75, -470); cr.line_to(0, -560); cr.line_to(75, -470); cr.close_path()
    cr.set_source_rgb(0.30, 0.32, 0.30); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    cr.arc(0, -410, 34, 0, 2 * math.pi); cr.set_source_rgb(0.98, 0.95, 0.86); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    cr.move_to(0, -410); cr.line_to(0, -432); cr.move_to(0, -410); cr.line_to(14, -404); cr.stroke()
    win = (0.98 - 0.0 * dusk, 0.88, 0.60 - 0.1 * dusk)
    for r in range(2):
        for c in range(6):
            if 2 <= c <= 3 and r == 1:
                continue
            wx = -290 + c * 104; wy = -290 + r * 130
            cr.rectangle(wx, wy, 60, 80); cr.set_source_rgb(*win); cr.fill_preserve()
            cr.set_source_rgb(*INK); cr.set_line_width(3); cr.stroke()
    # portico + door
    cr.move_to(-120, -170); cr.line_to(0, -230); cr.line_to(120, -170); cr.close_path()
    cr.set_source_rgb(0.95, 0.93, 0.88); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    for k in range(4):
        cr.rectangle(-105 + k * 64, -170, 18, 170); cr.set_source_rgb(0.95, 0.93, 0.88); cr.fill_preserve()
        cr.set_source_rgb(*INK); cr.stroke()
    cr.rectangle(-30, -110, 60, 110); cr.set_source_rgb(*BROWN); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    cr.restore()
    if label:
        text(cr, "MOREHOUSE COLLEGE", cx, gy + 60 * s + 10, 40 * s + 6, MAROON)


def tree(cr, x, y, s=1.0):
    cr.rectangle(x - 14 * s, y - 160 * s, 28 * s, 160 * s); cr.set_source_rgb(*BROWN); cr.fill()
    for dx, dy, r in ((0, -230, 90), (-70, -180, 70), (70, -180, 70)):
        cr.arc(x + dx * s, y + dy * s, r * s, 0, 2 * math.pi)
    cr.set_source_rgb(*GREEN); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()


KING_SKIN = (0.34, 0.23, 0.16)
NEWS = (0.94, 0.91, 0.83)
GREEN_OK = (0.15, 0.50, 0.25)
NIGHT = (0.09, 0.12, 0.24)


def king(cr, x, y, s=1.0, t=0.0, pose="rest", pose_to=None, pose_t=0.0, cap=False, prop=None, walking=False):
    """Young Martin Luther King Jr.: stylized student, navy suit, maroon tie (no mouth)."""
    man(cr, x, y, s, t, suit=(0.18, 0.24, 0.42), tie=MAROON, skin=KING_SKIN, hair=HAIR_DK, pose=pose, pose_to=pose_to,
        pose_t=pose_t, prop=prop, walking=walking)
    if cap:
        grad_cap(cr, x, head_y(y, s, t), s)


def talmadge(cr, x, y, s=1.0, t=0.0, pose="rest"):
    """Eugene Talmadge: stylized man, round glasses, dark hair, red tie (no mouth)."""
    man(cr, x, y, s, t, suit=(0.36, 0.34, 0.32), tie=RED, skin=SKIN_LT, hair=HAIR_DK, pose=pose)
    glasses(cr, x, head_y(y, s, t), s)


def pen(cr, x, y, s=1.0, rot=0.6):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    cr.move_to(0, 0); cr.line_to(-14, -42); cr.line_to(14, -42); cr.close_path()
    cr.set_source_rgb(*GOLDC); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    rounded_rect(cr, -17, -230, 34, 190, 14); cr.set_source_rgb(*MAROON); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    cr.rectangle(-17, -140, 34, 12); cr.set_source_rgb(*GOLDC); cr.fill()
    cr.restore()


def desk_king(cr, x, y, s, t, writing=True):
    """King seated behind a desk with a lamp, writing on a sheet."""
    king(cr, x, y + 60 * s, s, t, pose="write" if writing else "rest")
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    rounded_rect(cr, -330, -150, 660, 40, 8); cr.set_source_rgb(*WOOD2); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    cr.rectangle(-300, -110, 600, 170); cr.set_source_rgb(*[c * 0.85 for c in WOOD2]); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.stroke()
    # paper on the desk, seen as a leaning sheet
    cr.move_to(-30, -152); cr.line_to(100, -152); cr.line_to(84, -192); cr.line_to(-14, -192); cr.close_path()
    cr.set_source_rgb(1, 1, 1); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    # books
    for k, c in enumerate((MAROON, NAVY, GREEN_OK)):
        cr.rectangle(-300 + k * 6, -176 - k * 26, 150 - k * 10, 26); cr.set_source_rgb(*c); cr.fill_preserve()
        cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    # lamp
    cr.move_to(250, -152); cr.line_to(250, -290); cr.set_source_rgb(*INK); cr.set_line_width(10); cr.stroke()
    cr.move_to(190, -270); cr.line_to(220, -350); cr.line_to(280, -350); cr.line_to(310, -270); cr.close_path()
    cr.set_source_rgb(*GOLDC); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    cr.restore()
    wob = math.sin(t * 9) * 8 if writing else 0
    pen(cr, x + (28 + wob) * s, y - 172 * s, 0.55 * s, rot=0.45)


MAN_POSES["write"] = (((-75, -250), (-20, -222)), ((85, -250), (34, -232)))


def room(cr, night=True):
    if night:
        bg(cr, NIGHT, (0.24, 0.24, 0.38))
        cr.rectangle(0, 900, W, 180); cr.set_source_rgb(0.28, 0.20, 0.18); cr.fill()
    else:
        bg(cr, (0.95, 0.91, 0.83), (0.90, 0.84, 0.74))
        cr.rectangle(0, 900, W, 180); cr.set_source_rgb(0.62, 0.48, 0.34); cr.fill()
    cr.move_to(0, 900); cr.line_to(W, 900); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()


def glow(cr, x, y, r):
    g = cairo.RadialGradient(x, y, 10, x, y, r)
    g.add_color_stop_rgba(0, 1, 0.88, 0.5, 0.45); g.add_color_stop_rgba(1, 1, 0.88, 0.5, 0)
    cr.set_source(g); cr.arc(x, y, r, 0, 2 * math.pi); cr.fill()


def newspaper(cr, x, y, w, h, name, lines, p=1.0, rot=-0.03, by=None, name_size=70, head_size=72):
    """Generic newspaper page centred at x, y (plain type, no real masthead art)."""
    if p <= 0:
        return
    k = back_out(p)
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(k, k)
    cr.rectangle(-w / 2 + 14, -h / 2 + 16, w, h); cr.set_source_rgba(0, 0, 0, 0.18); cr.fill()
    cr.rectangle(-w / 2, -h / 2, w, h); cr.set_source_rgb(*NEWS); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    text(cr, name, 0, -h / 2 + name_size * 1.2, name_size, MAROON)
    yy = -h / 2 + name_size * 1.6
    for dy in (0, 9):
        cr.move_to(-w / 2 + 34, yy + dy); cr.line_to(w / 2 - 34, yy + dy); cr.set_source_rgb(*INK); cr.set_line_width(3); cr.stroke()
    yy += head_size * 1.25
    for ln in lines:
        text(cr, ln, 0, yy, head_size, TEXT); yy += head_size * 1.12
    if by:
        text(cr, by, 0, yy - head_size * 0.25, 36, MAROON); yy += 30
    yy -= head_size * 0.35
    cr.set_source_rgba(*INK, 0.35); cr.set_line_width(6)
    cw = (w - 100) / 3
    while yy < h / 2 - 30:
        for c in range(3):
            x0 = -w / 2 + 34 + c * (cw + 16)
            cr.move_to(x0, yy); cr.line_to(x0 + cw * (1 if int(yy + c * 7) % 5 else 0.7), yy); cr.stroke()
        yy += 24
    cr.restore()


def honor_key(cr, x, y, s, p):
    """Generic gold honor-society watch key (no letters)."""
    if p <= 0:
        return
    k = back_out(p) * s
    cr.save(); cr.translate(x, y); cr.scale(k, k)
    cr.arc(0, -92, 24, 0, 2 * math.pi); cr.set_source_rgb(*GOLD_DK); cr.set_line_width(12); cr.stroke()
    rounded_rect(cr, -58, -66, 116, 132, 14); cr.set_source_rgb(*GOLDC); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    cr.rectangle(-9, 66, 18, 62); cr.set_source_rgb(*GOLDC); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    for j in range(5):  # a small star
        a0 = -math.pi / 2 + j * 4 * math.pi / 5
        (cr.move_to if j == 0 else cr.line_to)(math.cos(a0) * 36, math.sin(a0) * 36)
    cr.close_path(); cr.set_source_rgb(*MAROON); cr.fill()
    cr.restore()


def yard_bg(cr):
    bg(cr, (0.80, 0.89, 0.98), (0.96, 0.94, 0.86))
    cr.rectangle(0, 880, W, 200); cr.set_source_rgb(*GRASS); cr.fill()
    cr.move_to(0, 880); cr.line_to(W, 880); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()


def chip(cr, s, x, y, p, col=MAROON, tcol=GOLDC, size=64):
    if p <= 0:
        return
    cr.save(); cr.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); cr.set_font_size(size)
    w = cr.text_extents(s).x_advance + 70; k = back_out(p)
    cr.translate(x, y); cr.scale(k, k)
    panel(cr, -w / 2, -size * 0.85, w, size * 1.6, col, r=22, alpha=min(1, p * 2))
    text(cr, s, 0, size * 0.32, size, tcol, alpha=min(1, p * 2)); cr.restore()


# ================= SCENES
def s0(cr, t):  # hook: a college kid with a pen; the thing he wrote for his student paper is still quoted
    i = 0; a, b = scene_bounds(i)
    tn = beat(i, "And one")
    if t < tn:
        room(cr); glow(cr, 1250, 640, 420)
        desk_king(cr, 960, 1010, 1.25, t)
        pop_text(cr, "BEFORE THE SPEECHES", 960, 170, 118, t, a + 0.05, color=GOLDC, outline=INK)
        pop_text(cr, "Martin Luther King Jr.", 960, 290, 76, t, beat(i, "Martin"), color=(1, 1, 1), outline=INK)
        pop_text(cr, "A COLLEGE KID", 330, 560, 60, t, beat(i, "a college"), color=(1, 1, 1), outline=INK)
        pop_text(cr, "WITH A PEN", 330, 640, 60, t, beat(i, "a pen"), color=GOLDC, outline=INK)
    else:
        room(cr, False)
        king(cr, 420, 1050, 1.35, t, pose="point")
        newspaper(cr, 1230, 560, 880, 760, "STUDENT PAPER", ["WHAT DID", "HE WRITE?"], prog(t, tn, 0.4), name_size=66, head_size=100)
        stamp(cr, "STILL QUOTED TODAY", 1230, 790, prog(t, beat(i, "still"), 0.4), size=76)
    sceneout(cr, t, a, b)


def s1(cr, t):  # 1946, 17, Morehouse; letter to the Atlanta Constitution
    i = 1; a, b = scene_bounds(i)
    ts = beat(i, "After a"); tk = beat(i, "Black people")
    if t < ts:
        yard_bg(cr)
        campus(cr, 1270, 880, 1.05, label=False)
        tree(cr, 1800, 890, 0.9)
        king(cr, 470, 1050, 1.35, t)
        pop_text(cr, "1946", 470, 200, 160, t, a + 0.2, color=MAROON, outline=(1, 1, 1))
        pop_text(cr, "AGE 17", 470, 320, 84, t, beat(i, "seventeen"), color=TEXT, outline=(1, 1, 1))
        chip(cr, "MOREHOUSE COLLEGE", 1270, 170, prog(t, beat(i, "Morehouse"), 0.4))
        chip(cr, "HBCU · ATLANTA", 1270, 970, prog(t, beat(i, "H. B. C. U."), 0.4), size=54)
    elif t < tk:
        room(cr); glow(cr, 1260, 640, 420)
        desk_king(cr, 960, 1010, 1.25, t)
        pop_text(cr, "AFTER RACIST MURDERS IN GEORGIA", 960, 170, 80, t, ts + 0.1, color=(1, 1, 1), outline=INK)
        pop_text(cr, "HE WRITES A LETTER", 960, 290, 92, t, beat(i, "he writes"), color=GOLDC, outline=INK)
    else:
        room(cr, False)
        king(cr, 380, 1050, 1.35, t, pose="open")
        newspaper(cr, 1210, 560, 980, 780, "ATLANTA CONSTITUTION", ["Kick Up", "Dust"],
                  prog(t, tk, 0.4), name_size=64, head_size=120, by="letter to the editor, August 1946")
        pop_text(cr, "BASIC RIGHTS", 395, 230, 72, t, beat(i, "the basic"), color=MAROON, outline=(1, 1, 1))
        pop_text(cr, "FOR BLACK CITIZENS", 395, 320, 50, t, beat(i, "of American"), color=TEXT, outline=(1, 1, 1))
        stamp(cr, "PRINTED!", 1240, 860, prog(t, beat(i, "The paper"), 0.4), col=GREEN_OK, size=100)
    sceneout(cr, t, a, b)


def s2(cr, t):  # early 1947: Maroon Tiger, The Purpose of Education
    i = 2; a, b = scene_bounds(i)
    tm = beat(i, "This time")
    if t < tm:
        room(cr); glow(cr, 1260, 640, 420)
        desk_king(cr, 960, 1010, 1.25, t)
        pop_text(cr, "EARLY 1947", 960, 190, 140, t, a + 0.2, color=GOLDC, outline=INK)
    else:
        yard_bg(cr)
        king(cr, 380, 1050, 1.35, t, pose="hold")
        tt = beat(i, "The Purpose")
        shown = t >= tt
        newspaper(cr, 1210, 550, 1000, 800, "THE MAROON TIGER", ["The Purpose", "of Education"] if shown else ["A new essay", "by a student"],
                  prog(t, tm, 0.4), name_size=84, head_size=112, by="by Martin Luther King Jr." if shown else None)
        pop_text(cr, "MOREHOUSE'S", 380, 170, 62, t, beat(i, "Morehouse's"), color=MAROON, outline=(1, 1, 1))
        pop_text(cr, "STUDENT PAPER", 380, 250, 62, t, beat(i, "student paper"), color=MAROON, outline=(1, 1, 1))
    sceneout(cr, t, a, b)


def s3(cr, t):  # What is school for?
    i = 3; a, b = scene_bounds(i)
    classroom(cr)
    chalkboard(cr, 700, 110, 1070, 680)
    king(cr, 380, 1050, 1.35, t, pose="point")
    pop_text(cr, "WHAT IS SCHOOL FOR?", 1235, 230, 82, t, beat(i, "What is"), color=GOLDC)
    for s, ph, y in (("Getting ahead", "Getting ahead", 390), ("Learning to think", "Learning to", 510)):
        p = prog(t, beat(i, ph), 0.35)
        if p > 0:
            text(cr, s, 900, y, 76, CHALK_TX, align="left", alpha=p)
        q = prog(t, beat(i, "that matters"), 0.3)
        if q > 0:
            cr.move_to(800, y - 28); cr.line_to(800 + 24 * min(1, q * 2), y - 4)
            if q > 0.5:
                cr.line_to(824 + 44 * (q - 0.5) * 2, y - 4 - 58 * (q - 0.5) * 2)
            cr.set_source_rgb(*GOLDC); cr.set_line_width(13); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    stamp(cr, "NOT ENOUGH", 1260, 700, prog(t, beat(i, "not enough"), 0.35), col=(1.0, 0.55, 0.45), size=104, rot=-0.05)
    sceneout(cr, t, a, b)


def s4(cr, t):  # Bo; then Talmadge as the example
    i = 4; a, b = scene_bounds(i)
    te = beat(i, "His example"); ty = beat(i, "Yet he")
    if t < te:
        bg(cr)
        bo(cr, 960, 1050, 0.56, t, pose="think", talk=False, brow=0.6)
        pop_text(cr, "THE PART NOBODY TELLS YOU", W / 2, 140, 84, t, a + 0.15, color=MAROON, outline=(1, 1, 1))
    else:
        bg(cr); ground(cr, 900)
        q = back_out(prog(t, te, 0.45))
        talmadge(cr, 960, 1050, 1.3 * max(0.01, q), t)
        king(cr, 300, 1050, 1.1, t, pose="point")
        if t < beat(i, "Martin says"):
            name_tag(cr, "Eugene Talmadge", "former Georgia governor", 960, 180, prog(t, te + 0.4, 0.4), size=66)
        elif t < ty:
            pop_text(cr, "A SHARP MIND", 960, 230, 120, t, beat(i, "one of the"), color=MAROON, outline=(1, 1, 1))
        else:
            pop_text(cr, "CALLED BLACK PEOPLE INFERIOR", 960, 170, 88, t, ty + 0.1, color=RED, outline=(1, 1, 1))
            pop_text(cr, "SMART WASN'T ENOUGH", 960, 290, 72, t, beat(i, "Black people"), color=TEXT, outline=(1, 1, 1))
        pk = prog(t, beat(i, "an honor"), 0.4)
        honor_key(cr, 1500, 620, 1.5, pk)
        pop_text(cr, "HONOR SOCIETY KEY", 1500, 880, 48, t, beat(i, "an honor") + 0.1, color=MAROON, outline=(1, 1, 1))
    sceneout(cr, t, a, b)


def s5(cr, t):  # the line
    i = 5; a, b = scene_bounds(i)
    ti = beat(i, "Intelligence")
    if t < ti:
        room(cr); glow(cr, 1260, 640, 420)
        desk_king(cr, 960, 1010, 1.25, t)
        pop_text(cr, "THE LINE PEOPLE REPEAT", 960, 190, 100, t, a + 0.3, color=GOLDC, outline=INK)
    else:
        bg(cr, MAROON, MAROON_DK)
        glow(cr, 960, 900, 700)
        king(cr, 960, 1060, 1.15, t, pose="open")
        pop_text(cr, "INTELLIGENCE", 520, 230, 98, t, ti, color=(1, 1, 1))
        pop_text(cr, "+", 985, 240, 150, t, beat(i, "plus"), color=GOLDC)
        pop_text(cr, "CHARACTER", 1390, 230, 98, t, beat(i, "character"), color=(1, 1, 1))
        pop_text(cr, "THE GOAL OF TRUE EDUCATION", 960, 430, 84, t, beat(i, "the goal"), color=GOLDC)
    sceneout(cr, t, a, b)


def s6(cr, t):  # graduates 1948 at 19; the Yard heard him first; CTA
    i = 6; a, b = scene_bounds(i)
    tq = beat(i, "So what")
    if t < tq:
        yard_bg(cr)
        campus(cr, 1270, 880, 1.05, label=False)
        tree(cr, 1800, 890, 0.9)
        king(cr, 480, 1050, 1.35, t, pose="hold", cap=True)
        diploma(cr, 480 + 189, 1050 - 330 * 1.35 - 20, 0.9, prog(t, beat(i, "graduated"), 0.4))
        pop_text(cr, "1948 · AGE 19", 480, 200, 100, t, beat(i, "nineteen"), color=MAROON, outline=(1, 1, 1))
        chip(cr, "MOREHOUSE GRADUATE", 1270, 160, prog(t, beat(i, "graduated"), 0.4), size=60)
        pop_text(cr, "THE YARD HEARD HIM FIRST", 1200, 1000, 78, t, beat(i, "The Yard"), color=(1, 1, 1), outline=INK)
    else:
        bg(cr)
        bo(cr, 420, 1020, 0.6, t, pose="point", pose_to="wave", pose_t=prog(t, tq + 1.2, 0.5), talk=False)
        king(cr, 1660, 1050, 0.95, t)
        pop_text(cr, "WHAT IS SCHOOL", 1230, 260, 104, t, tq, color=MAROON, outline=(1, 1, 1))
        pop_text(cr, "REALLY FOR?", 1230, 390, 104, t, beat(i, "school"), color=MAROON, outline=(1, 1, 1))
        pop_text(cr, "Tell us in the comments", 1230, 570, 56, t, tq + 0.9)
    sceneout(cr, t, a, 1e9)


def thumb_hero(cr, x, y, r):
    """Hero object: a student newspaper with a pen across it, in a glowing circle."""
    cr.arc(x, y, r, 0, 2 * math.pi); cr.set_source_rgb(*MAROON_DK); cr.fill_preserve()
    cr.set_source_rgb(*GOLDC); cr.set_line_width(r * 0.06); cr.stroke()
    k = r / 262.0
    cr.save(); cr.translate(x, y); cr.scale(k, k)
    newspaper(cr, 0, 0, 330, 370, "TIGER", ["1947"], 1.0, rot=-0.08, name_size=62, head_size=96)
    pen(cr, 40, 120, 1.0, rot=0.6)
    cr.restore()


SCENES = [s0, s1, s2, s3, s4, s5, s6]
