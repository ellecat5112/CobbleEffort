"""The CobbleEffort Venusaur (Grass/Psychic), after the art the user shared: a massive beast of cream, gilled
mushroom flesh in great muscle lumps, crowned with a cluster of strawberry-red speckled mushroom caps whose sparkles
glow, pale horn-cones curving up behind its head and along its flanks, leaf sprigs at its elbows, a green frog head
with red cheek rings round glowing red eyes, and red-tipped feet. Its spores' Slumbering Aura sends everything
around it to sleep.

Front is -z, y is up. 30 units tall to the top cap; baseScale 1.2 (2.3 m).
"""
from __future__ import annotations

from _boxmodel import Model, chain, mix
from _route import tone
from _shroomsaur import P, cone, face_eye, leg, mushroom, skin, solid, stem

SCALE = 1.2
HITBOX = [2.2, 1.9]
KIND = "quadruped"
K = 4
HEIGHT = 30
LOOK = ("a massive cream mushroom-flesh beast with a cluster of speckled strawberry-red caps on its back, pale horn-"
        "cones, leaf sprigs at its elbows, a green head with red cheek rings round glowing red eyes and red-tipped feet")

greenf = skin()
leaff = solid("leaf")
hornf = solid("horn")


def headf(x, y, z, face, variant, **k):
    p = P(variant)
    e = face_eye(face, x, y, z, 3.6, 13.4, 1.4, "iris_r", cheek=2.6, glow=True, variant=variant)
    if e is not None:
        return e
    if face == "north" and 13.4 + 2.0 < y < 15.6 and 1.0 < abs(x) < 5.4:
        return tone(p["skin_dark"], face), None                            # heavy brow over the eyes
    if face == "north" and 8.6 < y < 10.6 and abs(x) < 3.6 - (10.6 - y) * 0.6:
        return (p["mouth_in"] if y < 9.8 else p["mouth"]), None             # a grim mouth
    return greenf(x, y, z, face, variant)


def legf(x, y, z, face, variant, **k):
    p = P(variant)
    if y < 5:
        return tone(mix(p["skin"], p["stem"], max(0.0, (y - 3) / 2)), face), None
    return stem(x, y, z, face, variant)


def build() -> Model:
    m = Model("venusaur_cobbleeffortian")
    top = m.bone("venusaur_cobbleeffortian", None, (0, 0, 0))
    bd = m.bone("body", top, (0, 11, 1))
    m.round_box(bd, 0, 1.5, 9.6, 11.0, 6.0, 16.4, stem, cut=3.0)           # the great stem-flesh body
    for sx in (-1, 1):                                                     # great muscle lumps
        m.round_box(bd, sx * 7.4, -5.0, 4.0, 4.0, 6.4, 16.0, stem, cut=1.4)
        m.round_box(bd, sx * 7.6, 7.0, 4.0, 4.4, 6.0, 15.0, stem, cut=1.4)
        m.round_box(bd, sx * 4.0, -8.4, 3.6, 2.6, 8.0, 15.4, stem, cut=1.2)
    m.round_box(bd, 0, 1.5, 7.0, 8.0, 16.2, 18.0, stem, cut=2.2)
    m.round_box(bd, 0, -2.0, 6.0, 6.0, 4.6, 7.0, solid("belly"), cut=2.0)  # pale belly underneath
    for (cx, cz, r, h, lean) in ((-8.6, 1.0, 1.8, 5.6, -0.35), (8.6, 1.0, 1.8, 5.6, 0.35), (-6.8, 9.6, 1.6, 4.6, -0.3),
                                 (6.8, 9.6, 1.6, 4.6, 0.3), (0, 11.6, 1.6, 4.0, 0.0)):
        cone(m, bd, cx, 13.0, cz, r, h, stem, tiers=4, tilt=(lean, 0.2))   # pale horn-cones along its flanks
    for sx in (-1, 1):                                                     # two horns curving up behind the head
        chain(m, bd, [(sx * 4.4, 15.6, -6.0), (sx * 5.6, 20.0, -4.6), (sx * 6.0, 23.6, -1.8)], [2.0, 1.4], hornf)
    cp = m.bone("cap", bd, (0, 18.0, 1.5))
    mushroom(m, cp, 0, 18.2, 2.0, 5.4, 11.6)                               # the great central cap
    for (cx, cz, r, h, lean) in ((-5.4, -2.6, 3.0, 6.4, -0.3), (5.4, -2.6, 3.0, 6.4, 0.3),
                                 (-5.0, 6.4, 2.8, 6.0, -0.3), (5.0, 6.4, 2.8, 6.0, 0.3), (0, 8.6, 2.6, 5.4, 0.0)):
        mushroom(m, cp, cx, 17.0, cz, r, h, tilt=(lean, 0.15))             # smaller caps round it
    for (cx, cz) in ((-2.6, -3.4), (2.6, -3.4), (-6.4, 2.2), (6.4, 2.2)):
        m.box(cp, cx - 1.4, 17.4, cz - 0.3, cx + 1.4, 17.9, cz + 2.0, leaff, rotation=(25, 0, 0), pivot=(cx, 17.6, cz))
    hd = m.bone("head", bd, (0, 12, -9))
    m.round_box(hd, 0, -13.0, 5.6, 4.2, 8.0, 16.2, headf, cut=1.6)         # green head
    for sx in (-1, 1):
        m.round_box(hd, sx * 3.6, -15.8, 2.6, 1.4, 10.6, 16.2, headf, cut=0.9)   # cheek/eye bulges
    for nm, x, z, t in (("leg_front_left", 8.4, -5.0, 3.0), ("leg_front_right", -8.4, -5.0, 3.0),
                        ("leg_back_left", 8.6, 7.6, 3.2), ("leg_back_right", -8.6, 7.6, 3.2)):
        lg = m.bone(nm, top, (x, 10, z))
        leg(m, lg, x + (0.8 if x > 0 else -0.8), z, 10.0, t, legf, toes=3, toe_len=2.6)
        sx = 1 if x > 0 else -1
        if nm.startswith("leg_front"):                                     # leaf sprigs at the elbows
            m.box(lg, x + sx * 2.4, 6.0, z - 1.0, x + sx * 2.4 + sx * 0.01, 8.6, z + 2.6, leaff) if False else None
            cone(m, lg, x + sx * 3.2, 6.4, z + 1.0, 1.0, 2.4, leaff, tiers=3, tilt=(sx * 0.6, 0.3))
    return m
