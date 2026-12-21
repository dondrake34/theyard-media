"""Ep34 scenes: Ella Sheppard, pianist of the Fisk Jubilee Singers. One function per narration paragraph.
Helpers (man, woman, singers, palace, jubilee_hall ...) reused from ep04."""
from lib import *

NAVY = (0.16, 0.20, 0.34)
CHAR = (0.25, 0.25, 0.28)
GRAY = (0.80, 0.80, 0.80)
SKIN_LT = (0.93, 0.80, 0.68)
RED = (0.78, 0.14, 0.14)
PAPER = (0.98, 0.95, 0.86)
WOOD = (0.62, 0.48, 0.32)
WOOD_DK = (0.42, 0.31, 0.20)
FISK_BLUE = (0.18, 0.30, 0.58)   # school colour (blue and gold); no logos or seals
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


def singers(cr, cx, y, s, t, pose="rest", pose_to=None, pose_t=0.0, walking=False, appear=None, gap=150, skip_first=False):
    """The nine original singers: five women and four men, alternating. The first (leftmost) woman is Ella."""
    order = ["w", "m", "w", "m", "w", "m", "w", "m", "w"]
    x0 = cx - gap * s * 4
    wi = mi = 0
    for k, kind in enumerate(order):
        q = 1.0 if appear is None else prog(t, appear + k * 0.09, 0.35)
        if q <= 0 or (skip_first and k == 0):
            if kind == "w":
                wi += 1
            else:
                mi += 1
            continue
        x = x0 + k * gap * s
        yy = y - (0 if k % 2 == 0 else 0)
        sc = s * (0.92 if kind == "w" else 0.86) * back_out(q)
        if kind == "w":
            woman(cr, x, yy, sc, t + k * 0.37, dress=(ELLA_DRESS if wi == 0 else DRESSES[wi % 5]), pose=pose, pose_to=pose_to, pose_t=pose_t,
                  walking=walking)
            wi += 1
        else:
            man(cr, x, yy, sc, t + k * 0.37, suit=COATS[mi % 4], tie=(0.9, 0.9, 0.9), pose=pose, pose_to=pose_to,
                pose_t=pose_t, walking=walking)
            mi += 1


def note(cr, x, y, s=1.0, col=GOLDC, alpha=1.0, double=False):
    if alpha <= 0:
        return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.save(); cr.translate(0, 0); cr.rotate(-0.4); cr.scale(1.3, 1); cr.arc(0, 0, 14, 0, 2 * math.pi); cr.restore()
    cr.set_source_rgba(*col, alpha); cr.fill_preserve(); cr.set_source_rgba(*INK, alpha); cr.set_line_width(3); cr.stroke()
    cr.move_to(16, -4); cr.line_to(16, -70)
    if double:
        cr.line_to(62, -82); cr.line_to(62, -16)
        cr.stroke()
        cr.save(); cr.translate(46, -12); cr.rotate(-0.4); cr.scale(1.3, 1); cr.arc(0, 0, 14, 0, 2 * math.pi); cr.restore()
        cr.set_source_rgba(*col, alpha); cr.fill_preserve(); cr.set_source_rgba(*INK, alpha); cr.stroke()
    else:
        cr.curve_to(30, -50, 44, -48, 40, -24); cr.set_line_width(5); cr.stroke()
    cr.restore()


def notes_rise(cr, x, y, t, start, n=6, spread=700, s=1.0):
    if t < start:
        return
    for k in range(n):
        ph = ((t - start) * 0.45 + k / n) % 1.0
        nx = x - spread / 2 + (k * 137) % spread + math.sin(t * 2 + k) * 20
        ny = y - ph * 380
        a = clamp((t - start) / 0.5) * math.sin(math.pi * ph)
        note(cr, nx, ny, s * (0.9 + 0.3 * (k % 2)), alpha=a, double=k % 3 == 0)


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


