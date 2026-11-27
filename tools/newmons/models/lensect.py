"""Lensect (Music/Bug), CobbleEffort: Encore's buzzing singer, inspired by Kagamine Len's look; our name and design (a
robot idol on _singer.py).

Short golden hair tied in a little ponytail, a pair of feathery antennae, a white sailor-collared top with a yellow tie,
black shorts, white detached sleeves and leg warmers. Two pairs of translucent green insect wings hum on its back, its
LED eyes glow blue, and it holds a banana. Its chest core glows leaf green.

Shiny: lime hair.

Front is -z, y is up. 32 units tall; about 1.4 blocks.
"""
from __future__ import annotations

from _boxmodel import rod, spike
from _pgen1 import smooth_path
from _route import pal
from _singer import HY, singer, solid, wings

HEIGHT = 32
SCALE = round(1.4 * 16 / HEIGHT, 3)
HITBOX = [0.9, 30 / 16]
KIND = "biped"
K = 4
LOOK = ("a robot idol with short golden hair in a little ponytail, antennae, translucent green insect wings, a white "
        "sailor top with a yellow tie, black shorts, blue LED eyes and a banana")

BASE = {"metal": (226, 230, 238), "metal_dark": (100, 106, 122), "face": (246, 246, 250), "eye": (90, 180, 255),
        "mouth": (130, 60, 70), "hair": (246, 210, 80), "hair_dark": (190, 150, 40), "hair_tip": (255, 236, 150),
        "outfit": (242, 242, 246), "outfit_dark": (196, 198, 206), "trim": (40, 42, 52), "accent": (40, 42, 52),
        "skirt": (36, 38, 46), "boots": (240, 240, 244), "sleeve": (242, 242, 246), "core": (150, 230, 70),
        "tie": (250, 210, 60), "wing": (170, 240, 150), "wing_tip": (220, 255, 200), "wing_dark": (60, 140, 60),
        "banana": (250, 224, 80), "antenna": (60, 70, 50)}
SHINY = {"hair": (190, 230, 90), "hair_dark": (130, 170, 40), "hair_tip": (230, 255, 160), "tie": (190, 230, 90),
         "wing": (250, 220, 120), "wing_tip": (255, 246, 200), "wing_dark": (170, 120, 40)}


def P(v):
    return pal(BASE, SHINY, v)


def deco(m, b):
    hd = b["head"]
    for sx in (-1, 1):                                                                  # antennae
        pts = smooth_path([(sx * 1.2, HY + 3.4, -1.0), (sx * 2.2, HY + 6.0, -1.6), (sx * 3.6, HY + 7.4, -1.4)], 3)
        for a, c in zip(pts, pts[1:]):
            rod(m, hd, a, c, 1.0, solid(P, "antenna"), extend=0.3)
        spike(m, hd, pts[-1], (sx * 1, 0.3, 0), 1.0, 1.6, solid(P, "core", True))
    wings(m, b, P, "insect", span=8.0, height=11.0, alpha=150)
    m.box(b["body"], -1.4, 18.9, -2.4, 1.4, 20.3, -1.8, solid(P, "tie"))
    h = b["hand_right"]                                                                 # a banana
    pts = smooth_path([(h[0] + 0.4, h[1] - 0.6, h[2] - 0.6), (h[0] + 0.2, h[1] + 1.8, h[2] - 1.2),
                       (h[0] - 0.6, h[1] + 3.6, h[2] - 1.0)], 3)
    for a, c in zip(pts, pts[1:]):
        rod(m, b["arm_right"], a, c, 1.2, solid(P, "banana"), extend=0.4)


def build():
    m, b = singer("lensect", P, hair="ponytail", pony_len=4.0, bottom="shorts", sleeves="detached", deco=deco)
    return m
