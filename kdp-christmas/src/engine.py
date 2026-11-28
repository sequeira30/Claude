"""Vector illustration engine for the Little Christmas Tales picture books.

Every element is drawn in a local coordinate system (translate + scale), so a
single "unit" equals 1% of the page width times the element scale. Origin of
characters is the centre of their feet / base.
"""
import math
import random
from reportlab.lib.colors import HexColor, Color, white, black

LINEART = False  # coloring-page mode: white fills, black outlines
LANG = "en"
LABELS = {"en": {"flour": "FLOUR", "sugar": "SUGAR"}, "pt": {"flour": "FARINHA", "sugar": "AÇÚCAR"}}


def set_lineart(v):
    global LINEART
    LINEART = v


def hx(c):
    return HexColor(c) if isinstance(c, str) else c


def darken(col, f=0.35):
    col = hx(col)
    return Color(col.red * (1 - f), col.green * (1 - f), col.blue * (1 - f))


def lighten(col, f=0.4):
    col = hx(col)
    return Color(col.red + (1 - col.red) * f, col.green + (1 - col.green) * f,
                 col.blue + (1 - col.blue) * f)


# ---------------------------------------------------------------- primitives
def _style(c, col, outline=True, lw=0.35):
    if LINEART:
        c.setFillColor(white)
        c.setStrokeColor(black)
        c.setLineWidth(max(lw, 0.55))
        return 1
    c.setFillColor(hx(col))
    if outline:
        c.setStrokeColor(darken(col, 0.45))
        c.setLineWidth(lw)
        return 1
    return 0


def circ(c, x, y, r, col, outline=True, lw=0.35):
    s = _style(c, col, outline, lw)
    c.circle(x, y, r, stroke=s, fill=1)


def ell(c, cx, cy, rx, ry, col, outline=True, lw=0.35):
    s = _style(c, col, outline, lw)
    c.ellipse(cx - rx, cy - ry, cx + rx, cy + ry, stroke=s, fill=1)


def poly(c, pts, col, outline=True, lw=0.35, closed=True):
    s = _style(c, col, outline, lw)
    p = c.beginPath()
    p.moveTo(*pts[0])
    for pt in pts[1:]:
        p.lineTo(*pt)
    if closed:
        p.close()
    c.drawPath(p, stroke=s, fill=1 if closed else 0)


def rrect(c, x, y, w, h, r, col, outline=True, lw=0.35):
    s = _style(c, col, outline, lw)
    c.roundRect(x, y, w, h, r, stroke=s, fill=1)


def line(c, x1, y1, x2, y2, col="#3b2a2a", lw=0.5):
    c.setStrokeColor(black if LINEART else hx(col))
    c.setLineWidth(lw)
    c.setLineCap(1)
    c.line(x1, y1, x2, y2)


def arc(c, cx, cy, r, start, extent, col="#3b2a2a", lw=0.5):
    c.setStrokeColor(black if LINEART else hx(col))
    c.setLineWidth(lw)
    c.setLineCap(1)
    c.arc(cx - r, cy - r, cx + r, cy + r, start, extent)


def glow(c, x, y, r, col="#ffd76a", strength=1.0, rings=7):
    if LINEART:
        return
    c.saveState()
    c.setFillColor(hx(col))
    for i in range(rings, 0, -1):
        c.setFillAlpha(0.06 * strength)
        c.circle(x, y, r * i / rings, stroke=0, fill=1)
    c.restoreState()


def star_pts(cx, cy, ro, ri, n=5, rot=90):
    pts = []
    for i in range(n * 2):
        r = ro if i % 2 == 0 else ri
        a = math.radians(rot + i * 180 / n)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


class local:
    """Context manager: translate to (x,y) in page units, scale by s."""

    def __init__(self, c, x, y, s, U, flip=False):
        self.c, self.x, self.y, self.s, self.U, self.flip = c, x, y, s, U, flip

    def __enter__(self):
        self.c.saveState()
        self.c.translate(self.x * self.U, self.y * self.U)
        self.c.scale(self.s * self.U * (-1 if self.flip else 1), self.s * self.U)
        return self.c

    def __exit__(self, *a):
        self.c.restoreState()


# ---------------------------------------------------------------- faces
def face(c, cx, cy, r, mood="happy", eye=None):
    ink = "#2b1d1d"
    ex, ey, er = r * 0.36, cy + r * 0.12, max(r * 0.11, 0.35)
    if mood == "sleep":
        arc(c, cx - ex, ey, er * 1.3, 200, 140, ink, r * 0.06)
        arc(c, cx + ex, ey, er * 1.3, 200, 140, ink, r * 0.06)
    else:
        for sx in (-1, 1):
            circ(c, cx + sx * ex, ey, er * (1.25 if mood == "surprised" else 1), ink, False)
            if not LINEART:
                circ(c, cx + sx * ex + er * 0.35, ey + er * 0.35, er * 0.38, "#ffffff", False)
    if mood == "sad":
        for sx in (-1, 1):
            line(c, cx + sx * ex * 0.6, ey + er * 2.6, cx + sx * ex * 1.4, ey + er * 1.9, ink, r * 0.05)
    # blush
    if not LINEART:
        c.saveState()
        c.setFillAlpha(0.45)
        ell(c, cx - r * 0.58, cy - r * 0.12, r * 0.16, r * 0.1, "#ff8fa3", False)
        ell(c, cx + r * 0.58, cy - r * 0.12, r * 0.16, r * 0.1, "#ff8fa3", False)
        c.restoreState()
    my = cy - r * 0.22
    if mood in ("happy", "sleep"):
        arc(c, cx, my + r * 0.12, r * 0.2, 215, 110, ink, r * 0.06)
    elif mood == "big":
        s = _style(c, "#8a2a3a", False)
        c.wedge(cx - r * 0.22, my - r * 0.18, cx + r * 0.22, my + r * 0.2, 180, 180, stroke=0, fill=1)
    elif mood == "sad":
        arc(c, cx, my - r * 0.15, r * 0.17, 35, 110, ink, r * 0.06)
    elif mood == "surprised":
        circ(c, cx, my - r * 0.03, r * 0.09, "#5a2a2a", False)


# ---------------------------------------------------------------- backgrounds
SKIES = {
    "night": ["#0e1a3d", "#22356e", "#3d4f8f"],
    "dusk": ["#2b2d6b", "#6a4c93", "#e58f9a"],
    "day": ["#7ec8f2", "#b6e2f8", "#e8f6fd"],
    "storm": ["#2a3040", "#4a5468", "#7b869a"],
    "dark": ["#06080f", "#0d1224", "#141a33"],
    "cloud": ["#9fb3cf", "#c4d3e6", "#e6edf6"],
}


def sky(c, W, H, kind="night"):
    if LINEART:
        c.setFillColor(white)
        c.rect(0, 0, W, H, stroke=0, fill=1)
        return
    cols = [hx(x) for x in SKIES[kind]]
    c.linearGradient(0, H, 0, 0, cols, (0, 0.55, 1), extend=True)


def stars_bg(c, W, H, seed=1, n=70, ymin=0.35):
    if LINEART:
        return
    rnd = random.Random(seed)
    c.saveState()
    for _ in range(n):
        x, y = rnd.uniform(0, W), rnd.uniform(H * ymin, H)
        r = rnd.uniform(0.6, 1.8)
        c.setFillColor(hx("#fff6d5"))
        c.setFillAlpha(rnd.uniform(0.5, 1))
        c.circle(x, y, r, stroke=0, fill=1)
    c.restoreState()


def snowfall(c, W, H, seed=2, n=90, big=False):
    if LINEART:
        return
    rnd = random.Random(seed)
    c.saveState()
    for _ in range(n):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H)
        r = rnd.uniform(1.2, 4.5 if big else 3.0)
        c.setFillColor(white)
        c.setFillAlpha(rnd.uniform(0.55, 0.95))
        c.circle(x, y, r, stroke=0, fill=1)
    c.restoreState()


def ground(c, W, H, h=0.25, col="#f4f8ff", shade="#cfdcf2", seed=3):
    """Two layers of rolling snow hills; h = fraction of page height."""
    for layer, (cc, off) in enumerate(((shade, 0.04), (col, 0.0))):
        base = H * (h - off)
        p = c.beginPath()
        p.moveTo(0, 0)
        p.lineTo(0, base)
        rnd = random.Random(seed + layer)
        n = 4
        for i in range(n):
            x0 = W * i / n
            x1 = W * (i + 1) / n
            bump = H * rnd.uniform(0.015, 0.05) * (1 if layer else 1.3)
            p.curveTo(x0 + (x1 - x0) * 0.3, base + bump, x0 + (x1 - x0) * 0.7, base + bump, x1, base)
        p.lineTo(W, 0)
        p.close()
        if LINEART:
            c.setFillColor(white)
            c.setStrokeColor(black)
            c.setLineWidth(1.5)
            c.drawPath(p, stroke=1, fill=1)
        else:
            c.setFillColor(hx(cc))
            c.drawPath(p, stroke=0, fill=1)