def barracks(cr, cx, gy, s=1.0, t=0.0):
    """Long, worn wooden army barracks with crooked boards and a sagging roof."""
    cr.save(); cr.translate(cx, gy); cr.scale(s, s)
    cr.rectangle(-420, -230, 840, 230); cr.set_source_rgb(*WOOD); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    for k in range(-400, 420, 42):
        cr.move_to(k, -230); cr.line_to(k + (3 if k % 84 else -4), 0)
    cr.set_source_rgba(*WOOD_DK, 0.8); cr.set_line_width(3); cr.stroke()
    cr.move_to(-450, -225); cr.curve_to(-150, -300, 120, -275, 450, -228); cr.line_to(420, -230); cr.line_to(-420, -230)
    cr.close_path(); cr.set_source_rgb(*WOOD_DK); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    for k, wx in enumerate((-320, -160, 160, 320)):
        cr.save(); cr.translate(wx, -130); cr.rotate((-1) ** k * 0.05)
        cr.rectangle(-40, -40, 80, 70); cr.set_source_rgb(0.30, 0.26, 0.22); cr.fill_preserve()
        cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
        cr.move_to(-40, -5); cr.line_to(40, -5); cr.move_to(0, -40); cr.line_to(0, 30); cr.stroke()
        cr.restore()
    cr.save(); cr.translate(0, -100); cr.rotate(0.03)
    cr.rectangle(-45, 0, 90, 100); cr.set_source_rgb(*WOOD_DK); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    cr.restore()
    for (px, py, rot) in ((-260, -60, 0.4), (250, -190, -0.3)):  # loose boards
        cr.save(); cr.translate(px, py); cr.rotate(rot); cr.rectangle(-60, -9, 120, 18)
        cr.set_source_rgb(0.72, 0.58, 0.40); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(3); cr.stroke()
        cr.restore()
    cr.restore()


def money_bag(cr, x, y, s=1.0, label="$", col=(0.20, 0.45, 0.20)):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.move_to(-30, -110); cr.line_to(30, -110); cr.line_to(18, -80); cr.line_to(-18, -80); cr.close_path()
    cr.set_source_rgb(0.72, 0.58, 0.38); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    cr.arc(0, -20, 70, 0, 2 * math.pi); cr.set_source_rgb(0.80, 0.66, 0.44); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.stroke()
    text(cr, label, 0, 6, 70, col)
    cr.restore()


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


def calendar(cr, x, y, s, l1, l2, l3=None, alpha=1.0):
    if alpha <= 0:
        return
    cr.save(); cr.push_group(); cr.translate(x, y); cr.scale(s, s)
    panel(cr, -170, -190, 340, 380, (1, 1, 1), r=24)
    rounded_rect(cr, -170, -190, 340, 110, 24); cr.set_source_rgb(*MAROON); cr.fill()
    cr.rectangle(-170, -110, 340, 30); cr.fill()
    for dx in (-90, 90):
        cr.rectangle(dx - 10, -215, 20, 55); cr.set_source_rgb(*INK); cr.fill()
    text(cr, l1, 0, -112, 58, GOLDC)
    text(cr, l2, 0, 60, 170, TEXT)
    if l3:
        text(cr, l3, 0, 150, 56, MAROON)
    cr.pop_group_to_source(); cr.paint_with_alpha(alpha); cr.restore()


def chairs(cr, x0, y, n, filled, t):
    """Rows of concert chairs; `filled` = indexes with a listener."""
    for k in range(n):
        r, c = divmod(k, 8)
        cx = x0 + c * 130 + r * 40; cy = y + r * 90
        cr.rectangle(cx - 30, cy - 70, 60, 12); cr.rectangle(cx - 30, cy - 120, 10, 60)
        cr.set_source_rgb(*WOOD_DK); cr.fill()
        cr.move_to(cx - 26, cy - 58); cr.line_to(cx - 26, cy); cr.move_to(cx + 26, cy - 58); cr.line_to(cx + 26, cy)
        cr.set_line_width(6); cr.stroke()
        if k in filled:
            cr.arc(cx, cy - 150, 26, 0, 2 * math.pi); cr.set_source_rgb(*BROWN); cr.fill()
            rounded_rect(cr, cx - 28, cy - 125, 56, 60, 12); cr.set_source_rgb(*NAVY); cr.fill()


def white_house(cr, cx, gy, s=1.0):
    """Generic white columned mansion (stylized)."""
    cr.save(); cr.translate(cx, gy); cr.scale(s, s)
    cr.rectangle(-460, -300, 920, 300); cr.set_source_rgb(0.97, 0.97, 0.96); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    cr.move_to(-190, -330); cr.line_to(0, -430); cr.line_to(190, -330); cr.close_path()
    cr.set_source_rgb(0.97, 0.97, 0.96); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    cr.rectangle(-200, -340, 400, 40); cr.set_source_rgb(0.92, 0.92, 0.90); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    for k in range(6):
        cr.rectangle(-175 + k * 66, -300, 22, 300); cr.set_source_rgb(1, 1, 1); cr.fill_preserve()
        cr.set_source_rgb(*INK); cr.set_line_width(3); cr.stroke()
    for side in (-1, 1):
        for r in range(2):
            for c in range(3):
                wx = side * (260 + c * 70) - 20; wy = -260 + r * 120
                cr.rectangle(wx, wy, 40, 70); cr.set_source_rgb(0.55, 0.68, 0.80); cr.fill_preserve()
                cr.set_source_rgb(*INK); cr.set_line_width(3); cr.stroke()
    cr.move_to(-14, -460); cr.line_to(-14, -430); cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    cr.restore()


