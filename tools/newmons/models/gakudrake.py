"""Gakudrake (Music/Dragon), CobbleEffort: Encore's samurai singer, inspired by Kamui Gakupo's look; our name and design
(a robot idol on _singer.py).

A long violet ponytail, two swept-back dragon horns, a white samurai-style long coat trimmed in violet over dark
trousers and boots, a scaled dragon tail, and a katana with a violet hilt held ready. Its LED eyes glow violet and its
chest core dragon indigo.

Shiny: crimson hair and horns.

Front is -z, y is up. 33 units tall (to the horns); about 1.7 blocks.
"""
from __future__ import annotations

from _boxmodel import rod, spike
from _pgen1 import smooth_path
from _route import pal, tone
from _singer import HY, prop_rod, singer, solid

HEIGHT = 33
SCALE = round(1.7 * 16 / HEIGHT, 3)
HITBOX = [0.9, 30 / 16]
KIND = "biped"
K = 4
LOOK = ("a robot singer with a long violet ponytail, swept-back dragon horns, a white violet-trimmed samurai coat, a "
        "scaled dragon tail and a katana")

BASE = {"metal": (226, 228, 236), "metal_dark": (100, 104, 118), "face": (246, 244, 248), "eye": (180, 130, 255),
        "mouth": (110, 50, 80), "hair": (130, 90, 190), "hair_dark": (80, 50, 130), "hair_tip": (180, 140, 230),
        "outfit": (240, 240, 246), "outfit_dark": (200, 200, 212), "trim": (130, 90, 190), "accent": (40, 40, 50),
        "skirt": (44, 40, 60), "boots": (36, 34, 48), "sleeve": (240, 240, 246), "core": (110, 90, 255),
        "horn": (236, 226, 200), "scale": (110, 80, 180), "scale_dark": (70, 50, 130), "blade": (220, 226, 236),
        "hilt": (130, 90, 190)}
SHINY = {"hair": (200, 50, 70), "hair_dark": (140, 26, 44), "hair_tip": (240, 110, 120), "trim": (200, 50, 70),
         "scale": (200, 50, 70), "scale_dark": (140, 26, 44), "hilt": (200, 50, 70)}


def P(v):
    return pal(BASE, SHINY, v)


def scalef(x, y, z, face, variant, box=None, **k):
    p = P(variant)
    d = box.lo[2] + box.size[2] - z
    return tone(p["scale_dark"] if (d % 1.6) < 0.4 else p["scale"], face), None


def deco(m, b):
    hd = b["head"]
    for sx in (-1, 1):                                                                    # swept-back horns
        pts = smooth_path([(sx * 2.4, HY + 3.0, -0.6), (sx * 3.4, HY + 5.0, 0.6), (sx * 3.8, HY + 6.6, 2.6)], 3)
        for i, (a, c) in enumerate(zip(pts, pts[1:])):
            rod(m, hd, a, c, 1.4 - 0.4 * i, solid(P, "horn"), extend=0.3)
    tl = m.bone("tail", b["body"], (0, 13.0, 1.6))                                       # the dragon tail
    pts = smooth_path([(0, 13.4, 1.8), (0, 10.0, 4.6), (0.8, 6.0, 7.0), (2.0, 3.6, 9.0)], 6)
    for i, (a, c) in enumerate(zip(pts, pts[1:])):
        rod(m, tl, a, c, max(1.0, 2.4 - 0.25 * i), scalef, extend=0.5)
    spike(m, tl, pts[-1], (0.5, -0.2, 1), 1.2, 2.4, solid(P, "scale_dark"), tip=0.6)
    end = prop_rod(m, b, P, 3.0, 1.0, solid(P, "hilt"), up=(0.0, 1.0, -0.5))             # the katana
    rod(m, b["arm_right"], end, (end[0], end[1] + 9.0, end[2] - 4.6), 1.0, solid(P, "blade"), extend=0.0, t2=1.0)
    m.box(b["arm_right"], end[0] - 1.0, end[1] - 0.3, end[2] - 1.0, end[0] + 1.0, end[1] + 0.3, end[2] + 1.0,
          solid(P, "accent"))                                                             # its guard


def build():
    m, b = singer("gakudrake", P, hair="ponytail", pony_len=17.0, bottom="coat", sleeves="long", deco=deco)
    return m
