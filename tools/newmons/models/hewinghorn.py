"""Hewing Horn (Bug/Rock), the ancient paradox Genesect, built from boxes after the art the user shared (artist and name
not given; our name). It is revived from the Axe Fossil shown with it.

A Genesect from before it was ever rebuilt: a living beetle. Its thorax and drooping abdomen are dark red and ringed
in segments, armoured with plates of old cream bone pierced by dark holes and studded with red spikes. A great
crescent horn like a stag beetle's rises from its helm; its face is a red mask round two black lenses with green
slit eyes. Its forearms end in curved pale blue blades, its feet in pale blue claws, and two feathered wings of
slate-blue with tan spars rise from its back.

Shiny: a violet body with golden bone.

Front is -z, y is up. 47 units tall (to the wings); about 2.6 blocks.
"""
from __future__ import annotations

import math

from _boxmodel import Model, rod, spike
from _pgen1 import smooth_path
from _regi import ellipsoid, lit
from _route import mix, pal, tone

HEIGHT = 47
SCALE = round(2.6 * 16 / HEIGHT, 3)
HITBOX = [1.6, 40 / 16]
KIND = "biped"
K = 3
LOOK = ("a living beetle Genesect: a dark red segmented body under cream bone plates, a great crescent stag horn, black "
        "lenses with green eyes, pale blue scythe blades and slate-blue feathered wings")

BASE = {"red": (150, 30, 40), "red_dark": (104, 18, 28), "bone": (232, 222, 190), "bone_dark": (190, 176, 140),
        "hole": (60, 50, 50), "blade": (196, 214, 236), "blade_dark": (150, 170, 200), "black": (24, 24, 28),
        "eye": (180, 240, 90), "feather": (100, 110, 150), "feather_light": (150, 160, 196), "spar": (200, 176, 120)}
SHINY = {"red": (100, 50, 150), "red_dark": (70, 30, 110), "bone": (240, 210, 120), "bone_dark": (200, 170, 80)}


def P(v):
    return pal(BASE, SHINY, v)


def solid(key, glow=False):
    def s(x, y, z, face, variant, **k):
        c = P(variant)[key]
        return (c, c) if glow else (tone(c, face), None)
    return s


def segf(x, y, z, face, variant, **k):
    """Dark red, ringed in segments."""
    p = P(variant)
    if (y + 40.0) % 1.8 < 0.35:
        return p["red_dark"], None
    return lit(p["red"], face, y, 22, 8), None


def bonef(x, y, z, face, variant, **k):
    """Old cream bone pierced by dark holes."""
    p = P(variant)
    u = x if face in ("north", "south", "up", "down") else z
    if face != "up" and math.hypot((u % 2.6) - 1.3, (y % 3.2) - 1.6) < 0.45:
        return p["hole"], None
    return tone(p["bone"], face), None


def headf(x, y, z, face, variant, **k):
    """A red mask round two black lenses with green slit eyes."""
    p = P(variant)
    if face == "north":
        for sx in (-1, 1):
            r = math.hypot(x - sx * 1.3, y - 35.2)
            if r < 1.2:
                if abs(x - sx * 1.3) < 0.25 and r < 0.8:
                    return p["eye"], p["eye"]
                return p["black"], None
    if y > 36.6:
        return bonef(x, y, z, face, variant)
    return lit(p["red"], face, y, 35, 3), None


def bladef(x, y, z, face, variant, box=None, **k):
    p = P(variant)
    return tone(p["blade"] if face in ("up", "east", "north") else p["blade_dark"], face), None


def featherf(x, y, z, face, variant, box=None, **k):
    """A wing: slate-blue feathers along a tan spar (rods: y across the broad face, x the thin)."""
    p = P(variant)
    cy = box.lo[1] + box.size[1] / 2
    v = (y - cy) / (box.size[1] / 2)
    if v > 0.6:
        return tone(p["spar"], face), None
    d = box.lo[2] + box.size[2] - z
    if (d % 1.6) < 0.3:
        return p["feather"], None
    return tone(p["feather_light"] if v > 0 else p["feather"], face), None