def palace(cr, cx, gy, s=1.0):
    """Generic stone palace with flags (stylized, no real building)."""
    cr.save(); cr.translate(cx, gy); cr.scale(s, s)
    cr.rectangle(-480, -280, 960, 280); cr.set_source_rgb(0.86, 0.82, 0.74); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    for k in range(-480, 480, 40):
        cr.rectangle(k, -300, 22, 20)
    cr.set_source_rgb(0.86, 0.82, 0.74); cr.fill()
    for r in range(2):
        for c in range(10):
            cr.rectangle(-440 + c * 92, -240 + r * 115, 40, 70); cr.set_source_rgb(0.40, 0.46, 0.58); cr.fill_preserve()
            cr.set_source_rgb(*INK); cr.set_line_width(3); cr.stroke()
    for fx in (-300, 300):
        cr.move_to(fx, -300); cr.line_to(fx, -420); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
        cr.rectangle(fx, -420, 80, 50); cr.set_source_rgb(*MAROON); cr.fill()
    cr.restore()


def jubilee_hall(cr, cx, gy, s=1.0, build=1.0):
    """Tall red-brick Victorian Gothic hall with a centre tower and pointed windows (stylized).
    build in 0..1 raises it floor by floor."""
    if build <= 0:
        return
    cr.save(); cr.translate(cx, gy); cr.scale(s, s)
    top = -560 * ease(build)
    cr.save(); cr.rectangle(-600, top - 260, 1200, -top + 262); cr.clip()
    brick = (0.66, 0.30, 0.24)
    cr.rectangle(-380, -470, 760, 470); cr.set_source_rgb(*brick); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    cr.rectangle(-90, -620, 180, 620); cr.set_source_rgb(0.60, 0.26, 0.21); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    cr.move_to(-110, -620); cr.line_to(0, -760); cr.line_to(110, -620); cr.close_path()
    cr.set_source_rgb(0.30, 0.30, 0.34); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    cr.move_to(-400, -470); cr.line_to(-300, -540); cr.line_to(300, -540); cr.line_to(400, -470); cr.close_path()
    cr.set_source_rgb(0.30, 0.30, 0.34); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()

    def gothic(wx, wy, w=40, h=70):
        cr.move_to(wx - w / 2, wy + h); cr.line_to(wx - w / 2, wy + w / 2); cr.line_to(wx, wy - 4)
        cr.line_to(wx + w / 2, wy + w / 2); cr.line_to(wx + w / 2, wy + h); cr.close_path()
        cr.set_source_rgb(0.98, 0.88, 0.60); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(3); cr.stroke()
    for r in range(5):
        for c in range(6):
            wx = -330 + c * 52 if c < 3 else 330 - (5 - c) * 52
            gothic(wx + (0 if c < 3 else 0), -450 + r * 88)
            gothic(-wx, -450 + r * 88)
    for r in range(5):
        gothic(0, -590 + r * 100, 50, 76)
    cr.rectangle(-36, -100, 72, 100); cr.set_source_rgb(*BROWN); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    cr.restore()
    cr.restore()


def badge(cr, x, y, r, l1, l2, p):
    if p <= 0:
        return
    cr.save(); cr.translate(x, y); cr.scale(back_out(p), back_out(p)); cr.rotate(-0.08)
    n = 16
    for k in range(n * 2):
        a = k / (n * 2) * 2 * math.pi
        rr = r if k % 2 == 0 else r * 0.88
        cr.line_to(math.cos(a) * rr, math.sin(a) * rr)
    cr.close_path(); cr.set_source_rgb(*GOLDC); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    cr.arc(0, 0, r * 0.76, 0, 2 * math.pi); cr.set_source_rgb(*MAROON); cr.fill()
    text(cr, l1, 0, -8, r * 0.24, GOLDC)
    text(cr, l2, 0, r * 0.26, r * 0.24, (1, 1, 1))
    cr.restore()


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


