"""Meitoxin (Music/Poison), CobbleEffort: Encore's ravenous singer, inspired by MEIKO's look; our name and design (a
robot idol on _singer.py).

Short brown hair, a red top and skirt with dark trim, bare metal arms and brown boots. Glowing purple venom drips from
its skirt's hem, its LED eyes glow coral, and it carries a big silver fork, always hungry for more. Its chest core
glows poison purple.

Shiny: a violet outfit and dark plum hair.

Front is -z, y is up. 31 units tall; about 1.6 blocks.
"""
from __future__ import annotations

import math

from _boxmodel import rod, spike
from _route import pal
from _singer import prop_rod, singer, solid

HEIGHT = 31
SCALE = round(1.6 * 16 / HEIGHT, 3)
HITBOX = [0.9, 30 / 16]
KIND = "biped"
K = 4
LOOK = ("a robot singer with short brown hair, a red top and skirt dripping glowing purple venom, coral LED eyes and a "
        "big silver fork")

BASE = {"metal": (226, 228, 236), "metal_dark": (100, 104, 118), "face": (246, 244, 246), "eye": (255, 120, 96),
        "mouth": (140, 40, 60), "hair": (120, 66, 42), "hair_dark": (76, 40, 26), "hair_tip": (156, 96, 64),
        "outfit": (200, 40, 52), "outfit_dark": (150, 26, 36), "trim": (70, 26, 30), "accent": (200, 40, 52),
        "skirt": (200, 40, 52), "boots": (110, 66, 44), "sleeve": (200, 40, 52), "core": (180, 80, 236),
        "venom": (190, 90, 255), "fork": (210, 216, 228)}
SHINY = {"hair": (80, 40, 70), "hair_dark": (50, 24, 44), "hair_tip": (120, 70, 110), "outfit": (130, 60, 180),
         "skirt": (130, 60, 180), "accent": (130, 60, 180), "outfit_dark": (90, 40, 130)}


def P(v):
    return pal(BASE, SHINY, v)


def deco(m, b):
    for i in range(7):                                                                    # venom drips from the hem
        a = math.radians(-160 + i * 40)
        x, z = math.cos(a) * 3.4, math.sin(a) * 2.6
        if z > 1.5:
            continue
        spike(m, "skirt", (x, 10.8, z), (0, -1, 0), 1.0, 1.6 + (i % 3) * 0.8, solid(P, "venom", True))
    end = prop_rod(m, b, P, 10.0, 1.0, solid(P, "fork"), up=(0.1, 1.0, -0.3))            # a big fork
    for dx in (-0.9, 0.0, 0.9):
        rod(m, b["arm_right"], (end[0] + dx, end[1] - 0.4, end[2]), (end[0] + dx, end[1] + 2.4, end[2] - 0.6), 1.0,
            solid(P, "fork"), extend=0.2)
    m.box(b["arm_right"], end[0] - 1.4, end[1] - 0.8, end[2] - 0.5, end[0] + 1.4, end[1] + 0.2, end[2] + 0.5,
          solid(P, "fork"))


def build():
    m, b = singer("meitoxin", P, hair="short", bottom="skirt", sleeves="bare", deco=deco)
    return m
