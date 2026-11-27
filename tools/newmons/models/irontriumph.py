"""Iron Triumph (Fire/Steel), the future paradox Victini, built from boxes after @poketrainervb's art (no name given;
our name).

A sleek white Victini with its V grown into two long red blades swept up from its head, black inside, over sharp
blue eyes and a fanged grin. Its arms are round white mitts banded with red zigzags, a red scarf of a tail streams
behind it, and its legs taper into long red-and-white blades that roar with flame, red at the root and burning to
pink at their tips.

Shiny: black plating with gold blades and blue fire.

Front is -z, y is up. 42 units tall (flames to the V); about 1.2 blocks.
"""
from __future__ import annotations

import math

from _boxmodel import Model, rod, spike
from _pgen1 import CLEAR, smooth_path
from _regi import ellipsoid, lit
from _route import mix, pal, tone

HEIGHT = 42
SCALE = round(1.2 * 16 / HEIGHT, 3)
HITBOX = [0.8, 30 / 16]
KIND = "floater"
K = 4
LOOK = ("a sleek white robot Victini with a V of two long red blades, sharp blue eyes, round mitts banded in red "
        "zigzags, a red scarf tail and blade legs roaring with flame")

BASE = {"white": (246, 246, 250), "white_dark": (200, 200, 214), "red": (220, 40, 44), "red_dark": (160, 24, 30),
        "black": (36, 30, 34), "eye": (60, 160, 240), "eye_light": (170, 220, 255), "fang": (255, 255, 255),
        "flame": (240, 70, 40), "flame_mid": (255, 170, 60), "flame_tip": (255, 140, 200)}
SHINY = {"white": (56, 56, 66), "white_dark": (36, 36, 44), "red": (240, 190, 60), "red_dark": (190, 140, 30),
         "flame": (60, 120, 255), "flame_mid": (120, 200, 255), "flame_tip": (220, 240, 255)}
HY = 30.0


def P(v):
    return pal(BASE, SHINY, v)


def solid(key, glow=False):
    def s(x, y, z, face, variant, **k):
        c = P(variant)[key]
        return (c, c) if glow else (tone(c, face), None)
    return s


def headf(x, y, z, face, variant, **k):
    p = P(variant)
    if face == "north":
        for sx in (-1, 1):
            dx, dy = (x - sx * 1.9) * sx, y - (HY - 0.2)
            if 0 < dy + 0.5 * dx + 0.7 < 1.5 and abs(dx) < 1.2:
                return (p["eye_light"] if dx < -0.5 else p["eye"]), None
        if abs(y - (HY - 2.6)) < 0.25 and abs(x) < 1.2:
            return p["black"], None
        if 0.4 < x < 0.9 and HY - 3.2 < y < HY - 2.6:
            return p["fang"], None
    return lit(p["white"], face, y, HY, 4), None


def vbladef(x, y, z, face, variant, box=None, **k):
    """A V blade: red, black along its inner edge on its front (a rod pointing up shows its "down" face to the
    front)."""
    p = P(variant)
    cx = box.lo[0] + box.size[0] / 2
    cy = box.lo[1] + box.size[1] / 2
    if face in ("east", "west") and abs(y - cy) < box.size[1] * 0.2:
        return p["black"], None
    return tone(p["red"], face), None


def mittf(x, y, z, face, variant, **k):
    """A round white mitt banded with a red zigzag."""
    p = P(variant)
    zz = 0.5 * math.sin((z + x) * 2.2)
    if abs(y - (21.0 + zz)) < 0.4:
        return p["red"], None
    return lit(p["white"], face, y, 21, 3), None


def legf(x, y, z, face, variant, box=None, **k):
    """A blade leg: white at its root turning red toward its point (rods: z runs back from the root)."""
    p = P(variant)
    d = (box.lo[2] + box.size[2] - z) / max(box.size[2], 0.01)
    return tone(p["red"] if d > 0.4 else p["white"], face), None


