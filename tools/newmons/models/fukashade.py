"""Fukashade (Music/Shadow), CobbleEffort: Encore's shadowed singer, inspired by Fukase's look; our name and design (a
robot idol on _singer.py).

Short white hair streaked red at the tips, a black long coat trimmed in red over black trousers and boots, and a
stand microphone in its hand; dark violet flames of shadow aura flicker round its shoulders and feet. Its LED eyes glow
red and its chest core Shadow violet.

Shiny: black hair streaked blue.

Front is -z, y is up. 31 units tall; about 1.6 blocks.
"""
from __future__ import annotations

from _boxmodel import spike
from _route import pal
from _singer import prop_mic, singer, solid

HEIGHT = 31
SCALE = round(1.6 * 16 / HEIGHT, 3)
HITBOX = [0.9, 30 / 16]
KIND = "biped"
K = 4
LOOK = ("a robot singer with short white hair streaked red, a black red-trimmed long coat, a microphone and dark violet "
        "flames of shadow aura")

BASE = {"metal": (226, 228, 236), "metal_dark": (90, 92, 104), "face": (246, 244, 248), "eye": (255, 60, 70),
        "mouth": (120, 30, 50), "hair": (240, 240, 246), "hair_dark": (190, 190, 200), "hair_tip": (220, 40, 60),
        "outfit": (30, 28, 34), "outfit_dark": (18, 16, 20), "trim": (210, 40, 56), "accent": (30, 28, 34),
        "skirt": (30, 28, 34), "boots": (26, 24, 30), "sleeve": (30, 28, 34), "core": (160, 80, 230),
        "aura": (150, 70, 220)}
SHINY = {"hair": (44, 44, 52), "hair_dark": (24, 24, 30), "hair_tip": (60, 140, 240), "trim": (60, 140, 240),
         "eye": (90, 170, 255)}


def P(v):
    return pal(BASE, SHINY, v)


def auraf(x, y, z, face, variant, **k):
    c = P(variant)["aura"]
    return c + (170,), c


def deco(m, b):
    for nm, sx in (("arm_left", 1), ("arm_right", -1)):                                  # shadow flames
        for d in ((sx * 0.3, 1, 0.2), (sx * 0.8, 0.7, -0.2)):
            spike(m, nm, (sx * 3.2, 20.4, 0.0), d, 1.2, 3.0, auraf, tip=0.6)
    for nm, sx in (("leg_left", 1), ("leg_right", -1)):
        for d in ((sx * 0.6, 1, -0.4), (sx * 0.2, 1, 0.6)):
            spike(m, nm, (sx * 2.4, 0.6, 0.0), d, 1.2, 3.4, auraf, tip=0.6)
    prop_mic(m, b, P)


def build():
    m, b = singer("fukashade", P, hair="short", bottom="coat", sleeves="long", deco=deco)
    return m
