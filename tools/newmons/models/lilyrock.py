"""Lilyrock (Music/Rock), CobbleEffort: Encore's hard-rocking singer, inspired by Lily's look; our name and design (a
robot idol on _singer.py).

Long golden hair, a black long-sleeved jacket and shorts trimmed in gold, tall black boots, rough slabs of stone on its
shoulders, and a red electric guitar slung across its front. Its LED eyes glow blue and its chest core sandy tan.

Shiny: crimson hair and a black guitar.

Front is -z, y is up. 31 units tall; about 1.6 blocks.
"""
from __future__ import annotations

from _boxmodel import rod
from _route import pal, tone
from _singer import singer, solid

HEIGHT = 31
SCALE = round(1.6 * 16 / HEIGHT, 3)
HITBOX = [0.9, 30 / 16]
KIND = "biped"
K = 4
LOOK = ("a robot singer with long golden hair, a black gold-trimmed jacket and shorts, stone shoulder slabs, tall boots "
        "and a red electric guitar")

BASE = {"metal": (226, 228, 236), "metal_dark": (100, 104, 118), "face": (248, 246, 246), "eye": (90, 170, 255),
        "mouth": (140, 50, 60), "hair": (250, 220, 110), "hair_dark": (200, 166, 60), "hair_tip": (255, 240, 170),
        "outfit": (32, 32, 38), "outfit_dark": (20, 20, 24), "trim": (230, 190, 80), "accent": (32, 32, 38),
        "skirt": (32, 32, 38), "boots": (28, 28, 34), "sleeve": (32, 32, 38), "core": (220, 180, 110),
        "stone": (140, 130, 116), "guitar": (210, 40, 40), "guitar_white": (240, 236, 230), "neck": (120, 80, 50)}
SHINY = {"hair": (220, 60, 70), "hair_dark": (160, 30, 40), "hair_tip": (250, 140, 140), "guitar": (36, 36, 42)}


def P(v):
    return pal(BASE, SHINY, v)


def guitarf(x, y, z, face, variant, **k):
    p = P(variant)
    if face == "north" and abs(x + 0.6) < 0.7 and 12.0 < y < 14.4:
        return p["guitar_white"], None
    return tone(p["guitar"], face), None


def deco(m, b):
    for sx in (-1, 1):
        arm = f"arm_{'left' if sx > 0 else 'right'}"
        m.box(arm, sx * 3.0 - 1.8, 19.6, -1.8, sx * 3.0 + 1.8, 21.4, 1.8, solid(P, "stone"),
              rotation=(0, 0, sx * -14), pivot=(sx * 3.0, 20.0, 0))                      # stone shoulder slabs
    bd = b["body"]
    m.box(bd, -3.0, 11.0, -3.8, 1.6, 15.4, -2.6, guitarf, rotation=(0, 0, -24), pivot=(-0.6, 13.2, -3.2))   # guitar
    rod(m, bd, (0.4, 14.8, -3.2), (5.0, 21.4, -3.2), 1.0, solid(P, "neck"), extend=0.0)
    m.box(bd, 4.6, 20.8, -3.8, 6.0, 22.6, -2.6, solid(P, "guitar"))                       # head of the neck
    rod(m, bd, (-2.6, 15.6, -1.0), (2.6, 20.6, -1.0), 1.0, solid(P, "outfit_dark"), extend=0.0)   # strap


def build():
    m, b = singer("lilyrock", P, hair="long", bottom="shorts", sleeves="long", deco=deco)
    return m
