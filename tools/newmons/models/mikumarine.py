"""Mikumarine (Music/Water), CobbleEffort: Encore's singer of the sea, inspired by Hatsune Miku's look; our name and
design (a robot idol built on _singer.py).

Long teal twin tails tied high with black ties end in fin-like crests; its grey top has a teal tie, its black skirt and
detached sleeves are trimmed in teal, and it wears black boots. Its face is a white plate with glowing teal LED eyes, a
black headset with a teal light sits over its ears, and it holds up a leek. Its chest core glows sea blue.

Shiny: blossom pink tails and trims.

Front is -z, y is up. 31 units tall; about 1.5 blocks.
"""
from __future__ import annotations

from _boxmodel import rod, spike
from _route import pal, tone
from _singer import CLEAR, prop_rod, singer, solid

HEIGHT = 31
SCALE = round(1.5 * 16 / HEIGHT, 3)
HITBOX = [0.9, 30 / 16]
KIND = "biped"
K = 4
LOOK = ("a robot idol with long teal twin tails ending in fin crests, a teal tie on a grey top, a black teal-trimmed "
        "skirt and sleeves, glowing teal LED eyes, a black headset and a leek in its hand")

BASE = {"metal": (226, 230, 238), "metal_dark": (110, 116, 132), "face": (244, 246, 250), "eye": (60, 230, 220),
        "mouth": (150, 50, 80), "hair": (57, 197, 187), "hair_dark": (26, 130, 130), "hair_tip": (120, 230, 236),
        "outfit": (196, 202, 210), "outfit_dark": (150, 156, 166), "trim": (57, 197, 187), "accent": (40, 44, 54),
        "skirt": (44, 46, 56), "boots": (40, 42, 52), "sleeve": (44, 46, 56), "core": (70, 150, 255),
        "leek": (120, 200, 70), "leek_white": (238, 244, 230)}
SHINY = {"hair": (246, 160, 196), "hair_dark": (200, 100, 150), "hair_tip": (255, 220, 236), "trim": (246, 160, 196),
         "eye": (255, 150, 200)}


def P(v):
    return pal(BASE, SHINY, v)


def leekf(x, y, z, face, variant, box=None, **k):
    p = P(variant)
    d = (box.lo[2] + box.size[2] - z) / max(1.0, box.size[2])
    return tone(p["leek_white"] if d < 0.55 else p["leek"], face), None


def deco(m, b):
    for nm, sx in (("hair_left", 1), ("hair_right", -1)):                       # fin crests at the tails' tips
        for d, h in (((sx * 1.0, -0.6, 0.2), 3.0), ((sx * 0.6, -1.0, -0.4), 2.4)):
            spike(m, nm, (sx * 6.2, 3.2, 1.2), d, 1.0, h, solid(P, "hair_tip"), tip=0.6)
    end = prop_rod(m, b, P, 9.0, 1.2, leekf)                                    # a leek, held up
    for d in ((0.5, 1, -0.2), (-0.4, 1, 0.3)):
        spike(m, b["arm_right"], end, d, 1.0, 3.0, solid(P, "leek"), tip=0.6)


def build():
    m, b = singer("mikumarine", P, hair="twintails", bottom="skirt", sleeves="detached", deco=deco)
    m.box(b["body"], -0.5, 18.7, -2.3, 0.5, 20.3, -1.7, solid(P, "trim"))      # the tie, above the core
    return m
