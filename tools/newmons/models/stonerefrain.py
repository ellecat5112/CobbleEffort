"""Stone Refrain (Rock/Fighting), the ancient paradox Meloetta, built from boxes after the art the user shared
(watermarked by its artist; our name).

A wild, cheerful Meloetta of the stone age. Its round white face has two little horns, a red lightning mark on the
brow and grinning orange eyes; long green hair fading to gold hangs round it, knotted with old bones. It brandishes a
stone-tipped spear on a wooden shaft, and below its head its body is a long white tail like a koi's, splashed with
orange and curling round into a split orange fin.

Shiny: blue hair and a golden-patched tail.

Front is -z, y is up. 34 units tall (to the spear's point); about 1.2 blocks.
"""
from __future__ import annotations

import math

from _boxmodel import Model, rod, spike
from _pgen1 import smooth_path
from _regi import ellipsoid, lit
from _route import mix, pal, tone

HEIGHT = 34
SCALE = round(1.2 * 16 / HEIGHT, 3)
HITBOX = [1.0, 24 / 16]
KIND = "floater"
K = 4
LOOK = ("a stone-age Meloetta with a horned white face, long green hair knotted with bones, a stone-tipped spear and a "
        "koi-like white tail splashed with orange")

BASE = {"white": (248, 246, 240), "white_dark": (214, 210, 200), "green": (150, 200, 110), "green_dark": (110, 160, 80),
        "gold": (236, 220, 140), "bone": (220, 216, 226), "red": (220, 70, 50), "orange": (236, 100, 40),
        "eye": (240, 150, 40), "dark": (50, 46, 50), "wood": (130, 96, 60), "stone": (110, 110, 116)}
SHINY = {"green": (110, 170, 230), "green_dark": (70, 120, 190), "gold": (200, 230, 250), "orange": (240, 190, 50)}
HY = 22.0


def P(v):
    return pal(BASE, SHINY, v)


def solid(key, glow=False):
    def s(x, y, z, face, variant, **k):
        c = P(variant)[key]
        return (c, c) if glow else (tone(c, face), None)
    return s


def facef(x, y, z, face, variant, **k):
    p = P(variant)
    if face == "north":
        for sx in (-1, 1):
            r = math.hypot(x - sx * 1.2, y - (HY - 0.2))
            if r < 0.7:
                return p["eye"], None
            if abs(y - (HY + 0.9 - abs(x - sx * 1.2) * 0.4)) < 0.15 and abs(x - sx * 1.2) < 0.9:
                return p["dark"], None
        if abs(x + 0.2 * (y - HY - 1.6)) < 0.3 and HY + 1.0 < y < HY + 2.4:
            return p["red"], None
        if abs(y - (HY - 1.6)) < 0.15 and abs(x) < 0.6:
            return p["dark"], None
    return lit(p["white"], face, y, HY, 3), None


def hairf(x, y, z, face, variant, box=None, **k):
    """Green hair fading to gold toward its ends (rods: z runs back from the root)."""
    p = P(variant)
    d = (box.lo[2] + box.size[2] - z) / max(box.size[2], 0.01)
    return tone(mix(p["green"], p["gold"], max(0.0, (HY - y) / 10.0)), face), None


def tailf(x, y, z, face, variant, **k):
    """White, splashed with orange patches like a koi."""
    p = P(variant)
    if math.sin(x * 0.9 + y * 0.7) * math.sin(z * 0.8 - y * 0.5) > 0.4:
        return tone(p["orange"], face), None
    return lit(p["white"], face, y, 12, 8), None


def build() -> Model:
    m = Model("stonerefrain")
    top = m.bone("stonerefrain", None, (0, 0, 0))
    bd = m.bone("body", top, (0, 17.0, 0))
    hd = m.bone("head", bd, (0, 19.0, 0))
    ellipsoid(m, hd, 0, HY, -0.2, 3.2, 3.0, 3.0, facef, step=1)                      # round white face
    for sx in (-1, 1):
        spike(m, hd, (sx * 1.4, HY + 2.4, -0.6), (sx * 0.3, 1, 0), 1.0, 2.4, solid("white"), tip=0.4)   # little horns
    ellipsoid(m, hd, 0, HY + 1.0, 1.2, 3.6, 2.8, 3.0, solid("green"), step=1)                     # hair cap
    for sx in (-1, 1):                                                           # long hair, knotted with bones
        for j in range(3):
            root = (sx * (2.6 + j * 0.3), HY + 1.0, 0.6 + j * 1.0)
            end = (sx * (4.4 + j * 0.6), HY - 8.0 + j, 1.0 + j * 1.2)
            rod(m, hd, root, end, 1.8, hairf, extend=0.6, t2=1.6)
        b = (sx * 3.6, HY + 1.6, 1.4)
        rod(m, hd, (b[0] - sx * 1.6, b[1] + 1.0, b[2]), (b[0] + sx * 1.6, b[1] - 1.0, b[2]), 0.8, solid("bone"), extend=0.2)
        for e in ((b[0] - sx * 1.6, b[1] + 1.0, b[2]), (b[0] + sx * 1.6, b[1] - 1.0, b[2])):
            ellipsoid(m, hd, e[0], e[1], e[2], 0.6, 0.6, 0.6, solid("bone"), step=1)
    ar = m.bone("arm_left", bd, (2.4, 18.4, 0))                                      # arm brandishing the spear
    rod(m, ar, (2.4, 18.4, 0.0), (4.6, 21.0, -0.4), 1.4, solid("dark"), extend=0.3)
    ellipsoid(m, ar, 4.8, 21.4, -0.4, 1.0, 1.0, 1.0, solid("dark"), step=1)
    rod(m, ar, (2.6, 14.0, -0.4), (9.0, 32.0, -0.4), 0.8, solid("wood"), extend=0.2)
    spike(m, ar, (9.0, 32.0, -0.4), (0.33, 1, 0), 1.8, 4.0, solid("stone"), tip=0.8)
    tl = m.bone("tail", bd, (0, 17.0, 0))                                            # the curling koi tail
    pts = smooth_path([(0, 18.6, 0.4), (-1.4, 15.0, 0.8), (-2.8, 10.0, 1.0), (-2.0, 5.4, 0.8), (1.0, 3.0, 0.4),
                       (4.4, 4.0, 0.2), (5.6, 7.0, 0.0)], 14)
    for i, (a, b) in enumerate(zip(pts, pts[1:])):
        rod(m, tl, a, b, round((2.8 - 1.6 * i / (len(pts) - 2)) * 2) / 2, tailf, extend=0.5)
    e = pts[-1]
    for d in ((0.4, 1, 0), (1, 0.3, 0)):                                         # split orange fin
        spike(m, tl, e, d, 1.4, 3.6, solid("orange"), tip=0.5)
    return m
