"""Iron Engine (Fire/Fairy), the future paradox Reshiram, built from boxes after @Je_Fakemon_San's art (the art's own
name).

A Reshiram rebuilt as a machine of white armour plates seamed with glowing red lines. A blue visor glows on its long
head, a mane of pink-red flame flecked with sparks streams back from its crown, and its great wings are broad curved
white blades. Its tail is a jet turbine banded in red that roars out a plume of pink-red fire.

Shiny: black armour with blue seams and flame.

Front is -z, y is up. 57 units tall (to the wings); about 4.4 blocks.
"""
from __future__ import annotations

import math

from _boxmodel import Model, rod, spike
from _pgen1 import CLEAR, stars
from _regi import lit
from _route import mix, pal, tone
from _tao import tao

HEIGHT = 57
SCALE = round(4.4 * 16 / HEIGHT, 3)
HITBOX = [2.6, 54 / 16]
KIND = "biped"
K = 3
LOOK = ("a white armoured robot Reshiram seamed with glowing red, a blue visor, a mane of pink-red flame, broad curved "
        "wing blades and a jet turbine tail roaring pink-red fire")

BASE = {"white": (240, 244, 248), "white_dark": (196, 202, 216), "seam": (240, 70, 90), "visor": (80, 170, 240),
        "flame": (250, 80, 110), "flame_light": (255, 170, 190), "spark": (255, 255, 255), "grey": (160, 166, 184),
        "claw": (110, 112, 126)}
SHINY = {"white": (56, 56, 66), "white_dark": (36, 36, 46), "seam": (80, 160, 255), "flame": (70, 130, 255),
         "flame_light": (170, 210, 255)}


def P(v):
    return pal(BASE, SHINY, v)


def solid(key, glow=False):
    def s(x, y, z, face, variant, **k):
        c = P(variant)[key]
        return (c, c) if glow else (tone(c, face), None)
    return s


def armourf(x, y, z, face, variant, **k):
    """White plates seamed with glowing red lines."""
    p = P(variant)
    if abs(math.sin(y * 0.5 + abs(x) * 0.3)) < 0.06 or (face == "north" and abs(abs(x) - 2.0) < 0.25 and y < 40):
        return p["seam"], p["seam"]
    if face == "up":
        return p["white"], None
    return lit(p["white"], face, y, 34, 18), None


def headf(x, y, z, face, variant, **k):
    p = P(variant)
    if face in ("east", "west", "north") and abs(y - 52.4) < 0.6 and z < -6.0:
        return p["visor"], p["visor"]
    return armourf(x, y, z, face, variant)


def flamef(x, y, z, face, variant, box=None, **k):
    """Pink-red flame flecked with white sparks (rods: z runs back from the root)."""
    p = P(variant)
    if stars(x, y, z, face, cell=1.2, r=0.2, prob=0.3):
        return p["spark"], p["spark"]
    d = (box.lo[2] + box.size[2] - z) / max(box.size[2], 0.01)
    c = mix(p["flame"], p["flame_light"], d)
    return c, c


def bladef(x, y, z, face, variant, box=None, **k):
    """A wing blade: white, a grey groove along it."""
    p = P(variant)
    cy = box.lo[1] + box.size[1] / 2
    if face in ("east", "west") and abs(y - cy - box.size[1] * 0.15) < 0.3:
        return p["grey"], None
    return tone(p["white"], face), None


def turbinef(x, y, z, face, variant, box=None, **k):
    p = P(variant)
    d = box.lo[2] + box.size[2] - z
    if d % 4.0 < 0.8:
        return p["seam"], p["seam"]
    return tone(p["white"], face), None


def build() -> Model:
    m = Model("ironengine")
    mats = {"skin": armourf, "belly": solid("white_dark"), "head": headf, "claw": solid("claw"),
            "talon": solid("claw"), "tail": turbinef, "tail_tip": turbinef}
    a = tao(m, mats, "ironengine", teeth=0, mouth_open=6)
    bd, hd = a["body"], a["head"]
    for nm, sx in (("wing_left", 1), ("wing_right", -1)):                        # broad curved wing blades
        wg = m.bone(nm, bd, (sx * 4.0, 42.0, 3.0))
        pts = [(sx * 4.0, 42.0, 3.0), (sx * 12.0, 50.0, 4.0), (sx * 22.0, 54.0, 6.0), (sx * 30.0, 52.0, 8.0)]
        for i, (p0, p1) in enumerate(zip(pts, pts[1:])):
            rod(m, wg, p0, p1, 1.6, bladef, extend=0.6, t2=9.0 - i * 1.6)
        low = [(sx * 6.0, 38.0, 4.0), (sx * 16.0, 42.0, 6.0), (sx * 27.0, 42.0, 8.0)]   # a second, lower blade
        for i, (p0, p1) in enumerate(zip(low, low[1:])):
            rod(m, wg, p0, p1, 1.4, bladef, extend=0.6, t2=5.0 - i * 1.4)
        for j in range(3):                                                       # its clawed fingertips
            spike(m, wg, pts[2], (sx * 0.4, -1, 0.1 * j), 1.4, 4.0 - j * 0.6, bladef, tip=0.6)
    for i in range(6):                                                           # mane of pink-red flame
        ang = math.radians(-50 + i * 20)
        spike(m, hd, (math.sin(ang) * 1.6, a["skull_top"] - 0.6, -3.0), (math.sin(ang) * 0.6, 0.6, 1), 2.0,
              7.0 + 2.0 * math.cos(ang), flamef, tip=1.0)
    spike(m, hd, (0, a["skull_top"], -5.0), (0, 1, 0.4), 1.4, 5.0, armourf, tip=0.6)  # crest horn
    tl = a["tail_tip"]                                                           # the turbine's plume of fire
    e = a["tail_end"]
    m.round_box(tl, e[0], e[2], 2.6, 2.6, e[1] - 2.6, e[1] + 2.6, turbinef, cut=1)
    for j, d in enumerate(((0, 0, 1), (0.4, 0.3, 1), (-0.4, 0.3, 1), (0, -0.3, 1))):
        spike(m, tl, (e[0], e[1], e[2] + 1.0), d, 3.0 - j * 0.4, 9.0 - j, flamef, tip=1.2)
    return m
