"""Omnitone (Music/Psychic), CobbleEffort: Encore's secret singer: a serene, monk-inspired robot (the user's request
for a secret evolution "inspired by the Dalai Lama"; we made a respectful, calm Tibetan-Buddhist-monk-style singer, not
a likeness of any real person), our name and design (on _singer.py).

It floats cross-legged on a pink lotus, wearing a maroon robe draped across one shoulder over a saffron shirt. Its
smooth bronze head has calm closed eyes behind round glasses and a gentle smile; a string of wooden prayer beads hangs
round its neck, it holds a bronze singing bowl in its lap, and a golden halo turns slowly behind its head.

Shiny: a deep blue robe and a silver head.

Front is -z, y is up. 33 units tall (to the halo); about 1.4 blocks.
"""
from __future__ import annotations

import math

from _boxmodel import rod, spike
from _regi import ellipsoid, lit
from _route import mix, pal, tone
from _singer import HY, singer, solid

HEIGHT = 33
SCALE = round(1.4 * 16 / HEIGHT, 3)
HITBOX = [1.0, 30 / 16]
KIND = "floater"
K = 4
LOOK = ("a serene monk-like robot floating cross-legged on a lotus in a maroon robe over a saffron shirt, with a bronze "
        "head, closed eyes behind round glasses, prayer beads, a singing bowl and a golden halo")

BASE = {"metal": (196, 150, 100), "metal_dark": (120, 84, 54), "face": (214, 170, 120), "eye": (60, 40, 30),
        "mouth": (110, 60, 40), "hair": (0, 0, 0), "hair_dark": (0, 0, 0), "hair_tip": (0, 0, 0),
        "outfit": (240, 160, 40), "outfit_dark": (200, 120, 20), "trim": (130, 30, 40), "accent": (130, 30, 40),
        "skirt": (130, 30, 40), "boots": (130, 30, 40), "sleeve": (130, 30, 40), "core": (255, 200, 90),
        "robe": (130, 30, 40), "robe_dark": (96, 20, 30), "rim": (40, 30, 24), "lens": (220, 236, 240),
        "bead": (120, 70, 40), "bowl": (190, 140, 60), "bowl_in": (110, 70, 30), "petal": (250, 190, 210),
        "petal_tip": (240, 120, 160), "halo": (255, 214, 110)}
SHINY = {"robe": (40, 60, 140), "robe_dark": (26, 40, 100), "trim": (40, 60, 140), "accent": (40, 60, 140),
         "skirt": (40, 60, 140), "boots": (40, 60, 140), "sleeve": (40, 60, 140), "metal": (200, 204, 214),
         "metal_dark": (130, 134, 150), "face": (220, 224, 232), "halo": (200, 230, 255)}


def P(v):
    return pal(BASE, SHINY, v)


def facef(x, y, z, face, variant, **k):
    """Calm closed eyes behind round glasses, and a gentle smile."""
    p = P(variant)
    if face == "north":
        for sx in (-1, 1):
            ex, ey = x - sx * 1.45, y - (HY + 0.2)
            r = math.hypot(ex, ey)
            if abs(r - 1.15) < 0.16:
                return p["rim"], None                                               # round glasses
            if abs(ey + 0.15 - 0.3 * ex * ex) < 0.14 and abs(ex) < 0.75:
                return p["eye"], None                                               # closed eyes
            if r < 1.0:
                return mix(lit(p["face"], face, y, HY, 3), p["lens"], 0.25), None
        if abs(y - (HY + 0.3)) < 0.14 and abs(x) < 0.4:
            return p["rim"], None                                                   # the bridge
        if abs(y - (HY - 1.7) - 0.22 * x * x) < 0.14 and abs(x) < 0.9:
            return p["mouth"], None                                                 # a gentle smile
    return lit(p["face"], face, y, HY, 3), None


def robef(x, y, z, face, variant, **k):
    p = P(variant)
    if face != "up" and (x * 0.8 + y * 0.6) % 2.2 < 0.3:
        return p["robe_dark"], None                                                 # folds
    return tone(p["robe"], face), None


def deco(m, b):
    bd, hd = b["body"], b["head"]
    m.round_box(bd, 0, -1.0, 5.2, 3.8, 10.4, 13.6, robef, cut=1.2)                   # crossed legs in the robe
    m.round_box(bd, 0, -0.4, 3.4, 2.6, 12.6, 15.0, robef, cut=1)                     # robe over the hips
    for sx in (-1, 1):
        ellipsoid(m, bd, sx * 2.6, 12.2, -4.4, 1.0, 0.8, 0.8, solid(P, "metal"), step=1)   # feet tucked in
    rod(m, bd, (2.8, 20.6, -2.0), (-2.6, 13.6, -2.2), 2.4, robef, extend=0.8, t2=1.0)  # robe across the chest
    rod(m, bd, (2.8, 20.6, 1.8), (-2.6, 13.6, 2.0), 2.4, robef, extend=0.8, t2=1.0)
    for i in range(12):                                                             # prayer beads
        a = 2 * math.pi * i / 12
        x, z = math.sin(a) * 2.4, -math.cos(a) * 2.2
        y = 20.6 - 2.2 * max(0.0, -math.cos(a))
        m.box(bd, x - 0.5, y - 0.5, z - 0.5, x + 0.5, y + 0.5, z + 0.5, solid(P, "bead"))
    m.round_box(b["arm_left"], 0, -4.8, 2.2, 1.6, 13.4, 15.0, solid(P, "bowl"), cut=0.6)   # the singing bowl
    m.box(b["arm_left"], -1.4, 15.0, -5.8, 1.4, 15.2, -3.8, solid(P, "bowl_in"))
    for i in range(10):                                                             # the lotus
        a = 2 * math.pi * i / 10
        base = (math.cos(a) * 4.2, 8.6, math.sin(a) * 3.4 - 1.0)
        spike(m, bd, base, (math.cos(a), 0.9, math.sin(a)), 2.4, 3.4,
              solid(P, "petal" if i % 2 else "petal_tip"), tip=1.0)
    m.round_box(bd, 0, -1.0, 4.2, 3.4, 7.4, 10.6, solid(P, "petal_tip"), cut=1)
    rg = m.bone("ring_halo", hd, (0, HY + 0.6, 3.8))                               # the slowly turning halo
    for i in range(16):
        a0, a1 = 2 * math.pi * i / 16, 2 * math.pi * (i + 1) / 16
        p0 = (math.cos(a0) * 6.2, HY + 0.6 + math.sin(a0) * 6.2, 3.8)
        p1 = (math.cos(a1) * 6.2, HY + 0.6 + math.sin(a1) * 6.2, 3.8)
        rod(m, rg, p0, p1, 1.0, solid(P, "halo", True), extend=0.4)


def build():
    m, b = singer("omnitone", P, hair=None, bottom="none", sleeves="long", legs=False, arms="forward", deco=deco,
                  face_shader=facef, headset=False)
    return m
