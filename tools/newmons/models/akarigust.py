"""Akarigust (Music/Flying), CobbleEffort: Encore's soaring singer, inspired by Kizuna Akari's look; our name and design
(a robot idol on _singer.py).

Long honey-blonde hair with pink ribbons tied in it, a white long-sleeved top and skirt trimmed in pink, pink boots, and
a pair of white feathered wings tipped with pink on its back. Its LED eyes glow rose and its chest core sky blue.

Shiny: sky-blue hair.

Front is -z, y is up. 31 units tall; about 1.5 blocks.
"""
from __future__ import annotations

from _route import pal
from _singer import HY, singer, solid, wings

HEIGHT = 31
SCALE = round(1.5 * 16 / HEIGHT, 3)
HITBOX = [0.9, 30 / 16]
KIND = "biped"
K = 4
LOOK = ("a robot singer with long honey-blonde hair tied with pink ribbons, a white pink-trimmed outfit, white feathered "
        "wings tipped in pink and rose LED eyes")

BASE = {"metal": (226, 228, 236), "metal_dark": (100, 104, 118), "face": (246, 244, 246), "eye": (255, 110, 150),
        "mouth": (150, 60, 80), "hair": (246, 212, 150), "hair_dark": (200, 160, 100), "hair_tip": (255, 236, 196),
        "outfit": (246, 242, 244), "outfit_dark": (210, 204, 208), "trim": (240, 130, 170), "accent": (240, 130, 170),
        "skirt": (246, 242, 244), "boots": (240, 140, 176), "sleeve": (246, 242, 244), "core": (140, 200, 255),
        "wing": (250, 250, 252), "wing_tip": (246, 170, 200), "wing_dark": (210, 200, 210), "ribbon": (240, 90, 140)}
SHINY = {"hair": (160, 210, 250), "hair_dark": (100, 160, 220), "hair_tip": (220, 240, 255), "wing_tip": (150, 200, 255),
         "ribbon": (90, 150, 240)}


def P(v):
    return pal(BASE, SHINY, v)


def deco(m, b):
    hd = b["head"]
    for sx in (-1, 1):                                                                    # ribbons in its hair
        m.box(hd, sx * 3.6 - 0.6, HY + 2.4, -0.6, sx * 3.6 + 0.6, HY + 3.4, 0.6, solid(P, "ribbon"))
        m.box(hd, sx * 3.6 - 0.5, HY + 2.2, -1.6, sx * 3.6 + 0.5, HY + 4.6, -0.6, solid(P, "ribbon"),
              rotation=(0, 0, sx * 30), pivot=(sx * 3.6, HY + 2.9, 0))
    wings(m, b, P, "feather", span=10.0, height=12.0)


def build():
    m, b = singer("akarigust", P, hair="long", bottom="skirt", sleeves="long", deco=deco)
    return m
