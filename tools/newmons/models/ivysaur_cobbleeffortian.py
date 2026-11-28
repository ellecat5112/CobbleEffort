"""The CobbleEffort Ivysaur (Grass/Psychic), after the art the user shared: its body has grown into cream,
gilled mushroom flesh in muscly lumps, ringed by pointed cream cones, with a tall speckled red-orange mushroom cap
on its back; a green frog head with big red cheek rings round orange eyes and an open mouth; red-orange feet.

Front is -z, y is up. 20 units tall to the cap's tip; baseScale 0.95 (1.2 m).
"""
from __future__ import annotations

from _boxmodel import Model, mix
from _route import tone
from _shroomsaur import P, cone, face_eye, leg, mushroom, skin, stem

SCALE = 0.95
HITBOX = [1.0, 1.2]
KIND = "quadruped"
K = 5
HEIGHT = 20
LOOK = ("a cream mushroom-flesh frog with muscly gilled lumps, cream cones round a tall speckled red mushroom cap, "
        "a green head with red cheek rings round orange eyes, an open mouth and red-orange feet")

greenf = skin()


def headf(x, y, z, face, variant, **k):
    p = P(variant)
    e = face_eye(face, x, y, z, 3.0, 11.0, 1.1, "iris_o", cheek=2.1, variant=variant)
    if e is not None:
        return e
    if face == "north" and 6.6 < y < 8.8 and abs(x) < 3.0 - (8.8 - y) * 0.5:
        if y < 7.4 and abs(x) < 1.3:
            return p["tongue"], None
        return (p["mouth_in"] if y < 8.1 else p["mouth"]), None
    return greenf(x, y, z, face, variant)


def forelegf(x, y, z, face, variant, **k):
    p = P(variant)
    if y < 4.5:
        return tone(mix(p["skin"], p["stem"], max(0.0, (y - 2.5) / 2)), face), None   # green shins
    return stem(x, y, z, face, variant)


def build() -> Model:
    m = Model("ivysaur_cobbleeffortian")
    top = m.bone("ivysaur_cobbleeffortian", None, (0, 0, 0))
    bd = m.bone("body", top, (0, 8, 1))
    m.round_box(bd, 0, 1.2, 6.4, 7.4, 4.0, 11.4, stem, cut=2.0)            # the stem-flesh body
    for sx in (-1, 1):                                                     # muscly lumps
        m.round_box(bd, sx * 4.6, -3.0, 2.8, 2.8, 5.0, 10.6, stem, cut=1.0)
        m.round_box(bd, sx * 4.8, 5.0, 2.8, 3.0, 4.6, 10.2, stem, cut=1.0)
    m.round_box(bd, 0, 1.4, 4.6, 5.6, 11.2, 12.4, stem, cut=1.6)
    for (cx, cz, r, h, lean) in ((-4.6, -2.6, 1.3, 3.6, -0.3), (4.6, -2.6, 1.3, 3.6, 0.3), (-5.0, 3.2, 1.3, 3.4, -0.3),
                                 (5.0, 3.2, 1.3, 3.4, 0.3), (-2.6, 6.6, 1.2, 3.0, -0.2), (2.6, 6.6, 1.2, 3.0, 0.2),
                                 (0, -4.4, 1.2, 3.0, 0.0)):
        cone(m, bd, cx, 10.6, cz, r, h, stem, tiers=4, tilt=(lean, 0.15))  # pointed cream cones round the cap
    cp = m.bone("cap", bd, (0, 12.4, 1.4))
    mushroom(m, cp, 0, 12.6, 1.4, 4.4, 7.4)                                # the tall speckled red cap
    hd = m.bone("head", bd, (0, 9, -5))
    m.round_box(hd, 0, -8.6, 4.6, 3.6, 6.4, 12.8, headf, cut=1.4)          # green frog head
    for sx in (-1, 1):
        m.round_box(hd, sx * 3.0, -11.0, 2.2, 1.2, 8.8, 13.2, headf, cut=0.8)  # eye/cheek bulges
    for nm, x, z, t in (("leg_front_left", 5.6, -3.0, 2.0), ("leg_front_right", -5.6, -3.0, 2.0),
                        ("leg_back_left", 5.8, 5.4, 2.2), ("leg_back_right", -5.8, 5.4, 2.2)):
        lg = m.bone(nm, top, (x, 7, z))
        leg(m, lg, x + (0.6 if x > 0 else -0.6), z, 7.0, t, forelegf, toes=3, toe_len=1.8)
    return m
