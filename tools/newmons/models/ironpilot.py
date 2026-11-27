"""Iron Pilot (Steel/Electric), the future paradox Genesect, built from boxes after @gooompy's art ("Genesect Mk II";
the art's own name).

A little robot pilot hanging from a great swept flying-wing of dark navy steel, its slots and engine pods glowing
yellow. Its head is a black visor band with glowing yellow "OO" eyes over a white neck ball; its slim white body is
plated in grey, its arms reach up to grip the wing, and its legs end in round jet thrusters roaring yellow flame.

Drive forms (its cosmetic slot): a Blaze Rod makes it Steel/Fire and its glow red, a Prismarine Shard Steel/Water and
blue, Blue Ice Steel/Ice and pale cyan.

Shiny: a silver wing with magenta glow.

Front is -z, y is up. 33 units tall (to the wing); about 1.8 blocks.
"""
from __future__ import annotations

import math

from _boxmodel import Model, rod, spike
from _pgen1 import CLEAR, inside
from _regi import ellipsoid, lit
from _route import mix, tone

HEIGHT = 33
SCALE = round(1.8 * 16 / HEIGHT, 3)
HITBOX = [1.2, 30 / 16]
KIND = "floater"
K = 3
LOOK = ("a little robot pilot hanging from a great swept navy flying-wing with glowing slots, a black visor head with "
        "glowing OO eyes, a slim white body and jet-thruster legs")
FORM_VARIANTS = [("burn-drive", "burn"), ("douse-drive", "douse"), ("chill-drive", "chill")]

BASE = {"navy": (56, 62, 100), "navy_light": (96, 104, 150), "white": (240, 242, 248), "grey": (150, 156, 176),
        "black": (28, 28, 36), "glow": (255, 210, 60), "glow_light": (255, 246, 190)}
SHINY = {"navy": (180, 186, 200), "navy_light": (220, 224, 234), "glow": (240, 90, 220), "glow_light": (255, 200, 250)}
DRIVES = {"burn": {"glow": (250, 80, 60), "glow_light": (255, 190, 160)},
          "douse": {"glow": (60, 150, 255), "glow_light": (180, 220, 255)},
          "chill": {"glow": (150, 236, 250), "glow_light": (230, 252, 255)}}
WING = [(0.0, -9.0), (6.0, -8.0), (26.0, 4.0), (27.0, 8.0), (22.0, 8.0), (8.0, 3.0), (0.0, 4.0)]
WY = 32.0


def P(v):
    """The palette for a variant: "", "shiny", or a drive key, optionally with "_shiny"."""
    v = v or ""
    shiny = v.endswith("shiny")
    drive = v.replace("_shiny", "").replace("shiny", "")
    p = dict(BASE)
    if shiny:
        p.update(SHINY)
    if drive in DRIVES:
        p.update(DRIVES[drive])
    return p


def solid(key, glow=False):
    def s(x, y, z, face, variant, **k):
        c = P(variant)[key]
        return (c, c) if glow else (tone(c, face), None)
    return s


def wingf(x, y, z, face, variant, **k):
    """The flying-wing (a thin xz slab): dark navy, a glowing slot along each side, lighter on top."""
    p = P(variant)
    u = abs(x)
    if not inside(WING, u, z):
        return CLEAR
    if face in ("up", "down") and 10.0 < u < 18.0 and abs(z - (u * 0.5 - 2.5)) < 0.5:
        return p["glow"], p["glow"]
    if face == "up":
        return p["navy_light"], None
    return tone(p["navy"], face), None


def visorf(x, y, z, face, variant, **k):
    """The black visor band with glowing pixel "OO" eyes."""
    p = P(variant)
    if face == "north":
        for sx in (-1, 1):
            r = math.hypot(x - sx * 1.5, (y - 26.0) * 0.8)
            if 0.5 < r < 1.0 and ((x * 3) % 1.0 < 0.7):
                return p["glow"], p["glow"]
    return lit(p["black"], face, y, 26, 2), None


