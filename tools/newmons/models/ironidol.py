"""Iron Idol (Steel/Fairy), the future paradox Meloetta, built from boxes after Void Arkana's art (the art's own name).

A robot pop idol: a glossy black head whose face is a screen of glowing cyan pixels, a cyan gem on its brow and round
speaker-ears with little spikes. Its "hair" is two long curving panels of cyan, dotted white and rimmed in black, that
sweep out and down past its feet. Its black body wears a grey skirt, its arms are black rods tipped in cyan, and it
floats on thin white legs.

Shiny: a white head with magenta panels.

Front is -z, y is up. 25 units tall; about 1.2 blocks.
"""
from __future__ import annotations

import math

from _boxmodel import Model, rod, spike
from _pgen1 import smooth_path
from _regi import ellipsoid, lit
from _route import mix, pal, tone

HEIGHT = 25
SCALE = round(1.2 * 16 / HEIGHT, 3)
HITBOX = [1.0, 26 / 16]
KIND = "floater"
K = 4
LOOK = ("a robot Meloetta with a black head whose face is a screen of cyan pixels, long curving cyan hair panels dotted "
        "white, a grey skirt, cyan-tipped arms and thin white legs")

BASE = {"black": (36, 36, 44), "black_light": (70, 72, 84), "cyan": (110, 220, 230), "cyan_dark": (60, 160, 180),
        "white": (246, 248, 252), "grey": (150, 154, 168), "pixel": (120, 240, 255)}
SHINY = {"black": (230, 230, 238), "black_light": (250, 250, 254), "cyan": (236, 120, 220), "cyan_dark": (190, 70, 170),
         "pixel": (255, 140, 230)}
HY = 22.0


def P(v):
    return pal(BASE, SHINY, v)


def solid(key, glow=False):
    def s(x, y, z, face, variant, **k):
        c = P(variant)[key]
        return (c, c) if glow else (tone(c, face), None)
    return s


def headf(x, y, z, face, variant, **k):
    """Glossy black; its face a screen of cyan pixels: two eyes and a smile."""
    p = P(variant)
    if face == "north":
        gx, gy = math.floor(x * 2.5), math.floor(y * 2.5)
        cx, cy = (gx + 0.5) / 2.5, (gy + 0.5) / 2.5
        on = False
        for sx in (-1, 1):
            if math.hypot(cx - sx * 1.3, cy - (HY + 0.2)) < 0.9:
                on = True
        if abs(math.hypot(cx, cy - (HY - 0.2)) - 1.6) < 0.25 and cy < HY - 1.2:
            on = True
        if on and (x * 2.5 - gx) < 0.8 and (y * 2.5 - gy) < 0.8:
            return p["pixel"], p["pixel"]
    if face == "up":
        return p["black_light"], None
    return lit(p["black"], face, y, HY, 3), None


def hairf(x, y, z, face, variant, box=None, **k):
    """A hair panel: cyan with white dots down its middle, rimmed in black (rods in the xy plane show their broad x
    faces to the front)."""
    p = P(variant)
    cy = box.lo[1] + box.size[1] / 2
    v = (y - cy) / (box.size[1] / 2)
    d = box.lo[2] + box.size[2] - z
    if abs(v) > 0.86:
        return p["black"], None
    if face in ("east", "west") and abs(v) < 0.3 and (d % 2.2) < 1.0:
        return p["white"], None
    return tone(p["cyan"], face), None


def build() -> Model:
    m = Model("ironidol")
    top = m.bone("ironidol", None, (0, 0, 0))
    bd = m.bone("body", top, (0, 15.0, 0))
    ellipsoid(m, bd, 0, 15.6, 0.0, 1.8, 2.4, 1.6, solid("black"), step=1)            # body
    m.round_box(bd, 0, 0.0, 2.8, 2.4, 11.6, 13.6, solid("grey"), cut=1)               # skirt
    hd = m.bone("head", bd, (0, 18.0, 0))
    ellipsoid(m, hd, 0, HY, 0.0, 3.4, 3.2, 3.2, headf, step=1)                       # the screen head
    spike(m, hd, (0, HY + 2.6, -2.2), (0, 1, -0.3), 1.2, 1.6, solid("cyan", True), tip=0.5)   # brow gem
    for sx in (-1, 1):
        ellipsoid(m, hd, sx * 3.6, HY + 1.6, 0.0, 1.0, 1.0, 1.0, solid("cyan"), step=1)   # speaker-ears
        spike(m, hd, (sx * 4.2, HY + 1.6, 0.0), (sx * 1, 0.4, 0), 0.8, 1.6, solid("black"))
        spike(m, hd, (sx * 2.2, HY + 2.6, 0.4), (sx * 0.6, 1, 0), 1.0, 2.2, solid("black"), tip=0.4)
        hr = m.bone("hair_left" if sx > 0 else "hair_right", hd, (sx * 3.0, HY + 1.0, 0.6))
        pts = smooth_path([(sx * 3.0, HY + 1.0, 0.6), (sx * 7.0, HY + 1.0, 0.8), (sx * 9.4, HY - 4.0, 0.8),
                           (sx * 9.6, HY - 12.0, 0.6), (sx * 8.6, HY - 19.0, 0.4)], 12)
        for i, (a, b) in enumerate(zip(pts, pts[1:])):
            rod(m, hr, a, b, 1.0, hairf, extend=0.5, t2=round((3.0 + 1.6 * math.sin(i / 11 * math.pi)) * 2) / 2)
    for nm, sx in (("arm_left", 1), ("arm_right", -1)):                          # black rod arms tipped in cyan
        ar = m.bone(nm, bd, (sx * 1.6, 16.6, 0))
        rod(m, ar, (sx * 1.6, 16.6, 0.0), (sx * 5.6, 15.0, -0.4), 1.0, solid("black"), extend=0.3)
        ellipsoid(m, ar, sx * 6.2, 14.8, -0.4, 0.8, 0.8, 0.8, solid("cyan", True), step=1)
    for nm, sx in (("leg_left", 1), ("leg_right", -1)):                          # thin white legs
        lg = m.bone(nm, bd, (sx * 0.8, 11.6, 0))
        rod(m, lg, (sx * 0.8, 11.6, 0.0), (sx * 1.4, 6.0, -0.4), 1.0, solid("white"), extend=0.3)
        spike(m, lg, (sx * 1.4, 6.0, -0.4), (sx * 0.1, -1, 0.1), 0.9, 3.0, solid("white"), tip=0.4)
    return m
