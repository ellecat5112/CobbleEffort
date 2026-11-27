"""Melodroid (Music), CobbleEffort: Encore's base singer: a plain grey singing robot (the user's design: "a gray singing
robot with no special details"), our name. Born when Meloetta's song echoed through a paradox rift into a scrapped
machine; it evolves into a singer of every type when it hears the right song (built on _singer.py).

All dull grey plating and joints, a round head with two round white lights for eyes and a little singing mouth, and a
plain grey headset. No hair, no clothes, nothing else.

Shiny: pale gold plating.

Front is -z, y is up. 29 units tall; about 0.9 blocks.
"""
from __future__ import annotations

from _route import pal
from _singer import singer

HEIGHT = 29
SCALE = round(0.9 * 16 / HEIGHT, 3)
HITBOX = [0.9, 28 / 16]
KIND = "biped"
K = 3
LOOK = "a plain grey robot with a round head, two round white lights for eyes, a little singing mouth and a grey headset"

GREY, DARK = (150, 152, 160), (96, 98, 106)
BASE = {"metal": GREY, "metal_dark": DARK, "face": (176, 178, 186), "eye": (236, 240, 246), "mouth": (60, 60, 68),
        "hair": GREY, "hair_dark": DARK, "hair_tip": GREY, "outfit": GREY, "outfit_dark": DARK, "trim": DARK,
        "accent": (120, 122, 130), "skirt": GREY, "boots": (120, 122, 130), "sleeve": GREY, "core": (200, 202, 210)}
SHINY = {"metal": (214, 196, 140), "metal_dark": (160, 140, 90), "face": (230, 214, 166), "outfit": (214, 196, 140),
         "skirt": (214, 196, 140), "boots": (180, 160, 110), "accent": (190, 170, 120), "trim": (160, 140, 90),
         "core": (255, 240, 180)}


def P(v):
    return pal(BASE, SHINY, v)


def build():
    m, b = singer("melodroid", P, hair=None, bottom="shorts", sleeves="bare", face="plain")
    return m
