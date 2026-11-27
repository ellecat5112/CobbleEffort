"""Eternal Overheating (Fire/Flying), the ancient paradox Reshiram, built from boxes after @amalryart's art (Brasto
region; the art's own name).

A feathered Reshiram of soft white plumage. Its great wings are ragged crescents of white feathers flushed with
glowing orange and pink from their roots, a crown of spiky white feathers sweeps back from its head over a green eye
and roaring jaws, and its tail streams into tongues of orange flame. Its arms and legs end in long pale claws.

Shiny: ash-grey plumage with blue fire.

Front is -z, y is up. 62 units tall (to the wing tips); about 4.6 blocks.
"""
from __future__ import annotations

import math

from _boxmodel import Model, rod, spike
from _pgen1 import CLEAR, inside, smooth_path
from _regi import lit
from _route import mix, pal, tone
from _tao import tao

HEIGHT = 62
SCALE = round(4.6 * 16 / HEIGHT, 3)
HITBOX = [2.6, 56 / 16]
KIND = "biped"
K = 3
LOOK = ("a feathered white Reshiram with ragged crescent wings flushed with glowing orange and pink, a crown of spiky "
        "feathers, roaring jaws and a tail streaming into orange flame")

BASE = {"white": (246, 244, 248), "white_dark": (206, 204, 216), "orange": (250, 160, 80), "pink": (246, 130, 150),
        "flame": (255, 140, 60), "flame_light": (255, 214, 140), "eye": (90, 200, 90), "mouth": (220, 110, 120),
        "claw": (220, 222, 232), "line": (190, 180, 196)}
SHINY = {"white": (200, 200, 208), "white_dark": (150, 150, 164), "orange": (90, 150, 255), "pink": (140, 120, 255),
         "flame": (80, 150, 255), "flame_light": (190, 230, 255)}
WING = [(4.0, 38.0), (9.0, 50.0), (16.0, 58.0), (24.0, 62.0), (22.0, 56.0), (29.0, 55.0), (26.0, 49.0),
        (32.0, 44.0), (26.0, 42.0), (30.0, 34.0), (23.0, 35.0), (24.0, 26.0), (17.0, 32.0), (12.0, 27.0), (9.0, 34.0)]


def P(v):
    return pal(BASE, SHINY, v)


def solid(key, glow=False):
    def s(x, y, z, face, variant, **k):
        c = P(variant)[key]
        return (c, c) if glow else (tone(c, face), None)
    return s


def plumef(x, y, z, face, variant, **k):
    """Soft white plumage, a little shaded in fine feather rows."""
    p = P(variant)
    if (y * 1.3 + abs(x) * 0.4) % 2.6 < 0.3 and face != "up":
        return mix(p["white"], p["white_dark"], 0.6), None
    return lit(p["white"], face, y, 34, 18), None


def headf(x, y, z, face, variant, **k):
    p = P(variant)
    if face in ("east", "west") and math.hypot(z + 7.6, y - 52.4) < 0.7:
        return p["eye"], p["eye"]
    return plumef(x, y, z, face, variant)


def wingf(side):
    """A ragged crescent wing of white feathers (an xy plane), flushed with glowing orange and pink at its root."""
    def s(x, y, z, face, variant, **k):
        p = P(variant)
        u = side * x
        if not inside(WING, u, y):
            return CLEAR
        r = math.hypot(u - 6.0, y - 40.0)
        if r < 12.0:
            t = r / 12.0
            c = mix(p["orange"], p["pink"], max(0.0, math.sin(u * 0.5 + y * 0.3)) * 0.6)
            c = mix(c, p["white"], t ** 2)
            return (c, c) if t < 0.7 else (c, None)
        if (u * 0.8 + y * 0.6) % 4.0 < 0.3:
            return p["line"], None
        return p["white"], None
    return s


def flamef(x, y, z, face, variant, box=None, **k):
    p = P(variant)
    d = (box.lo[2] + box.size[2] - z) / max(box.size[2], 0.01)
    c = mix(p["flame"], p["flame_light"], d)
    return c, c


def build() -> Model:
    m = Model("eternaloverheating")
    mats = {"skin": plumef, "head": headf, "claw": solid("claw"), "talon": solid("claw"), "tail_tip": flamef}
    a = tao(m, mats, "eternaloverheating", teeth=5)
    bd, hd = a["body"], a["head"]
    for nm, side in (("wing_left", 1), ("wing_right", -1)):                       # ragged crescent wings
        wg = m.bone(nm, bd, (side * 4.0, 40.0, 4.0))
        x0, x1 = sorted((side * 3.5, side * 32.5))
        m.box(wg, x0, 25.5, 4.6, x1, 62.5, 4.6, wingf(side))
    for i in range(7):                                                           # crown of spiky feathers
        ang = math.radians(-60 + i * 20)
        d = (math.sin(ang) * 0.7, 0.8, 1)
        spike(m, hd, (math.sin(ang) * 2.0, a["skull_top"] - 0.4, -6.0), d, 1.6, 6.0 + 2.0 * math.cos(ang), plumef,
              tip=0.8)
    for sx in (-1, 1):                                                           # feathered fluff at its chest
        for j in range(3):
            spike(m, bd, (sx * 3.0, 44.0 - j * 3.0, -6.0), (sx * 0.6, -0.6, -1), 1.6, 3.6, plumef, tip=0.6)
    tl = a["tail_tip"]                                                           # tongues of flame from its tail
    e = a["tail_end"]
    for j, d in enumerate(((0.6, 0.4, 1), (-0.6, 0.3, 1), (0, 1, 0.8), (0.3, -0.4, 1), (0, 0.2, 1), (-0.2, 0.7, 1))):
        spike(m, tl, e, d, 3.4, 12.0 - j * 1.2, flamef, tip=1.4)
    return m
