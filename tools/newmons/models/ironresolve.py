"""Iron Resolve (Water/Steel), the future paradox Keldeo, built from boxes after the art the user shared (artist and
name not given; our name).

A small robot pony of grey and blue armour on jointed legs. A tall blue sword-horn flecked with stars rises from its
brow, its head is a round red helm swept back into a ponytail, crowned with three feathers of teal, orange and pink,
over a blue pixel eye. Its tail is a plume of starry blue, and starry blue glows round its hooves.

Shiny: white armour, a gold helm and a magenta horn.

Front is -z, y is up. 37 units tall (to the horn); about 1.8 blocks.
"""
from __future__ import annotations

import math

from _boxmodel import Model, rod, spike
from _digibeast import quadruped
from _pgen1 import stars
from _regi import ellipsoid, lit
from _route import mix, pal, tone

HEIGHT = 37
SCALE = round(1.8 * 16 / HEIGHT, 3)
HITBOX = [1.2, 26 / 16]
KIND = "quadruped"
K = 4
LOOK = ("a small robot pony of grey and blue armour with a starry blue sword-horn, a round red helm and ponytail crowned "
        "with three coloured feathers, a starry tail and glowing starry hooves")

BASE = {"grey": (176, 180, 194), "grey_dark": (122, 126, 142), "blue": (90, 160, 230), "blue_dark": (60, 110, 180),
        "starry": (60, 110, 240), "star": (255, 255, 255), "red": (200, 90, 90), "red_dark": (150, 60, 66),
        "teal": (90, 210, 200), "orange": (250, 170, 60), "pink": (240, 90, 120), "eye": (60, 120, 220)}
SHINY = {"grey": (232, 234, 242), "grey_dark": (190, 192, 206), "red": (236, 196, 70), "red_dark": (196, 150, 40),
         "starry": (210, 70, 200), "blue": (170, 120, 230)}


def P(v):
    return pal(BASE, SHINY, v)


def solid(key, glow=False):
    def s(x, y, z, face, variant, **k):
        c = P(variant)[key]
        return (c, c) if glow else (tone(c, face), None)
    return s


def armourf(x, y, z, face, variant, **k):
    """Blue plates above, grey below."""
    p = P(variant)
    if y > 14.0 or face == "up":
        return lit(p["blue"], face, y, 16, 4), None
    return lit(p["grey"], face, y, 10, 6), None


def starf(x, y, z, face, variant, **k):
    p = P(variant)
    if stars(x, y, z, face, cell=1.0, r=0.22, prob=0.35):
        return p["star"], p["star"]
    return p["starry"], p["starry"]


def headf(x, y, z, face, variant, **k):
    p = P(variant)
    if face in ("east", "west") and abs(z + 15.6) < 0.8 and abs(y - 24.4) < 0.6:
        return p["eye"], p["eye"]
    return lit(p["grey"], face, y, 24, 3), None


def helmf(x, y, z, face, variant, **k):
    p = P(variant)
    return lit(p["red"] if y > 24.0 else p["red_dark"], face, y, 25, 3), None


def build() -> Model:
    m = Model("ironresolve")
    mats = {"skin": armourf, "belly": solid("grey_dark"), "neck": armourf, "head": headf, "leg_upper": armourf,
            "leg_lower": solid("grey"), "paw": starf, "claw": starf, "tail": starf}
    a = quadruped(m, mats, "ironresolve", length=16.0, body_y=12.0, body_rx=3.6, body_ry=3.6, chest_bulk=1.1,
                  neck=((0, 18, -9), (0, 22, -12)), head_len=7.0, head_w=2.4, head_h=3.0, snout=0.6, mouth_open=0,
                  leg_bulk=0.8, tail=((0, 14, 10), (0, 12, 14), (0, 9, 16)), tail_r=(1.8, 1.8, 1.4), toes=0,
                  claws=False)
    bd, hd = a["body"], a["head"]
    ellipsoid(m, hd, 0, 25.2, -11.0, 3.6, 3.4, 3.8, helmf, step=1)                  # round red helm
    for sx in (-1, 1):
        spike(m, hd, (0, 26.4, -7.6), (sx * 0.3, 0.2, 1), 2.4, 5.0, helmf, tip=1.6)  # ponytail
    for i, (key, dx) in enumerate((("teal", -1.0), ("orange", 0.0), ("pink", 1.0))):  # three feathers
        rod(m, hd, (dx, 28.0, -11.0 + i), (dx * 1.6 + 1.0, 32.0, -8.0 + i), 1.0, solid(key, True), extend=0.4, t2=2.0)
    rod(m, hd, (0, 26.0, -14.0), (0, 35.0, -18.0), 1.4, starf, extend=0.4, t2=3.6)   # the starry sword-horn
    spike(m, hd, (0, 35.0, -18.0), (0, 1, -0.45), 2.4, 3.0, starf, tip=1.0)
    m.box(hd, -1.8, 28.4, -16.0, 1.8, 29.4, -14.6, starf)                            # its crossguard
    for i in range(4):                                                           # a plume of starry tail
        spike(m, a["tail"], (0, 14.0, 10.0), ((i - 1.5) * 0.2, -0.8, 1), 2.0, 7.0 - i * 0.6, starf, tip=0.8)
    return m
