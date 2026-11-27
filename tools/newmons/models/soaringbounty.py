"""Soaring Bounty (Flying/Dragon), the ancient paradox Landorus, built from boxes after the art the user shared (artist
and name not given; our name).

A Landorus that rules the sky instead of the soil: a powerful orange body marked violet on its chest and rose on its
hips and legs, spreading two great orange wings whose long feathers are tipped violet. White cloud wraps its wrists
and ankles round rose claws, and its striped tail curls behind. Its head wears a white helm with a spiked crown and
violet horns over yellow eyes and a white beard.

Shiny: a sky-blue body with golden feather tips.

Front is -z, y is up. 74 units tall (to the wing tips); about 3.6 blocks.
"""
from __future__ import annotations

import math

from _boxmodel import Model, rod, spike
from _digibody import humanoid
from _pgen1 import CLEAR, smooth_path
from _regi import _hash, ellipsoid, lit
from _route import mix, pal, tone

HEIGHT = 74
SCALE = round(3.6 * 16 / HEIGHT, 3)
HITBOX = [2.0, 64 / 16]
KIND = "floater"
K = 3
LOOK = ("a winged Landorus: a powerful orange body marked violet and rose, great orange wings with violet-tipped "
        "feathers, white cloud round its wrists and ankles, a striped tail and a white spiked helm")

BASE = {"orange": (236, 146, 70), "orange_dark": (196, 110, 48), "violet": (100, 70, 170), "violet_light": (150, 120, 210),
        "rose": (226, 110, 120), "red": (200, 50, 70), "cloud": (246, 246, 250), "claw": (226, 120, 130),
        "helm": (232, 232, 240), "eye": (250, 220, 60), "line": (60, 40, 30), "blue": (60, 130, 220)}
SHINY = {"orange": (110, 180, 236), "orange_dark": (70, 140, 200), "violet": (240, 196, 70),
         "violet_light": (255, 226, 130)}


def P(v):
    return pal(BASE, SHINY, v)


def solid(key, glow=False):
    def s(x, y, z, face, variant, **k):
        c = P(variant)[key]
        return (c, c) if glow else (tone(c, face), None)
    return s


def skinf(x, y, z, face, variant, **k):
    """Orange, a violet mark on its chest, rose patches on its hips and legs, a blue spot on its belly."""
    p = P(variant)
    if face == "north" and 44.0 < y < 50.0 and abs(x) < 5.0 - (50.0 - y) * 0.6 and not (abs(x) < 0.8 and y > 48.0):
        return p["violet"], None
    if face == "north" and math.hypot(x, y - 38.0) < 0.9:
        return p["blue"], None
    if y < 31.0 and math.sin(x * 0.9 + y * 0.5) > 0.2:
        return tone(p["rose"], face), None
    return lit(p["orange"], face, y, 36, 20), None


def cloudf(x, y, z, face, variant, **k):
    p = P(variant)
    return lit(p["cloud"], face, y, 20, 20), None


def helmf(x, y, z, face, variant, **k):
    p = P(variant)
    if face == "north":
        for sx in (-1, 1):
            if math.hypot(x - sx * 1.2, y - 58.6) < 0.6:
                return p["eye"], p["eye"]
        if y < 57.6:
            return p["orange"], None
    return lit(p["helm"], face, y, 59, 3), None


def wingf(side):
    """A great wing (an xy plane): long orange feathers from the shoulder, each tipped violet, dark lines between."""
    cx, cy, n, rmax = side * 5.0, 50.0, 7, 30.0

    def s(x, y, z, face, variant, **k):
        p = P(variant)
        dx, dy = side * (x - cx), y - cy
        r = math.hypot(dx, dy)
        a = math.degrees(math.atan2(dy, dx))
        if not (-25 <= a <= 75) or r < 2.0:
            return CLEAR
        f = (a + 25) / 100 * n
        i = math.floor(f)
        off = f - i - 0.5
        R = rmax * (0.72 + 0.28 * math.sin(math.pi * (i + 0.5) / n)) * (1 - 0.6 * off * off)
        if r > R:
            return CLEAR
        if abs(off) > 0.44:
            return p["line"], None
        if r / R > 0.72:
            return p["violet"], None
        return mix(p["orange"], p["orange_dark"], abs(off)), None
    return s


def tailf(x, y, z, face, variant, box=None, **k):
    p = P(variant)
    d = box.lo[2] + box.size[2] - z
    if d % 2.6 < 0.8:
        return p["red"], None
    return tone(p["orange"], face), None


def cloudball(m, bone, c, n, r, seed):
    for i in range(n):
        a = 2 * math.pi * i / n
        q = (c[0] + math.cos(a) * r * 0.8, c[1] + math.sin(a * 2) * 0.8, c[2] + math.sin(a) * r * 0.8)
        ellipsoid(m, bone, q[0], q[1], q[2], r * 0.7, r * 0.7, r * 0.7, cloudf, step=1)


def build() -> Model:
    m = Model("soaringbounty")
    mats = {"skin": skinf, "hand": solid("orange"), "finger": solid("claw"), "foot": solid("orange"),
            "toe": solid("claw"), "neck": skinf}
    a = humanoid(m, mats, bulk=1.15, arm_bulk=1.05, leg_bulk=1.0, name="soaringbounty", fingers=3, toes=3)
    bd = a["body"]
    hd = m.bone("head", bd, (0, 55.0, 0))
    ellipsoid(m, hd, 0, 58.4, -0.4, 3.0, 3.2, 3.2, helmf, step=1)                   # head in its white helm
    for i in range(5):                                                           # spiked crown
        ang = math.radians(-60 + i * 30)
        spike(m, hd, (math.sin(ang) * 2.2, 61.0, 0.4 + math.cos(ang) * 0.6), (math.sin(ang) * 0.4, 1, 0.2), 1.6, 4.0,
              solid("helm"), tip=0.6)
    for sx in (-1, 1):
        rod(m, hd, (sx * 2.6, 60.4, 1.2), (sx * 6.0, 61.0, 4.0), 2.6, solid("helm"), extend=0.4)   # the helm's rolls
        spike(m, hd, (sx * 1.6, 60.4, -2.4), (sx * 0.5, 1, -0.2), 1.0, 2.6, solid("violet"), tip=0.4)
    for i in range(4):                                                           # white beard
        spike(m, hd, (-1.5 + i, 56.0, -2.6), ((i - 1.5) * 0.2, -1, -0.3), 1.2, 3.0, solid("cloud"), tip=0.5)
    for nm in ("arm_left", "arm_right", "leg_left", "leg_right"):                 # cloud at its wrists and ankles
        lim = a[nm]
        c = lim.get("wrist") or lim.get("ankle")
        cloudball(m, lim["bone"], (c[0], c[1] + 1.0, c[2]), 6, 2.6, 1)
    for nm, sx in (("wing_left", 1), ("wing_right", -1)):                        # great feathered wings
        wg = m.bone(nm, bd, (sx * 5.0, 50.0, 3.0))
        x0, x1 = sorted((sx * 4.5, sx * 35.0))
        m.box(wg, x0, 38.0, 3.6, x1, 74.0, 3.6, wingf(sx))
    tl = m.bone("tail", bd, (0, 32.0, 3.4))                                         # striped curling tail
    tp = smooth_path([(0, 32.0, 3.4), (2.0, 27.0, 8.0), (4.0, 22.0, 9.0), (6.0, 20.0, 6.0), (7.0, 23.0, 4.0)], 10)
    for a_, b in zip(tp, tp[1:]):
        rod(m, tl, a_, b, 2.4, tailf, extend=0.5)
    return m