def indoor(c, W, H, wall="#f3d9b1", floor="#b77b4b", floor_h=0.28, pattern="dots", warm=True):
    if LINEART:
        c.setFillColor(white)
        c.rect(0, 0, W, H, stroke=0, fill=1)
        c.setStrokeColor(black)
        c.setLineWidth(1.5)
        c.line(0, H * floor_h, W, H * floor_h)
        return
    c.setFillColor(hx(wall))
    c.rect(0, 0, W, H, stroke=0, fill=1)
    c.saveState()
    c.setFillColor(darken(wall, 0.08))
    if pattern == "dots":
        for i in range(0, 14):
            for j in range(0, 16):
                c.circle(W * (i + (j % 2) * 0.5) / 12, H * j / 14, 3, stroke=0, fill=1)
    elif pattern == "stripes":
        for i in range(0, 20, 2):
            c.rect(W * i / 20, 0, W / 20, H, stroke=0, fill=1)
    c.restoreState()
    c.setFillColor(hx(floor))
    c.rect(0, 0, W, H * floor_h, stroke=0, fill=1)
    c.setStrokeColor(darken(floor, 0.2))
    c.setLineWidth(1.2)
    for k in range(1, 5):
        y = H * floor_h * k / 5
        c.line(0, y, W, y)
    c.setFillColor(darken(floor, 0.3))
    c.rect(0, H * floor_h - 4, W, 8, stroke=0, fill=1)
    if warm:
        c.saveState()
        c.setFillColor(hx("#ffcf7a"))
        c.setFillAlpha(0.12)
        c.rect(0, 0, W, H, stroke=0, fill=1)
        c.restoreState()


def darken_overlay(c, W, H, a=0.55, col="#05070f"):
    if LINEART:
        return
    c.saveState()
    c.setFillColor(hx(col))
    c.setFillAlpha(a)
    c.rect(0, 0, W, H, stroke=0, fill=1)
    c.restoreState()


def cave_bg(c, W, H):
    if LINEART:
        c.setFillColor(white)
        c.rect(0, 0, W, H, stroke=0, fill=1)
        return
    c.setFillColor(hx("#3a2c2a"))
    c.rect(0, 0, W, H, stroke=0, fill=1)
    c.saveState()
    c.setFillColor(hx("#5a4440"))
    p = c.beginPath()
    p.moveTo(W * 0.05, 0)
    p.curveTo(W * 0.0, H * 1.1, W * 1.0, H * 1.1, W * 0.95, 0)
    p.close()
    c.drawPath(p, stroke=0, fill=1)
    c.setFillColor(hx("#7a5c4e"))
    c.rect(0, 0, W, H * 0.22, stroke=0, fill=1)
    c.restoreState()
    glow(c, W * 0.5, H * 0.3, W * 0.6, "#ffb347", 1.2, 9)


# ---------------------------------------------------------------- scenery
def tree(c, x, y, s, U, decorated=False, seed=0, snowy=True, col="#2f7d4f"):
    with local(c, x, y, s, U):
        poly(c, [(-1.6, 0), (1.6, 0), (1.6, 4), (-1.6, 4)], "#7a4b2a")
        layers = [(0, 4, 11, 13), (1, 10, 9, 10), (2, 15, 7, 8)]
        for i, base, hw, ht in layers:
            poly(c, [(-hw, base), (hw, base), (0, base + ht)], lighten(col, 0.08 * i))
            if snowy:
                tip = base + ht
                poly(c, [(-hw * 0.35, tip - ht * 0.32), (0, tip), (hw * 0.35, tip - ht * 0.32),
                         (hw * 0.15, tip - ht * 0.25), (0, tip - ht * 0.36), (-hw * 0.18, tip - ht * 0.26)],
                     "#ffffff", True, 0.2)
        if decorated:
            rnd = random.Random(seed)
            cols = ["#e63946", "#ffd166", "#4cc9f0", "#f28482", "#c77dff"]
            for _ in range(16):
                yy = rnd.uniform(6, 22)
                frac = 1 - (yy - 4) / 21
                xx = rnd.uniform(-9, 9) * frac
                col2 = rnd.choice(cols)
                if not LINEART:
                    glow(c, xx, yy, 1.6, col2, 0.8, 3)
                circ(c, xx, yy, 0.7, col2, True, 0.15)


def xmas_tree(c, x, y, s, U, topper=None, lit=True, seed=5):
    """Decorated indoor tree in a pot. topper: None|'star'|'new'|'dull'."""
    with local(c, x, y, s, U):
        poly(c, [(-4, 0), (4, 0), (5, 5), (-5, 5)], "#c0392b")
        rrect(c, -5.5, 4.5, 11, 1.5, 0.5, "#e74c3c")
        poly(c, [(-1.2, 6), (1.2, 6), (1.2, 8), (-1.2, 8)], "#7a4b2a")
        for i, (base, hw, ht) in enumerate(((8, 12, 12), (15, 10, 10), (21, 7.5, 8), (26, 5, 6))):
            poly(c, [(-hw, base), (hw, base), (0, base + ht)], lighten("#2e8b57", 0.07 * i))
        # garland
        c.setStrokeColor(black if LINEART else hx("#ffd166"))
        c.setLineWidth(0.4)
        for (y0, w0, y1, w1) in ((11, 10, 15.5, -8.5), (18, 8.5, 22, -6), (24, 6, 27.5, -4)):
            c.bezier(-w0, y0, -w0 * 0.2, y0 - 2, w0 * 0.2, y1 - 2, -w1, y1)
        rnd = random.Random(seed)
        cols = ["#e63946", "#ffd166", "#4cc9f0", "#ff70a6", "#c77dff", "#ffffff"]
        for _ in range(22):
            yy = rnd.uniform(9.5, 28)
            frac = max(0.1, 1 - (yy - 8) / 24)
            xx = rnd.uniform(-10.5, 10.5) * frac
            col2 = rnd.choice(cols)
            if lit:
                glow(c, xx, yy, 1.8, col2, 0.9, 3)
            circ(c, xx, yy, 0.8 if lit else 0.7, col2 if lit else darken(col2, 0.5), True, 0.15)
        if topper == "star":
            star_char(c, 0, 33.5, 0.55, 1, glowing=1.0, mood="happy", local_mode=True)
        elif topper == "new":
            if lit:
                glow(c, 0, 33.5, 5, "#7bdff2", 1, 4)
            poly(c, star_pts(0, 33.5, 3.6, 1.6), "#bde0fe" if lit else "#4a5568", True, 0.25)
        elif topper == "dull":
            poly(c, star_pts(0, 33.5, 3.4, 1.5), "#6b6b6b", True, 0.25)


def house(c, x, y, s, U, wall="#c8553d", roof="#5b3a29", lit=True, smoke=True):
    with local(c, x, y, s, U):
        poly(c, [(8, 22), (11, 22), (11, 30), (8, 30)], "#8d5a3b")
        poly(c, [(-14, 0), (14, 0), (14, 18), (-14, 18)], wall)
        poly(c, [(-17, 17), (17, 17), (0, 31)], roof)
        poly(c, [(-17, 17), (-11, 21.9), (-6, 20.5), (0, 24.5), (6, 21), (11, 22.5), (17, 17),
                 (0, 31)], "#ffffff", True, 0.2)
        poly(c, [(-17, 17), (17, 17), (0, 31)], roof)
        # snow cap on roof
        p = [(-17.5, 16.8), (0, 31.5), (17.5, 16.8), (15, 17.6), (12, 19), (9, 18.7), (5, 22.5),
             (0, 26), (-4, 23), (-8, 20.5), (-12, 19.6), (-15, 18)]
        poly(c, p, "#ffffff", True, 0.2)
        winc = "#ffd166" if lit else "#3d4a6b"
        for wx in (-9, 5):
            if lit:
                glow(c, wx + 2, 10, 7, "#ffcf6a", 0.9, 4)
            rrect(c, wx, 7, 4.5, 5.5, 0.5, winc, True, 0.3)
            line(c, wx + 2.25, 7, wx + 2.25, 12.5, "#7a4b2a", 0.3)
            line(c, wx, 9.75, wx + 4.5, 9.75, "#7a4b2a", 0.3)
        rrect(c, -2.5, 0, 5, 9, 2.4, "#6b3e26", True, 0.3)
        circ(c, 1.3, 4.5, 0.4, "#ffd166", False)
        if smoke and not LINEART:
            c.saveState()
            for i, (sx, sy, r) in enumerate(((9.5, 32, 1.6), (10.5, 35, 2.1), (9, 38.5, 2.6))):
                c.setFillColor(white)
                c.setFillAlpha(0.55 - i * 0.12)
                c.circle(sx, sy, r, stroke=0, fill=1)
            c.restoreState()


