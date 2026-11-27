"""Lukariat (Music/Fighting), CobbleEffort: Encore's wrestling singer, inspired by Megurine Luka's look; our name and
design (a robot idol on _singer.py).

Long rose-pink hair falls down its back; it wears a black top and skirt with gold trim, black detached sleeves, a gold
champion's belt with a big round plate, and black boots, and it fights in red padded gloves. Its LED eyes glow blue
and its chest core burns fighting orange.

Shiny: lavender hair.

Front is -z, y is up. 31 units tall; about 1.6 blocks.
"""
from __future__ import annotations

from _regi import ellipsoid
from _route import pal
from _singer import singer, solid

HEIGHT = 31
SCALE = round(1.6 * 16 / HEIGHT, 3)
HITBOX = [0.9, 30 / 16]
KIND = "biped"
K = 4
LOOK = ("a robot singer with long rose-pink hair, a black gold-trimmed top and skirt, a gold champion's belt, red "
        "padded gloves and blue LED eyes")

BASE = {"metal": (226, 228, 236), "metal_dark": (100, 104, 118), "face": (246, 244, 246), "eye": (90, 180, 255),
        "mouth": (150, 60, 80), "hair": (240, 150, 180), "hair_dark": (196, 98, 136), "hair_tip": (255, 196, 216),
        "outfit": (38, 36, 44), "outfit_dark": (24, 22, 28), "trim": (230, 190, 80), "accent": (230, 190, 80),
        "skirt": (38, 36, 44), "boots": (36, 34, 42), "sleeve": (38, 36, 44), "core": (240, 130, 60),
        "gold": (236, 196, 80), "glove": (220, 50, 50)}
SHINY = {"hair": (200, 170, 250), "hair_dark": (150, 120, 210), "hair_tip": (236, 220, 255), "glove": (60, 120, 230)}


def P(v):
    return pal(BASE, SHINY, v)


def deco(m, b):
    bd = b["body"]
    m.round_box(bd, 0, 0.0, 2.4, 2.0, 13.6, 14.8, solid(P, "gold"), cut=0.6)            # champion's belt
    ellipsoid(m, bd, 0, 14.2, -2.2, 1.4, 1.2, 0.5, solid(P, "gold"), step=1)               # its plate
    m.box(bd, -0.6, 13.6, -2.8, 0.6, 14.8, -2.4, solid(P, "core", True))
    for nm in ("hand_left", "hand_right"):                                                 # padded gloves
        h = b[nm]
        ellipsoid(m, b["arm_" + nm.split("_")[1]], h[0], h[1], h[2], 1.3, 1.3, 1.3, solid(P, "glove"), step=1)


def build():
    m, b = singer("lukariat", P, hair="long", bottom="skirt", sleeves="detached", deco=deco)
    return m
