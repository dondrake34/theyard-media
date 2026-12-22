"""Ep35 scenes: Jubilee Hall, the Fisk University dorm paid for with songs. One function per narration paragraph.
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
    for r in range(6):
        for c in range(4):
            wx = -335 + c * 66
            gothic(wx, -452 + r * 75, 38, 54)
            gothic(-wx, -452 + r * 75, 38, 54)
    for r in range(6):
        gothic(0, -600 + r * 82, 48, 60)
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
def student(cr, x, y, s, t, k=0, **kw):
    """Present-day student: bright top, no period dress."""
    cols = [(0.18, 0.30, 0.58), (0.89, 0.67, 0.20), (0.62, 0.20, 0.28), (0.20, 0.50, 0.46)]
    woman(cr, x, y, 0.95 * s, t + k * 0.6, dress=cols[k % 4], **kw)


def fort(cr, cx, gy, s=1.0):
    """Generic earth-and-timber Civil War fort with a plain flag pole and a cannon."""
    cr.save(); cr.translate(cx, gy); cr.scale(s, s)
    cr.move_to(-620, 0); cr.line_to(-520, -190); cr.line_to(520, -190); cr.line_to(620, 0); cr.close_path()
    cr.set_source_rgb(0.56, 0.46, 0.32); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    for k in range(-510, 511, 60):
        cr.move_to(k - 28, -180); cr.line_to(k - 28, -290); cr.line_to(k, -330); cr.line_to(k + 28, -290)
        cr.line_to(k + 28, -180); cr.close_path()
        cr.set_source_rgb(*WOOD); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    cr.move_to(0, -320); cr.line_to(0, -560); cr.set_line_width(9); cr.stroke()
    cr.rectangle(4, -556, 150, 84); cr.set_source_rgb(0.24, 0.34, 0.56); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    for wx in (-330, 330):
        d = 1 if wx > 0 else -1
        cr.move_to(wx, -215); cr.line_to(wx + d * 150, -250); cr.set_line_width(34); cr.set_line_cap(cairo.LINE_CAP_ROUND)
        cr.set_source_rgb(0.22, 0.22, 0.25); cr.stroke()
        cr.arc(wx, -190, 44, 0, 2 * math.pi); cr.set_source_rgb(*WOOD_DK); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
    cr.restore()


def soldier(cr, x, y, s, t, k=0):
    man(cr, x, y, s, t + k * 0.5, suit=(0.17, 0.24, 0.42), tie=GOLDC)
    cr.save(); cr.translate(x, y - 425 * s); cr.scale(s, s)   # simple blue cap
    cr.move_to(-46, 4); cr.line_to(-38, -44); cr.line_to(34, -40); cr.line_to(48, 4); cr.close_path()
    cr.set_source_rgb(0.17, 0.24, 0.42); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    cr.rectangle(-52, 0, 108, 11); cr.set_source_rgb(*INK); cr.fill()
    cr.restore()


def ship(cr, x, y, s, t):
    cr.save(); cr.translate(x, y + math.sin(t * 1.6) * 8); cr.rotate(math.sin(t * 1.2) * 0.015); cr.scale(s, s)
    cr.move_to(-430, -120); cr.line_to(430, -120); cr.line_to(350, 40); cr.line_to(-360, 40); cr.close_path()
    cr.set_source_rgb(0.24, 0.20, 0.22); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    cr.rectangle(-425, -122, 850, 18); cr.set_source_rgb(*GOLDC); cr.fill()
    for mx in (-330, 330):
        cr.move_to(mx, -120); cr.line_to(mx, -520); cr.set_source_rgb(*WOOD_DK); cr.set_line_width(12); cr.stroke()
        cr.move_to(mx + 8, -500); cr.curve_to(mx + 110, -430, mx + 110, -300, mx + 8, -230); cr.close_path()
        cr.set_source_rgb(0.97, 0.95, 0.90); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
    cr.restore()


def waves(cr, y, t, col, amp=14):
    cr.move_to(0, H); cr.line_to(0, y)
    for x in range(0, W + 41, 40):
        cr.line_to(x, y + math.sin(x * 0.012 + t * 2) * amp)
    cr.line_to(W, H); cr.close_path(); cr.set_source_rgb(*col); cr.fill()


def portrait(cr, cx, cy, w, h, t, p=1.0):
    """Big gold-framed group portrait of the singers (stylized)."""
    if p <= 0:
        return
    k = back_out(p)
    cr.save(); cr.translate(cx, cy); cr.scale(k, k)
    cr.rectangle(-w / 2 - 34, -h / 2 - 34, w + 68, h + 68); cr.set_source_rgb(*GOLDC); cr.fill_preserve()
    cr.set_source_rgb(*INK); cr.set_line_width(6); cr.stroke()
    cr.rectangle(-w / 2 - 14, -h / 2 - 14, w + 28, h + 28); cr.set_source_rgb(*GOLD_DK); cr.fill()
    cr.rectangle(-w / 2, -h / 2, w, h); cr.set_source_rgb(0.36, 0.27, 0.20); cr.fill_preserve(); cr.clip()
    singers(cr, 0, h / 2 + 18, w / 1240.0, 0.4, gap=128)
    cr.restore()


def night_hall(cr, t, s=1.0):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, 0.10, 0.13, 0.30); g.add_color_stop_rgb(1, 0.62, 0.42, 0.44)
    cr.set_source(g); cr.paint()
    random.seed(8)
    for k in range(40):
        cr.arc(random.uniform(0, W), random.uniform(0, 420), random.uniform(1.5, 4), 0, 2 * math.pi)
        cr.set_source_rgba(1, 1, 0.9, 0.5 + 0.4 * math.sin(t * 2 + k)); cr.fill()
    ground(cr, 930, (0.24, 0.36, 0.28))


# ================= SCENES
def s0(cr, t):  # hook: a dorm paid for with songs; 150 this year; students still live inside
    i = 0
    a, b = scene_bounds(i)
    night_hall(cr, t)
    jubilee_hall(cr, 1240, 934, 1.0)
    notes_rise(cr, 1240, 560, t, a - 2, n=8, spread=1000, s=1.2)
    t2 = beat(i, "It turned")
    pop = 1 - prog(t, t2 - 0.1, 0.3)
    layer(cr, pop, lambda: (text(cr, "A DORM", 460, 330, 130, (1, 1, 1), outline=INK),
                            pop_text(cr, "PAID FOR", 460, 480, 110, t, beat(i, "paid for"), color=GOLDC, outline=INK),
                            pop_text(cr, "WITH SONGS", 460, 600, 100, t, beat(i, "with songs."), color=GOLDC, outline=INK)))
    badge(cr, 440, 350, 230, "150", "YEARS", prog(t, beat(i, "a hundred and fifty"), 0.45))
    ts = beat(i, "and students")
    for k in range(4):
        q = prog(t, ts + k * 0.12, 0.4)
        if q > 0:
            student(cr, 200 + k * 165, 985, back_out(q) * 0.95, t, k)
    fade_edges(cr, t, a, b) if t > a + 0.4 else None


def s1(cr, t):  # Jubilee Hall, Fisk, Nashville; 1871: no hall, decaying barracks, deep in debt
    i = 1
    a, b = scene_bounds(i)
    tb = beat(i, "In eighteen seventy-one,")

    def one():
        bg(cr, SKY, BG); ground(cr, 940, (0.55, 0.70, 0.45))
        jubilee_hall(cr, 1300, 942, 0.98)
        pop_text(cr, "JUBILEE HALL", 500, 380, 92, t, beat(i, "Jubilee Hall,"), color=MAROON, outline=(1, 1, 1))
        pop_text(cr, "Fisk University", 500, 500, 72, t, beat(i, "Fisk University"), color=FISK_BLUE, outline=(1, 1, 1))
        pop_text(cr, "Nashville", 500, 600, 64, t, beat(i, "Nashville."), color=TEXT, outline=(1, 1, 1))
        for k in range(3):
            student(cr, 330 + k * 170, 990, 0.95, t, k)
    layer(cr, 1 - prog(t, tb - 0.1, 0.35), one)

    def two():
        bg(cr, (0.74, 0.74, 0.76), BG2); ground(cr, 900, (0.66, 0.58, 0.46))
        barracks(cr, 1180, 900, 1.25, t)
        pop_text(cr, "1871", 380, 260, 170, t, tb, color=MAROON, outline=(1, 1, 1))
        for k in range(3):
            q = prog(t, beat(i, "Classes met") + k * 0.15, 0.4)
            if q > 0:
                (woman if k != 1 else man)(cr, 240 + k * 190, 960, 0.9 * back_out(q), t + k,
                                           **({'dress': DRESSES[k]} if k != 1 else {'suit': CHAR}))
        td = beat(i, "and the school")
        layer(cr, prog(t, beat(i, "Union Army hospital,"), 0.4) * (1 - prog(t, td, 0.3)),
              lambda: text(cr, "old Army hospital", 1180, 440, 72, TEXT, outline=(1, 1, 1)))
        stamp(cr, "DEEP IN DEBT", 1180, 420, prog(t, beat(i, "deep in debt."), 0.35), size=92)
    layer(cr, prog(t, tb, 0.4), two)
    fade_edges(cr, t, a, b)


def s2(cr, t):  # treasurer George White, nine singers on the road, last money; the Jubilee Singers
    i = 2
    a, b = scene_bounds(i)
    tw = beat(i, "The world")
    bg(cr, SKY, BG); ground(cr, 880, (0.78, 0.70, 0.52))
    cr.move_to(0, 1000); cr.line_to(W, 1000); cr.set_source_rgba(1, 1, 1, 0.55); cr.set_line_width(10)
    cr.set_dash([70, 60], t * 90); cr.stroke(); cr.set_dash([])
    g_white(cr, 300, 950, 1.1, t, walking=t < tw, pose="hold")
    if t < tw + 0.3:
        money_bag(cr, 300 + 154, 950 - 350, 0.55 * back_out(prog(t, beat(i, "the last money"), 0.4)) if t > beat(i, "the last money") else 0.001)
    name_tag(cr, "GEORGE L. WHITE", "Fisk treasurer", 340, 965, prog(t, beat(i, "George White"), 0.4) * (1 - prog(t, tw, 0.3)), 42)
    singers(cr, 1190, 935, 0.88, t, walking=t < tw, pose="rest", pose_to="sing", pose_t=prog(t, tw, 0.5),
            gap=145, appear=beat(i, "nine student"))
    p = 1 - prog(t, tw - 0.1, 0.3)
    layer(cr, p, lambda: pop_text(cr, "9 STUDENTS", 1190, 250, 110, t, beat(i, "nine student"), color=MAROON, outline=(1, 1, 1)))
    layer(cr, p, lambda: pop_text(cr, "the school's last money", 1190, 370, 66, t, beat(i, "the last money"), color=TEXT, outline=(1, 1, 1)))
    pop_text(cr, "THE JUBILEE SINGERS", 1130, 260, 104, t, beat(i, "the Jubilee Singers."), color=FISK_BLUE, outline=(1, 1, 1))
    notes_rise(cr, 1190, 520, t, tw, n=7, spread=1000)
    fade_edges(cr, t, a, b)


def s3(cr, t):  # 1873 crossed the ocean; sang spirituals in Britain, for Queen Victoria; money for a building
    i = 3
    a, b = scene_bounds(i)
    ts = beat(i, "They sang"); tc = beat(i, "Concert by")

    def one():
        bg(cr, (0.70, 0.84, 0.92), (0.95, 0.92, 0.84))
        waves(cr, 800, t, (0.36, 0.56, 0.70))
        x = 700 + 300 * prog(t, a, 4.0)
        singers(cr, x, 712 + math.sin(t * 1.6) * 8, 0.46, t, gap=120)
        ship(cr, x, 810, 1.0, t)
        waves(cr, 850, t + 1.3, (0.22, 0.42, 0.58))
        pop_text(cr, "1873", 420, 230, 160, t, a + 0.15, color=MAROON, outline=(1, 1, 1))
    layer(cr, 1 - prog(t, ts - 0.1, 0.35), one)

    def two():
        bg(cr, (0.84, 0.86, 0.90), (0.94, 0.93, 0.90)); ground(cr, 900, (0.55, 0.66, 0.48))
        palace(cr, 1150, 900, 1.0)
        pop_text(cr, "BRITAIN", 1150, 330, 100, t, beat(i, "Britain,"), color=NAVY, outline=(1, 1, 1))
        singers(cr, 1210, 950, 0.72, t, pose="sing", gap=140)
        q = prog(t, beat(i, "even for"), 0.4)
        if q > 0:
            woman(cr, 330, 950, 1.15 * back_out(q), t, dress=(0.08, 0.08, 0.10), skin=SKIN_LT, hair=(0.35, 0.28, 0.22), crown=True, veil=True)
        name_tag(cr, "QUEEN VICTORIA", "", 350, 965, prog(t, beat(i, "Queen Victoria."), 0.4), 44)
        notes_rise(cr, 1210, 560, t, ts, n=7, spread=900)
    layer(cr, prog(t, ts, 0.4) * (1 - prog(t, tc - 0.1, 0.35)), two)

    def three():
        bg(cr, SKY, BG); ground(cr, 940, (0.55, 0.70, 0.45))
        cr.save(); cr.set_dash([18, 14]); cr.push_group(); jubilee_hall(cr, 1330, 942, 0.95); cr.pop_group_to_source()
        cr.paint_with_alpha(0.22); cr.restore()
        singers(cr, 560, 950, 0.62, t, pose="sing", gap=135)
        for k in range(12):
            q = prog(t, tc + 0.1 + k * 0.17, 0.5)
            if q > 0:
                cx = 560 + (1330 - 560 + (k % 4 - 1.5) * 95) * ease(q)
                cy = 560 - 260 * math.sin(math.pi * q) + (330 - (k // 4) * 80) * q
                coin(cr, cx, cy, 40, label="")
        pop_text(cr, "SONG BY SONG", 560, 300, 90, t, tc + 0.1, color=MAROON, outline=(1, 1, 1))
    layer(cr, prog(t, tc, 0.4), three)
    fade_edges(cr, t, a, b)


def s4(cr, t):  # Bo: part nobody tells you; built on the site of a Union fort; soldiers then students
    i = 4
    a, b = scene_bounds(i)
    tj = beat(i, "Jubilee Hall went"); tg = beat(i, "Ground that"); th = beat(i, "would now")

    def zero():
        bg(cr)
        bo(cr, 960, 1020, 0.55, t, pose="think", wide=0.6, brow=0.8)
        text(cr, "Here's the part nobody tells you...", W / 2, 180, 68, MAROON)
    layer(cr, 1 - prog(t, tj - 0.1, 0.3), zero)

    def one():
        bg(cr, (0.86, 0.80, 0.70), BG2); ground(cr, 880, (0.62, 0.60, 0.42))
        fort(cr, 1080, 885, 1.05)
        for k, x in enumerate((230, 400, 1720)):
            soldier(cr, x, 965, 0.95, t, k)
        pop_text(cr, "A UNION ARMY FORT", 900, 190, 104, t, beat(i, "a Union Army fort"), color=NAVY, outline=(1, 1, 1))
    layer(cr, prog(t, tj, 0.35) * (1 - prog(t, th - 0.05, 0.6)), one)

    def two():
        bg(cr, SKY, BG); ground(cr, 940, (0.55, 0.70, 0.45))
        jubilee_hall(cr, 1240, 942, 0.98)
        pop_text(cr, "NOW: STUDENTS", 480, 330, 88, t, beat(i, "hold students."), color=FISK_BLUE, outline=(1, 1, 1))
        for k in range(4):   # 1870s students
            (woman if k % 2 == 0 else man)(cr, 190 + k * 185, 985, 0.98, t + k,
                                           **({'dress': DRESSES[k]} if k % 2 == 0 else {'suit': COATS[k]}))
    layer(cr, prog(t, th - 0.05, 0.6), two)
    fade_edges(cr, t, a, b)


def s5(cr, t):  # January 1876 dedicated; six stories, first permanent building; portrait, gift from Queen Victoria
    i = 5
    a, b = scene_bounds(i)
    tp = beat(i, "And inside"); t6 = beat(i, "Six stories")

    def one():
        bg(cr, SKY, BG); ground(cr, 940, (0.55, 0.70, 0.45))
        jubilee_hall(cr, 1230, 942, 1.0, 0.15 + 0.85 * prog(t, a + 0.1, 2.0))
        layer(cr, 1 - prog(t, t6 - 0.1, 0.3), lambda: (
            pop_text(cr, "JANUARY", 430, 330, 100, t, a + 0.15, color=TEXT, outline=(1, 1, 1)),
            pop_text(cr, "1876", 430, 500, 180, t, beat(i, "eighteen seventy-six,"), color=MAROON, outline=(1, 1, 1))))
        for k in range(6):
            q = prog(t, t6 + k * 0.13, 0.3)
            if q > 0:
                y = 942 - 452 + (5 - k) * 75 + 32
                cr.arc(770, y, 31 * back_out(q), 0, 2 * math.pi); cr.set_source_rgb(*GOLDC); cr.fill_preserve()
                cr.set_source_rgb(*INK); cr.set_line_width(4); cr.stroke()
                text(cr, str(k + 1), 770, y + 15, 42, INK, alpha=q)
        pop_text(cr, "6 STORIES", 430, 380, 104, t, t6, color=MAROON, outline=(1, 1, 1))
        pop_text(cr, "Fisk's first", 430, 520, 68, t, beat(i, "first permanent"), color=FISK_BLUE, outline=(1, 1, 1))
        pop_text(cr, "permanent building", 430, 605, 58, t, beat(i, "first permanent"), color=FISK_BLUE, outline=(1, 1, 1))
        singers(cr, 420, 1010, 0.46, t, gap=130, pose="sing")
    layer(cr, 1 - prog(t, tp - 0.1, 0.35), one)

    def two():
        cr.set_source_rgb(0.52, 0.20, 0.22); cr.paint()
        for x in range(0, W, 120):
            cr.rectangle(x, 0, 56, 900); cr.set_source_rgba(0, 0, 0, 0.05); cr.fill()
        cr.rectangle(0, 880, W, 200); cr.set_source_rgb(*WOOD); cr.fill()
        cr.rectangle(0, 866, W, 20); cr.set_source_rgb(*WOOD_DK); cr.fill()
        portrait(cr, 1130, 470, 1080, 560, t, prog(t, tp + 0.1, 0.5))
        tq = beat(i, "a gift from")
        q = prog(t, tq, 0.4)
        if q > 0:
            woman(cr, 330, 960, 1.2 * back_out(q), t, dress=(0.08, 0.08, 0.10), skin=SKIN_LT, hair=(0.35, 0.28, 0.22),
                  crown=True, veil=True, pose="rest", pose_to="point", pose_t=prog(t, tq + 0.3, 0.5))
        name_tag(cr, "QUEEN VICTORIA", "", 350, 970, prog(t, beat(i, "Queen Victoria."), 0.4), 44)
        name_tag(cr, "THE JUBILEE SINGERS", "", 1130, 905, prog(t, beat(i, "portrait of"), 0.4), 52)
    layer(cr, prog(t, tp, 0.4), two)
    fade_edges(cr, t, a, b)


def s6(cr, t):  # today: National Historic Landmark, first-year women live there; student voices; CTA (Bo)
    i = 6
    a, b = scene_bounds(i)
    tv = beat(i, "A building raised"); tq = beat(i, "Which H. B. C. U.")

    def one():
        bg(cr, (0.62, 0.80, 0.94), BG); ground(cr, 940, (0.50, 0.70, 0.42))
        jubilee_hall(cr, 1260, 942, 1.0)
        badge(cr, 420, 330, 235, "NATIONAL", "LANDMARK", prog(t, beat(i, "National Historic"), 0.45) * (1 if t < tv else 0))
        tf = beat(i, "first-year women")
        for k in range(4):
            q = prog(t, tf + k * 0.12, 0.4)
            if q > 0 and t < tv + 0.2:
                student(cr, 190 + k * 170, 990, 0.98 * back_out(q), t, k)
        if t > tv:
            singers(cr, 560, 990, 0.72 * back_out(prog(t, tv, 0.5)), t, pose="sing", gap=118)
            notes_rise(cr, 620, 600, t, tv, n=7, spread=900)
            pop_text(cr, "RAISED BY SONG", 480, 330, 96, t, tv + 0.1, color=MAROON, outline=(1, 1, 1))
    layer(cr, 1 - prog(t, tq - 0.1, 0.35), one)

    def two():
        bg(cr)
        bo(cr, 420, 1020, 0.6, t, pose="point", pose_to="wave", pose_t=prog(t, tq + 1.2, 0.5), talk=t < P[i][1])
        text(cr, "Which HBCU building", 1220, 380, 78, TEXT)
        text(cr, "should we cover next?", 1220, 490, 72, MAROON)
        pop_text(cr, "Tell us in the comments", 1220, 650, 56, t, tq + 0.6)
        pop_text(cr, "THE YARD", 1220, 800, 90, t, tq + 1.0, color=GOLDC, outline=INK)
    layer(cr, prog(t, tq, 0.4), two)
    k = max(0, (t - (b - 0.8)) / 0.8)
    if k > 0:
        cr.set_source_rgba(*BG, k); cr.paint()
    else:
        k0 = 1 - clamp((t - a) / 0.3)
        if k0 > 0:
            cr.set_source_rgba(*BG, k0 * 0.9); cr.paint()


def thumb_hero(cr, x, y, r):
    """Hero object for thumbnails: Jubilee Hall."""
    jubilee_hall(cr, x, y + r * 1.0, r / 370.0)


SCENES = [s0, s1, s2, s3, s4, s5, s6]