def moon(c, x, y, s, U):
    with local(c, x, y, s, U):
        glow(c, 0, 0, 12, "#fff3c4", 1.2, 6)
        circ(c, 0, 0, 5, "#fff6d8", False)
        if not LINEART:
            c.saveState()
            c.setFillAlpha(0.25)
            for (cx, cy, r) in ((-1.5, 1.2, 1.1), (1.8, -1, 0.8), (0.6, 2.3, 0.5)):
                circ(c, cx, cy, r, "#e0cf9a", False)
            c.restoreState()


def cloud(c, x, y, s, U, col="#ffffff", a=1.0):
    with local(c, x, y, s, U):
        c.saveState()
        if not LINEART:
            c.setFillAlpha(a)
        for (cx, cy, r) in ((-7, 0, 4.5), (-2, 2.5, 6), (4, 1.5, 5), (8.5, -0.5, 3.8), (1, -1.5, 5)):
            circ(c, cx, cy, r, col, LINEART)
        c.restoreState()


def wind(c, x, y, s, U):
    with local(c, x, y, s, U):
        col = "#ffffff"
        c.saveState()
        if not LINEART:
            c.setStrokeAlpha(0.8)
        for k, dy in enumerate((0, 4, 8)):
            c.setStrokeColor(black if LINEART else hx(col))
            c.setLineWidth(0.6)
            c.setLineCap(1)
            p = c.beginPath()
            p.moveTo(-14 + k * 2, dy)
            p.curveTo(-6, dy + 3, 4, dy - 3, 10 - k, dy)
            p.curveTo(14, dy + 2, 13, dy + 6, 9.5, dy + 5)
            c.drawPath(p, stroke=1, fill=0)
        c.restoreState()


def snowman(c, x, y, s, U, scarf="#e63946"):
    with local(c, x, y, s, U):
        circ(c, 0, 6, 7, "#ffffff")
        circ(c, 0, 16, 5.2, "#ffffff")
        circ(c, 0, 24, 4, "#ffffff")
        for yy in (14.5, 17):
            circ(c, 0, yy, 0.6, "#2b2d42", False)
        poly(c, [(0, 23.6), (4.5, 23), (0, 22.6)], "#f77f00", True, 0.2)
        circ(c, -1.4, 25, 0.5, "#2b2d42", False)
        circ(c, 1.4, 25, 0.5, "#2b2d42", False)
        arc(c, 0, 22.8, 1.4, 220, 100, "#2b2d42", 0.35)
        rrect(c, -4.2, 19.6, 8.4, 1.9, 0.8, scarf)
        poly(c, [(1.8, 20), (3.6, 20), (4.4, 15.5), (2.6, 15.5)], scarf)
        rrect(c, -4.5, 27.2, 9, 1.2, 0.3, "#2b2d42")
        rrect(c, -3, 28, 6, 4.5, 0.4, "#2b2d42")
        line(c, -4.5, 16.5, -10, 20, "#6b4226", 0.6)
        line(c, 4.5, 16.5, 10, 20.5, "#6b4226", 0.6)


def sparkle(c, x, y, s, U, col="#fff3b0"):
    with local(c, x, y, s, U):
        if not LINEART:
            glow(c, 0, 0, 3, col, 0.9, 3)
        poly(c, [(0, 3), (0.6, 0.6), (3, 0), (0.6, -0.6), (0, -3), (-0.6, -0.6), (-3, 0), (-0.6, 0.6)],
             col, LINEART, 0.2)


def sparkles(c, W, H, U, pts, col="#fff3b0"):
    for (x, y, s) in pts:
        sparkle(c, x, y, s, U, col)


def heart(c, x, y, s, U, col="#ff5d8f"):
    with local(c, x, y, s, U):
        p = c.beginPath()
        p.moveTo(0, -3)
        p.curveTo(-5, 1, -3, 5, 0, 2.5)
        p.curveTo(3, 5, 5, 1, 0, -3)
        p.close()
        st = _style(c, col, True, 0.25)
        c.drawPath(p, stroke=st, fill=1)


def gift(c, x, y, s, U, col="#e63946", ribbon="#ffd166"):
    with local(c, x, y, s, U):
        rrect(c, -4, 0, 8, 6.5, 0.4, col)
        rrect(c, -4.6, 6.2, 9.2, 2, 0.4, lighten(col, 0.15))
        poly(c, [(-0.7, 0), (0.7, 0), (0.7, 8.2), (-0.7, 8.2)], ribbon, True, 0.2)
        ell(c, -1.8, 9, 1.8, 1.0, ribbon, True, 0.2)
        ell(c, 1.8, 9, 1.8, 1.0, ribbon, True, 0.2)
        circ(c, 0, 8.8, 0.7, darken(ribbon, 0.1), True, 0.2)


