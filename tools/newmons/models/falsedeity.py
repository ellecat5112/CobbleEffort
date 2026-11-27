"""False Deity (Ice/Dark), the ancient paradox Kyurem, built from boxes after @goldmills_'s art (a commission; the art's
own name).

A shaggy primeval Kyurem. Ragged white fur hangs from its neck, shoulders and legs over a dark grey body, and long
blades of pale blue ice rise from its back and sweep back from its head in a tall crest, a yellow mark across its
brow over a golden eye. Magenta spikes stud its shoulders and back, its claws are long magenta hooks, and its grey
tail is ringed and trails tufts of fur.

Shiny: a brown body, cream fur and teal ice.

Front is -z, y is up. 39 units tall (to the crest); about 4.2 blocks.
"""
from __future__ import annotations

import math

from _boxmodel import Model, rod, spike
from _digibeast import quadruped
from _regi import _hash, ellipsoid, lit
from _route import mix, pal, tone

HEIGHT = 39
SCALE = round(4.2 * 16 / HEIGHT, 3)
HITBOX = [2.8, 34 / 16]
KIND = "quadruped"
K = 3
LOOK = ("a shaggy Kyurem with ragged white fur over a dark grey body, tall blades of pale blue ice on its back and head, "
        "magenta spikes and claws and a ringed tail")

BASE = {"dark": (108, 112, 122), "dark_light": (140, 144, 154), "fur": (246, 246, 250), "fur_shade": (196, 200, 214),
        "ice": (170, 214, 236), "ice_light": (220, 242, 252), "ice_dark": (110, 160, 190), "magenta": (190, 60, 120),
        "magenta_light": (236, 140, 190), "yellow": (250, 214, 60), "eye": (240, 170, 40)}
SHINY = {"dark": (100, 76, 60), "dark_light": (140, 110, 86), "fur": (240, 226, 196), "fur_shade": (210, 190, 150),
         "ice": (110, 220, 200), "ice_light": (190, 250, 236), "ice_dark": (60, 160, 150)}


def P(v):
    return pal(BASE, SHINY, v)


def solid(key, glow=False):
    def s(x, y, z, face, variant, **k):
        c = P(variant)[key]
        return (c, c) if glow else (tone(c, face), None)
    return s


def darkf(x, y, z, face, variant, **k):
    p = P(variant)
    return lit(p["dark"], face, y, 18, 10), None


def furf(x, y, z, face, variant, box=None, **k):
    """A ragged hank of white fur, shaded in streaks."""
    p = P(variant)
    if (x * 2.1 + z * 1.7) % 1.6 < 0.35:
        return p["fur_shade"], None
    return tone(p["fur"], face), None


def icef(x, y, z, face, variant, box=None, **k):
    """A blade of ice: pale blue, lighter along one edge, darker along the other."""
    p = P(variant)
    if face == "up":
        return p["ice_light"], None
    if face in ("east", "north"):
        return p["ice"], None
    return p["ice_dark"], None


def spikef(x, y, z, face, variant, box=None, **k):
    p = P(variant)
    d = (box.lo[2] + box.size[2] - z) / max(box.size[2], 0.01)
    return tone(p["magenta_light"] if d > 0.6 else p["magenta"], face), None


def headf(x, y, z, face, variant, **k):
    p = P(variant)
    if face in ("east", "west") and math.hypot(z + 23.6, y - 30.2) < 0.8:
        return p["eye"], p["eye"]
    if face in ("east", "west", "up") and abs(y - (31.4 + (z + 22.0) * 0.25)) < 0.4:
        return p["yellow"], None
    return icef(x, y, z, face, variant)


def tailf(x, y, z, face, variant, box=None, **k):
    p = P(variant)
    d = box.lo[2] + box.size[2] - z
    if d % 2.4 < 0.6:
        return p["dark"], None
    return tone(p["dark_light"], face), None


def build() -> Model:
    m = Model("falsedeity")
    mats = {"skin": darkf, "belly": darkf, "neck": darkf, "head": headf, "leg_upper": darkf, "leg_lower": darkf,
            "paw": darkf, "claw": spikef, "tail": tailf}
    a = quadruped(m, mats, "falsedeity", length=28.0, body_y=17.0, body_rx=6.0, body_ry=6.0, chest_bulk=1.2,
                  neck=((0, 23, -15), (0, 28, -20)), head_len=9.0, head_w=3.0, head_h=3.8, snout=0.7, mouth_open=6,
                  leg_bulk=1.3, tail=((0, 19, 18), (0, 17, 24), (0, 14, 30), (0, 13, 36)), tail_r=(2.6, 2.0, 1.4, 1.0))
    bd, hd = a["body"], a["head"]
    for i in range(18):                                                          # ragged white fur
        ang = _hash(i, 4) * 2 * math.pi
        base = (math.cos(ang) * 6.0, 18.0 + math.sin(ang) * 3.0, -14.0 + (i % 9) * 2.6)
        d = (math.cos(ang) * 0.5, -1.0, 0.3)
        spike(m, bd, base, d, 2.6, 5.0 + 3.0 * _hash(i, 5), furf, tip=1.2)
    for i in range(6):                                                           # fur ruff at the neck
        ang = math.radians(i * 60)
        spike(m, a["neck"], (math.cos(ang) * 3.0, 25.0, -16.0 + math.sin(ang) * 2.0), (math.cos(ang) * 0.6, -0.6, -0.6),
              2.6, 5.0, furf, tip=1.0)
    for j, (base, d, L) in enumerate((((2.0, 22.0, -6.0), (0.3, 1, 0.5), 15.0), ((-2.0, 22.0, -2.0), (-0.3, 1, 0.7), 13.0),
                                      ((3.0, 21.0, 4.0), (0.5, 1, 0.8), 11.0), ((-3.0, 21.0, 8.0), (-0.5, 0.8, 1), 10.0))):
        rod(m, bd, base, tuple(b + q * L / math.sqrt(sum(v * v for v in d)) for b, q in zip(base, d)), 1.4, icef,
            extend=0.6, t2=4.0)                                                  # blades of ice on its back
    for j, (dx, h) in enumerate(((0.0, 16.0), (-1.4, 10.0), (1.4, 10.0))):         # tall ice crest
        spike(m, hd, (dx, a["skull_top"] - 0.4, -20.0), (dx * 0.2, 1, 0.5), 2.4, h, icef, tip=1.2)
    for i in range(8):                                                           # magenta spikes
        sx = 1 if i % 2 else -1
        spike(m, bd, (sx * 5.0, 21.0, -10.0 + i * 3.0), (sx * 0.8, 0.6, 0.3), 1.6, 4.0, spikef, tip=0.6)
    return m
