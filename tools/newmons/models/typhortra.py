"""Typhortra (Dragon/Poison), the ancient paradox Thundurus, built from boxes after @artworks218_'s art (the art's own
name).

A long charcoal dragon on four sturdy legs, its belly and the front of its rising neck plated in cream, red stripes
down its tail. A great storm of purple cloud billows along its back in round puffs tipped with little spikes, curls
in spirals round its cheeks and chest, and sweeps up into cloud horns. Its crocodile snout bares fangs under a
glowering orange eye, its claws are red-orange, and its tail ends in purple fins jagged like lightning.

Shiny: a slate-blue body under teal clouds.

Front is -z, y is up. 45 units tall (to the cloud); about 3.0 blocks.
"""
from __future__ import annotations

import math

from _boxmodel import Model, rod, spike
from _digibeast import slab_z
from _pgen1 import CLEAR, smooth_path
from _regi import ellipsoid, lit
from _rotomform import bolt_shape
from _route import mix, pal, tone

HEIGHT = 45
SCALE = round(3.0 * 16 / HEIGHT, 3)
HITBOX = [2.2, 40 / 16]
KIND = "quadruped"
K = 3
LOOK = ("a long charcoal dragon with cream belly plates and a billowing purple storm cloud along its back, curling "
        "round its head, a fanged crocodile snout and lightning-jagged purple tail fins")

BASE = {"charcoal": (62, 58, 70), "charcoal_light": (92, 88, 102), "cream": (240, 232, 176), "red": (220, 80, 60),
        "cloud": (184, 140, 222), "cloud_dark": (140, 96, 186), "cloud_light": (214, 186, 240), "claw": (232, 100, 70),
        "eye": (250, 170, 40), "fang": (250, 250, 240)}
SHINY = {"charcoal": (60, 76, 104), "charcoal_light": (90, 108, 140), "cloud": (110, 210, 200),
         "cloud_dark": (60, 160, 160), "cloud_light": (170, 240, 230)}
BY = 15.0


def P(v):
    return pal(BASE, SHINY, v)


def solid(key, glow=False):
    def s(x, y, z, face, variant, **k):
        c = P(variant)[key]
        return (c, c) if glow else (tone(c, face), None)
    return s


def bodyf(x, y, z, face, variant, **k):
    """Charcoal hide, cream plates beneath."""
    p = P(variant)
    if face == "down" or (face in ("north", "east", "west") and y < BY - 2.6):
        return tone(p["cream"], face), None
    return lit(p["charcoal"], face, y, BY, 6), None


def neckf(x, y, z, face, variant, box=None, **k):
    """The neck: cream plates down its front (a rod pointing up shows its local "down" face to the front)."""
    p = P(variant)
    if face == "down":
        d = box.lo[2] + box.size[2] - z
        return (p["cream"] if d % 3.0 > 0.4 else mix(p["cream"], (0, 0, 0), 0.25)), None
    return tone(p["charcoal"], face), None


def cloudf(x, y, z, face, variant, **k):
    """Purple cloud with a curling spiral drawn on its sides."""
    p = P(variant)
    if face in ("east", "west", "north"):
        u = z if face != "north" else x
        r = math.hypot(u % 4.0 - 2.0, y % 4.0 - 2.0)
        a = math.atan2(y % 4.0 - 2.0, u % 4.0 - 2.0)
        if abs((r - a * 0.25) % 0.9) < 0.14 and r < 1.6:
            return p["cloud_dark"], None
    if face == "up":
        return p["cloud_light"], None
    return lit(p["cloud"], face, y, 30, 12), None


def headf(x, y, z, face, variant, **k):
    p = P(variant)
    if face in ("east", "west") and math.hypot(z + 16.6, y - 36.6) < 0.8:
        return p["eye"], p["eye"]
    if y < 34.6 and z < -16:
        return tone(p["cream"], face), None
    return lit(p["charcoal"], face, y, 36, 3), None


def tailf(x, y, z, face, variant, box=None, **k):
    p = P(variant)
    d = box.lo[2] + box.size[2] - z
    if face == "up" and d % 3.4 < 1.0:
        return p["red"], None
    return tone(p["charcoal"], face), None


def boltf(x0, y0, w, h, flip=False):
    def s(x, y, z, face, variant, **k):
        p = P(variant)
        u, v = (z - x0) / w, (y - y0) / h
        if flip:
            u = 1 - u
        if not (0 <= u <= 1 and 0 <= v <= 1) or not bolt_shape(u, v):
            return CLEAR
        return tone(p["cloud"], face), None
    return s


