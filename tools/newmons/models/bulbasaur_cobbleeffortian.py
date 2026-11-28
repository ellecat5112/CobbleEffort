"""The CobbleEffort Bulbasaur (Grass/Psychic), a little mushroom frog after the art the user shared: a squat teal
frog-lizard with a wide head, big green eyes and an open pink mouth, round orange pads on its shoulders, hips and
knees, red-orange toes, and a cream patch on its back sprouting small gilled mushroom cones.

Front is -z, y is up. 13 units tall; baseScale 0.85 (0.7 m).
"""
from __future__ import annotations

from _boxmodel import Model
from _route import tone
from _shroomsaur import P, cone, face_eye, leg, skin, stem

SCALE = 0.85
HITBOX = [0.8, 0.8]
KIND = "quadruped"
K = 5
HEIGHT = 14
LOOK = ("a squat teal mushroom frog with a wide head, big green eyes, an open pink mouth, orange joint pads, "
        "red-orange toes and small cream mushroom cones on its back")

PADS = [(s * 5.2, 6.6, -2.6, 1.9) for s in (-1, 1)] + [(s * 5.2, 6.0, 4.6, 2.0) for s in (-1, 1)]
bodyf = skin(PADS)


def backf(x, y, z, face, variant, **k):
    """The cream patch on its back (gilled like a mushroom stem)."""
    return stem(x, y, z, face, variant)


def headf(x, y, z, face, variant, **k):
    p = P(variant)
    e = face_eye(face, x, y, z, 3.0, 10.5, 1.45, "iris_g", variant=variant)
    if e is not None:
        return e
    if face == "north" and 5.6 < y < 7.6 and abs(x) < 3.6 - (7.6 - y) * 0.6:
        if y < 6.4 and abs(x) < 1.6:
            return p["tongue"], None                                        # tongue in the open mouth
        return (p["mouth_in"] if y < 7.0 else p["mouth"]), None
    return bodyf(x, y, z, face, variant)


def kneef(x, y, z, face, variant, **k):
    p = P(variant)
    if 2.2 < y < 3.8:
        return tone(p["pad"], face), None                                   # orange knee pad
    return tone(p["skin"], face), None


def build() -> Model:
    m = Model("bulbasaur_cobbleeffortian")
    top = m.bone("bulbasaur_cobbleeffortian", None, (0, 0, 0))
    bd = m.bone("body", top, (0, 6, 1))
    m.round_box(bd, 0, 1.2, 5.4, 6.2, 3.2, 8.8, bodyf, cut=1.6)            # squat body
    m.round_box(bd, 0, 1.6, 4.0, 5.0, 8.7, 9.6, backf, cut=1.4)            # cream back patch
    cp = m.bone("cap", bd, (0, 9.6, 1.5))
    for (cx, cz, r, h, lean) in ((0, -1.6, 1.8, 4.4, 0.0), (-2.8, 0.4, 1.4, 3.4, -0.25), (2.8, 0.4, 1.4, 3.4, 0.25),
                                 (0, 2.4, 1.7, 3.8, 0.0), (-2.6, 4.0, 1.2, 2.8, -0.25), (2.6, 4.0, 1.2, 2.8, 0.25),
                                 (0, 5.6, 1.2, 2.4, 0.0)):
        cone(m, cp, cx, 9.3, cz, r, h, stem, tiers=4, tilt=(lean, 0.2))      # gilled mushroom cones, leaning back
    hd = m.bone("head", bd, (0, 7, -4))
    m.round_box(hd, 0, -6.6, 4.8, 3.6, 5.0, 11.4, headf, cut=1.4)          # wide frog head
    for sx in (-1, 1):
        m.round_box(hd, sx * 3.0, -9.3, 1.7, 1.3, 8.8, 12.2, headf, cut=0.6)  # bulging frog eyes
    for nm, x, z in (("leg_front_left", 4.8, -2.6), ("leg_front_right", -4.8, -2.6),
                     ("leg_back_left", 4.8, 4.8), ("leg_back_right", -4.8, 4.8)):
        lg = m.bone(nm, top, (x, 5.5, z))
        leg(m, lg, x + (0.6 if x > 0 else -0.6), z, 5.5, 1.5, kneef, toes=3, toe_len=1.4)
    return m