# ================= SCENES
# ================= ep34 additions
MAN_POSES["play"] = (((-78, -255), (-44, -205)), ((78, -255), (44, -205)))
ELLA_DRESS = (0.18, 0.30, 0.58)        # Fisk blue, so Ella reads as the same person across scenes
SIMON_COAT = (0.30, 0.22, 0.16)
SARAH_DRESS = (0.36, 0.30, 0.24)
PIANO = (0.36, 0.20, 0.12)


def ella(cr, x, y, s, t, **kw):
    woman(cr, x, y, s, t, dress=ELLA_DRESS, **kw)


def simon(cr, x, y, s, t, **kw):
    man(cr, x, y, s, t, suit=SIMON_COAT, tie=(0.85, 0.85, 0.80), **kw)


def sarah(cr, x, y, s, t, **kw):
    woman(cr, x, y, s, t, dress=SARAH_DRESS, **kw)


def g_white(cr, x, y, s, t, **kw):
    man(cr, x, y, s, t, suit=CHAR, tie=FISK_BLUE, skin=SKIN_LT, hair=(0.35, 0.25, 0.15), whiskers=True, **kw)


def piano(cr, x, y, s=1.0, p=1.0):
    """Upright piano seen from the front, feet at (x, y). Keyboard top at y - 190*s."""
    if p <= 0:
        return
    cr.save(); cr.translate(x, y); cr.scale(s * back_out(p), s * back_out(p))
    cr.rectangle(-230, -330, 460, 150); cr.set_source_rgb(*PIANO); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    cr.rectangle(-170, -310, 340, 90); cr.set_source_rgb(0.46, 0.28, 0.17); cr.fill_preserve(); cr.stroke()
    cr.rectangle(-250, -190, 500, 40); cr.set_source_rgb(1, 1, 1); cr.fill_preserve(); cr.stroke()
    for k in range(-240, 250, 24):
        cr.move_to(k, -190); cr.line_to(k, -150)
    cr.set_line_width(2); cr.stroke()
    for k in range(-232, 240, 24):
        if (k // 24) % 7 in (2, 6):
            continue
        cr.rectangle(k + 6, -190, 12, 24); cr.set_source_rgb(*INK); cr.fill()
    cr.rectangle(-240, -150, 480, 70); cr.set_source_rgb(*PIANO); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    for dx in (-210, 190):
        cr.rectangle(dx, -80, 20, 80); cr.set_source_rgb(*PIANO); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.stroke()
    cr.restore()


def at_piano(cr, x, y, s, t, p_play=1.0, child=False):
    """Ella behind a piano, hands on the keys (the piano hides her lower body)."""
    if child:
        kid(cr, x, y - 40 * s, 1.5 * s, dress=ELLA_DRESS, girl=True, t=t)
        piano(cr, x, y, 0.62 * s)
    else:
        ella(cr, x, y - 30 * s, 0.82 * s, t, pose="rest", pose_to="play", pose_t=p_play)
        piano(cr, x, y, 0.85 * s)


def sheet(cr, x, y, s=1.0, p=1.0, rot=0.0, title=None):
    if p <= 0:
        return
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s * back_out(p), s * back_out(p))
    cr.rectangle(-80, -105, 160, 210); cr.set_source_rgb(*PAPER); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    for r in range(4):
        for k in range(5):
            cr.move_to(-62, -70 + r * 45 + k * 6); cr.line_to(62, -70 + r * 45 + k * 6)
    cr.set_source_rgba(*INK, 0.5); cr.set_line_width(1.5); cr.stroke()
    for k in range(5):
        cr.new_sub_path(); cr.arc(-45 + k * 24, -52 + (k % 3) * 8 + 45 * (k % 2), 5, 0, 2 * math.pi)
    cr.set_source_rgb(*INK); cr.fill()
    if title:
        text(cr, title, 0, -78, 20, MAROON)
    cr.restore()


def fence(cr, x0, x1, y):
    for xx in range(int(x0), int(x1), 60):
        cr.rectangle(xx, y - 150, 18, 150)
    cr.rectangle(x0, y - 120, x1 - x0, 14); cr.rectangle(x0, y - 60, x1 - x0, 14)
    cr.set_source_rgb(*WOOD_DK); cr.fill()


