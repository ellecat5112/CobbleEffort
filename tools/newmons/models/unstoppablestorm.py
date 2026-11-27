"""Unstoppable Storm (Electric/Flying), the ancient paradox Zekrom, built from boxes after @amalryart's art (Brasto
region; the art's own name).

A Zekrom of storm-dark scales mottled in charcoal and slate, with two pairs of great angular wings, each plate split
by glowing cyan bands like lightning caught in a cloud. Its head roars on a red eye and a pink maw, its arms end in
long hooked claws, and its tail is ringed with glowing cyan bands down to a spiked tip.

Shiny: slate-blue scales with golden bands.

Front is -z, y is up. 62 units tall (to the wings); about 4.6 blocks.
"""
from __future__ import annotations

import math

from _boxmodel import Model, rod, spike
from _regi import lit
from _route import mix, pal, tone
from _tao import tao

HEIGHT = 62
SCALE = round(4.6 * 16 / HEIGHT, 3)
HITBOX = [2.6, 54 / 16]
KIND = "biped"
K = 3
LOOK = ("a storm-dark Zekrom with two pairs of angular wings split by glowing cyan bands, a red eye, hooked claws and "
        "a tail ringed with cyan light")

BASE = {"dark": (40, 44, 50), "slate": (66, 74, 84), "cyan": (70, 210, 250), "cyan_light": (190, 244, 255),
        "eye": (220, 40, 40), "claw": (90, 96, 108), "mouth": (200, 90, 110)}
SHINY = {"dark": (50, 70, 110), "slate": (80, 104, 150), "cyan": (255, 200, 60), "cyan_light": (255, 240, 170)}


def P(v):
    return pal(BASE, SHINY, v)


def solid(key, glow=False):
    def s(x, y, z, face, variant, **k):
        c = P(variant)[key]
        return (c, c) if glow else (tone(c, face), None)
    return s


def scalef(x, y, z, face, variant, **k):
    """Storm-dark scales mottled with slate."""
    p = P(variant)
    n = math.sin(x * 0.5 + y * 0.3) * math.sin(z * 0.45 - y * 0.2)
    c = p["slate"] if n > 0.35 else p["dark"]
    return lit(c, face, y, 34, 18), None


def headf(x, y, z, face, variant, **k):
    p = P(variant)
    if face in ("east", "west") and math.hypot(z + 7.6, y - 52.4) < 0.8:
        return p["eye"], p["eye"]
    return scalef(x, y, z, face, variant)


def wingf(x, y, z, face, variant, box=None, **k):
    """A wing plate: dark, split by a glowing cyan band along it (rods: y across the broad face, z along it)."""
    p = P(variant)
    cy = box.lo[1] + box.size[1] / 2
    v = (y - cy) / (box.size[1] / 2)
    d = (box.lo[2] + box.size[2] - z) / max(box.size[2], 0.01)
    if face in ("east", "west") and -0.3 < v < 0.3 and 0.15 < d < 0.92:     # (an xy rod's broad faces face front)
        c = p["cyan_light"] if abs(v) < 0.08 else p["cyan"]
        return c, c
    return scalef(x, y, z, face, variant)


def tailf(x, y, z, face, variant, box=None, **k):
    p = P(variant)
    d = box.lo[2] + box.size[2] - z
    if d % 3.0 < 0.8:
        return p["cyan"], p["cyan"]
    return scalef(x, y, z, face, variant)


def build() -> Model:
    m = Model("unstoppablestorm")
    mats = {"skin": scalef, "belly": scalef, "head": headf, "claw": solid("claw"), "talon": solid("claw"),
            "tail": scalef, "tail_tip": tailf}
    a = tao(m, mats, "unstoppablestorm", teeth=5)
    bd, hd = a["body"], a["head"]
    for nm, sx in (("wing_left", 1), ("wing_right", -1)):                        # two pairs of angular wings
        wg = m.bone(nm, bd, (sx * 4.0, 42.0, 3.0))
        for root, d, L, w in (((sx * 4.0, 44.0, 3.0), (sx * 1.0, 0.85, 0.3), 26.0, 7.0),
                              ((sx * 4.0, 40.0, 3.6), (sx * 1.0, 0.15, 0.35), 24.0, 6.0)):
            n = math.sqrt(sum(v * v for v in d))
            mid = tuple(r + q / n * L * 0.5 for r, q in zip(root, d))
            end = tuple(r + q / n * L for r, q in zip(root, d))
            rod(m, wg, root, mid, 1.6, wingf, extend=0.6, t2=w)
            rod(m, wg, mid, end, 1.4, wingf, extend=0.6, t2=w * 0.8)
            spike(m, wg, end, d, 2.2, 4.0, scalef, tip=0.8)
            for j in range(3):                                                   # trailing blades
                q = tuple(r + q_ / n * L * (0.35 + 0.25 * j) for r, q_ in zip(root, d))
                spike(m, wg, q, (sx * 0.3, -1, 0.2), 1.6, 5.0 - j, wingf, tip=0.6)
    for sx in (-1, 1):                                                           # horns sweeping back
        spike(m, hd, (sx * 2.4, a["skull_top"] - 0.6, -4.0), (sx * 0.4, 0.5, 1), 1.8, 6.0, scalef, tip=0.8)
    spike(m, hd, (0, a["skull_top"], -6.0), (0, 0.6, 1), 2.0, 7.0, scalef, tip=1.0)
    e = a["tail_end"]                                                            # spiked tail tip
    for d in ((0.5, 0.3, 1), (-0.5, 0.3, 1), (0, -0.4, 1)):
        spike(m, a["tail_tip"], e, d, 2.0, 4.6, tailf, tip=0.8)
    return m
