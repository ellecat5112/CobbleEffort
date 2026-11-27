"""Kaitofrost (Music/Ice), CobbleEffort: Encore's wintry singer, inspired by KAITO's look; our name and design (a robot
idol on _singer.py).

Short blue hair, a long white coat trimmed in blue with tails behind, dark trousers and boots, and a long blue scarf
round its neck whose ends hang down its front. Frost crystals grow on its shoulders, its LED eyes glow ice blue, and it
holds an ice-cream cone. Its chest core is pale ice.

Shiny: violet hair and scarf.

Front is -z, y is up. 31 units tall; about 1.6 blocks.
"""
from __future__ import annotations

from _boxmodel import rod, spike
from _regi import ellipsoid
from _route import pal
from _singer import CHEST, singer, solid

HEIGHT = 31
SCALE = round(1.6 * 16 / HEIGHT, 3)
HITBOX = [0.9, 30 / 16]
KIND = "biped"
K = 4
LOOK = ("a robot singer with short blue hair, a long white blue-trimmed coat, a long blue scarf, frost crystals on its "
        "shoulders, ice-blue LED eyes and an ice-cream cone")

BASE = {"metal": (226, 230, 238), "metal_dark": (100, 108, 124), "face": (244, 246, 250), "eye": (140, 214, 255),
        "mouth": (110, 60, 80), "hair": (40, 90, 200), "hair_dark": (22, 52, 130), "hair_tip": (100, 150, 230),
        "outfit": (236, 238, 244), "outfit_dark": (190, 196, 210), "trim": (60, 110, 220), "accent": (40, 44, 56),
        "skirt": (44, 50, 72), "boots": (36, 40, 56), "sleeve": (236, 238, 244), "core": (180, 236, 255),
        "scarf": (50, 110, 220), "frost": (200, 240, 255), "cone": (200, 150, 90), "cream": (250, 246, 240)}
SHINY = {"hair": (140, 100, 210), "hair_dark": (90, 60, 150), "hair_tip": (190, 160, 240), "trim": (150, 110, 220),
         "scarf": (150, 110, 220), "eye": (210, 170, 255)}


def P(v):
    return pal(BASE, SHINY, v)


def deco(m, b):
    bd = b["body"]
    m.round_box(bd, 0, 0.0, 2.4, 2.4, 20.2, 21.6, solid(P, "scarf"), cut=0.8)          # the scarf round its neck
    for x, l in ((-1.2, 9.0), (0.2, 7.0)):                                             # its two hanging ends
        rod(m, bd, (x, 20.6, -2.2), (x - 0.3, 20.6 - l, -2.6), 1.4, solid(P, "scarf"), extend=0.3, t2=1.0)
    for sx in (-1, 1):                                                                  # frost crystals
        for d in ((sx * 0.4, 1, 0), (sx * 0.9, 0.6, -0.3), (sx * 0.6, 0.8, 0.5)):
            spike(m, f"arm_{'left' if sx > 0 else 'right'}", (sx * 3.2, 20.4, 0), d, 1.0, 2.2, solid(P, "frost", True), tip=0.6)
    h = b["hand_right"]                                                                 # an ice-cream cone
    spike(m, b["arm_right"], (h[0], h[1] + 2.4, h[2] - 0.4), (0, -1, 0), 1.6, 3.0, solid(P, "cone"), tip=0.8)
    ellipsoid(m, b["arm_right"], h[0], h[1] + 3.0, h[2] - 0.4, 1.1, 1.0, 1.1, solid(P, "cream"), step=1)


def build():
    m, b = singer("kaitofrost", P, hair="short", bottom="coat", sleeves="long", deco=deco)
    return m
