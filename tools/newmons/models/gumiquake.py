"""Gumiquake (Music/Ground), CobbleEffort: Encore's earth-shaking singer, inspired by GUMI's look; our name and design (a
robot idol on _singer.py).

Short leaf-green hair with red goggles pushed up on its forehead, an orange top and skirt trimmed in white, orange
detached sleeves, and heavy stone-plated boots; slabs of brown stone guard its shoulders. Its LED eyes glow green, it
holds a carrot, and its chest core glows earthy gold.

Shiny: turquoise hair and blue goggles.

Front is -z, y is up. 31 units tall; about 1.5 blocks.
"""
from __future__ import annotations

from _boxmodel import spike
from _regi import ellipsoid
from _route import pal
from _singer import HY, singer, solid

HEIGHT = 31
SCALE = round(1.5 * 16 / HEIGHT, 3)
HITBOX = [0.9, 30 / 16]
KIND = "biped"
K = 4
LOOK = ("a robot singer with short green hair, red goggles on its forehead, an orange white-trimmed outfit, stone "
        "shoulder slabs and boots, green LED eyes and a carrot")

BASE = {"metal": (226, 228, 236), "metal_dark": (100, 104, 118), "face": (246, 244, 246), "eye": (120, 240, 110),
        "mouth": (140, 60, 60), "hair": (110, 200, 70), "hair_dark": (60, 140, 40), "hair_tip": (170, 230, 120),
        "outfit": (246, 140, 50), "outfit_dark": (200, 100, 30), "trim": (250, 250, 250), "accent": (40, 40, 48),
        "skirt": (246, 140, 50), "boots": (130, 100, 70), "sleeve": (246, 140, 50), "core": (230, 180, 80),
        "goggle": (220, 50, 50), "lens": (255, 210, 160), "stone": (150, 120, 90), "carrot": (250, 130, 40),
        "carrot_top": (90, 180, 60)}
SHINY = {"hair": (70, 200, 190), "hair_dark": (30, 140, 140), "hair_tip": (150, 236, 226), "goggle": (60, 110, 230),
         "eye": (110, 230, 230)}


def P(v):
    return pal(BASE, SHINY, v)


def deco(m, b):
    hd = b["head"]
    m.box(hd, -4.0, HY + 2.6, -3.0, 4.0, HY + 3.4, 2.0, solid(P, "accent"))              # goggle strap
    for sx in (-1, 1):
        ellipsoid(m, hd, sx * 1.5, HY + 3.4, -3.6, 1.2, 1.0, 0.6, solid(P, "goggle"), step=1)
        m.box(hd, sx * 1.5 - 0.6, HY + 3.0, -4.3, sx * 1.5 + 0.6, HY + 4.0, -3.9, solid(P, "lens", True))
        arm = f"arm_{'left' if sx > 0 else 'right'}"
        m.box(arm, sx * 3.0 - 1.6, 19.8, -1.8, sx * 3.0 + 1.6, 21.2, 1.8, solid(P, "stone"),
              rotation=(0, 0, sx * -12), pivot=(sx * 3.0, 20.0, 0))                      # stone shoulder slabs
    h = b["hand_right"]                                                                   # a carrot
    spike(m, b["arm_right"], (h[0], h[1] + 1.0, h[2] - 0.8), (0.1, 1, -0.3), 1.4, 4.0, solid(P, "carrot"), tip=0.8)
    spike(m, b["arm_right"], (h[0], h[1] - 0.2, h[2] - 0.4), (0, -1, 0.2), 1.0, 2.2, solid(P, "carrot_top"))


def build():
    m, b = singer("gumiquake", P, hair="short", bottom="skirt", sleeves="detached", deco=deco)
    return m