def build() -> Model:
    m = Model("hewinghorn")
    top = m.bone("hewinghorn", None, (0, 0, 0))
    bd = m.bone("body", top, (0, 24.0, 0))
    ellipsoid(m, bd, 0, 18.0, 3.4, 4.0, 6.0, 4.2, segf, step=1)                     # drooping abdomen
    ellipsoid(m, bd, 0, 28.0, 0.0, 3.2, 4.0, 2.8, segf, step=1)                     # thorax
    m.box(bd, -3.4, 27.0, -3.2, 3.4, 31.0, -2.2, bonef)                            # bone chest plate
    for sx in (-1, 1):
        m.box(bd, sx * 2.0 - 1.8, 29.6, -2.6, sx * 2.0 + 1.8, 32.6, 2.4, bonef)    # bone shoulder plates
        spike(m, bd, (sx * 3.6, 31.6, 0.0), (sx * 0.6, 1, 0), 1.6, 3.0, solid("blade"), tip=0.5)
        for j in range(3):
            spike(m, bd, (sx * 3.4, 22.0 - j * 3.0, 3.6), (sx * 1, 0.2, 0.4), 1.2, 2.0, solid("red"), tip=0.4)
    hd = m.bone("head", bd, (0, 32.6, 0))
    m.round_box(hd, 0, -0.6, 3.2, 2.8, 32.6, 38.4, headf, cut=1)                    # helm
    for sx in (-1, 1):
        spike(m, hd, (sx * 3.0, 37.0, 0.0), (sx * 1, 0.4, 0), 1.6, 2.6, solid("blade"), tip=0.5)
    horn = m.bone("cap", hd, (0, 38.4, -0.4))                                      # the great crescent horn
    for sx in (-1, 1):
        pts = smooth_path([(0, 38.2, -0.4), (sx * 1.2, 41.0, -1.0), (sx * 3.4, 44.6, -0.6), (sx * 2.6, 47.6, 0.0)], 8)
        for i, (a, b) in enumerate(zip(pts, pts[1:])):
            rod(m, horn, a, b, round((2.2 - 1.2 * i / (len(pts) - 2)) * 2) / 2, solid("bone"), extend=0.4)
    for nm, sx in (("arm_left", 1), ("arm_right", -1)):                          # bone arms, blue scythe blades
        ar = m.bone(nm, bd, (sx * 3.4, 30.0, 0))
        el = (sx * 7.0, 26.0, -2.0)
        rod(m, ar, (sx * 3.4, 30.0, 0.0), el, 2.0, bonef, extend=0.4)
        rod(m, ar, el, (sx * 8.4, 20.0, -4.0), 1.8, bonef, extend=0.4)
        bp = smooth_path([(sx * 8.4, 20.0, -4.0), (sx * 9.6, 16.6, -5.0), (sx * 9.0, 13.0, -4.6), (sx * 7.6, 11.6, -4.0)], 6)
        for a, b in zip(bp, bp[1:]):
            rod(m, ar, a, b, 1.2, bladef, extend=0.3, t2=2.0)
        spike(m, ar, el, (sx * 0.5, 0.2, 1), 1.0, 2.4, solid("red"))
    for nm, sx in (("leg_left", 1), ("leg_right", -1)):                          # bone legs, blue claw feet
        lg = m.bone(nm, top, (sx * 2.0, 22.0, 1.0))
        kn = (sx * 4.0, 12.0, -1.6)
        rod(m, lg, (sx * 2.0, 22.0, 1.0), kn, 2.6, bonef, extend=0.6)
        rod(m, lg, kn, (sx * 4.4, 3.0, 0.4), 2.2, bonef, extend=0.4)
        spike(m, lg, kn, (sx * 0.4, 0.4, -1), 1.6, 2.6, solid("blade"), tip=0.5)
        m.box(lg, sx * 4.4 - 1.6, 0, -2.6, sx * 4.4 + 1.6, 3.0, 1.4, solid("blade"))
        spike(m, lg, (sx * 4.4, 1.0, -2.6), (0, -0.2, -1), 1.4, 2.0, solid("blade"), tip=0.5)
    for nm, sx in (("wing_left", 1), ("wing_right", -1)):                        # feathered wings
        wg = m.bone(nm, bd, (sx * 2.0, 31.0, 2.6))
        for j, (d, L) in enumerate((((sx * 0.5, 1.0, 0.25), 18.0), ((sx * 1.0, 0.35, 0.3), 16.0))):
            n = math.sqrt(sum(v * v for v in d))
            end = tuple(r + q / n * L for r, q in zip((sx * 2.0, 31.0, 2.6), d))
            rod(m, wg, (sx * 2.0, 31.0, 2.6), end, 1.0, featherf, extend=0.4, t2=4.4 - j)
            spike(m, wg, end, d, 1.0, 2.0, solid("spar"))
    return m
