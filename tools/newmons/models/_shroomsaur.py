"""Shared parts of the CobbleEffort Bulbasaur line (Grass/Psychic mushroom frogs, after the art the user shared):
palettes, the shaders (teal frog skin with orange joint pads, cream gilled mushroom-stem flesh, speckled
red caps with glowing sparkles, red-ringed eyes, gradient toes) and builders for cones, caps and splayed legs.

Front is -z, y up, +x the creature's left.
"""
from __future__ import annotations

import math

from _boxmodel import mix, spike
from _route import pal, round_eye, tone

BASE = {"skin": (52, 204, 170), "skin_dark": (30, 150, 128), "skin_light": (120, 232, 196),
        "pad": (246, 176, 52), "pad_rim": (214, 122, 36),
        "stem": (232, 238, 214), "gill": (196, 208, 178), "stem_shade": (204, 214, 188),
        "cap": (226, 60, 46), "cap_dark": (170, 34, 34), "speck": (255, 244, 214), "spark": (255, 236, 160),
        "cheek": (222, 54, 52), "cheek_rim": (150, 30, 34), "iris_g": (60, 170, 70), "iris_o": (246, 160, 40),
        "iris_r": (255, 70, 70), "mouth": (196, 64, 92), "mouth_in": (120, 34, 56), "tongue": (240, 120, 140),
        "toe": (232, 66, 52), "toe_y": (246, 176, 52), "leaf": (60, 170, 90), "horn": (240, 240, 226),
        "belly": (250, 216, 132)}
# shiny: moonlit mushrooms (cobalt caps with silver speckles, lilac flesh, aqua-blue skin, violet pads)
SHINY = {"skin": (70, 150, 226), "skin_dark": (44, 104, 180), "skin_light": (140, 196, 246),
         "pad": (176, 110, 236), "pad_rim": (120, 70, 190),
         "stem": (234, 222, 246), "gill": (206, 190, 226), "stem_shade": (212, 198, 230),
         "cap": (52, 82, 214), "cap_dark": (30, 46, 150), "speck": (230, 240, 255), "spark": (170, 230, 255),
         "cheek": (136, 70, 220), "cheek_rim": (80, 40, 150), "iris_r": (120, 220, 255), "iris_o": (170, 120, 255),
         "toe": (150, 80, 230), "toe_y": (176, 110, 236), "leaf": (60, 150, 200), "belly": (226, 200, 250)}


def P(v):
    return pal(BASE, SHINY, v)


def _hash(a, b, c):
    s = math.sin(a * 127.1 + b * 311.7 + c * 74.7) * 43758.5453
    return s - math.floor(s)


def speck(x, y, z, cell=1.7, r=0.42):
    """A white speckle on a jittered 3-D grid -> 0 (none), 1 (speckle) or 2 (a glowing sparkle)."""
    cx, cy, cz = math.floor(x / cell), math.floor(y / cell), math.floor(z / cell)
    px = (cx + 0.2 + 0.6 * _hash(cx, cy, cz)) * cell
    py = (cy + 0.2 + 0.6 * _hash(cy, cz, cx)) * cell
    pz = (cz + 0.2 + 0.6 * _hash(cz, cx, cy)) * cell
    d = math.sqrt((x - px) ** 2 + (y - py) ** 2 + (z - pz) ** 2)
    if d > r * cell:
        return 0
    return 2 if _hash(cx + 9, cy, cz) < 0.3 else 1


def skin(pads=()):
    """Teal frog skin, darker below, with round orange pads ((x, y, z, r) centres, painted on any face near them)."""
    def s(x, y, z, face, variant, **k):
        p = P(variant)
        for (px, py, pz, r) in pads:
            d = math.sqrt((x - px) ** 2 + (y - py) ** 2 + (z - pz) ** 2)
            if d < r:
                return tone(p["pad"] if d < r * 0.78 else p["pad_rim"], face), None
        c = p["skin"]
        if face == "down":
            c = p["skin_dark"]
        elif face == "up":
            c = mix(c, p["skin_light"], 0.25)
        return tone(c, face), None
    return s


def stem(x, y, z, face, variant, **k):
    """Cream mushroom-stem flesh with fine vertical gills (lines every 1.5 units across the face)."""
    p = P(variant)
    u = z if face in ("east", "west") else x
    if face in ("up", "down"):
        u = math.atan2(z, x) * 6
    c = p["gill"] if abs((u / 1.5) % 1 - 0.5) < 0.12 else p["stem"]
    if face == "down":
        c = p["stem_shade"]
    return tone(c, face), None


