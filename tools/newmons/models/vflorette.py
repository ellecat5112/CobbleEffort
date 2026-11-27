"""Vflorette (Music/Grass), CobbleEffort: Encore's blooming singer, inspired by v flower's look; our name and design (a
robot idol on _singer.py).

Long violet hair, a big pale-pink flower pinned over its left ear, a black long-sleeved top and shorts trimmed in
violet, black boots, and green vines that wind up its arms with leaves sprouting from them. Its LED eyes glow violet and
its chest core glows leaf green.

Shiny: green hair and a golden flower.

Front is -z, y is up. 31 units tall; about 1.5 blocks.
"""
from __future__ import annotations

import math

from _boxmodel import rod, spike
from _regi import ellipsoid
from _route import pal
from _singer import HY, singer, solid

HEIGHT = 31
SCALE = round(1.5 * 16 / HEIGHT, 3)
HITBOX = [0.9, 30 / 16]
KIND = "biped"
K = 4
LOOK = ("a robot singer with long violet hair, a big pale-pink flower over one ear, a black violet-trimmed outfit, vines "
        "winding up its arms and violet LED eyes")

BASE = {"metal": (226, 228, 236), "metal_dark": (100, 104, 118), "face": (246, 244, 246), "eye": (200, 120, 255),
        "mouth": (120, 50, 90), "hair": (140, 70, 190), "hair_dark": (84, 34, 124), "hair_tip": (196, 146, 236),
        "outfit": (40, 36, 50), "outfit_dark": (26, 24, 32), "trim": (160, 90, 220), "accent": (40, 36, 50),
        "skirt": (40, 36, 50), "boots": (34, 30, 42), "sleeve": (40, 36, 50), "core": (100, 230, 100),
        "petal": (250, 206, 226), "petal_dark": (230, 150, 190), "vine": (70, 160, 70), "leaf": (110, 200, 90)}
SHINY = {"hair": (110, 196, 120), "hair_dark": (60, 140, 70), "hair_tip": (180, 236, 180), "petal": (250, 220, 110),
         "petal_dark": (230, 180, 60), "trim": (110, 196, 120), "eye": (130, 240, 150)}


def P(v):
    return pal(BASE, SHINY, v)


def deco(m, b):
    hd = b["head"]
    c = (3.6, HY + 2.0, -1.0)                                                            # the flower over its ear
    for i in range(5):
        a = math.radians(90 + i * 72)
        ellipsoid(m, hd, c[0], c[1] + math.sin(a) * 1.2, c[2] + math.cos(a) * 1.2, 0.6, 0.9, 0.9,
                  solid(P, "petal" if i % 2 else "petal_dark"), step=1)
    m.box(hd, c[0] - 0.4, c[1] - 0.5, c[2] - 0.5, c[0] + 1.0, c[1] + 0.5, c[2] + 0.5, solid(P, "core", True))
    for nm, sx in (("arm_left", 1), ("arm_right", -1)):                                  # vines winding up its arms
        pts = [(sx * (3.8 + 0.8 * math.cos(t)), 12.4 + t * 0.7, -0.8 + 0.8 * math.sin(t)) for t in
               [i * 0.9 for i in range(11)]]
        for a, c2 in zip(pts, pts[1:]):
            rod(m, nm, a, c2, 1.0, solid(P, "vine"), extend=0.3)
        for t in (2, 5, 8):
            spike(m, nm, pts[t], (sx * 1, 0.4, -0.4), 1.0, 1.8, solid(P, "leaf"))


def build():
    m, b = singer("vflorette", P, hair="long", bottom="shorts", sleeves="long", deco=deco)
    return m
