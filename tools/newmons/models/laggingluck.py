"""Lagging Luck (Psychic/Poison), the ancient paradox Victini, built from boxes after the art the user shared (the
art's own name; artist not named).

A slouching, sulky Victini. Its great V has grown lopsided: one huge peach ear rises like a cone, lined in maroon and
hollow black inside, while the other arm of the V juts out sideways as a long maroon blade. Its half-lidded orange
eyes are ringed in magenta, a fang pokes out over its lolling tongue, and it points one maroon finger smugly ahead.
A magenta star marks its chest, its round hips and feet are magenta, and its little cream tail curls in a spiral.
(The art's hand makes a rude gesture; here it points instead.)

Shiny: a lilac V and teal markings.

Front is -z, y is up. 40 units tall (to the ear's tip); about 1.0 block.
"""
from __future__ import annotations

import math

from _boxmodel import Model, rod, spike
from _pgen1 import smooth_path
from _regi import ellipsoid, lit
from _route import mix, pal, tone

HEIGHT = 40
SCALE = round(1.0 * 16 / HEIGHT, 3)
HITBOX = [0.8, 22 / 16]
KIND = "biped"
K = 4
LOOK = ("a slouching Victini with a lopsided V of one huge peach ear and a long maroon blade, half-lidded eyes, a lolling "
        "tongue, a magenta star on its chest and one finger pointing smugly ahead")

BASE = {"cream": (250, 228, 168), "cream_dark": (222, 194, 132), "peach": (246, 188, 136), "maroon": (134, 38, 54),
        "maroon_dark": (96, 24, 38), "black": (40, 36, 40), "magenta": (206, 56, 112), "magenta_dark": (160, 36, 86),
        "iris": (240, 176, 90), "white": (252, 250, 246), "lid": (190, 60, 110), "tongue": (236, 120, 150)}
SHINY = {"peach": (214, 180, 236), "maroon": (110, 70, 160), "maroon_dark": (80, 50, 120), "magenta": (40, 170, 160),
         "magenta_dark": (24, 120, 116), "lid": (40, 150, 150)}
HY = 15.0


def P(v):
    return pal(BASE, SHINY, v)


def solid(key, glow=False):
    def s(x, y, z, face, variant, **k):
        c = P(variant)[key]
        return (c, c) if glow else (tone(c, face), None)
    return s


def headf(x, y, z, face, variant, **k):
    """Cream head; half-lidded eyes ringed in magenta, a lolling pink tongue and one fang on its front."""
    p = P(variant)
    if face == "north":
        for sx in (-1, 1):
            dx, dy = x - sx * 2.0, y - (HY + 0.2)
            r = math.hypot(dx, dy * 1.1)
            if r < 1.5:
                if dy > 0.2:
                    return p["lid"], None                       # heavy upper lid
                if r < 0.55:
                    return p["white"], None
                return p["iris"], None
            if r < 1.9:
                return p["lid"], None
        if abs(x - 0.4) < 0.6 and HY - 3.4 < y < HY - 2.2:
            return p["tongue"], None
        if -0.8 < x < -0.3 and HY - 2.6 < y < HY - 2.0:
            return p["white"], None
    return lit(p["cream"], face, y, HY, 4), None


def ear_cx(y):
    return -1.2 - 0.12 * (y - (HY + 3.0))


def ear_w(y):
    return max(0.8, 8.4 * (1 - (y - (HY + 3.0)) / 21.0))


def earf(x, y, z, face, variant, **k):
    """The tall ear: peach, maroon along its outer (+x) edge, hollow black inside on its front."""
    p = P(variant)
    cx, w = ear_cx(y), ear_w(y)
    u = (x - cx) / (w / 2)
    if u > 0.5 or face == "east":
        return tone(p["maroon"], face), None
    t = (y - (HY + 3.0)) / 21.0
    if face == "north" and 0.12 < t < 0.75 and abs(u + 0.1) < 0.42 * (1 - t / 0.75):
        return p["black"], None
    return tone(p["peach"], face), None


