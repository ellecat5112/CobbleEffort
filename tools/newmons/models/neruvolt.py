"""Neruvolt (Music/Electric), CobbleEffort: Encore's crackling singer, inspired by Akita Neru's look; our name and
design (a robot idol on _singer.py).

One long golden side ponytail, clipped with a glowing lightning bolt, swings from the left of its head; it wears a grey
top with a yellow tie, a black skirt and detached sleeves trimmed in yellow, and black boots. Its LED eyes glow amber
and it never puts down its flip phone, whose screen glows. Its chest core sparks yellow.

Shiny: a silver-blue ponytail.

Front is -z, y is up. 31 units tall; about 1.5 blocks.
"""
from __future__ import annotations

from _boxmodel import rod
from _route import pal
from _singer import singer, solid

HEIGHT = 31
SCALE = round(1.5 * 16 / HEIGHT, 3)
HITBOX = [0.9, 30 / 16]
KIND = "biped"
K = 4
LOOK = ("a robot idol with one long golden side ponytail clipped with a glowing lightning bolt, a yellow tie, a black "
        "yellow-trimmed skirt, amber LED eyes and a glowing flip phone")

BASE = {"metal": (226, 228, 236), "metal_dark": (100, 104, 118), "face": (246, 246, 248), "eye": (255, 196, 50),
        "mouth": (150, 50, 60), "hair": (240, 200, 50), "hair_dark": (186, 140, 24), "hair_tip": (255, 236, 140),
        "outfit": (186, 188, 198), "outfit_dark": (140, 142, 152), "trim": (240, 200, 50), "accent": (40, 42, 50),
        "skirt": (42, 44, 52), "boots": (38, 38, 44), "sleeve": (44, 46, 54), "core": (255, 230, 60),
        "phone": (60, 62, 74), "screen": (140, 230, 255), "bolt": (255, 240, 90)}
SHINY = {"hair": (190, 214, 250), "hair_dark": (120, 150, 210), "hair_tip": (236, 244, 255), "trim": (150, 190, 250),
         "eye": (130, 200, 255), "bolt": (150, 220, 255), "core": (150, 220, 255)}


def P(v):
    return pal(BASE, SHINY, v)


def deco(m, b):
    for (x0, y0), (x1, y1) in (((6.2, 26.4), (7.4, 24.6)), ((7.4, 24.6), (6.4, 24.0)), ((6.4, 24.0), (7.8, 21.8))):
        rod(m, "hair_left", (x0, y0, 0.4), (x1, y1, 0.4), 1.0, solid(P, "bolt", True), extend=0.3)   # bolt clip
    h = b["hand_right"]                                                            # the flip phone
    m.box(b["arm_right"], h[0] - 0.8, h[1] + 0.2, h[2] - 1.0, h[0] + 0.8, h[1] + 3.2, h[2] + 0.0, solid(P, "phone"))
    m.box(b["arm_right"], h[0] - 0.6, h[1] + 0.9, h[2] - 1.2, h[0] + 0.6, h[1] + 2.9, h[2] - 0.9, solid(P, "screen", True))


def build():
    m, b = singer("neruvolt", P, hair="side", bottom="skirt", sleeves="detached", deco=deco)
    m.box(b["body"], -0.5, 18.7, -2.3, 0.5, 20.3, -1.7, solid(P, "trim"))      # the tie
    return m
