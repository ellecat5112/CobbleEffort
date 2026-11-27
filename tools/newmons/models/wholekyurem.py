"""Whole Kyurem (Ice/Dragon), the ancient paradox Kyurem, built from boxes after the art the user shared (the art's own
name; artist not named).

The "original dragon" Kyurem, before it was ever split: a grey four-legged dragon buried under jagged crusts of pale
blue ice, shards bristling from its shoulders, back and legs like broken wings, its head locked in an icy crest
lit by yellow eyes. A long black cable of a tail sweeps out behind it to a glowing pink ring and a spike of ice.

Shiny: a sandy body under golden ice.

Front is -z, y is up. 34 units tall (to the shards); about 4.0 blocks.
"""
from __future__ import annotations

import math

from _boxmodel import Model, rod, spike
from _digibeast import quadruped
from _pgen1 import smooth_path
from _regi import _hash, ellipsoid, lit
from _route import mix, pal, tone

HEIGHT = 34
SCALE = round(4.0 * 16 / HEIGHT, 3)
HITBOX = [3.0, 36 / 16]
KIND = "quadruped"
K = 3
LOOK = ("a grey four-legged dragon buried under jagged crusts of pale blue ice bristling with shards, yellow eyes in an "
        "icy crest and a long black cable tail ending in a glowing pink ring")

BASE = {"grey": (96, 100, 110), "grey_dark": (64, 66, 76), "ice": (190, 226, 240), "ice_light": (236, 248, 255),
        "ice_dark": (130, 180, 206), "black": (34, 34, 40), "pink": (240, 110, 200), "yellow": (250, 220, 70)}
SHINY = {"grey": (150, 130, 100), "grey_dark": (110, 94, 70), "ice": (246, 220, 140), "ice_light": (255, 244, 200),
         "ice_dark": (210, 170, 90)}


def P(v):
    return pal(BASE, SHINY, v)


def solid(key, glow=False):
    def s(x, y, z, face, variant, **k):
        c = P(variant)[key]
        return (c, c) if glow else (tone(c, face), None)
    return s


def bodyf(x, y, z, face, variant, **k):
    """Grey hide crusted with patches of ice."""
    p = P(variant)
    n = math.sin(x * 0.5 + z * 0.4) * math.sin(y * 0.45 - z * 0.3)
    if n > 0.25:
        return iceface(face, p, y), None
    return lit(p["grey"], face, y, 18, 10), None


def iceface(face, p, y):
    if face == "up":
        return p["ice_light"]
    return p["ice"] if face in ("north", "east") else p["ice_dark"]


def icef(x, y, z, face, variant, **k):
    p = P(variant)
    return iceface(face, p, y), None


def headf(x, y, z, face, variant, **k):
    p = P(variant)
    if face in ("east", "west") and math.hypot(z + 24.6, y - 30.0) < 0.8:
        return p["yellow"], p["yellow"]
    return icef(x, y, z, face, variant)


def build() -> Model:
    m = Model("wholekyurem")
    mats = {"skin": bodyf, "belly": solid("grey_dark"), "neck": bodyf, "head": headf, "leg_upper": bodyf,
            "leg_lower": icef, "paw": icef, "claw": icef, "tail": solid("black")}
    a = quadruped(m, mats, "wholekyurem", length=30.0, body_y=18.0, body_rx=6.6, body_ry=6.4, chest_bulk=1.2,
                  neck=((0, 24, -16), (0, 28, -21)), head_len=10.0, head_w=3.6, head_h=4.0, snout=0.6, mouth_open=12,
                  teeth=4, leg_bulk=1.4, tail=((0, 20, 18), (4, 18, 26), (10, 16, 32)), tail_r=(2.0, 1.4, 1.2))
    bd, hd = a["body"], a["head"]
    for i in range(16):                                                          # jagged shards bristling on its back
        ang = _hash(i, 1) * math.pi - math.pi / 2
        z = -12.0 + i * 1.7
        base = (math.sin(ang) * 5.0, 22.0 + math.cos(ang) * 2.0, z)
        d = (math.sin(ang) * 0.9, 1.0, 0.4 + _hash(i, 2) * 0.4)
        spike(m, bd, base, d, 2.8, 7.0 + 9.0 * _hash(i, 3) * math.cos(ang), icef, tip=1.2)
    for sx in (-1, 1):                                                           # broken wings of ice at the shoulders
        for j, (d, L) in enumerate((((sx * 1.0, 1.0, 0.6), 16.0), ((sx * 1.0, 0.5, 1.0), 13.0))):
            spike(m, bd, (sx * 5.0, 23.0, -8.0 + j * 4.0), d, 3.6, L, icef, tip=1.4)
    for i, (dx, h) in enumerate(((0.0, 7.0), (-2.0, 5.0), (2.0, 5.0))):           # icy head crest
        spike(m, hd, (dx, a["skull_top"] - 0.4, -21.0), (dx * 0.2, 1, 0.6), 2.4, h, icef, tip=1.0)
    for nm in ("leg_front_left", "leg_front_right", "leg_back_left", "leg_back_right"):
        lg = a[nm]
        sx = 1 if lg["hip"][0] > 0 else -1
        spike(m, lg["bone"], lg["elbow"], (sx * 1.0, 0.5, 0.2), 2.4, 5.0, icef, tip=1.0)
    tl = a["tail"]                                                               # the long cable tail
    tp = smooth_path([(10, 16, 32), (16, 15, 35), (22, 17, 34), (26, 20, 30)], 8)
    for p0, p1 in zip(tp, tp[1:]):
        rod(m, tl, p0, p1, 1.4, solid("black"), extend=0.4)
    e = tp[-1]
    for i in range(10):                                                          # the glowing pink ring
        a0, a1 = 2 * math.pi * i / 10, 2 * math.pi * (i + 1) / 10
        rod(m, tl, (e[0], e[1] + math.cos(a0) * 2.6, e[2] + math.sin(a0) * 2.6),
            (e[0], e[1] + math.cos(a1) * 2.6, e[2] + math.sin(a1) * 2.6), 1.0, solid("pink", True), extend=0.2)
    spike(m, tl, e, (0.6, 0.5, -0.6), 1.6, 4.0, icef, tip=0.6)
    return m