def layer(cr, alpha, fn):
    if alpha <= 0:
        return
    cr.save(); cr.push_group(); fn(); cr.pop_group_to_source(); cr.paint_with_alpha(alpha); cr.restore()


# ================= SCENES
def s0(cr, t):  # hook: born enslaved in 1851; twenty years later at the piano for the singers who saved an HBCU
    i = 0
    a, b = scene_bounds(i)
    tt = beat(i, "Twenty years")
    p1 = 1 - prog(t, tt - 0.1, 0.35)

    def one():
        bg(cr, (0.80, 0.78, 0.76), BG2)
        ground(cr, 900, (0.70, 0.64, 0.54))
        fence(cr, 900, 1900, 900)
        sarah(cr, 1180, 905, 1.05, t)
        kid(cr, 1380, 905, 1.6, dress=ELLA_DRESS, girl=True, t=t)
        pop_text(cr, "1851", 480, 360, 210, t, beat(i, "eighteen fifty-one."), color=MAROON, outline=(1, 1, 1))
        pop_text(cr, "BORN ENSLAVED", 480, 520, 78, t, beat(i, "born enslaved"), color=TEXT)
    layer(cr, p1, one)
    p2 = prog(t, tt, 0.4)

    def two():
        g = cairo.RadialGradient(W / 2, 380, 50, W / 2, 380, 1100)
        g.add_color_stop_rgb(0, 0.98, 0.88, 0.62); g.add_color_stop_rgb(1, 0.18, 0.30, 0.58)
        cr.set_source(g); cr.paint()
        cr.rectangle(0, 900, W, 180); cr.set_source_rgb(*WOOD_DK); cr.fill()
        singers(cr, 1240, 900, 0.62, t, pose="sing", gap=140, appear=beat(i, "for the singers"), skip_first=True)
        at_piano(cr, 430, 960, 1.0, t, p_play=prog(t, tt + 0.3, 0.5))
        name_tag(cr, "ELLA SHEPPARD", "pianist", 430, 70, prog(t, beat(i, "Ella Sheppard"), 0.4), 50)
        notes_rise(cr, 1240, 420, t, tt + 0.5, n=7, spread=900, s=0.8)
        pop_text(cr, "saved an HBCU", 1240, 170, 84, t, beat(i, "saved an"), color=GOLDC, outline=INK)
    layer(cr, p2, two)
    fade_edges(cr, t, a, b)


def s1(cr, t):  # father Simon bought his own freedom in Nashville; then bought Ella's; mother Sarah not set free
    i = 1
    a, b = scene_bounds(i)
    te = beat(i, "Then he bought")
    tm = beat(i, "But her mother")
    bg(cr, SKY, BG)
    ground(cr, 900, (0.80, 0.74, 0.62))
    pop_text(cr, "NASHVILLE", 1500, 150, 80, t, beat(i, "Nashville."), color=FISK_BLUE, outline=(1, 1, 1))
    sx = 560 - 120 * ease(prog(t, te, 0.6))
    simon(cr, sx, 905, 1.1, t, pose="rest", pose_to="open", pose_t=prog(t, beat(i, "bought his own"), 0.5))
    name_tag(cr, "SIMON SHEPPARD", "her father", sx, 930, prog(t, beat(i, "Simon Sheppard"), 0.4), 44)
    broken_chain(cr, 1150, 360, 0.9, prog(t, beat(i, "own freedom"), 0.7) * (1 - prog(t, te - 0.1, 0.3)))
    layer(cr, prog(t, beat(i, "own freedom"), 0.4) * (1 - prog(t, te - 0.1, 0.3)),
          lambda: text(cr, "bought his own freedom", 1150, 520, 64, MAROON, outline=(1, 1, 1)))
    pk = prog(t, te, 0.5)
    if pk > 0:
        kid(cr, sx + 190, 905, 1.6 * back_out(pk), dress=ELLA_DRESS, girl=True, t=t)
        stamp(cr, "ELLA: FREE", sx + 260, 300, prog(t, beat(i, "freedom too."), 0.35), col=GREEN, size=60)
    pm = prog(t, tm, 0.5)
    if pm > 0:
        layer(cr, pm, lambda: (fence(cr, 1150, 1900, 905), sarah(cr, 1480, 905, 1.05, t)))
        name_tag(cr, "SARAH", "her mother", 1480, 930, prog(t, beat(i, "Sarah,"), 0.4), 44)
        stamp(cr, "NOT SET FREE", 1480, 340, prog(t, beat(i, "not set free."), 0.35), size=64, rot=0.05)
    fade_edges(cr, t, a, b)