def bodyf(x, y, z, face, variant, **k):
    p = P(variant)
    if face == "north" and abs(x) < 1.0:
        return tone(p["grey"], face), None
    return lit(p["white"], face, y, 16, 6), None


def flamef(x, y, z, face, variant, box=None, **k):
    p = P(variant)
    d = (box.lo[2] + box.size[2] - z) / max(box.size[2], 0.01)
    c = mix(p["glow"], p["glow_light"], d)
    return c, c


def build() -> Model:
    m = Model("ironpilot")
    top = m.bone("ironpilot", None, (0, 0, 0))
    bd = m.bone("body", top, (0, 18.0, 0))
    m.round_box(bd, 0, 0.0, 2.0, 1.6, 14.0, 21.0, bodyf, cut=0.6)                     # slim white body
    for sx in (-1, 1):
        m.box(bd, sx * 1.0 - 1.4, 17.0, -2.0, sx * 1.0 + 1.4, 21.4, 2.0, solid("grey"))   # grey plates
    hd = m.bone("head", bd, (0, 22.0, 0))
    ellipsoid(m, hd, 0, 22.6, 0.0, 1.4, 1.4, 1.4, solid("white"), step=1)            # neck ball
    m.round_box(hd, 0, -0.4, 3.6, 2.2, 24.4, 27.8, visorf, cut=1)                    # the visor head
    wg = m.bone("cap", hd, (0, WY, 0))                                              # the great flying-wing
    tilt = dict(rotation=(26, 0, 0), pivot=(0, WY, 0))                          # pitched so its face shows
    m.box(wg, -27.5, WY - 0.6, -9.5, 27.5, WY + 0.6, 8.5, wingf, **tilt)
    for sx in (-1, 1):
        m.box(wg, sx * 26.4 - 0.4, WY - 4.0, 4.0, sx * 26.4 + 0.4, WY + 0.6, 8.0, solid("navy"), **tilt)   # tail fins
        rod(m, wg, (sx * 8.0, WY - 1.8, -3.0), (sx * 8.0, WY - 1.8, 3.0), 2.6, solid("navy"), extend=0.2)   # pods
        spike(m, wg, (sx * 8.0, WY - 1.8, 3.4), (0, 0, 1), 2.0, 3.0, flamef, tip=1.0)
        ellipsoid(m, wg, sx * 8.0, WY - 1.8, -3.4, 1.2, 1.2, 0.6, solid("glow", True), step=1)
    for nm, sx in (("arm_left", 1), ("arm_right", -1)):                          # arms up to the wing
        ar = m.bone(nm, bd, (sx * 2.2, 20.4, 0))
        rod(m, ar, (sx * 2.2, 20.4, 0.0), (sx * 4.4, 25.0, -1.0), 1.2, solid("white"), extend=0.3)
        rod(m, ar, (sx * 4.4, 25.0, -1.0), (sx * 4.0, WY - 0.8, -1.0), 1.2, solid("grey"), extend=0.3)
    for nm, sx in (("leg_left", 1), ("leg_right", -1)):                          # jet-thruster legs
        lg = m.bone(nm, bd, (sx * 1.2, 14.0, 0))
        rod(m, lg, (sx * 1.2, 14.0, 0.0), (sx * 2.0, 9.0, -0.6), 1.6, solid("grey"), extend=0.3)
        rod(m, lg, (sx * 2.0, 9.0, -0.6), (sx * 2.2, 6.0, 0.0), 2.2, solid("white"), extend=0.3)
        m.round_box(lg, sx * 2.2, 0.0, 1.6, 1.6, 4.2, 6.4, solid("black"), cut=0.5)
        spike(m, lg, (sx * 2.2, 4.4, 0.0), (0, -1, 0), 2.4, 4.4, flamef, tip=1.0)
    return m
