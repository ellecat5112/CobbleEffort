"""Kafairy (Music/Fairy), CobbleEffort: Encore's dreamy singer, inspired by KAFU's look; our name and design (a robot
idol on _singer.py).

Long silver-white hair fading to sky blue at the tips, an oversized white hoodie with its hood down behind its head
and long sleeves trimmed in blue, grey-blue shorts and white boots, and a pair of translucent pink fairy wings. Its LED
eyes glow blue and its chest core fairy pink.

Shiny: pink hair.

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
LOOK = ("a robot singer with long silver hair fading to sky blue, an oversized white hoodie, translucent pink fairy "
        "wings and blue LED eyes")

BASE = {"metal": (226, 228, 236), "metal_dark": (100, 104, 118), "face": (248, 246, 250), "eye": (130, 190, 255),
        "mouth": (140, 70, 100), "hair": (236, 236, 244), "hair_dark": (196, 198, 214), "hair_tip": (130, 190, 250),
        "outfit": (244, 242, 238), "outfit_dark": (210, 206, 200), "trim": (130, 180, 240), "accent": (200, 210, 230),
        "skirt": (110, 130, 160), "boots": (240, 240, 244), "sleeve": (244, 242, 238), "core": (255, 150, 210),
        "wing": (255, 190, 226), "wing_tip": (230, 210, 255), "wing_dark": (240, 130, 190)}
SHINY = {"hair": (250, 200, 226), "hair_dark": (220, 150, 190), "hair_tip": (255, 140, 190), "wing": (190, 230, 255),
         "wing_tip": (220, 250, 255), "wing_dark": (120, 190, 240)}


def P(v):
    return pal(BASE, SHINY, v)


def deco(m, b):
    m.round_box(b["head"], 0, 3.4, 3.6, 1.6, HY - 4.0, HY - 0.6, solid(P, "outfit"), cut=0.8)   # the hood, down
    wings(m, b, P, "fairy", span=8.0, height=11.0, alpha=150)


def build():
    m, b = singer("kafairy", P, hair="long", bottom="shorts", sleeves="long", tail_len=0.8, deco=deco)
    return m