def s2(cr, t):  # family to Cincinnati; father bought a piano and lessons; 1866 he died; young Ella helped support family
    i = 2
    a, b = scene_bounds(i)
    tp = beat(i, "Her father bought")
    td = beat(i, "Then, in")
    p1 = 1 - prog(t, tp - 0.1, 0.35)

    def one():
        bg(cr, (0.86, 0.90, 0.96), BG)
        # simple map arrow Nashville -> Cincinnati
        cr.move_to(520, 820); cr.curve_to(700, 500, 1100, 380, 1400, 330)
        cr.set_source_rgba(*MAROON, 0.9); cr.set_line_width(14); cr.set_dash([30, 22])
        pa = ease(prog(t, a + 0.2, 1.6))
        cr.save(); cr.rectangle(0, 0, 520 + 900 * pa, H); cr.clip(); cr.stroke(); cr.restore(); cr.set_dash([])
        for (x, y, lab, st) in ((520, 820, "Nashville", a), (1400, 330, "Cincinnati, Ohio", beat(i, "Cincinnati"))):
            q = prog(t, st, 0.4)
            if q > 0:
                cr.arc(x, y, 26 * back_out(q), 0, 2 * math.pi); cr.set_source_rgb(*GOLDC); cr.fill_preserve()
                cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
                text(cr, lab, x, y + 90, 64, TEXT, alpha=q)
        simon(cr, 760 + 500 * pa, 1040, 0.55, t, walking=pa < 1)
        kid(cr, 860 + 500 * pa, 1040, 0.8, dress=ELLA_DRESS, t=t, walking=pa < 1)
    layer(cr, p1, one)
    p2 = prog(t, tp, 0.4) * (1 - prog(t, td - 0.1, 0.35))

    def two():
        bg(cr, (0.95, 0.90, 0.82), BG2)
        cr.rectangle(0, 900, W, 180); cr.set_source_rgb(*WOOD); cr.fill()
        at_piano(cr, 760, 960, 1.0, t, child=True)
        simon(cr, 1250, 905, 1.05, t, pose="rest", pose_to="point", pose_t=prog(t, tp + 0.4, 0.5))
        notes_rise(cr, 760, 500, t, tp + 0.5, n=5, spread=500, s=0.8)
        pop_text(cr, "PIANO LESSONS", W / 2, 160, 90, t, beat(i, "music lessons."), color=MAROON, outline=(1, 1, 1))
    layer(cr, p2, two)
    p3 = prog(t, td, 0.4)

    def three():
        bg(cr, (0.82, 0.82, 0.86), BG2)
        ground(cr, 900, (0.70, 0.66, 0.60))
        pop_text(cr, "1866", 420, 330, 190, t, beat(i, "eighteen sixty-six,"), color=MAROON, outline=(1, 1, 1))
        fa = 1 - prog(t, beat(i, "he died,"), 0.9)
        layer(cr, fa * 0.9, lambda: simon(cr, 1100, 905, 1.05, t))
        th = beat(i, "and young")
        ella(cr, 1420, 905, 1.0 * (0.85 + 0.15 * ease(prog(t, th, 0.6))), t, pose="rest", pose_to="hold",
             pose_t=prog(t, th + 0.3, 0.5))
        layer(cr, prog(t, th, 0.4), lambda: (panel(cr, 180, 560, 520, 200, (1, 1, 1)),
                                            text(cr, "she helped", 440, 640, 56, TEXT),
                                            text(cr, "support the family", 440, 715, 50, MAROON)))
    layer(cr, p3, three)
    fade_edges(cr, t, a, b)


