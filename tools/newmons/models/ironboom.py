"""Iron Boom (Electric/Dark), the future paradox Zekrom, built from boxes after the "Unovan paradoxes" art the user
shared (the art's own name; artist not named).

A hulking robot Zekrom of glossy black, with panels of glowing cyan full of drifting stars. Great drum-shaped
turbines sit on its shoulders, cyan faces swirling, and jet wings of cyan banded with black slats sweep back from
them. Its beaked head glares with red eyes, its heavy arms end in black claws, its thick legs stand on slatted feet,
and the drum of its tail generator bristles with spikes.

Shiny: white plating with violet panels.

Front is -z, y is up. 56 units tall (to the wings); about 4.0 blocks.
"""
from __future__ import annotations

import math

from _boxmodel import Model, rod, spike
from _pgen1 import stars
from _regi import ellipsoid, lit
from _route import mix, pal, tone
from _tao import tao

HEIGHT = 56
SCALE = round(4.0 * 16 / HEIGHT, 3)
HITBOX = [2.8, 48 / 16]
KIND = "biped"
K = 3
LOOK = ("a hulking glossy black robot Zekrom with starry cyan panels, drum turbines on its shoulders, cyan jet wings, "
        "red eyes and a spiked drum of a tail")

BASE = {"black": (34, 36, 42), "black_light": (70, 74, 84), "cyan": (60, 200, 240), "cyan_light": (170, 240, 255),
        "star": (255, 255, 255), "eye": (230, 50, 60), "grey": (110, 114, 126)}
SHINY = {"black": (226, 228, 236), "black_light": (250, 250, 254), "cyan": (170, 110, 240), "cyan_light": (226, 200, 255)}


def P(v):
    return pal(BASE, SHINY, v)


def solid(key, glow=False):
    def s(x, y, z, face, variant, **k):
        c = P(variant)[key]
        return (c, c) if glow else (tone(c, face), None)
    return s


def blackf(x, y, z, face, variant, **k):
    p = P(variant)
    if face == "up":
        return p["black_light"], None
    return lit(p["black"], face, y, 30, 16), None


def panelf(x, y, z, face, variant, **k):
    """Glowing cyan full of drifting stars."""
    p = P(variant)
    if stars(x, y, z, face, cell=1.3, r=0.2, prob=0.35):
        return p["star"], p["star"]
    return p["cyan"], p["cyan"]


def hullf(x, y, z, face, variant, **k):
    """Glossy black, with cyan panels on its chest, thighs and shins."""
    if face == "north" and ((abs(x) > 1.2 and 34.0 < y < 40.0) or (8.0 < y < 14.0) or (22.0 < y < 26.0)):
        return panelf(x, y, z, face, variant)
    return blackf(x, y, z, face, variant)


def headf(x, y, z, face, variant, **k):
    p = P(variant)
    if face in ("east", "west") and math.hypot(z + 7.6, y - 52.4) < 0.8:
        return p["eye"], p["eye"]
    return blackf(x, y, z, face, variant)


def drumf(x, y, z, face, variant, **k):
    """A shoulder turbine: black rim, its outer face a swirl of glowing cyan rings."""
    p = P(variant)
    if face in ("east", "west"):
        r = math.hypot(y - 41.0, z - 1.0)
        if r < 4.4:
            if (r % 1.4) < 0.3:
                return p["cyan_light"], p["cyan_light"]
            return panelf(x, y, z, face, variant)
    return blackf(x, y, z, face, variant)


def jetf(x, y, z, face, variant, box=None, **k):
    """A jet wing: glowing cyan banded with black slats across it (rods: z along)."""
    p = P(variant)
    d = box.lo[2] + box.size[2] - z
    if d % 4.0 < 1.2:
        return blackf(x, y, z, face, variant)
    return panelf(x, y, z, face, variant)


def tailf(x, y, z, face, variant, **k):
    p = P(variant)
    if face in ("south", "up", "down") and math.hypot(x, y - 18.0) < 3.6:
        return panelf(x, y, z, face, variant)
    return blackf(x, y, z, face, variant)


def build() -> Model:
    m = Model("ironboom")
    mats = {"skin": hullf, "belly": hullf, "neck": blackf, "head": headf, "arm": blackf, "hand": blackf,
            "claw": solid("grey"), "thigh": hullf, "shin": hullf, "foot": blackf, "talon": solid("grey"),
            "tail": blackf, "tail_tip": blackf}
    a = tao(m, mats, "ironboom", bulk=1.25, neck_top=(0, 48.0, -6.0), head_len=9.0, head_w=3.6, mouth_open=4, teeth=0,
            tail=((0, 20, 11), (0, 18, 15)), tail_r=(5.0, 4.4))
    bd, hd = a["body"], a["head"]
    spike(m, hd, (0, 48.0, -10.0), (0, -0.5, -1), 3.0, 6.0, blackf, tip=1.4)        # the beak
    for nm, sx in (("wing_left", 1), ("wing_right", -1)):
        wg = m.bone(nm, bd, (sx * 8.0, 41.0, 1.0))
        m.round_box(wg, sx * 9.6, 1.0, 2.4, 5.0, 36.0, 46.0, drumf, cut=1)          # shoulder turbine (a drum)
        x0, x1 = sorted((sx * 7.4, sx * 12.0))
        m.box(wg, x0, 37.0, -3.6, x1, 45.0, 5.6, drumf)
        root = (sx * 11.0, 45.0, 3.0)                                            # jet wings
        for d, L, w in (((sx * 1.0, 0.55, 0.4), 22.0, 4.6), ((sx * 1.0, 0.25, 0.5), 18.0, 3.6)):
            n = math.sqrt(sum(v * v for v in d))
            end = tuple(r + q / n * L for r, q in zip(root, d))
            rod(m, wg, root, end, 1.4, jetf, extend=0.6, t2=w)
            spike(m, wg, end, d, 1.8, 3.6, blackf, tip=0.8)
    tl = a["tail"]                                                               # the spiked tail drum
    m.round_box(tl, 0, 18.0, 4.0, 4.0, 13.0, 23.0, tailf, cut=1)
    for i in range(8):
        ang = 2 * math.pi * i / 8
        spike(m, tl, (math.cos(ang) * 4.0, 18.0 + math.sin(ang) * 4.0, 18.0), (math.cos(ang), math.sin(ang), 0.2), 1.8,
              3.6, solid("grey"), tip=0.6)
    return m
