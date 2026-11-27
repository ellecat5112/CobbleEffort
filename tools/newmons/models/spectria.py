"""Spectria (Music/Ghost), CobbleEffort: Encore's spectral singer, inspired by IA's look; our name and design (a robot
idol on _singer.py).

Very long pale pink-white hair with two thin braids in front, a black long-sleeved top and skirt trimmed in pink, and
no legs at all: below its skirt it trails away into a translucent violet ghost-wisp, and it floats. Its LED eyes glow
pale blue and its chest core ghostly violet.

Shiny: lavender hair.

Front is -z, y is up. 30 units tall; about 1.5 blocks.
"""
from __future__ import annotations

from _regi import ellipsoid
from _route import pal
from _singer import singer, solid

HEIGHT = 30
SCALE = round(1.5 * 16 / HEIGHT, 3)
HITBOX = [0.9, 28 / 16]
KIND = "floater"
K = 4
LOOK = ("a floating robot singer with very long pale pink hair and braids, a black pink-trimmed outfit and a translucent "
        "violet ghost-wisp instead of legs")

BASE = {"metal": (226, 228, 236), "metal_dark": (100, 104, 118), "face": (248, 246, 250), "eye": (170, 230, 255),
        "mouth": (130, 60, 90), "hair": (246, 228, 236), "hair_dark": (214, 184, 204), "hair_tip": (255, 246, 250),
        "outfit": (34, 32, 40), "outfit_dark": (20, 18, 24), "trim": (240, 170, 200), "accent": (240, 170, 200),
        "skirt": (34, 32, 40), "boots": (34, 32, 40), "sleeve": (34, 32, 40), "core": (160, 100, 240),
        "wisp": (170, 120, 240)}
SHINY = {"hair": (210, 190, 246), "hair_dark": (160, 140, 210), "hair_tip": (240, 234, 255), "wisp": (120, 200, 240)}


def P(v):
    return pal(BASE, SHINY, v)


def wispf(x, y, z, face, variant, **k):
    c = P(variant)["wisp"]
    a = int(90 + 110 * max(0.0, min(1.0, (y - 2.0) / 9.0)))
    return c + (a,), None


def deco(m, b):
    for i, (y, r) in enumerate(((10.0, 3.0), (8.0, 2.4), (6.0, 1.8), (4.4, 1.2), (3.0, 0.8))):   # the ghost-wisp
        ellipsoid(m, "skirt", 0.3 * i, y, 0.4 * i, r, 1.0, r * 0.8, wispf, step=1)


def build():
    m, b = singer("spectria", P, hair="braids", bottom="skirt", sleeves="long", legs=False, tail_len=1.1, deco=deco)
    return m