def s3(cr, t):  # 1868 came to Fisk University, Nashville, with about six dollars; lasted only a few weeks
    i = 3
    a, b = scene_bounds(i)
    tl = beat(i, "That money")
    bg(cr, SKY, BG)
    ground(cr, 900, (0.80, 0.74, 0.62))
    barracks(cr, 1350, 900, 0.75, t)
    pop_text(cr, "1868", 300, 200, 130, t, a + 0.15, color=MAROON, outline=(1, 1, 1))
    pop_text(cr, "FISK UNIVERSITY", 1350, 220, 90, t, beat(i, "Fisk University"), color=FISK_BLUE, outline=(1, 1, 1))
    wk = ease(prog(t, a + 0.2, 2.2))
    ella(cr, 260 + 420 * wk, 905, 1.0, t, walking=wk < 1, pose="rest", pose_to="hold",
         pose_t=prog(t, beat(i, "six dollars."), 0.5))
    name_tag(cr, "ELLA SHEPPARD", "student", 260 + 420 * wk, 930, prog(t, a + 0.6, 0.4) * (1 - prog(t, tl, 0.3)), 44)
    n_left = 6
    if t > tl:
        n_left = 6 - int(clamp((t - tl - 0.3) / 1.8) * 6)
    pc = prog(t, beat(i, "six dollars."), 0.4)
    for k in range(6):
        if pc > 0 and k < n_left:
            coin(cr, 380 + k * 95, 380, 42 * back_out(pc), label="$1")
    layer(cr, pc, lambda: text(cr, "about $6", 620, 300, 64, GOLD_DK, outline=(1, 1, 1)))
    stamp(cr, "A FEW WEEKS", 1350, 430, prog(t, beat(i, "a few weeks."), 0.35), size=62)
    fade_edges(cr, t, a, b)


def s4(cr, t):  # Bo: part nobody tells you; George White saw her talent; accompanist; 1871 one of nine Jubilee Singers on tour
    i = 4
    a, b = scene_bounds(i)
    tg = beat(i, "The school's")
    tn = beat(i, "And in")
    p0 = prog(t, a + 0.1, 0.3) * (1 - prog(t, tg - 0.1, 0.3))

    def zero():
        bg(cr)
        bo(cr, 960, 1020, 0.55, t, pose="think", wide=0.6, brow=0.8)
        text(cr, "Here's the part nobody tells you...", W / 2, 180, 68, MAROON)
    layer(cr, p0, zero)
    p1 = prog(t, tg, 0.3) * (1 - prog(t, tn - 0.1, 0.35))

    def one():
        bg(cr, (0.95, 0.90, 0.82), BG2)
        cr.rectangle(0, 900, W, 180); cr.set_source_rgb(*WOOD); cr.fill()
        at_piano(cr, 1250, 960, 1.0, t, p_play=1.0)
        notes_rise(cr, 1250, 480, t, tg, n=5, spread=500, s=0.8)
        g_white(cr, 520, 905, 1.1, t, pose="rest", pose_to="point", pose_t=prog(t, beat(i, "saw her talent"), 0.5),
                prop=None)
        name_tag(cr, "GEORGE L. WHITE", "Fisk treasurer", 520, 930, prog(t, beat(i, "George White"), 0.4), 44)
        stamp(cr, "ACCOMPANIST", 1250, 170, prog(t, beat(i, "accompanist."), 0.35), col=FISK_BLUE, size=72)
    layer(cr, p1, one)
    p2 = prog(t, tn, 0.4)

    def two():
        bg(cr, SKY, BG)
        ground(cr, 880, (0.78, 0.70, 0.52))
        walk = ease(prog(t, tn, 6.0))
        cx = 760 + 400 * walk
        singers(cr, cx, 905, 0.72, t, walking=True, gap=140)
        # Ella is the first singer (leftmost woman); tag her
        ex = cx - 140 * 0.72 * 4
        name_tag(cr, "ELLA", "", ex, 545, prog(t, beat(i, "she became"), 0.4), 40)
        pop_text(cr, "1871", 220, 160, 110, t, tn + 0.1, color=MAROON, outline=(1, 1, 1), align="left")
        pop_text(cr, "9 JUBILEE SINGERS", 1250, 170, 80, t, beat(i, "nine Jubilee"), color=MAROON, outline=(1, 1, 1))
        pop_text(cr, "on tour to save Fisk", 1250, 280, 60, t, beat(i, "went on tour"), color=TEXT)
    layer(cr, p2, two)
    fade_edges(cr, t, a, b)


