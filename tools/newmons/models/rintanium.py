"""Rintanium (Music/Steel), CobbleEffort: Encore's steel-plated singer, inspired by Kagamine Rin's look; our name and
design (a robot idol on _singer.py).

Short golden hair crowned by a huge white bow, white hair clips, a white sailor-collared top with a yellow tie, black
shorts, white detached sleeves and leg warmers. Polished steel plates armour its shoulders, its LED eyes glow blue, and
it holds an orange. Its chest core shines silver.

Shiny: silver hair and a black bow.

Front is -z, y is up. 31 units tall; about 1.4 blocks.
"""
from __future__ import annotations

from _boxmodel import rod
from _regi import ellipsoid
from _route import pal
from _singer import HY, singer, solid

HEIGHT = 32
SCALE = round(1.4 * 16 / HEIGHT, 3)
HITBOX = [0.9, 30 / 16]
KIND = "biped"
K = 4
LOOK = ("a robot idol with short golden hair under a huge white bow, a white sailor top with a yellow tie, black shorts, "
        "steel shoulder plates, blue LED eyes and an orange")

BASE = {"metal": (226, 230, 238), "metal_dark": (100, 106, 122), "face": (246, 246, 250), "eye": (90, 180, 255),
        "mouth": (150, 60, 70), "hair": (248, 216, 70), "hair_dark": (196, 160, 30), "hair_tip": (255, 236, 140),
        "outfit": (242, 242, 246), "outfit_dark": (196, 198, 206), "trim": (40, 42, 52), "accent": (40, 42, 52),
        "skirt": (36, 38, 46), "boots": (240, 240, 244), "sleeve": (242, 242, 246), "core": (220, 230, 245),
        "bow": (250, 250, 252), "tie": (250, 210, 60), "steel": (176, 186, 204), "orange": (250, 150, 40)}
SHINY = {"hair": (214, 218, 228), "hair_dark": (150, 156, 172), "hair_tip": (240, 244, 250), "bow": (40, 42, 52),
         "tie": (210, 214, 226), "eye": (110, 230, 230)}


def P(v):
    return pal(BASE, SHINY, v)


def deco(m, b):
    hd = b["head"]
    top = HY + 3.4
    for sx in (-1, 1):                                                                  # the huge bow's loops
        m.box(hd, sx * 0.8 if sx > 0 else -4.4, top, -0.6, 4.4 if sx > 0 else -0.8, top + 3.4, 1.2, solid(P, "bow"),
              rotation=(0, 0, sx * -14), pivot=(sx * 0.8, top + 1.0, 0))
    m.box(hd, -1.0, top + 0.4, -0.8, 1.0, top + 2.4, 1.4, solid(P, "bow"))              # its knot
    for sx in (-1, 1):
        m.box(hd, sx * 2.0 - 0.6, HY + 2.0, -4.0, sx * 2.0 + 0.6, HY + 2.6, -3.6, solid(P, "bow"))   # hair clips
        m.box(f"arm_{'left' if sx > 0 else 'right'}", sx * 3.0 - 1.4, 20.2, -1.6, sx * 3.0 + 1.4, 21.0, 1.6,
              solid(P, "steel"))                                                        # steel shoulder plates
    m.box(b["body"], -1.4, 18.9, -2.4, 1.4, 20.3, -1.8, solid(P, "tie"))                 # sailor tie
    h = b["hand_right"]
    ellipsoid(m, b["arm_right"], h[0], h[1] + 1.2, h[2] - 0.6, 1.1, 1.1, 1.1, solid(P, "orange"), step=1)


def build():
    m, b = singer("rintanium", P, hair="short", bottom="shorts", sleeves="detached", deco=deco)
    return m