def flamef(x0, y0, w, h, side):
    """A trail of flame (an xy plane) roaring down from a blade's tip: a wavering ribbon, red to orange to pink."""
    def s(x, y, z, face, variant, **k):
        p = P(variant)
        v = (y0 - y) / h                                    # 0 at the tip of the blade, 1 at the flame's end
        if not 0 <= v <= 1:
            return CLEAR
        cx = x0 + side * v * w * 0.6 + math.sin(v * 9.0) * 0.8
        half = 2.4 * (1 - v) + 0.5
        if abs(x - cx) > half:
            return CLEAR
        c = p["flame"] if v < 0.3 else (p["flame_mid"] if v < 0.65 else p["flame_tip"])
        if abs(x - cx) < half * 0.4:
            c = mix(c, (255, 250, 220), 0.4)
        return c, c
    return s


def build() -> Model:
    m = Model("irontriumph")
    top = m.bone("irontriumph", None, (0, 0, 0))
    bd = m.bone("body", top, (0, 22.0, 0))
    ellipsoid(m, bd, 0, 23.0, 0.4, 2.8, 3.4, 2.4, solid("white"), step=1)            # body
    m.box(bd, -2.0, 24.0, -2.6, 2.0, 25.6, -2.0, solid("red"))                       # red collar
    hd = m.bone("head", bd, (0, 26.4, 0))
    ellipsoid(m, hd, 0, HY, -0.2, 4.0, 3.6, 3.8, headf, step=1)                     # head
    for nm, sx in (("ear_left", 1), ("ear_right", -1)):                          # the V of red blades
        er = m.bone(nm, hd, (sx * 1.0, HY + 3.0, 0))
        a, b = (sx * 1.0, HY + 3.0, 0.2), (sx * 9.4, HY + 17.0, 1.0)
        mid = tuple(p + (q - p) * 0.55 for p, q in zip(a, b))
        rod(m, er, a, mid, 1.6, vbladef, extend=0.4, t2=3.6)
        rod(m, er, mid, b, 1.2, vbladef, extend=0.4, t2=2.2)
        spike(m, er, (sx * 3.6, HY + 6.0, 0.4), (sx * 1, 0.2, 0.3), 1.6, 3.4, vbladef, tip=0.6)
    for nm, sx in (("arm_left", 1), ("arm_right", -1)):                          # round white mitts
        ar = m.bone(nm, bd, (sx * 2.6, 24.0, 0))
        rod(m, ar, (sx * 2.6, 24.0, 0.0), (sx * 5.0, 22.4, -0.6), 1.4, solid("white"), extend=0.3)
        ellipsoid(m, ar, sx * 6.6, 21.0, -0.8, 2.4, 2.8, 2.4, mittf, step=1)
        spike(m, ar, (sx * 6.6, 23.6, -0.8), (sx * 0.3, 1, 0), 1.2, 1.8, solid("red"), tip=0.5)
    tl = m.bone("tail", bd, (0, 22.0, 2.4))                                         # red scarf tail
    tp = smooth_path([(0, 22.0, 2.4), (2.6, 21.0, 5.0), (6.0, 22.0, 6.4), (9.0, 24.0, 6.0)], 8)
    for i, (a, b) in enumerate(zip(tp, tp[1:])):
        rod(m, tl, a, b, 1.0, solid("red"), extend=0.4, t2=max(1.0, 3.0 - i * 0.25))
    for nm, sx in (("leg_left", 1), ("leg_right", -1)):                          # blade legs roaring with flame
        lg = m.bone(nm, bd, (sx * 1.4, 20.0, 0))
        a, tip = (sx * 1.4, 20.0, 0.0), (sx * 7.0, 8.0, 0.4)
        rod(m, lg, a, tip, 1.6, legf, extend=0.4, t2=2.8)
        spike(m, lg, tip, (sx * 0.45, -1, 0.04), 1.4, 3.0, solid("red"), tip=0.5)
        x0 = min(sx * 7.6, sx * 7.6 + sx * 7.0)
        x1 = max(sx * 7.6, sx * 7.6 + sx * 7.0)
        m.box(lg, x0 - 2.0, 0.0, 0.4, x1 + 2.0, 8.0, 0.4, flamef(sx * 8.0, 8.0, 7.0, 8.0, sx))
    return m