def build() -> Model:
    m = Model("typhortra")
    top = m.bone("typhortra", None, (0, 0, 0))
    bd = m.bone("body", top, (0, BY, 0))
    for z0, z1, rx, ry in ((-10, -5, 4.6, 5.4), (-5, 1, 4.8, 5.2), (1, 7, 4.6, 4.8), (7, 11, 4.0, 4.2)):
        slab_z(m, bd, 0, BY, z0, z1, rx, ry, bodyf)                                 # the long body
    nk = m.bone("neck", bd, (0, BY + 3.0, -8.0))
    pts = smooth_path([(0, BY + 2.0, -8.0), (0, BY + 10.0, -10.0), (0, BY + 17.0, -11.0), (0, BY + 20.0, -13.0)], 8)
    for i, (a, b) in enumerate(zip(pts, pts[1:])):
        rod(m, nk, a, b, round((6.0 - 1.8 * i / (len(pts) - 2)) * 2) / 2, neckf, extend=0.8)
    hd = m.bone("head", nk, (0, BY + 21.0, -13.0))
    m.round_box(hd, 0, -14.6, 3.0, 3.0, 34.0, 39.0, headf, cut=1)                    # skull
    m.round_box(hd, 0, -19.6, 2.2, 3.2, 33.6, 36.6, headf, cut=0.6)                  # crocodile snout
    for sx in (-1, 1):
        for i in range(3):
            spike(m, hd, (sx * 1.8, 33.8, -21.6 + i * 1.6), (sx * 0.1, -1, 0), 0.9, 2.0, solid("fang"))
    for i, (c, r) in enumerate((((0, 34.0, -4.0), 5.0), ((0, 38.0, 1.0), 4.6), ((0, 33.0, 6.0), 4.4),
                                ((0, 27.0, 10.0), 3.6), ((0, 28.0, -9.0), 4.4), ((0, 23.0, -2.0), 4.0))):
        ellipsoid(m, bd, c[0], c[1], c[2], r, r, r, cloudf, step=1)                  # cloud puffs along its back
        spike(m, bd, (c[0], c[1] + r * 0.9, c[2]), (0, 1, 0.2), 1.6, 3.0, cloudf, tip=0.6)
    for sx in (-1, 1):                                                           # curls round its cheeks and chest
        ellipsoid(m, hd, sx * 3.4, 34.4, -12.4, 1.8, 2.2, 2.2, cloudf, step=1)
        ellipsoid(m, bd, sx * 3.6, BY + 4.0, -10.6, 2.4, 3.0, 2.4, cloudf, step=1)
        rod(m, hd, (sx * 2.0, 38.6, -13.0), (sx * 3.4, 43.0, -10.0), 2.4, cloudf, extend=0.6)   # cloud horns
        spike(m, hd, (sx * 3.4, 43.0, -10.0), (sx * 0.4, 1, 0.6), 1.8, 3.0, cloudf, tip=0.6)
    for nm, sx, z in (("leg_front_left", 1, -6.0), ("leg_front_right", -1, -6.0), ("leg_back_left", 1, 7.0),
                      ("leg_back_right", -1, 7.0)):
        hip = (sx * 4.2, BY - 1.0, z)
        lg = m.bone(nm, top, hip)
        ellipsoid(m, lg, sx * 4.6, BY - 3.0, z, 2.4, 3.6, 2.8, bodyf, step=1)
        rod(m, lg, (sx * 4.8, BY - 4.0, z), (sx * 5.2, 1.4, z - 0.6), 3.0, solid("charcoal"), extend=0.6)
        m.box(lg, sx * 5.2 - 1.8, 0, z - 3.0, sx * 5.2 + 1.8, 1.8, z + 1.0, solid("charcoal"))
        for c in (-1, 0, 1):
            spike(m, lg, (sx * 5.2 + c * 1.1, 0.8, z - 3.0), (c * 0.25, -0.2, -1), 1.1, 2.2, solid("claw"), tip=0.5)
    tl = m.bone("tail", bd, (0, BY, 10.0))
    tp = smooth_path([(0, BY, 10.0), (0, BY + 1.0, 16.0), (0, BY + 4.0, 22.0), (0, BY + 9.0, 26.0)], 8)
    for i, (a, b) in enumerate(zip(tp, tp[1:])):
        rod(m, tl, a, b, round((5.0 - 3.0 * i / (len(tp) - 2)) * 2) / 2, tailf, extend=0.8)
    e = tp[-1]                                                                   # lightning-jagged fins
    m.box(tl, -0.2, e[1] - 2.0, e[2] - 4.0, -0.2, e[1] + 6.0, e[2] + 5.0, boltf(e[2] - 4.0, e[1] - 2.0, 9.0, 8.0))
    m.box(tl, -0.2, e[1] - 7.0, e[2] - 7.0, -0.2, e[1] - 1.0, e[2] + 1.0, boltf(e[2] - 7.0, e[1] - 7.0, 8.0, 6.0, True))
    return m