def s5(cr, t):  # pianist, soprano, White's assistant director; gathered spirituals; in Europe sang for Queen Victoria
    i = 5
    a, b = scene_bounds(i)
    ts = beat(i, "She gathered")
    te = beat(i, "In Europe")
    p1 = 1 - prog(t, te - 0.1, 0.35)

    def one():
        bg(cr, (0.95, 0.92, 0.86), BG2)
        ground(cr, 900, (0.86, 0.80, 0.70))
        ella(cr, 480, 905, 1.2, t, pose="rest", pose_to="sing", pose_t=prog(t, beat(i, "a soprano"), 0.5))
        name_tag(cr, "ELLA SHEPPARD", "", 480, 930, 1.0, 48)
        for k, (lab, ph) in enumerate((("PIANIST", "their pianist"), ("SOPRANO", "a soprano"),
                                       ("ASSISTANT DIRECTOR", "assistant director"))):
            q = prog(t, beat(i, ph), 0.4) * (1 - prog(t, ts - 0.1, 0.3))
            if q > 0:
                panel(cr, 900, 170 + k * 150, 880, 120, (1, 1, 1), alpha=q)
                text(cr, lab, 1340, 250 + k * 150, 64, (FISK_BLUE, MAROON, TEXT)[k], alpha=q)
        for k in range(5):
            q = prog(t, ts + 0.15 + k * 0.15, 0.4)
            sheet(cr, 1000 + k * 170, 420 + (k % 2) * 50, 1.0, q, rot=(k - 2) * 0.08)
        pop_text(cr, "SPIRITUALS", 1340, 250, 110, t, beat(i, "spirituals"), color=MAROON, outline=(1, 1, 1))
    layer(cr, p1, one)
    p2 = prog(t, te, 0.4)

    def two():
        bg(cr, (0.84, 0.86, 0.90), (0.94, 0.93, 0.90))
        ground(cr, 900, (0.55, 0.66, 0.48))
        palace(cr, 1250, 900, 0.9)
        pop_text(cr, "EUROPE", 1250, 300, 70, t, te, color=NAVY)
        tv = beat(i, "Queen Victoria.")
        woman(cr, 420, 905, 1.1, t, dress=(0.08, 0.08, 0.10), skin=SKIN_LT, hair=(0.35, 0.28, 0.22),
              crown=True, veil=True)
        name_tag(cr, "QUEEN VICTORIA", "", 420, 930, prog(t, tv, 0.4), 44)
        singers(cr, 1250, 905, 0.5, t, pose="sing", gap=130)
        notes_rise(cr, 1250, 640, t, te + 0.3, n=6, spread=600, s=0.8)
    layer(cr, p2, two)
    fade_edges(cr, t, a, b)


def s6(cr, t):  # tours paid for Jubilee Hall, Fisk's first permanent building; Ella helped; CTA (Bo hosts)
    i = 6
    a, b = scene_bounds(i)
    tq = beat(i, "Which H. B. C. U.")
    p1 = 1 - prog(t, tq - 0.1, 0.35)

    def one():
        bg(cr, SKY, BG)
        ground(cr, 940, (0.55, 0.70, 0.45))
        jubilee_hall(cr, 1180, 942, 0.95, prog(t, beat(i, "Jubilee Hall"), 1.6))
        name_tag(cr, "JUBILEE HALL", "Fisk's first permanent building", 1180, 120,
                 prog(t, beat(i, "first permanent"), 0.4), 48)
        th = beat(i, "And Ella")
        layer(cr, prog(t, th, 0.4), lambda: (ella(cr, 380, 945, 1.15, t, pose="rest", pose_to="open",
                                                   pose_t=prog(t, th + 0.3, 0.5)),
                                              name_tag(cr, "ELLA SHEPPARD", "Fisk Jubilee Singers", 380, 960, 1.0, 46)))
    layer(cr, p1, one)
    p2 = prog(t, tq, 0.4)

    def two():
        bg(cr)
        bo(cr, 420, 1020, 0.6, t, pose="point", pose_to="wave", pose_t=prog(t, tq + 1.2, 0.5), talk=t < P[i][1])
        text(cr, "Which HBCU legend", 1220, 380, 80, TEXT)
        text(cr, "should we cover next?", 1220, 490, 72, MAROON)
        pop_text(cr, "Tell us in the comments", 1220, 650, 56, t, tq + 0.6)
        pop_text(cr, "THE YARD", 1220, 800, 90, t, tq + 1.0, color=GOLDC, outline=INK)
    layer(cr, p2, two)
    k = max(0, (t - (b - 0.8)) / 0.8)
    if k > 0:
        cr.set_source_rgba(*BG, k); cr.paint()
    else:
        k0 = 1 - clamp((t - a) / 0.3)
        if k0 > 0:
            cr.set_source_rgba(*BG, k0 * 0.9); cr.paint()


def thumb_hero(cr, x, y, r):
    """Hero object for thumbnails: a small upright piano."""
    piano(cr, x, y + r * 0.9, r / 230.0)


SCENES = [s0, s1, s2, s3, s4, s5, s6]