def bodyf(x, y, z, face, variant, **k):
    """Cream torso, a magenta star on its chest, magenta below the waist."""
    p = P(variant)
    if y < 6.0:
        return tone(p["magenta"] if face != "down" else p["magenta_dark"], face), None
    if face == "north":
        a = math.atan2(y - 8.0, x)
        r = math.hypot(x, y - 8.0)
        if r < 1.0 + 1.0 * abs(math.cos(2.5 * a + math.pi / 2)) ** 3:
            return p["magenta"], None
    return lit(p["cream"], face, y, 8, 3), None


def build() -> Model:
    m = Model("laggingluck")
    top = m.bone("laggingluck", None, (0, 0, 0))
    bd = m.bone("body", top, (0, 7.0, 0))
    ellipsoid(m, bd, 0, 8.4, 0.4, 2.6, 3.0, 2.4, bodyf, step=1)                     # torso
    ellipsoid(m, bd, 0, 4.4, 0.6, 3.6, 2.6, 3.0, bodyf, step=1)                     # round magenta hips
    hd = m.bone("head", bd, (0, 11.0, 0))
    ellipsoid(m, hd, 0, HY, -0.2, 4.4, 4.0, 4.0, headf, step=1)                     # big head
    ear = m.bone("cap", hd, (-1.2, HY + 3.0, 0))                                    # the huge cone ear
    for i in range(14):                                                           # a stepped, leaning cone
        y0 = HY + 3.0 + i * 1.5
        cx, w = ear_cx(y0 + 0.75), ear_w(y0 + 0.75)
        d = 1.4 * max(0.4, 1 - i / 16)
        m.box(ear, cx - w / 2, y0, -d, cx + w / 2, y0 + 1.5, d, earf)
    blade = m.bone("blade", hd, (2.0, HY + 2.6, 0))                                 # the V's other arm, sideways
    bp = [(2.0 + i * 1.9, HY + 2.6 - i * 0.18, 0.2) for i in range(9)]
    for i, (a, b) in enumerate(zip(bp, bp[1:])):
        h = 5.4 * (1 - i / 8) + 0.6
        rod(m, blade, a, b, 2.2, solid("maroon"), extend=0.6, t2=round(h * 2) / 2)
    ar = m.bone("arm_right", bd, (-2.4, 9.4, -0.4))                                 # pointing arm
    rod(m, ar, (-2.4, 9.4, -0.4), (-5.4, 10.6, -3.4), 2.0, bodyf, extend=0.4)
    rod(m, ar, (-5.4, 10.6, -3.4), (-6.6, 11.0, -5.4), 1.8, solid("maroon"), extend=0.4)
    spike(m, ar, (-6.6, 11.0, -5.6), (-0.3, 0.2, -1), 0.8, 1.8, solid("maroon"))   # one finger pointing ahead
    al = m.bone("arm_left", bd, (2.4, 9.0, 0))
    rod(m, al, (2.4, 9.0, 0.0), (4.0, 7.6, 0.6), 1.8, bodyf, extend=0.4)
    for nm, sx in (("leg_left", 1), ("leg_right", -1)):
        lg = m.bone(nm, bd, (sx * 1.8, 2.4, 0))
        m.box(lg, sx * 1.8 - 1.2, 0, -1.6, sx * 1.8 + 1.2, 2.6, 1.0, solid("magenta"))
        for c in (-0.5, 0.5):
            spike(m, lg, (sx * 1.8 + c, 0.6, -1.6), (0, -0.2, -1), 0.7, 1.2, solid("maroon"))
    tl = m.bone("tail", bd, (-1.2, 4.0, 2.6))                                       # little spiral tail
    tp = smooth_path([(-1.2, 4.0, 2.6), (-3.6, 2.6, 4.4), (-6.0, 2.4, 3.6), (-6.6, 3.6, 2.4), (-5.6, 4.2, 2.0)], 8)
    for a, b in zip(tp, tp[1:]):
        rod(m, tl, a, b, 1.6, solid("cream"), extend=0.4)
    for p_ in tp[2:7:2]:
        spike(m, tl, p_, (0, 1, 0.3), 0.8, 1.2, solid("magenta"))
    return m
