"""Iron Utopia (Ice/Psychic), the future paradox Kyurem, built from boxes after @goldmills_'s art (a commission; the
art's own name).

A sleek robot Kyurem stalking on four jointed legs, plated in pale grey and white over black joints. Its head is a
helm with a black visor glowing with a pink pixel eye, a yellow blade on its brow and frosted crests rising into pink
crystal tips. A great pale wing-blade sweeps back from its shoulders to two cones of glowing pink crystal, its tail
is a spiked drum trailing a pink cable, and shards of pink crystal float around it.

Shiny: dark steel with icy blue crystal.

Front is -z, y is up. 40 units tall (to the wing blade); about 3.4 blocks.
"""
from __future__ import annotations

import math

from _boxmodel import Model, rod, spike
from _digibeast import quadruped
from _pgen1 import CLEAR, smooth_path, stars
from _regi import lit
from _route import mix, pal, tone

HEIGHT = 40
SCALE = round(3.4 * 16 / HEIGHT, 3)
HITBOX = [2.6, 30 / 16]
KIND = "quadruped"
K = 3
LOOK = ("a sleek pale grey robot Kyurem with a black visor and pink pixel eye, frosted crests tipped with pink crystal, "
        "a great wing blade ending in pink crystal cones and a spiked drum tail")

BASE = {"grey": (176, 186, 196), "grey_dark": (120, 128, 140), "white": (240, 244, 248), "black": (40, 40, 46),
        "pink": (236, 150, 236), "pink_light": (255, 214, 255), "dot": (255, 255, 255), "yellow": (246, 214, 70),
        "frost": (200, 228, 240)}
SHINY = {"grey": (80, 86, 100), "grey_dark": (52, 56, 66), "white": (140, 150, 170), "pink": (120, 200, 255),
         "pink_light": (200, 236, 255)}
CRYSTALS = [(-12.0, 30.0, -6.0), (13.0, 32.0, 2.0), (-10.0, 8.0, 10.0), (12.0, 10.0, -10.0), (0.0, 38.0, 14.0)]


def P(v):
    return pal(BASE, SHINY, v)


def solid(key, glow=False):
    def s(x, y, z, face, variant, **k):
        c = P(variant)[key]
        return (c, c) if glow else (tone(c, face), None)
    return s


def platef(x, y, z, face, variant, **k):
    p = P(variant)
    if face == "up":
        return p["white"], None
    return lit(p["grey"], face, y, 16, 10), None


def crystalf(x, y, z, face, variant, **k):
    """Glowing pink crystal flecked with white dots."""
    p = P(variant)
    if stars(x, y, z, face, cell=1.0, r=0.22, prob=0.35):
        return p["dot"], p["dot"]
    return p["pink"], p["pink"]


def headf(x, y, z, face, variant, **k):
    p = P(variant)
    if face in ("north", "east", "west") and 25.0 < y < 27.0 and z < -21.0:
        if face != "north" and abs(z + 22.6) < 0.7 and ((y * 3) % 1.0 < 0.6):
            return p["pink"], p["pink"]
        return p["black"], None
    return platef(x, y, z, face, variant)


def shardf(cx, cy, s_):
    def s(x, y, z, face, variant, **k):
        p = P(variant)
        u, v = (x - cx) / s_, (y - cy) / s_
        if v < -0.8 or v > 1.0 - abs(u) * 1.8 or abs(u) > 0.9:
            return CLEAR
        return crystalf(x, y, z, face, variant)
    return s


def build() -> Model:
    m = Model("ironutopia")
    mats = {"skin": platef, "belly": solid("black"), "neck": platef, "head": headf, "leg_upper": platef,
            "leg_lower": platef, "paw": solid("grey_dark"), "claw": solid("grey_dark"), "tail": platef}
    a = quadruped(m, mats, "ironutopia", length=26.0, body_y=15.0, body_rx=5.0, body_ry=5.0, chest_bulk=1.1,
                  neck=((0, 21, -14), (0, 25, -18)), head_len=9.0, head_w=3.2, head_h=3.6, snout=0.6, mouth_open=4,
                  leg_bulk=1.1, tail=((0, 17, 15), (0, 17, 18)), tail_r=(3.0, 3.0))
    bd, hd = a["body"], a["head"]
    spike(m, hd, (0, a["skull_top"], -21.0), (0, 0.5, -1), 1.2, 4.0, solid("yellow"), tip=0.5)   # yellow brow blade
    for sx in (-1, 1):                                                           # frosted crests with pink tips
        rod(m, hd, (sx * 2.4, 27.0, -18.0), (sx * 6.4, 31.0, -14.0), 1.4, solid("frost"), extend=0.4, t2=3.0)
        spike(m, hd, (sx * 6.4, 31.0, -14.0), (sx * 0.8, 0.6, 0.6), 2.0, 4.0, crystalf, tip=0.8)
    wg = m.bone("wing_left", bd, (0, 20.0, -4.0))                                  # the great wing blade
    rod(m, wg, (0, 20.0, -4.0), (0, 32.0, 6.0), 2.0, platef, extend=0.6, t2=7.0)
    rod(m, wg, (0, 32.0, 6.0), (0, 36.0, 12.0), 1.8, platef, extend=0.6, t2=6.0)
    for dx in (-1.6, 1.6):
        spike(m, wg, (dx, 35.0, 12.0), (dx * 0.1, 0.4, 1), 3.0, 6.0, crystalf, tip=1.2)
    tl = a["tail"]                                                               # spiked drum + pink cable
    m.round_box(tl, 0, 19.0, 3.6, 2.4, 13.6, 20.4, platef, cut=1)
    for i in range(6):
        ang = 2 * math.pi * i / 6
        spike(m, tl, (math.cos(ang) * 3.6, 17.0 + math.sin(ang) * 3.4, 20.0), (math.cos(ang), math.sin(ang), 0.4), 1.6,
              3.4, solid("grey_dark"), tip=0.6)
    cp = smooth_path([(1.0, 17.0, 19.0), (4.0, 20.0, 14.0), (5.0, 24.0, 10.0), (3.0, 25.0, 6.0), (1.0, 22.0, 4.0)], 10)
    for p0, p1 in zip(cp, cp[1:]):
        rod(m, tl, p0, p1, 0.8, solid("pink", True), extend=0.3)
    fl = m.bone("ring_crystals", a["top"], (0, 20.0, 0))                            # floating pink shards
    for (cx, cy, cz) in CRYSTALS:
        m.box(fl, cx - 2.0, cy - 2.0, cz, cx + 2.0, cy + 2.0, cz, shardf(cx, cy, 2.0))
    return m
