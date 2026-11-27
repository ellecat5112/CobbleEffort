"""Yukarimoon (Music/Psychic), CobbleEffort: Encore's moonlit singer, inspired by Yuzuki Yukari's look; our name and
design (a robot idol on _singer.py).

Long lavender hair under a violet hood with two tall rabbit ears, a violet long-sleeved parka trimmed in white over a
white skirt, white boots, and a glowing golden crescent moon pinned to its hood. Its LED eyes glow violet and its chest
core psychic pink.

Shiny: silver-blue hair and hood.

Front is -z, y is up. 37 units tall (to the ears' tips); about 1.6 blocks.
"""
from __future__ import annotations

from _boxmodel import rod
from _route import pal
from _singer import HY, singer, solid

HEIGHT = 37
SCALE = round(1.6 * 16 / HEIGHT, 3)
HITBOX = [0.9, 30 / 16]
KIND = "biped"
K = 4
LOOK = ("a robot singer with long lavender hair under a violet rabbit-eared hood, a violet parka over a white skirt, a "
        "glowing crescent moon and violet LED eyes")

BASE = {"metal": (226, 228, 236), "metal_dark": (100, 104, 118), "face": (246, 244, 248), "eye": (210, 140, 255),
        "mouth": (130, 60, 100), "hair": (176, 130, 220), "hair_dark": (120, 80, 170), "hair_tip": (220, 196, 246),
        "outfit": (130, 80, 180), "outfit_dark": (94, 54, 140), "trim": (246, 244, 250), "accent": (130, 80, 180),
        "skirt": (246, 244, 250), "boots": (240, 238, 246), "sleeve": (130, 80, 180), "core": (255, 110, 200),
        "hood": (130, 80, 180), "ear_in": (246, 200, 236), "moon": (255, 220, 110)}
SHINY = {"hair": (190, 210, 240), "hair_dark": (130, 150, 200), "hair_tip": (236, 244, 255), "outfit": (110, 140, 200),
         "sleeve": (110, 140, 200), "hood": (110, 140, 200), "accent": (110, 140, 200), "outfit_dark": (80, 100, 160)}


def P(v):
    return pal(BASE, SHINY, v)


def earf(x, y, z, face, variant, box=None, **k):
    """A rabbit ear: violet outside, pink inside (rods pointing up show their "down" face to the front)."""
    p = P(variant)
    return (p["ear_in"] if face == "down" else p["hood"]), None


def deco(m, b):
    hd = b["head"]
    m.box(hd, -4.2, HY - 2.0, 1.0, 4.2, HY + 4.0, 4.2, solid(P, "hood"))                  # the hood, behind the hair
    for sx in (-1, 1):                                                                    # tall rabbit ears
        rod(m, hd, (sx * 1.8, HY + 3.4, 1.4), (sx * 3.0, HY + 11.4, 2.4), 1.6, earf, extend=0.4, t2=2.4)
    for (x0, y0), (x1, y1) in (((2.4, HY + 4.6), (3.4, HY + 3.4)), ((3.4, HY + 3.4), (3.4, HY + 2.0)),
                               ((3.4, HY + 2.0), (2.4, HY + 0.8))):
        rod(m, hd, (x0, y0, -2.6), (x1, y1, -2.6), 1.0, solid(P, "moon", True), extend=0.3)   # crescent moon


def build():
    m, b = singer("yukarimoon", P, hair="long", bottom="skirt", sleeves="long", deco=deco)
    return m
