"""Tetoblaze (Music/Fire), CobbleEffort: Encore's blazing singer, inspired by Kasane Teto's look; our name and design (a
robot idol on _singer.py).

Two great red drill-curls spiral down from its head, their tips flickering into flame; it wears a grey uniform top and
skirt trimmed in red, detached grey sleeves and black boots, with red LED eyes and a red headset. It carries a long
baguette. Its chest core burns orange.

Shiny: pink drills.

Front is -z, y is up. 31 units tall; about 1.5 blocks.
"""
from __future__ import annotations

from _boxmodel import spike
from _route import pal, tone
from _singer import prop_rod, singer, solid

HEIGHT = 31
SCALE = round(1.5 * 16 / HEIGHT, 3)
HITBOX = [0.9, 30 / 16]
KIND = "biped"
K = 4
LOOK = ("a robot idol with two great red drill-curls tipped with flame, a grey red-trimmed uniform, red LED eyes and a "
        "baguette")

BASE = {"metal": (226, 228, 236), "metal_dark": (100, 104, 118), "face": (246, 244, 246), "eye": (255, 80, 90),
        "mouth": (150, 40, 60), "hair": (210, 50, 74), "hair_dark": (140, 26, 46), "hair_tip": (240, 110, 90),
        "outfit": (120, 122, 132), "outfit_dark": (90, 92, 100), "trim": (210, 50, 74), "accent": (200, 44, 64),
        "skirt": (84, 86, 96), "boots": (36, 34, 40), "sleeve": (110, 112, 122), "core": (255, 140, 40),
        "flame": (255, 170, 60), "bread": (214, 156, 80), "bread_dark": (170, 110, 50)}
SHINY = {"hair": (246, 120, 176), "hair_dark": (190, 70, 130), "hair_tip": (255, 190, 220), "trim": (246, 120, 176),
         "accent": (230, 90, 150), "eye": (255, 140, 200)}


def P(v):
    return pal(BASE, SHINY, v)


def breadf(x, y, z, face, variant, box=None, **k):
    p = P(variant)
    d = box.lo[2] + box.size[2] - z
    if face in ("up", "north", "south") and (d % 2.2) < 0.5:
        return p["bread_dark"], None
    return tone(p["bread"], face), None


def deco(m, b):
    for nm, sx in (("hair_left", 1), ("hair_right", -1)):                       # the drills' tips catch fire
        tip = (sx * 6.6, 10.6, 1.6)
        for d in ((0, -1, 0), (sx * 0.5, -0.8, 0.3), (-sx * 0.4, -0.8, -0.3)):
            spike(m, nm, tip, d, 1.0, 2.6, solid(P, "flame", True), tip=0.6)
    prop_rod(m, b, P, 11.0, 1.4, breadf, up=(0.2, 1.0, -0.4))


def build():
    m, b = singer("tetoblaze", P, hair="drills", bottom="skirt", sleeves="detached", deco=deco)
    return m
