"""Zunkotune (Music/Normal), CobbleEffort: Encore's cheerful singer, inspired by Tohoku Zunko's look; our name and design
(a robot idol on _singer.py).

Long green hair with an edamame-pod hairpin, a white kimono-style top with wide green-trimmed sleeves, a pleated green
skirt and white boots, and a skewer of three green zunda dumplings in its hand. Its LED eyes glow gold and its chest
core warm cream.

Shiny: amber hair and skirt.

Front is -z, y is up. 31 units tall; about 1.5 blocks.
"""
from __future__ import annotations

from _boxmodel import rod
from _regi import ellipsoid
from _route import pal
from _singer import HY, prop_rod, singer, solid

HEIGHT = 31
SCALE = round(1.5 * 16 / HEIGHT, 3)
HITBOX = [0.9, 30 / 16]
KIND = "biped"
K = 4
LOOK = ("a robot singer with long green hair and an edamame hairpin, a white kimono-style top with wide sleeves, a "
        "pleated green skirt and a skewer of green dumplings")

BASE = {"metal": (226, 228, 236), "metal_dark": (100, 104, 118), "face": (248, 246, 244), "eye": (255, 200, 90),
        "mouth": (150, 70, 70), "hair": (120, 190, 90), "hair_dark": (70, 140, 50), "hair_tip": (170, 220, 140),
        "outfit": (246, 246, 240), "outfit_dark": (210, 210, 200), "trim": (100, 170, 80), "accent": (100, 170, 80),
        "skirt": (120, 190, 90), "boots": (240, 240, 236), "sleeve": (246, 246, 240), "core": (240, 230, 196),
        "pod": (110, 180, 70), "bean": (170, 220, 110), "dango": (150, 210, 110), "stick": (200, 170, 120)}
SHINY = {"hair": (230, 160, 70), "hair_dark": (180, 110, 40), "hair_tip": (250, 210, 140), "skirt": (230, 160, 70),
         "trim": (230, 160, 70), "accent": (230, 160, 70)}


def P(v):
    return pal(BASE, SHINY, v)


def deco(m, b):
    hd = b["head"]
    rod(m, hd, (2.4, HY + 3.6, -1.4), (4.6, HY + 1.6, -1.6), 1.4, solid(P, "pod"), extend=0.3, t2=1.2)   # edamame pin
    for t in (0.25, 0.55, 0.85):
        ellipsoid(m, hd, 2.4 + 2.2 * t, HY + 3.6 - 2.0 * t, -2.2, 0.6, 0.6, 0.5, solid(P, "bean"), step=1)
    for nm, sx in (("arm_left", 1), ("arm_right", -1)):                                  # wide kimono sleeves
        rod(m, nm, (sx * 3.8, 15.8, -0.4), (sx * 4.3, 12.2, -1.5), 2.8, solid(P, "outfit"), extend=0.2, t2=3.2)
    end = prop_rod(m, b, P, 8.0, 1.0, solid(P, "stick"), up=(0.1, 1.0, -0.3))           # zunda dumplings
    for i in range(3):
        ellipsoid(m, b["arm_right"], end[0] - 0.08 * i, end[1] - 1.0 - 1.8 * i, end[2] + 0.3 * i, 0.9, 0.9, 0.9,
                  solid(P, "dango"), step=1)


def build():
    m, b = singer("zunkotune", P, hair="long", bottom="skirt", sleeves="long", deco=deco)
    return m