def capf(x, y, z, face, variant, **k):
    """A speckled red cap: white speckles, some glowing like the sparkles in the art."""
    p = P(variant)
    sp = speck(x, y, z)
    if sp == 2:
        return p["spark"], p["spark"]
    if sp == 1:
        return p["speck"], None
    c = p["cap"] if face != "down" else p["cap_dark"]
    return tone(c, face), None


def toef(y0, y1):
    """Feet that turn from the leg colour above to red-orange toes."""
    def s(x, y, z, face, variant, **k):
        p = P(variant)
        t = min(1.0, max(0.0, (y - y0) / max(0.1, y1 - y0)))
        return tone(mix(p["toe"], p["toe_y"], t), face), None
    return s


def solid(key):
    def s(x, y, z, face, variant, **k):
        return tone(P(variant)[key], face), None
    return s


def face_eye(face, x, y, z, ex, ey, r, iris, cheek=0.0, glow=False, variant=None):
    """An eye on the front of the head at (+-ex, ey), with an optional red cheek ring of radius `cheek` round it."""
    if face != "north":
        return None
    p = P(variant)
    for sx in (-1, 1):
        dx, dy = x - sx * ex, y - ey
        e = round_eye(dx * sx, dy, r, p[iris], glow=p[iris] if glow else None)
        if e is not None:
            return e
        if cheek and math.hypot(dx, dy) < cheek:
            return (p["cheek"] if math.hypot(dx, dy) < cheek * 0.85 else p["cheek_rim"]), None
    return None


def cone(m, bone, cx, cy, cz, r, h, shader, tiers=4, tilt=(0.0, 0.0)):
    """A cone of stacked rounded tiers (base radius r, height h), leaning by tilt (dx, dz per unit up)."""
    for i in range(tiers):
        t0, t1 = i / tiers, (i + 1) / tiers
        rr = max(0.5, r * (1 - t0) ** 1.1)
        y0 = cy + h * t0
        y1 = cy + h * t1 + 0.02
        ox, oz = tilt[0] * h * t0, tilt[1] * h * t0
        m.round_box(bone, cx + ox, cz + oz, rr, rr, y0, y1, shader, cut=max(0.3, round(rr * 0.35, 1)))


def mushroom(m, bone, cx, cy, cz, r, h, tilt=(0.0, 0.0)):
    """A pointed red mushroom cap (fly-agaric cone) on a short cream collar."""
    m.round_box(bone, cx, cz, r * 0.62, r * 0.62, cy - 1.2, cy + 0.3, stem, cut=max(0.4, round(r * 0.2, 1)))
    m.round_box(bone, cx, cz, r, r, cy, cy + 1.0, capf, cut=max(0.5, round(r * 0.3, 1)))  # the brim
    cone(m, bone, cx + tilt[0], cy + 1.0, cz + tilt[1], r * 0.92, h - 1.0, capf, tiers=max(3, int(h / 1.6)), tilt=tilt)


def leg(m, bone, x, z, top, thick, upper, toes=3, toe_len=1.6, splay=1.0):
    """A splayed frog leg: upper part (shader `upper`), a red-orange foot with `toes` toes."""
    sx = 1 if x > 0 else -1
    m.round_box(bone, x, z, thick, thick, 1.0, top, upper, cut=max(0.4, round(thick * 0.35, 1)))
    m.round_box(bone, x - sx * thick * 0.9, z, thick * 1.3, thick * 1.05, top - thick * 1.2, top + thick * 0.5, upper,
                cut=max(0.4, round(thick * 0.4, 1)))                       # the thigh, out from the body
    foot = toef(0, 2.0)
    m.round_box(bone, x + sx * 0.4 * splay, z - 0.3, thick + 0.4, thick + 0.4, 0, 1.6, foot, cut=0.6)
    for i in range(toes):
        a = (i - (toes - 1) / 2) * 0.55
        d = (math.sin(a) * 0.8 + sx * 0.25 * splay, -0.25, -math.cos(a))
        spike(m, bone, (x + sx * 0.3 * splay + math.sin(a) * thick * 0.7, 0.6, z - thick * 0.6), d,
              max(1.0, thick * 0.45), toe_len, foot, tip=None)
