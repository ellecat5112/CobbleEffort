"""Seeuprism (Music/Crystal), CobbleEffort: Encore's crystalline singer, inspired by SeeU's look; our name and design (a
robot idol on _singer.py).

Long golden hair, a headset with pointed cat ears, a white top and blue skirt, blue detached sleeves and white boots;
clear cyan crystal prisms grow from its shoulders and sparkle as ornaments in its hair. Its LED eyes glow blue and its
chest core clear crystal.

Shiny: rose-pink hair and pink crystals.

Front is -z, y is up. 33 units tall (to the cat ears); about 1.5 blocks.
"""
from __future__ import annotations

from _boxmodel import spike
from _route import pal
from _singer import HY, singer, solid

HEIGHT = 33
SCALE = round(1.5 * 16 / HEIGHT, 3)
HITBOX = [0.9, 30 / 16]
KIND = "biped"
K = 4
LOOK = ("a robot singer with long golden hair, a cat-eared headset, a white top and blue skirt and clear cyan crystal "
        "prisms on its shoulders and in its hair")

BASE = {"metal": (226, 228, 236), "metal_dark": (100, 104, 118), "face": (248, 246, 248), "eye": (110, 170, 255),
        "mouth": (140, 60, 80), "hair": (250, 210, 100), "hair_dark": (200, 160, 50), "hair_tip": (255, 236, 170),
        "outfit": (244, 246, 250), "outfit_dark": (200, 204, 214), "trim": (70, 130, 230), "accent": (244, 246, 250),
        "skirt": (70, 130, 230), "boots": (244, 246, 250), "sleeve": (70, 130, 230), "core": (200, 246, 255),
        "crystal": (160, 236, 250)}
SHINY = {"hair": (250, 160, 190), "hair_dark": (210, 110, 150), "hair_tip": (255, 220, 236), "crystal": (255, 170, 220)}


def P(v):
    return pal(BASE, SHINY, v)


def crystalf(x, y, z, face, variant, **k):
    c = P(variant)["crystal"]
    return c + (190,), (c if face == "up" else None)


def deco(m, b):
    hd = b["head"]
    for sx in (-1, 1):
        spike(m, hd, (sx * 3.6, HY + 1.0, 0.2), (sx * 0.3, 1, 0), 1.6, 3.4, solid(P, "accent"), tip=0.8)   # cat ears
        arm = f"arm_{'left' if sx > 0 else 'right'}"
        for d, h in (((sx * 0.3, 1, 0), 3.6), ((sx * 0.9, 0.6, -0.4), 2.6), ((sx * 0.5, 0.8, 0.6), 2.2)):
            spike(m, arm, (sx * 3.2, 20.4, 0.0), d, 1.2, h, crystalf, tip=0.6)
        spike(m, hd, (sx * 2.8, HY + 2.8, -2.6), (sx * 0.5, 1, -0.3), 1.0, 2.0, crystalf)       # hair ornaments


def build():
    m, b = singer("seeuprism", P, hair="long", bottom="skirt", sleeves="detached", deco=deco)
    return m
