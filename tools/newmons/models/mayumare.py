"""Mayumare (Music/Dark), CobbleEffort: Encore's sweet and sinister singer, inspired by MAYU's look; our name and design
(a robot idol on _singer.py).

Long blonde hair that fades into pastel blue at the tips, a black bow headdress with rabbit-ear loops, a black gothic
dress with white frilled trim and long sleeves, black boots, a little axe in one hand and a stitched white rabbit
plush in the other. Its LED eyes glow gold and its chest core dark crimson.

Shiny: hair fading to pink, a white dress.

Front is -z, y is up. 33 units tall (to the bow); about 1.5 blocks.
"""
from __future__ import annotations

from _boxmodel import rod
from _regi import ellipsoid
from _route import pal
from _singer import HY, prop_rod, singer, solid

HEIGHT = 33
SCALE = round(1.5 * 16 / HEIGHT, 3)
HITBOX = [0.9, 30 / 16]
KIND = "biped"
K = 4
LOOK = ("a robot singer with long blonde hair fading to pastel blue, a black bow headdress with rabbit-ear loops, a black "
        "frilled gothic dress, a little axe and a stitched rabbit plush")

BASE = {"metal": (226, 228, 236), "metal_dark": (100, 104, 118), "face": (248, 246, 250), "eye": (255, 200, 80),
        "mouth": (140, 40, 70), "hair": (250, 226, 140), "hair_dark": (200, 170, 90), "hair_tip": (170, 214, 250),
        "outfit": (30, 28, 36), "outfit_dark": (18, 16, 22), "trim": (246, 246, 250), "accent": (30, 28, 36),
        "skirt": (30, 28, 36), "boots": (30, 28, 36), "sleeve": (30, 28, 36), "core": (210, 40, 80),
        "bow": (30, 28, 36), "plush": (246, 244, 248), "stitch": (210, 40, 80), "wood": (130, 90, 60),
        "axe": (200, 206, 216)}
SHINY = {"hair_tip": (250, 160, 210), "outfit": (240, 238, 244), "skirt": (240, 238, 244), "sleeve": (240, 238, 244),
         "trim": (30, 28, 36), "outfit_dark": (200, 198, 206), "bow": (240, 238, 244)}


def P(v):
    return pal(BASE, SHINY, v)


def deco(m, b):
    hd = b["head"]
    for sx in (-1, 1):                                                                    # bow with rabbit-ear loops
        rod(m, hd, (sx * 1.0, HY + 3.4, 0.0), (sx * 2.6, HY + 7.4, 0.6), 1.4, solid(P, "bow"), extend=0.3, t2=2.0)
    m.box(hd, -1.0, HY + 3.0, -0.8, 1.0, HY + 4.4, 1.0, solid(P, "bow"))
    end = prop_rod(m, b, P, 7.0, 1.0, solid(P, "wood"), up=(0.1, 1.0, -0.3))              # a little axe
    m.box(b["arm_right"], end[0] - 0.5, end[1] - 2.4, end[2] - 2.6, end[0] + 0.5, end[1] + 0.2, end[2] - 0.2,
          solid(P, "axe"))
    h = b["hand_left"]                                                                    # the rabbit plush
    ellipsoid(m, b["arm_left"], h[0] + 0.4, h[1] - 0.4, h[2] - 0.8, 1.2, 1.4, 1.0, solid(P, "plush"), step=1)
    ellipsoid(m, b["arm_left"], h[0] + 0.4, h[1] + 1.8, h[2] - 0.8, 1.1, 1.0, 1.0, solid(P, "plush"), step=1)
    for sx in (-0.5, 0.5):
        rod(m, b["arm_left"], (h[0] + 0.4 + sx, h[1] + 2.6, h[2] - 0.8), (h[0] + 0.4 + sx * 2, h[1] + 4.8, h[2] - 0.8),
            1.0, solid(P, "plush"), extend=0.2)
    m.box(b["arm_left"], h[0] - 0.2, h[1] + 1.4, h[2] - 1.9, h[0] + 1.0, h[1] + 2.0, h[2] - 1.7, solid(P, "stitch"))


def build():
    m, b = singer("mayumare", P, hair="long", bottom="skirt", sleeves="long", deco=deco)
    return m
