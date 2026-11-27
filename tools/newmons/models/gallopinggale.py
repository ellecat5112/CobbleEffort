"""Galloping Gale (Flying/Ghost), the ancient paradox Tornadus, built from boxes after the art the user shared (artist
and name not given; our name).

A wild horse woven of storm cloud. Its body is a heap of fluffy white cloud with green patches like Tornadus' hide, a
tuft of violet fur on its chest; its legs are green, banded in cloud, on dark violet hooves. Its head wears a dark
violet mask with two horns over a red eye, and a vast mane of grey and white cloud, curling in spirals, billows up
and back over it, trailing away into a long cloud tail.

Shiny: a golden-green body under rose clouds.

Front is -z, y is up. 50 units tall (to the mane); about 3.6 blocks.
"""
from __future__ import annotations

import math

from _boxmodel import Model, rod, spike
from _digibeast import quadruped
from _pgen1 import smooth_path
from _regi import _hash, ellipsoid, lit
from _route import mix, pal, tone

HEIGHT = 50
SCALE = round(3.6 * 16 / HEIGHT, 3)
HITBOX = [2.0, 38 / 16]
KIND = "quadruped"
K = 3
LOOK = ("a wild horse of storm cloud: a fluffy white body with green patches, green legs banded in cloud, a dark violet "
        "horned mask and a vast curling mane and tail of grey and white cloud")

BASE = {"cloud": (240, 240, 246), "cloud_dark": (196, 196, 210), "grey": (156, 154, 168), "grey_dark": (116, 114, 128),
        "green": (70, 120, 70), "green_light": (110, 160, 90), "violet": (70, 40, 90), "violet_light": (120, 80, 150),
        "eye": (220, 40, 40), "hoof": (60, 40, 70)}
SHINY = {"green": (170, 170, 60), "green_light": (210, 210, 100), "grey": (220, 150, 170), "grey_dark": (180, 110, 140),
         "cloud_dark": (230, 200, 214)}


def P(v):
    return pal(BASE, SHINY, v)


def solid(key, glow=False):
    def s(x, y, z, face, variant, **k):
        c = P(variant)[key]
        return (c, c) if glow else (tone(c, face), None)
    return s


def cloudf(x, y, z, face, variant, **k):
    p = P(variant)
    if face == "up":
        return p["cloud"], None
    return lit(p["cloud"], face, y, 20, 10), None


def bodyf(x, y, z, face, variant, **k):
    """White cloud with green patches like Tornadus' hide."""
    p = P(variant)
    if math.sin(x * 0.6 + z * 0.35) * math.sin(z * 0.5 - y * 0.4) > 0.45:
        return tone(p["green"], face), None
    return cloudf(x, y, z, face, variant)


def legf(x, y, z, face, variant, **k):
    p = P(variant)
    if (y % 5.0) < 1.4:
        return cloudf(x, y, z, face, variant)
    return tone(p["green"], face), None


def greyf(x, y, z, face, variant, **k):
    """Grey storm cloud, curling in pale spirals on its sides."""
    p = P(variant)
    if face in ("east", "west", "north"):
        u = z if face != "north" else x
        r = math.hypot(u % 5.0 - 2.5, y % 5.0 - 2.5)
        a = math.atan2(y % 5.0 - 2.5, u % 5.0 - 2.5)
        if abs((r - a * 0.3) % 1.1) < 0.18 and r < 2.0:
            return p["cloud"], None
    return lit(p["grey"], face, y, 34, 12), None


def maskf(x, y, z, face, variant, **k):
    p = P(variant)
    if face in ("east", "west") and math.hypot(z + 22.4, y - 31.6) < 0.8:
        return p["eye"], p["eye"]
    return lit(p["violet"], face, y, 30, 3), None


def build() -> Model:
    m = Model("gallopinggale")
    mats = {"skin": bodyf, "belly": cloudf, "neck": bodyf, "head": maskf, "leg_upper": bodyf, "leg_lower": legf,
            "paw": solid("hoof"), "claw": solid("hoof"), "tail": greyf}
    a = quadruped(m, mats, "gallopinggale", length=24.0, body_y=17.0, body_rx=5.0, body_ry=5.4, chest_bulk=1.15,
                  neck=((0, 24, -14), (0, 29, -18)), head_len=9.0, head_w=2.8, head_h=3.6, snout=0.6, mouth_open=0,
                  leg_bulk=1.0, tail=((0, 19, 14), (0, 21, 19), (0, 24, 24)), tail_r=(2.6, 2.2, 1.6), toes=0,
                  claws=False)
    bd, hd = a["body"], a["head"]
    for i in range(10):                                                          # fluffy cloud over the body
        c = (_hash(i, 1) * 6 - 3, 20.0 + _hash(i, 2) * 3.0, -10.0 + i * 2.2)
        ellipsoid(m, bd, c[0], c[1], c[2], 3.0, 2.6, 3.0, cloudf, step=1)
    ellipsoid(m, bd, 0, 16.0, -12.6, 2.8, 2.6, 1.8, solid("violet_light"), step=1)   # violet chest tuft
    for sx in (-1, 1):                                                           # horns on the mask
        rod(m, hd, (sx * 1.6, 32.6, -19.0), (sx * 3.6, 36.6, -16.6), 1.6, solid("violet_light"), extend=0.4)
        spike(m, hd, (sx * 3.6, 36.6, -16.6), (sx * 0.2, 1, 0.4), 1.2, 3.0, solid("violet_light"), tip=0.5)
    mane = m.bone("mane", a["neck"], (0, 30.0, -16.0))                            # the vast billowing mane
    for i, (c, r) in enumerate((((0, 34.0, -14.0), 4.6), ((0, 39.0, -10.0), 5.6), ((0, 44.0, -4.0), 5.4),
                                ((0, 43.0, 3.0), 5.0), ((0, 38.0, 8.0), 4.6), ((2.0, 34.0, -6.0), 4.0),
                                ((-2.4, 40.0, -2.0), 4.4), ((0, 32.0, 12.0), 4.0))):
        ellipsoid(m, mane, c[0], c[1], c[2], r * 0.9, r, r, greyf if i % 3 else cloudf, step=1)
    tl = a["tail"]                                                               # long trailing cloud tail
    for i, (c, r) in enumerate((((0, 25.0, 25.0), 3.4), ((0, 28.0, 29.0), 3.8), ((0, 26.0, 33.0), 3.2),
                                ((0, 22.0, 36.0), 2.6))):
        ellipsoid(m, tl, c[0], c[1], c[2], r * 0.8, r, r, greyf if i % 2 else cloudf, step=1)
    return m