def gift_pile(c, x, y, s, U, n=7, seed=4):
    rnd = random.Random(seed)
    cols = [("#e63946", "#ffd166"), ("#2a9d8f", "#ffffff"), ("#4361ee", "#ffd166"), ("#ff70a6", "#ffffff"),
            ("#f4a261", "#e63946"), ("#9b5de5", "#00f5d4"), ("#06d6a0", "#ef476f")]
    rows = [(n - n // 2, 0), (n // 2, 7)]
    k = 0
    for cnt, yy in ((max(1, (n + 1) // 2), 0), (n // 3, 7.5), (max(0, n - (n + 1) // 2 - n // 3), 15)):
        for i in range(cnt):
            col, rib = cols[k % len(cols)]
            k += 1
            xx = (i - (cnt - 1) / 2) * 8.6
            gift(c, x + xx * s, y + yy * s, s * rnd.uniform(0.85, 1.0), U, col, rib)


def lantern(c, x, y, s, U, lit=True):
    with local(c, x, y, s, U):
        if lit:
            glow(c, 0, 4, 16, "#ffcf6a", 1.4, 8)
        arc(c, 0, 9, 2.4, 0, 180, "#6b4226", 0.5)
        rrect(c, -3, 0, 6, 8, 1.6, "#fff3d6" if lit else "#c7d0d9", True, 0.3)
        rrect(c, -3.3, 7.6, 6.6, 1.4, 0.4, "#7a4b2a")
        rrect(c, -1, 1, 2, 3.5, 0.3, "#ffffff")
        if lit:
            ell(c, 0, 5.4, 0.7, 1.2, "#ffb703", False)


def candle(c, x, y, s, U):
    with local(c, x, y, s, U):
        glow(c, 0, 7, 14, "#ffcf6a", 1.3, 7)
        ell(c, 0, 0.4, 3.2, 1, "#c9a227")
        rrect(c, -1.2, 0.5, 2.4, 5.5, 0.4, "#fff3d6")
        ell(c, 0, 7.1, 0.75, 1.3, "#ffb703", False)
        ell(c, 0, 6.9, 0.35, 0.7, "#fff3b0", False)


def clock(c, x, y, s, U, hour=9, minute=0):
    with local(c, x, y, s, U):
        circ(c, 0, 0, 6, "#8d5a3b")
        circ(c, 0, 0, 5, "#fffaf0")
        for i in range(12):
            a = math.radians(90 - i * 30)
            line(c, 4.2 * math.cos(a), 4.2 * math.sin(a), 4.7 * math.cos(a), 4.7 * math.sin(a), "#3b2a2a", 0.35)
        ah = math.radians(90 - (hour % 12) * 30 - minute * 0.5)
        am = math.radians(90 - minute * 6)
        line(c, 0, 0, 2.6 * math.cos(ah), 2.6 * math.sin(ah), "#3b2a2a", 0.6)
        line(c, 0, 0, 3.8 * math.cos(am), 3.8 * math.sin(am), "#3b2a2a", 0.4)
        circ(c, 0, 0, 0.5, "#e63946", False)


def window(c, x, y, s, U, night=True, snow=True, flake=False):
    with local(c, x, y, s, U):
        rrect(c, -9, -1, 18, 2, 0.5, "#f1e3c8")
        rrect(c, -8, 0, 16, 18, 0.8, "#8d5a3b")
        if LINEART:
            rrect(c, -7, 1, 14, 16, 0.5, "#ffffff")
        else:
            c.saveState()
            p = c.beginPath()
            p.roundRect(-7, 1, 14, 16, 0.5)
            c.clipPath(p, stroke=0, fill=0)
            cols = [hx(v) for v in (SKIES["night"] if night else SKIES["day"])]
            c.linearGradient(0, 17, 0, 1, cols, (0, 0.5, 1), extend=True)
            if snow:
                rnd = random.Random(9)
                c.setFillColor(white)
                for _ in range(26):
                    c.setFillAlpha(rnd.uniform(0.5, 1))
                    c.circle(rnd.uniform(-7, 7), rnd.uniform(1, 17), rnd.uniform(0.15, 0.45), stroke=0, fill=1)
            c.restoreState()
        line(c, 0, 1, 0, 17, "#8d5a3b", 0.8)
        line(c, -7, 9, 7, 9, "#8d5a3b", 0.8)
        if flake:
            snowflake_char(c, 3.5, 12.5, 0.18, 1, mood="happy", local_mode=True)


def fireplace(c, x, y, s, U, lit=True, stockings=True):
    with local(c, x, y, s, U):
        rrect(c, -16, 0, 32, 20, 0.8, "#b5523b")
        if not LINEART:
            c.saveState()
            c.setStrokeColor(darken("#b5523b", 0.25))
            c.setLineWidth(0.25)
            for row in range(10):
                yy = row * 2
                c.line(-16, yy, 16, yy)
                for k in range(8):
                    xx = -16 + k * 4 + (2 if row % 2 else 0)
                    c.line(xx, yy, xx, yy + 2)
            c.restoreState()
        rrect(c, -18, 19, 36, 3, 0.6, "#7a4b2a")
        rrect(c, -9, 0, 18, 13, 6, "#2b1d1d")
        if lit:
            glow(c, 0, 4, 14, "#ff9f1c", 1.2, 6)
            for (fx, fh, col) in ((-3, 7, "#ff6b35"), (0, 9, "#ffb703"), (3, 6.5, "#ff6b35"), (0, 5, "#fff3b0")):
                poly(c, [(fx - 2.5, 1.5), (fx + 2.5, 1.5), (fx + 0.8, 1.5 + fh * 0.6), (fx, 1.5 + fh),
                         (fx - 0.8, 1.5 + fh * 0.6)], col, False)
        rrect(c, -6, 0.6, 12, 1.6, 0.8, "#6b4226")
        if stockings:
            for i, col in enumerate(("#e63946", "#2a9d8f", "#4361ee")):
                sx = -10 + i * 9.5
                rrect(c, sx - 1.8, 15.2, 4.4, 2, 0.4, "#ffffff")
                poly(c, [(sx - 1.4, 15.3), (sx + 2.2, 15.3), (sx + 2.2, 11), (sx + 4.8, 9.6), (sx + 4.4, 8),
                         (sx - 1.4, 8.8)], col)


def shelf(c, x, y, s, U, w=24):
    with local(c, x, y, s, U):
        rrect(c, -w / 2, 0, w, 1.6, 0.3, "#8d5a3b")
        poly(c, [(-w / 2 + 2, 0), (-w / 2 + 3.4, 0), (-w / 2 + 3.4, -3), (-w / 2 + 2, -1.6)], "#6b4226")
        poly(c, [(w / 2 - 2, 0), (w / 2 - 3.4, 0), (w / 2 - 3.4, -3), (w / 2 - 2, -1.6)], "#6b4226")


def deco_box(c, x, y, s, U):
    with local(c, x, y, s, U):
        poly(c, [(-11, 0), (11, 0), (11, 10), (-11, 10)], "#c49a6c")
        poly(c, [(-11, 10), (-14.5, 14), (-3, 14), (0, 10)], "#d9b38c")
        poly(c, [(11, 10), (14.5, 14), (3, 14), (0, 10)], "#b08354")
        line(c, -11, 5, 11, 5, "#8d6a44", 0.3)


def bed(c, x, y, s, U, quilt="#4cc9f0"):
    with local(c, x, y, s, U):
        rrect(c, -22, 0, 3, 22, 1, "#8d5a3b")
        rrect(c, 19, 0, 3, 14, 1, "#8d5a3b")
        rrect(c, -20, 5, 40, 6, 1, "#ffffff")
        rrect(c, -18, 10.5, 10, 5, 2.5, "#ffffff")


def quilt(c, x, y, s, U, col="#4cc9f0"):
    with local(c, x, y, s, U):
        rrect(c, -14, 5, 34, 9, 3, col)
        if not LINEART:
            for i in range(5):
                for j in range(2):
                    circ(c, -10 + i * 7, 8 + j * 3.4, 0.7, "#ffffff", False)


def bowl(c, x, y, s, U, col="#e9c46a", flour=True):
    with local(c, x, y, s, U):
        p = c.beginPath()
        p.moveTo(-12, 10)
        p.curveTo(-12, -2, 12, -2, 12, 10)
        p.close()
        st = _style(c, col, True, 0.35)
        c.drawPath(p, stroke=st, fill=1)
        ell(c, 0, 10, 12, 2, "#f8f1e3" if flour else darken(col, 0.2))
        line(c, 4, 10, 10, 19, "#8d5a3b", 1.0)


def flour_cloud(c, x, y, s, U):
    with local(c, x, y, s, U):
        c.saveState()
        if not LINEART:
            c.setFillAlpha(0.85)
        rnd = random.Random(11)
        for _ in range(16):
            circ(c, rnd.uniform(-14, 14), rnd.uniform(-6, 10), rnd.uniform(3, 6.5), "#fbf8f1", LINEART)
        c.restoreState()
        for _ in range(14):
            circ(c, rnd.uniform(-20, 20), rnd.uniform(-10, 16), rnd.uniform(0.3, 0.8), "#ffffff", False)


def smoke(c, x, y, s, U):
    with local(c, x, y, s, U):
        c.saveState()
        if not LINEART:
            c.setFillAlpha(0.6)
        for (cx, cy, r) in ((0, 0, 3), (2, 5, 4), (-1, 10, 5), (2.5, 16, 6)):
            circ(c, cx, cy, r, "#8d8d99", LINEART)
        c.restoreState()


def oven(c, x, y, s, U, smoky=False, glowing=True):
    with local(c, x, y, s, U):
        rrect(c, -10, 0, 20, 20, 1.5, "#d9534f")
        rrect(c, -8, 3, 16, 11, 1.2, "#2b1d1d")
        if glowing:
            glow(c, 0, 8, 7, "#ff9f1c", 0.8, 3)
            rrect(c, -7, 4, 14, 9, 1, "#ff9f1c" if not smoky else "#4a2f2f", False)
        rrect(c, -6, 14.8, 12, 1, 0.5, "#c0c0c0")
        for k in (-6, -2, 2, 6):
            circ(c, k, 17.6, 0.9, "#2b1d1d")
        if smoky:
            smoke(c, 0, 22, 1, 1)


def cookie(c, x, y, s, U, burnt=False, shape="star", sprinkles=True):
    with local(c, x, y, s, U):
        col = "#2b2420" if burnt else "#d4954b"
        if shape == "star":
            poly(c, star_pts(0, 0, 5, 2.6), col)
            if not burnt:
                poly(c, star_pts(0, 0, 4.1, 2.1), "#fff1e6", False)
                poly(c, star_pts(0, 0, 3.4, 1.8), col, False)
        elif shape == "tree":
            poly(c, [(-4, -4), (4, -4), (0, 5)], col)
        else:
            circ(c, 0, 0, 4, col)
        if sprinkles and not burnt:
            rnd = random.Random(int(x * 7 + y))
            for _ in range(8):
                circ(c, rnd.uniform(-1.8, 1.8), rnd.uniform(-1.8, 1.8), 0.32,
                     rnd.choice(["#e63946", "#4cc9f0", "#06d6a0", "#ffd166"]), False)


def giant_cookie(c, x, y, s, U, decorated=True):
    with local(c, x, y, s, U):
        if decorated:
            glow(c, 0, 0, 30, "#ffd166", 0.6, 6)
        poly(c, star_pts(0, 0, 22, 11), "#d4954b", True, 0.5)
        if decorated:
            poly(c, star_pts(0, 0, 19, 9.5), "#fff1e6", False)
            poly(c, star_pts(0, 0, 17, 8.5), "#e0a65f", False)
            rnd = random.Random(3)
            for _ in range(60):
                a = rnd.uniform(0, 2 * math.pi)
                r = rnd.uniform(0, 9)
                c.saveState()
                c.translate(r * math.cos(a), r * math.sin(a))
                c.rotate(rnd.uniform(0, 180))
                rrect(c, -0.7, -0.2, 1.4, 0.4, 0.2,
                      rnd.choice(["#e63946", "#4cc9f0", "#06d6a0", "#ffd166", "#c77dff"]), False)
                c.restoreState()
            circ(c, 0, 0, 2.4, "#d00000")
            if not LINEART:
                circ(c, -0.7, 0.8, 0.6, "#ff8a8a", False)


def table(c, x, y, s, U, w=40):
    with local(c, x, y, s, U):
        rrect(c, -w / 2, 12, w, 2.5, 0.6, "#a0673f")
        poly(c, [(-w / 2 + 2, 0), (-w / 2 + 4, 0), (-w / 2 + 4, 12), (-w / 2 + 2, 12)], "#7a4b2a")
        poly(c, [(w / 2 - 4, 0), (w / 2 - 2, 0), (w / 2 - 2, 12), (w / 2 - 4, 12)], "#7a4b2a")


def honey(c, x, y, s, U):
    with local(c, x, y, s, U):
        ell(c, 0, 3, 3.6, 3.4, "#e9a23b")
        rrect(c, -2.6, 5.8, 5.2, 1.6, 0.5, "#c97c1f")
        poly(c, [(-2.6, 5.8), (-1.6, 4.2), (-0.6, 5.8)], "#ffcf56", False)


def berries(c, x, y, s, U):
    with local(c, x, y, s, U):
        for (bx, by) in ((-1.5, 0.8), (0.4, 1.6), (1.6, 0.6), (0, 0)):
            circ(c, bx, by, 1.1, "#c1121f")
        poly(c, [(-0.8, 2.4), (1.8, 3.4), (0.6, 2.2)], "#2d6a4f", False)


def carrot(c, x, y, s, U, rot=20):
    with local(c, x, y, s, U):
        c.rotate(rot)
        poly(c, [(-1.2, 0), (1.2, 0), (0, -6)], "#f77f00")
        poly(c, [(0, 0), (-1.5, 2.5), (0, 1), (1.5, 2.6)], "#2d6a4f")


def notes(c, x, y, s, U, col="#ffffff"):
    with local(c, x, y, s, U):
        for (nx, ny) in ((0, 0), (5, 3), (10, 0.5)):
            ell(c, nx, ny, 1.1, 0.8, col)
            line(c, nx + 1, ny, nx + 1, ny + 4, col, 0.35)
            line(c, nx + 1, ny + 4, nx + 2.6, ny + 3.2, col, 0.35)


def zzz(c, x, y, s, U, col="#ffffff"):
    with local(c, x, y, s, U):
        c.setFillColor(black if LINEART else hx(col))
        for i, sz in enumerate((3, 4, 5)):
            c.setFont("Title", sz)
            c.drawString(i * 2.6, i * 3.2, "z")


def scroll(c, x, y, s, U):
    with local(c, x, y, s, U):
        rrect(c, -5, -8, 10, 16, 0.6, "#fff5dc")
        ell(c, 0, 8, 5.6, 1, "#e9d8a6")
        ell(c, 0, -8, 5.6, 1, "#e9d8a6")
        for k in range(6):
            line(c, -3.5, 5 - k * 2.2, 2.5, 5 - k * 2.2, "#9c8463", 0.3)
            line(c, 3, 5.2 - k * 2.2, 3.6, 4.6 - k * 2.2, "#2a9d8f", 0.3)


def pole(c, x, y, s, U):
    with local(c, x, y, s, U):
        rrect(c, -1.2, 0, 2.4, 26, 1, "#ffffff")
        for k in range(6):
            poly(c, [(-1.2, 2 + k * 4.2), (1.2, 3.2 + k * 4.2), (1.2, 4.6 + k * 4.2), (-1.2, 3.4 + k * 4.2)],
                 "#e63946", False)
        circ(c, 0, 27, 2, "#ffd166")


def bauble(c, x, y, s, U, col="#e63946", talk=True, mood="happy"):
    with local(c, x, y, s, U):
        line(c, 0, 5.5, 0, 9, "#c9a227", 0.3)
        rrect(c, -1, 4.2, 2, 1.6, 0.3, "#c9a227")
        circ(c, 0, 0, 4.6, col)
        if not LINEART:
            c.saveState()
            c.setFillAlpha(0.5)
            circ(c, -1.6, 1.8, 1.1, "#ffffff", False)
            c.restoreState()
        if talk:
            face(c, 0, -0.4, 3.6, mood)


def bell_char(c, x, y, s, U, mood="happy"):
    with local(c, x, y, s, U):
        p = c.beginPath()
        p.moveTo(-5.5, 0)
        p.curveTo(-4, 1.5, -4.2, 8, -2.5, 9.5)
        p.curveTo(-1, 11, 1, 11, 2.5, 9.5)
        p.curveTo(4.2, 8, 4, 1.5, 5.5, 0)
        p.close()
        st = _style(c, "#f4c430", True, 0.35)
        c.drawPath(p, stroke=st, fill=1)
        circ(c, 0, -0.6, 1.2, "#c9a227")
        ell(c, -3.5, 10.6, 2.2, 1.2, "#2d6a4f")
        ell(c, 3.5, 10.6, 2.2, 1.2, "#2d6a4f")
        circ(c, 0, 10.6, 1.0, "#d00000")
        face(c, 0, 5, 3.4, mood)


def glass_bird(c, x, y, s, U, mood="happy", col="#7bdff2", flip=False, belly=None):
    with local(c, x, y, s, U, flip):
        poly(c, [(4, 3), (9, 5.5), (8.5, 1.5)], darken(col, 0.15))
        ell(c, 0, 2.5, 5, 3.6, col)
        circ(c, -3.5, 5.5, 2.8, col)
        poly(c, [(-6, 5.8), (-8.2, 5.2), (-6, 4.6)], "#ffb703", True, 0.2)
        ell(c, -1.5 if belly else 1, 1.8 if belly else 2.6, 2.6, 1.6 if not belly else 2.2, belly or lighten(col, 0.4))
        circ(c, -4.1, 6, 0.45, "#2b1d1d", False)
        if not LINEART:
            c.saveState()
            c.setFillAlpha(0.6)
            circ(c, -1, 4.6, 0.9, "#ffffff", False)
            c.restoreState()
        line(c, -0.5, -1, -0.5, -2.2, "#c9a227", 0.35)
        line(c, 1, -1, 1, -2.2, "#c9a227", 0.35)


# ---------------------------------------------------------------- characters
def snowflake_char(c, x, y, s, U, mood="happy", col="#eaf6ff", local_mode=False):
    """Six-armed snowflake with a face. (x,y) is the centre."""
    cm = local(c, x, y, s, 1 if local_mode else U)
    with cm:
        glow(c, 0, 0, 14, "#cfeaff", 0.7, 4)
        for i in range(6):
            a = math.radians(90 + i * 60)
            ca, sa = math.cos(a), math.sin(a)
            c.setStrokeColor(black if LINEART else hx("#8ecae6"))
            c.setLineCap(1)
            c.setLineWidth(2.0)
            c.line(0, 0, 10 * ca, 10 * sa)
            c.setStrokeColor(white if LINEART else hx(col))
            c.setLineWidth(1.3)
            c.line(0, 0, 10 * ca, 10 * sa)
            for d, ln in ((5.5, 3), (8, 2)):
                bx, by = d * ca, d * sa
                for sgn in (-1, 1):
                    b = a + sgn * math.radians(45)
                    c.setStrokeColor(black if LINEART else hx("#8ecae6"))
                    c.setLineWidth(1.6)
                    c.line(bx, by, bx + ln * math.cos(b), by + ln * math.sin(b))
                    c.setStrokeColor(white if LINEART else hx(col))
                    c.setLineWidth(1.0)
                    c.line(bx, by, bx + ln * math.cos(b), by + ln * math.sin(b))
            circ(c, 10.4 * ca, 10.4 * sa, 0.9, col, True, 0.2)
        circ(c, 0, 0, 5, col, True, 0.4)
        face(c, 0, -0.2, 4, mood)


def star_char(c, x, y, s, U, glowing=0.0, mood="happy", dull=False, chipped=False, local_mode=False):
    cm = local(c, x, y, s, 1 if local_mode else U)
    with cm:
        if glowing > 0:
            glow(c, 0, 0, 10 + 22 * glowing, "#ffe066", 0.7 + glowing, 7)
        col = "#c9bfa0" if dull else ("#ffd23f" if glowing else "#f2c94c")
        pts = star_pts(0, 0, 9, 4.2)
        if chipped:
            pts[2] = (pts[2][0] * 0.8, pts[2][1] * 0.82)
        poly(c, pts, col, True, 0.45)
        if not dull and not LINEART:
            c.saveState()
            c.setFillAlpha(0.5)
            poly(c, star_pts(-0.5, 0.6, 5.5, 2.6), "#fff6c2", False)
            c.restoreState()
        face(c, 0, -0.6, 3.6, mood)


def bear(c, x, y, s, U, col="#8b5a3c", mood="happy", lantern_on=None, scarf=None, sleeping=False,
         flip=False):
    with local(c, x, y, s, U, flip):
        belly = lighten(col, 0.45)
        if sleeping:
            ell(c, 0, 6, 15, 7, col)
            circ(c, -12, 9, 7, col)
            circ(c, -17, 15, 2.6, col)
            circ(c, -7.5, 15, 2.6, col)
            ell(c, -12.5, 6.8, 3.6, 2.6, belly)
            circ(c, -12.5, 7.8, 1.1, "#2b1d1d", False)
            face(c, -12, 10, 5.2, "sleep")
            return
        # legs
        ell(c, -5, 2.5, 4, 3, col)
        ell(c, 5, 2.5, 4, 3, col)
        ell(c, 0, 11, 10, 10, col)
        ell(c, 0, 10, 6.4, 7, belly)
        # arms
        ell(c, -9.5, 12, 3, 5.2, col)
        ell(c, 9.5, 12, 3, 5.2, col)
        # head
        circ(c, -6.6, 28, 3.2, col)
        circ(c, 6.6, 28, 3.2, col)
        circ(c, -6.6, 28, 1.6, belly, False)
        circ(c, 6.6, 28, 1.6, belly, False)
        circ(c, 0, 23, 8.2, col)
        ell(c, 0, 20.6, 3.6, 2.8, belly)
        ell(c, 0, 21.8, 1.3, 0.9, "#2b1d1d", False)
        face(c, 0, 23.6, 6.5, mood)
        if scarf:
            rrect(c, -7, 15.6, 14, 2.4, 1, scarf)
            poly(c, [(3, 16), (6, 16), (7, 10.5), (4, 10.5)], scarf)
        if lantern_on:
            lantern(c, 11.5, 4, 0.8, 1, lit=True)
            line(c, 10, 12.5, 11.5, 11.4, "#6b4226", 0.5)


def fox(c, x, y, s, U, mood="happy", snowy=False, flip=False):
    with local(c, x, y, s, U, flip):
        col = "#e76f2a"
        # tail
        p = c.beginPath()
        p.moveTo(6, 3)
        p.curveTo(16, 2, 18, 12, 13, 16)
        p.curveTo(13, 10, 9, 7, 5, 7)
        p.close()
        st = _style(c, col, True, 0.35)
        c.drawPath(p, stroke=st, fill=1)
        circ(c, 13.6, 15, 2.2, "#ffffff" if not snowy else "#f4f8ff")
        ell(c, 0, 6, 6.5, 6.5, col)
        ell(c, 0, 5.5, 3.6, 4.6, "#fff1e6")
        ell(c, -3, 0.8, 2, 1.3, "#3b2a2a")
        ell(c, 3, 0.8, 2, 1.3, "#3b2a2a")
        poly(c, [(-7, 17), (-5.5, 25), (-1.5, 19.5)], col)
        poly(c, [(7, 17), (5.5, 25), (1.5, 19.5)], col)
        poly(c, [(-5.8, 18.5), (-5.3, 23), (-3.2, 19.6)], "#3b2a2a", False)
        poly(c, [(5.8, 18.5), (5.3, 23), (3.2, 19.6)], "#3b2a2a", False)
        circ(c, 0, 16, 7, col)
        poly(c, [(-6.8, 15), (0, 9.6), (6.8, 15), (3, 14.2), (0, 12.6), (-3, 14.2)], "#fff1e6", True, 0.2)
        ell(c, 0, 11.2, 1.1, 0.8, "#2b1d1d", False)
        face(c, 0, 16.8, 5.4, mood)
        if snowy:
            for (sx, sy) in ((11, 12), (15, 9), (12.5, 6)):
                circ(c, sx, sy, 1.2, "#ffffff", False)


def rabbit(c, x, y, s, U, col="#d9d9e3", mood="happy", flip=False):
    with local(c, x, y, s, U, flip):
        inner = "#ffc2d1"
        ell(c, -3.2, 24, 2, 7, col)
        ell(c, 3.2, 24, 2, 7, col)
        ell(c, -3.2, 24, 0.9, 5, inner, False)
        ell(c, 3.2, 24, 0.9, 5, inner, False)
        circ(c, 6.5, 4, 2.4, "#ffffff")
        ell(c, 0, 6, 6, 6.2, col)
        ell(c, 0, 5.5, 3.4, 4, lighten(col, 0.6))
        ell(c, -3, 0.8, 2.4, 1.3, col)
        ell(c, 3, 0.8, 2.4, 1.3, col)
        circ(c, 0, 15, 6, col)
        ell(c, 0, 12.6, 0.8, 0.6, "#ff8fa3", False)
        face(c, 0, 15.4, 4.8, mood)


def owl(c, x, y, s, U, col="#8d6346", mood="happy"):
    with local(c, x, y, s, U):
        poly(c, [(-6.5, 15), (-7.5, 20), (-3.5, 16.5)], col)
        poly(c, [(6.5, 15), (7.5, 20), (3.5, 16.5)], col)
        ell(c, 0, 8, 7, 9.5, col)
        ell(c, 0, 6.5, 4.6, 6, lighten(col, 0.5))
        ell(c, -6.8, 8, 2, 5, darken(col, 0.15))
        ell(c, 6.8, 8, 2, 5, darken(col, 0.15))
        for sx in (-1, 1):
            circ(c, sx * 2.9, 13, 2.8, "#fff8e8")
            if mood == "sleep":
                arc(c, sx * 2.9, 13.4, 1.3, 200, 140, "#2b1d1d", 0.45)
            else:
                circ(c, sx * 2.9, 13, 1.3, "#2b1d1d", False)
                if not LINEART:
                    circ(c, sx * 2.9 + 0.5, 13.5, 0.45, "#ffffff", False)
        poly(c, [(-0.9, 11.8), (0.9, 11.8), (0, 10)], "#f4a261", True, 0.2)
        for k in (-2.4, 0, 2.4):
            arc(c, k, 4.5, 0.9, 200, 140, darken(col, 0.2), 0.3)
        poly(c, [(-3.5, -0.8), (-1.5, -0.8), (-2.5, 0.8)], "#f4a261", True, 0.2)
        poly(c, [(1.5, -0.8), (3.5, -0.8), (2.5, 0.8)], "#f4a261", True, 0.2)


def mouse(c, x, y, s, U, col="#a7a2a9", shirt=None, apron=False, mood="happy", flour=False, flip=False,
          hat=False):
    with local(c, x, y, s, U, flip):
        inner = "#ffc2d1"
        c.setStrokeColor(black if LINEART else hx("#c98b98"))
        c.setLineWidth(0.6)
        c.setLineCap(1)
        p = c.beginPath()
        p.moveTo(4, 2)
        p.curveTo(10, 0, 12, 6, 9, 8)
        c.drawPath(p, stroke=1, fill=0)
        ell(c, -2.4, 0.6, 2, 1, inner)
        ell(c, 2.4, 0.6, 2, 1, inner)
        ell(c, 0, 5.5, 5, 5.5, col)
        if shirt:
            p = c.beginPath()
            p.moveTo(-4.8, 4.5)
            p.curveTo(-5, 10, 5, 10, 4.8, 4.5)
            p.curveTo(4, 1, -4, 1, -4.8, 4.5)
            p.close()
            st = _style(c, shirt, True, 0.3)
            c.drawPath(p, stroke=st, fill=1)
        if apron:
            rrect(c, -3.2, 1.4, 6.4, 7.4, 1.4, "#ffffff")
            heart(c, 0, 5, 0.35, 1, "#ff5d8f")
        circ(c, -5.2, 16.5, 3.6, col)
        circ(c, 5.2, 16.5, 3.6, col)
        circ(c, -5.2, 16.5, 2.2, inner, False)
        circ(c, 5.2, 16.5, 2.2, inner, False)
        circ(c, 0, 12.5, 5.6, col)
        circ(c, 0, 10.6, 0.8, "#ff8fa3", False)
        for sx in (-1, 1):
            line(c, sx * 1.6, 10.4, sx * 5, 11.2, "#5a5a5a", 0.18)
            line(c, sx * 1.6, 10.1, sx * 5, 9.6, "#5a5a5a", 0.18)
        face(c, 0, 12.8, 4.5, mood)
        if hat:
            ell(c, 0, 18, 4.4, 1.6, "#ffffff")
            for (hx_, hy_, r) in ((-2, 19.6, 2.2), (0.2, 20.6, 2.5), (2.3, 19.6, 2.1)):
                circ(c, hx_, hy_, r, "#ffffff")
        if flour and not LINEART:
            c.saveState()
            c.setFillAlpha(0.8)
            for (fx, fy, r) in ((-3, 14, 2.4), (2, 12, 2.0), (-1, 5, 3), (3, 6, 2), (0, 16, 2)):
                circ(c, fx, fy, r, "#ffffff", False)
            c.restoreState()


def deer(c, x, y, s, U, col="#a0673f", mood="happy", flip=False, bell=True):
    with local(c, x, y, s, U, flip):
        for lx in (-6, -3, 4, 7):
            rrect(c, lx - 1, 0, 2, 9, 0.8, darken(col, 0.1))
        ell(c, 0.5, 11, 9.5, 5.5, col)
        ell(c, 1, 10, 5.5, 3, lighten(col, 0.45))
        poly(c, [(-7, 12), (-5, 13), (-6.5, 19), (-9, 18)], col)
        # antlers
        for sgn in (-1, 1):
            bx = -7.5 + sgn * 2
            line(c, bx, 26, bx + sgn * 2.5, 31.5, "#6b4226", 0.8)
            line(c, bx + sgn * 1.2, 28.6, bx + sgn * 4.2, 29.4, "#6b4226", 0.7)
            line(c, bx + sgn * 2.1, 30.4, bx + sgn * 1.4, 33, "#6b4226", 0.6)
        ell(c, -11.5, 24, 2.6, 1.3, col)
        ell(c, -3.5, 24, 2.6, 1.3, col)
        circ(c, -7.5, 22, 4.8, col)
        ell(c, -7.5, 19, 2.8, 2.2, lighten(col, 0.45))
        circ(c, -7.5, 19.8, 1.0, "#2b1d1d", False)
        face(c, -7.5, 22.8, 3.8, mood)
        ell(c, 9.6, 13.5, 1.5, 1.2, lighten(col, 0.5))
        if bell:
            rrect(c, -10, 16.4, 5, 1.2, 0.5, "#e63946")
            circ(c, -7.5, 15.6, 0.9, "#ffd166")


def child(c, x, y, s, U, skin="#f1c27d", hair="#5a3825", sweater="#e63946", hat=None, mood="happy",
          hairstyle="short", arms="down", pants="#264653", glasses=False, adult=False, flip=False):
    sc = 1.3 if adult else 1.0
    with local(c, x, y, s * sc, U, flip):
        # legs
        rrect(c, -3.4, 0, 3, 8, 1.2, pants)
        rrect(c, 0.4, 0, 3, 8, 1.2, pants)
        ell(c, -2, 0.5, 2.3, 1.1, "#3b2a2a")
        ell(c, 2, 0.5, 2.3, 1.1, "#3b2a2a")
        # body
        rrect(c, -5.2, 6.5, 10.4, 10, 3.6, sweater)
        if not LINEART:
            line(c, -5, 9, 5, 9, lighten(sweater, 0.5), 0.6)
        # arms
        if arms == "up":
            rrect(c, -8.6, 14, 2.8, 7.5, 1.4, sweater)
            rrect(c, 5.8, 14, 2.8, 7.5, 1.4, sweater)
            circ(c, -7.2, 22, 1.6, skin)
            circ(c, 7.2, 22, 1.6, skin)
        elif arms == "hold":
            rrect(c, -6.6, 9.5, 2.8, 6.5, 1.4, sweater)
            rrect(c, 3.8, 9.5, 2.8, 6.5, 1.4, sweater)
            circ(c, -2.8, 10.6, 1.6, skin)
            circ(c, 2.8, 10.6, 1.6, skin)
            rrect(c, -4.5, 9.6, 6, 2.2, 1.1, sweater)
            rrect(c, -1.5, 9.6, 6, 2.2, 1.1, sweater)
        else:
            rrect(c, -7.4, 8, 2.8, 7.5, 1.4, sweater)
            rrect(c, 4.6, 8, 2.8, 7.5, 1.4, sweater)
            circ(c, -6, 7.8, 1.6, skin)
            circ(c, 6, 7.8, 1.6, skin)
        head_child(c, 0, 22.5, skin, hair, hat, mood, hairstyle, glasses)


def head_child(c, cx, cy, skin, hair, hat, mood, hairstyle, glasses=False):
    if hairstyle == "long":
        rrect(c, cx - 7.2, cy - 7, 14.4, 11, 4, hair)
    elif hairstyle == "bun":
        circ(c, cx, cy + 7.8, 2.8, hair)
    elif hairstyle == "curly":
        for k in range(9):
            a = math.radians(-20 + k * 25)
            circ(c, cx + 6.4 * math.cos(a), cy + 1 + 6.4 * math.sin(a), 2.6, hair)
    elif hairstyle == "puffs":
        circ(c, cx - 6.5, cy + 4.5, 3.2, hair)
        circ(c, cx + 6.5, cy + 4.5, 3.2, hair)
    circ(c, cx - 6.2, cy - 0.5, 1.4, skin)
    circ(c, cx + 6.2, cy - 0.5, 1.4, skin)
    circ(c, cx, cy, 6.3, skin)
    # fringe
    p = c.beginPath()
    p.moveTo(cx - 6.4, cy + 0.8)
    p.curveTo(cx - 6.6, cy + 8, cx + 6.6, cy + 8, cx + 6.4, cy + 0.8)
    p.curveTo(cx + 4, cy + 3.6, cx - 1, cy + 4.6, cx - 6.4, cy + 0.8)
    p.close()
    st = _style(c, hair, True, 0.3)
    c.drawPath(p, stroke=st, fill=1)
    face(c, cx, cy - 1, 5, mood)
    if glasses:
        c.setStrokeColor(black if LINEART else hx("#4a3a3a"))
        c.setLineWidth(0.35)
        c.circle(cx - 1.8, cy - 0.4, 1.5, stroke=1, fill=0)
        c.circle(cx + 1.8, cy - 0.4, 1.5, stroke=1, fill=0)
        c.line(cx - 0.3, cy - 0.2, cx + 0.3, cy - 0.2)
    if hat == "beanie":
        p = c.beginPath()
        p.moveTo(cx - 6.8, cy + 2.6)
        p.curveTo(cx - 6.8, cy + 10.5, cx + 6.8, cy + 10.5, cx + 6.8, cy + 2.6)
        p.close()
        st = _style(c, "#2a9d8f", True, 0.3)
        c.drawPath(p, stroke=st, fill=1)
        rrect(c, cx - 7.2, cy + 1.6, 14.4, 2.4, 1.2, "#ffffff")
        circ(c, cx, cy + 10.4, 1.9, "#ffffff")


def elf(c, x, y, s, U, skin="#f1c27d", suit="#2d9a4e", mood="happy", sleeping=False, arms="down", hair="#7a4b2a",
        flip=False):
    with local(c, x, y, s, U, flip):
        if sleeping:
            ell(c, 0, 4, 10, 4, suit)
            rrect(c, -10, 2.2, 6, 2.4, 1, "#ffd166")
            circ(c, -10, 7, 5.5, skin)
            poly(c, [(-15.4, 7.5), (-17.6, 10), (-15, 9.5)], skin)
            p = c.beginPath()
            p.moveTo(-14.8, 9.8)
            p.curveTo(-13, 14, -7, 14.4, -5, 10)
            p.close()
            st = _style(c, hair, True, 0.3)
            c.drawPath(p, stroke=st, fill=1)
            poly(c, [(-15, 10.2), (-5, 10.2), (-1.5, 17.5)], "#d62828")
            circ(c, -1.2, 17.8, 1.3, "#ffffff")
            rrect(c, -15.8, 9.4, 11.6, 1.8, 0.8, "#ffffff")
            face(c, -10, 6.6, 4.4, "sleep")
            return
        rrect(c, -3.2, 0, 2.8, 6, 1.1, "#d62828")
        rrect(c, 0.4, 0, 2.8, 6, 1.1, "#d62828")
        poly(c, [(-4.5, 0), (-1, 0), (-1, 1.6), (-5.6, 2.2)], "#3b2a2a")
        poly(c, [(1, 0), (4.5, 0), (5.6, 2.2), (1, 1.6)], "#3b2a2a")
        poly(c, [(-5.2, 5), (5.2, 5), (4.2, 14), (-4.2, 14)], suit)
        rrect(c, -5.2, 7.4, 10.4, 1.6, 0.4, "#3b2a2a")
        rrect(c, -1, 7.2, 2, 2, 0.3, "#ffd166")
        if arms == "up":
            rrect(c, -8, 11.5, 2.6, 7, 1.3, suit)
            rrect(c, 5.4, 11.5, 2.6, 7, 1.3, suit)
            circ(c, -6.7, 19, 1.5, skin)
            circ(c, 6.7, 19, 1.5, skin)
        else:
            rrect(c, -7, 6.5, 2.6, 7, 1.3, suit)
            rrect(c, 4.4, 6.5, 2.6, 7, 1.3, suit)
            circ(c, -5.7, 6.3, 1.5, skin)
            circ(c, 5.7, 6.3, 1.5, skin)
        poly(c, [(-5.4, 13.8), (5.4, 13.8), (3.6, 15.4), (0, 14.6), (-3.6, 15.4)], "#ffffff")
        poly(c, [(-5.6, 19), (-8.6, 22.5), (-5.2, 21.2)], skin)
        poly(c, [(5.6, 19), (8.6, 22.5), (5.2, 21.2)], skin)
        circ(c, 0, 19.5, 5.6, skin)
        p = c.beginPath()
        p.moveTo(-5.7, 20.5)
        p.curveTo(-5.6, 26, 5.6, 26, 5.7, 20.5)
        p.curveTo(3, 23, -2, 23.4, -5.7, 20.5)
        p.close()
        st = _style(c, hair, True, 0.3)
        c.drawPath(p, stroke=st, fill=1)
        poly(c, [(-6, 22.6), (6, 22.6), (4, 31), (9, 33.5)], "#d62828")
        circ(c, 9.2, 33.6, 1.5, "#ffffff")
        rrect(c, -6.6, 21.6, 13.2, 2.2, 1, "#ffffff")
        face(c, 0, 18.8, 4.4, mood)


def santa(c, x, y, s, U, mood="happy", flip=False):
    with local(c, x, y, s, U, flip):
        red = "#d62828"
        ell(c, -3.2, 0.8, 3, 1.4, "#2b1d1d")
        ell(c, 3.2, 0.8, 3, 1.4, "#2b1d1d")
        rrect(c, -5, 1, 4.2, 6, 1.4, red)
        rrect(c, 0.8, 1, 4.2, 6, 1.4, red)
        ell(c, 0, 12, 10, 8.6, red)
        rrect(c, -0.9, 3.4, 1.8, 13, 0.6, "#ffffff")
        rrect(c, -10, 9.6, 20, 2.6, 0.6, "#2b1d1d")
        rrect(c, -1.6, 9.3, 3.2, 3.2, 0.4, "#ffd166")
        ell(c, -10.5, 12.5, 2.8, 5.8, red)
        ell(c, 10.5, 12.5, 2.8, 5.8, red)
        circ(c, -10.8, 7.2, 2, "#ffffff")
        circ(c, 10.8, 7.2, 2, "#ffffff")
        skin = "#f6c9a8"
        circ(c, 0, 25, 6.3, skin)
        # beard
        p = c.beginPath()
        p.moveTo(-6.6, 25)
        p.curveTo(-7.5, 15, -2, 13.5, 0, 13.2)
        p.curveTo(2, 13.5, 7.5, 15, 6.6, 25)
        p.curveTo(4, 21.5, -4, 21.5, -6.6, 25)
        p.close()
        st = _style(c, "#ffffff", True, 0.3)
        c.drawPath(p, stroke=st, fill=1)
        ell(c, -1.8, 21.6, 2, 1.1, "#ffffff")
        ell(c, 1.8, 21.6, 2, 1.1, "#ffffff")
        circ(c, 0, 23.2, 1.1, "#f4978e")
        face(c, 0, 25.6, 4.6, mood)
        poly(c, [(-6.8, 28.6), (6.8, 28.6), (5, 35), (12, 33)], red)
        circ(c, 12, 32.6, 1.8, "#ffffff")
        rrect(c, -7.4, 27.4, 14.8, 2.8, 1.4, "#ffffff")


def sleigh(c, x, y, s, U, with_santa=True, with_elf=True, sack=True):
    with local(c, x, y, s, U):
        c.setStrokeColor(black if LINEART else hx("#c9a227"))
        c.setLineWidth(1.0)
        c.setLineCap(1)
        p = c.beginPath()
        p.moveTo(-16, 0)
        p.lineTo(14, 0)
        p.curveTo(19, 0, 19, 5, 15.5, 5)
        c.drawPath(p, stroke=1, fill=0)
        line(c, -10, 0, -10, 3, "#c9a227", 0.8)
        line(c, 8, 0, 8, 3, "#c9a227", 0.8)
        if sack:
            ell(c, -10, 14, 6.5, 6.5, "#a0522d")
            for i, col in enumerate(("#4361ee", "#06d6a0")):
                gift(c, -12 + i * 5, 18, 0.5, 1, col, "#ffd166")
        if with_santa:
            santa(c, -1, 6, 0.55, 1)
        if with_elf:
            elf(c, 7.5, 6, 0.45, 1, mood="big", arms="up")
        p = c.beginPath()
        p.moveTo(-17, 3)
        p.lineTo(-17, 14)
        p.curveTo(-17, 17, -14, 16, -13, 12)
        p.lineTo(13, 12)
        p.curveTo(16, 12, 17, 8, 15, 3)
        p.close()
        st = _style(c, "#c1121f", True, 0.45)
        c.drawPath(p, stroke=st, fill=1)
        c.setStrokeColor(black if LINEART else hx("#ffd166"))
        c.setLineWidth(0.6)
        c.bezier(-15, 5, -10, 10, 5, 10, 13, 5)


def bird(c, x, y, s, U, col="#8d6346", belly="#e85d3a", flip=False):
    glass_bird(c, x, y, s, U, col=col, belly=belly, flip=flip)


def cave_mouth(c, x, y, s, U, lit=True):
    with local(c, x, y, s, U):
        p = c.beginPath()
        p.moveTo(-30, 0)
        p.curveTo(-28, 30, 28, 30, 30, 0)
        p.close()
        st = _style(c, "#8a8580", True, 0.5)
        c.drawPath(p, stroke=st, fill=1)
        p = c.beginPath()
        p.moveTo(-26, 21)
        p.curveTo(-14, 28, 14, 28, 26, 21)
        p.curveTo(20, 24, -20, 24, -26, 21)
        p.close()
        c.setFillColor(white)
        c.drawPath(p, stroke=1 if LINEART else 0, fill=1)
        p = c.beginPath()
        p.moveTo(-12, 0)
        p.curveTo(-11, 17, 11, 17, 12, 0)
        p.close()
        st = _style(c, "#2b1d1d", False)
        c.drawPath(p, stroke=1 if LINEART else 0, fill=1)
        if lit:
            glow(c, 0, 5, 14, "#ffb347", 1.3, 6)


def kid_in_bed(c, x, y, s, U, mood="happy", quilt_col="#4cc9f0", **kid):
    with local(c, x, y, s, U):
        bed(c, 0, 0, 1, 1)
        head_child(c, -12, 17.5, kid.get("skin", "#f1c27d"), kid.get("hair", "#5a3825"), None, mood,
                   kid.get("hairstyle", "short"))
        quilt(c, 0, 0, 1, 1, quilt_col)


def mousehole(c, x, y, s, U):
    with local(c, x, y, s, U):
        p = c.beginPath()
        p.moveTo(-6, 0)
        p.curveTo(-6, 11, 6, 11, 6, 0)
        p.close()
        st = _style(c, "#2b1d1d", True, 0.6)
        c.drawPath(p, stroke=st, fill=1)
        if not LINEART:
            glow(c, 0, 3, 6, "#ffcf6a", 0.8, 3)


def flour_sack(c, x, y, s, U, label="FLOUR"):
    with local(c, x, y, s, U):
        p = c.beginPath()
        p.moveTo(-6, 0)
        p.curveTo(-8, 8, -6, 14, -4, 15)
        p.lineTo(4, 15)
        p.curveTo(6, 14, 8, 8, 6, 0)
        p.close()
        st = _style(c, "#efe3c8", True, 0.4)
        c.drawPath(p, stroke=st, fill=1)
        ell(c, 0, 15.4, 4.4, 1.2, "#fbf8f1")
        c.setFillColor(black if LINEART else hx("#9c6644"))
        c.setFont("Title", 2.4)
        c.setFont("Title", 2.4 if LANG == "en" else 1.9)
        c.drawCentredString(0, 6, LABELS[LANG].get(label, label))


def jar(c, x, y, s, U, col="#ffffff", label=None):
    with local(c, x, y, s, U):
        rrect(c, -3, 0, 6, 7, 1.2, col)
        rrect(c, -3.3, 6.6, 6.6, 1.6, 0.5, "#e76f51")


def drum(c, x, y, s, U, col="#e63946"):
    with local(c, x, y, s, U):
        rrect(c, -5, 0, 10, 7, 0.8, col)
        for k in range(5):
            line(c, -5 + k * 2.5, 0.5, -5 + (k + 1) * 2.5, 6.5, "#ffd166", 0.35)
        ell(c, 0, 7, 5, 1.4, "#fff8e8")
        line(c, 2, 8, 6, 12, "#8d5a3b", 0.5)
        circ(c, 6, 12, 0.7, "#ffd166")


def bush(c, x, y, s, U, col="#2f6d4f"):
    with local(c, x, y, s, U):
        for (bx, by, r) in ((-6, 4, 5), (0, 6, 6.5), (6, 4, 5)):
            circ(c, bx, by, r, col)
        for (bx, by, r) in ((-6, 8, 2.6), (0, 11.6, 3.2), (6, 8, 2.6)):
            ell(c, bx, by, r * 1.3, r * 0.6, "#ffffff", True, 0.2)


def aurora(c, W, H):
    if LINEART:
        return
    c.saveState()
    for i, (col, y0, a) in enumerate((("#3ddc97", 0.78, 0.22), ("#62e5c8", 0.7, 0.16), ("#b388eb", 0.86, 0.14))):
        c.setFillColor(hx(col))
        c.setFillAlpha(a)
        p = c.beginPath()
        p.moveTo(0, H * y0)
        p.curveTo(W * 0.3, H * (y0 + 0.12), W * 0.6, H * (y0 - 0.1), W, H * (y0 + 0.05))
        p.lineTo(W, H * (y0 - 0.07))
        p.curveTo(W * 0.6, H * (y0 - 0.2), W * 0.3, H * (y0 + 0.02), 0, H * (y0 - 0.1))
        p.close()
        c.drawPath(p, stroke=0, fill=1)
    c.restoreState()


def village(c, W, H, U, y=18):
    house(c, 14, y, 0.55, U, wall="#e76f51", roof="#6d3b47")
    house(c, 86, y + 1, 0.6, U, wall="#2a9d8f", roof="#264653")
    house(c, 34, y + 4, 0.42, U, wall="#f4a261", roof="#6d3b47", smoke=False)
    house(c, 68, y + 4, 0.44, U, wall="#e9c46a", roof="#5b3a29", smoke=False)
    pole(c, 50, y - 2, 0.9, U)
