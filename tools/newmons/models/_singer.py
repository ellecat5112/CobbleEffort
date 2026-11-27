"""CobbleEffort: Encore's singers: one robot-idol body for Melodroid and all its evolutions.

`singer(name, P, **look)` builds a slim robot singer, front -z, y up, about 31 units tall: boots, jointed metal legs,
a skirt / shorts / trousers / long coat, a slim torso with a glowing type core on the chest, ball-jointed arms (bare,
long-sleeved or with detached sleeves), a round head whose face is a light metal plate with glowing LED eyes and a
little singing mouth, a headset (ear speakers and a mic boom), and a hairstyle:

    "twintails" long tails tied high on each side      "drills"   twin drill-curls (spirals of rods)
    "side"      one side ponytail on its left (+x)     "long"     a long panel down its back + front locks
    "ponytail"  a high ponytail (`pony_len` long)      "short"    a short cap with side locks
    "braids"    long hair + two thin braids in front    None       a bald metal head (Melodroid, the monk)

Hair hangs on bones hair_left / hair_right / hair_back (they sway). `P(variant)` gives the palette: metal,
metal_dark, face, eye, mouth, hair, hair_dark, hair_tip, outfit, outfit_dark, trim, accent, skirt, boots, sleeve,
core. `deco(m, b)` adds a species' own parts; b holds the bones and anchor points ("hand_right", "chest", "head_top",
"back"...). Props for the right hand: prop_* helpers below.
"""
from __future__ import annotations

import math

from _boxmodel import Model, rod, spike
from _pgen1 import inside, plane_xy, smooth_path
from _regi import ellipsoid, lit
from _route import mix, tone

CLEAR = ((0, 0, 0, 0), None)
HY = 25.6                     # head centre
CHEST = 18.0


def solid(P, key, glow=False):
    def s(x, y, z, face, variant, **k):
        c = P(variant)[key]
        return (c, c) if glow else (tone(c, face), None)
    return s


def metalf(P, key="metal"):
    """Robot plating: smooth, with a faint panel seam every few units."""
    def s(x, y, z, face, variant, **k):
        p = P(variant)
        if face != "up" and (y + 40.0) % 3.4 < 0.22:
            return p["metal_dark"], None
        return lit(p[key], face, y, 16, 10), None
    return s


def outfitf(P, key="outfit", trim="trim", seam=0.5):
    """Cloth: the main colour with a trim band along the bottom hem of each box."""
    def s(x, y, z, face, variant, box=None, **k):
        p = P(variant)
        if box is not None and face in ("north", "south", "east", "west") and y - box.lo[1] < seam:
            return p[trim], None
        return tone(p[key], face), None
    return s


def hairf(P, a0=0.0, a1=1.0):
    """Hair: strands (darker lines along the lock) and a fade toward hair_tip from a0 to a1 along a rod."""
    def s(x, y, z, face, variant, box=None, **k):
        p = P(variant)
        d = 0.0
        if box is not None and box.size[2] > 0:
            d = (box.lo[2] + box.size[2] - z) / box.size[2]
        g = a0 + (a1 - a0) * d
        c = mix(p["hair"], p["hair_tip"], max(0.0, min(1.0, g)) ** 1.5)
        if face in ("east", "west", "up", "down") and (x * 1.9 + y * 0.3) % 1.0 < 0.2:
            c = mix(c, p["hair_dark"], 0.6)
        return tone(c, face), None
    return s


def capf(P):
    """The hair cap: strands parted down the middle."""
    def s(x, y, z, face, variant, **k):
        p = P(variant)
        if abs(x) < 0.25 and face == "up":
            return p["hair_dark"], None
        if (x * 1.6 + z * 0.4) % 1.0 < 0.18 and face != "down":
            return mix(p["hair"], p["hair_dark"], 0.55), None
        return lit(p["hair"], face, y, HY + 1, 3), None
    return s


def facef(P, look="idol"):
    """A light metal face plate with glowing LED eyes and a small open singing mouth; `look` "closed" draws calm
    closed eyes (arcs), "visor" one long glowing band, "plain" two round lights."""
    def s(x, y, z, face, variant, **k):
        p = P(variant)
        if face == "north":
            if look == "visor":
                if abs(y - (HY + 0.4)) < 0.6 and abs(x) < 2.4:
                    return p["eye"], p["eye"]
            else:
                for sx in (-1, 1):
                    ex, ey = x - sx * 1.45, y - (HY + 0.2)
                    if look == "closed":
                        if abs(ey + 0.25 - 0.35 * ex * ex) < 0.18 and abs(ex) < 0.8:
                            return p["eye"], p["eye"]
                    elif look == "plain":
                        if math.hypot(ex, ey) < 0.62:
                            return (p["eye"], p["eye"]) if math.hypot(ex + 0.2, ey - 0.2) > 0.2 else ((255, 255, 255), (255, 255, 255))
                    else:                                   # idol: tall rounded LED eyes with a shine
                        if (ex / 0.72) ** 2 + (ey / 1.05) ** 2 < 1:
                            if math.hypot(ex + 0.25, ey - 0.45) < 0.26:
                                return (255, 255, 255), (255, 255, 255)
                            return p["eye"], p["eye"]
                        if abs(ey - 1.35) < 0.16 and abs(ex) < 0.8:      # lashes / brows
                            return p["metal_dark"], None
            m = ((x / 0.6) ** 2 + ((y - (HY - 1.8)) / 0.5) ** 2)
            if look != "closed" and m < 1:
                return p["mouth"], None
            if look == "closed" and abs(y - (HY - 1.7) - 0.25 * x * x) < 0.14 and abs(x) < 0.8:
                return p["metal_dark"], None
        return lit(p["face"], face, y, HY, 3), None
    return s


def braidf(P):
    def s(x, y, z, face, variant, box=None, **k):
        p = P(variant)
        d = (box.lo[2] + box.size[2] - z) if box is not None else 0
        c = p["hair_dark"] if (d % 1.2) < 0.3 else p["hair"]
        return tone(c, face), None
    return s


def coref(P):
    """The type core: a glowing gem, lighter in the middle."""
    def s(x, y, z, face, variant, **k):
        c = P(variant)["core"]
        if math.hypot(x, y - CHEST) < 0.5:
            c = mix(c, (255, 255, 255), 0.55)
        return c, c
    return s


def lock(m, bone, pts, widths, depth, P, g0=0.0, g1=1.0, shader=None):
    """A lock of hair along a path: flat rods (`widths` across, `depth` deep), fading toward the tip colour."""
    n = len(pts) - 1
    for i, (a, b) in enumerate(zip(pts, pts[1:])):
        w = widths[i] if isinstance(widths, (list, tuple)) else widths
        sh = shader or hairf(P, g0 + (g1 - g0) * i / n, g0 + (g1 - g0) * (i + 1) / n)
        rod(m, bone, a, b, max(1.0, round(w * 2) / 2), sh, extend=0.6, t2=max(1.0, round(depth * 2) / 2))


def taper(w0, w1, n):
    return [w0 + (w1 - w0) * i / max(1, n - 1) for i in range(n)]


def singer(name, P, hair="twintails", bottom="skirt", sleeves="detached", headset=True, face="idol", float_=False,
           bangs=True, pony_len=14.0, tail_len=1.0, deco=None, legs=True, arms="down", face_shader=None):
    m = Model(name)
    top = m.bone(name, None, (0, 0, 0))
    bd = m.bone("body", top, (0, 13.0, 0))
    b = {"top": top, "body": bd, "chest": (0, CHEST, -1.9), "back": (0, CHEST, 1.8), "hip": (0, 13.0, 0)}
    metal, metal2 = metalf(P), metalf(P, "metal_dark")
    # --- torso, core
    m.round_box(bd, 0, 0.0, 2.0, 1.6, 13.4, 16.0, outfitf(P, "outfit", "outfit"), cut=0.6)      # waist
    m.round_box(bd, 0, 0.0, 2.6, 1.8, 16.0, 20.4, outfitf(P, "outfit", "trim", seam=0.0), cut=0.8)   # chest
    m.box(bd, -2.0, 19.4, -2.0, 2.0, 20.4, 2.0, solid(P, "trim"))                                 # collar
    m.box(bd, -0.6, CHEST - 0.6, -2.2, 0.6, CHEST + 0.6, -1.6, coref(P))                           # type core
    rod(m, bd, (0, 20.2, 0), (0, 22.6, 0), 1.0, metal, extend=0.2)                                  # neck
    # --- bottom
    if bottom == "skirt":
        sk = m.bone("skirt", bd, (0, 14.0, 0))
        m.round_box(sk, 0, 0.0, 3.0, 2.4, 12.6, 14.4, outfitf(P, "skirt", "skirt"), cut=0.8)
        m.round_box(sk, 0, 0.0, 3.8, 3.0, 10.6, 12.6, outfitf(P, "skirt", "trim"), cut=1)
    elif bottom == "shorts":
        m.round_box(bd, 0, 0.0, 2.6, 2.0, 11.0, 13.8, outfitf(P, "skirt", "trim"), cut=0.6)
    elif bottom == "coat":                                               # long coat tails behind and at the sides
        sk = m.bone("skirt", bd, (0, 14.0, 0))
        m.round_box(bd, 0, 0.0, 2.6, 2.0, 11.0, 13.8, outfitf(P, "skirt", "skirt"), cut=0.6)
        for sx in (-1, 1):
            m.box(sk, sx * 1.2 - 1.6, 4.0, -1.0, sx * 1.2 + 1.6, 14.0, 2.4, outfitf(P, "outfit", "trim"),
                  rotation=(-6, 0, sx * 6), pivot=(sx * 1.2, 14.0, 0))
    elif bottom == "robe":                                               # a long robe to the ground (seated: None)
        sk = m.bone("skirt", bd, (0, 14.0, 0))
        m.round_box(sk, 0, 0.0, 3.2, 2.6, 7.0, 14.4, outfitf(P, "skirt", "trim"), cut=1)
    # --- legs
    if legs and bottom != "robe":
        for nm, sx in (("leg_left", 1), ("leg_right", -1)):
            lg = m.bone(nm, bd, (sx * 1.3, 12.6, 0))
            thigh = outfitf(P, "skirt", "skirt") if bottom in ("coat", "shorts") and False else metal
            if bottom == "coat":
                thigh = solid(P, "skirt")
            rod(m, lg, (sx * 1.3, 12.6, 0.0), (sx * 1.5, 7.6, -0.2), 1.6, thigh, extend=0.4)
            ellipsoid(m, lg, sx * 1.5, 7.4, -0.2, 0.9, 0.9, 0.9, metal2, step=1)              # knee joint
            rod(m, lg, (sx * 1.5, 7.4, -0.2), (sx * 1.6, 2.6, 0.0), 2.2, solid(P, "boots"), extend=0.3)
            m.round_box(lg, sx * 1.6, -0.5, 1.3, 1.9, 0.0, 2.8, solid(P, "boots"), cut=0.5)   # boot
            m.box(lg, sx * 1.6 - 1.3, 0.0, -2.4, sx * 1.6 + 1.3, 0.6, 1.4, solid(P, "metal_dark"))  # sole
    # --- arms
    for nm, sx in (("arm_left", 1), ("arm_right", -1)):
        ar = m.bone(nm, bd, (sx * 3.0, 19.6, 0))
        ellipsoid(m, ar, sx * 3.0, 19.6, 0.0, 1.0, 1.0, 1.0, metal2, step=1)                  # shoulder joint
        up = solid(P, "sleeve") if sleeves == "long" else metal
        el = (sx * 3.8, 15.5, -0.4) if arms == "down" else (sx * 3.6, 16.0, -1.6)
        hand = (sx * 4.3, 11.6, -1.6) if arms == "down" else (sx * 1.8, 13.6, -4.2)
        rod(m, ar, (sx * 3.0, 19.4, 0.0), el, 1.2, up, extend=0.3)
        ellipsoid(m, ar, el[0], el[1], el[2], 0.7, 0.7, 0.7, metal2, step=1)                  # elbow
        low = solid(P, "sleeve") if sleeves == "long" else metal
        rod(m, ar, el, hand, 1.2, low, extend=0.3)
        if sleeves == "detached":                                                             # a flared sleeve
            rod(m, ar, el, (hand[0], hand[1] - 0.2, hand[2] + 0.1), 2.4, outfitf(P, "sleeve", "trim"), extend=0.2, t2=2.4)
        ellipsoid(m, ar, hand[0], hand[1], hand[2], 0.8, 0.8, 0.8, metal, step=1)              # hand
        b["hand_" + nm.split("_")[1]] = (hand[0], hand[1] - 0.2, hand[2])
        b[nm] = ar
    # --- head
    hd = m.bone("head", bd, (0, 21.6, 0))
    b["head"] = hd
    ellipsoid(m, hd, 0, HY, 0.0, 3.8, 3.6, 3.4, face_shader or facef(P, face), step=1)
    b["head_top"] = (0, HY + 3.6, 0.0)
    if headset:
        for sx in (-1, 1):
            ellipsoid(m, hd, sx * 3.9, HY, 0.2, 0.6, 1.4, 1.4, solid(P, "accent"), step=1)        # ear speakers
            m.box(hd, sx * 4.1 - 0.5, HY - 0.5, -0.3, sx * 4.1 + 0.5, HY + 0.5, 0.7, solid(P, "core", True))
        rod(m, hd, (-3.8, HY - 0.6, -0.6), (-1.8, HY - 2.2, -3.4), 1.0, solid(P, "metal_dark"), extend=0.2)   # mic boom
        m.box(hd, -1.8, HY - 2.6, -3.9, -0.8, HY - 1.6, -2.9, solid(P, "accent"))
    if hair:
        cap = capf(P)
        hb = m.bone("hair_back", hd, (0, HY + 2.0, 1.6))
        ellipsoid(m, hd, 0, HY + 0.8, 0.9, 4.1, 3.3, 3.3, cap, step=1)                          # cap: sides, back
        ellipsoid(m, hd, 0, HY + 2.3, 0.3, 3.9, 1.9, 3.4, cap, step=1)                          # crown
        m.box(hd, -3.4, HY - 2.6, 1.4, 3.4, HY + 1.0, 3.8, cap)                                  # nape
        if bangs:
            m.box(hd, -3.4, HY + 1.8, -3.8, 3.4, HY + 3.4, -2.6, cap)                          # bangs
            for sx in (-1, 1):
                m.box(hd, sx * 3.1 - 0.6, HY - 1.4, -3.4, sx * 3.1 + 0.6, HY + 2.2, -2.2, cap)   # face-framing locks
                m.box(hd, sx * 1.4 - 0.6, HY + 1.0, -3.9, sx * 1.4 + 0.6, HY + 2.0, -3.0, cap)
        if hair in ("twintails", "drills"):
            for nm, sx in (("hair_left", 1), ("hair_right", -1)):
                hb2 = m.bone(nm, hd, (sx * 3.9, HY + 2.6, 0.8))
                m.box(hb2, sx * 3.9 - 0.7, HY + 1.8, -0.2, sx * 3.9 + 0.7, HY + 3.4, 1.8, solid(P, "accent"))   # tie
                if hair == "twintails":
                    L = tail_len
                    pts = smooth_path([(sx * 4.3, HY + 2.6, 0.8), (sx * 6.2, HY + 1.2, 1.4), (sx * 7.2, HY - 8.0 * L, 1.8),
                                       (sx * 7.0, HY - 17.0 * L, 1.6), (sx * 6.2, HY - 23.0 * L, 1.2)], 8)
                    lock(m, hb2, pts, taper(3.0, 1.8, 8), 2.0, P)
                else:
                    drill(m, hb2, (sx * 5.0, HY + 1.6, 1.0), sx, P)
        if hair == "side":
            hb2 = m.bone("hair_left", hd, (3.9, HY + 2.6, 0.8))
            m.box(hb2, 3.2, HY + 1.8, -0.2, 4.6, HY + 3.4, 1.8, solid(P, "accent"))
            pts = smooth_path([(4.3, HY + 2.6, 0.8), (6.0, HY + 1.8, 1.4), (7.0, HY - 6.0, 1.8), (6.4, HY - 14.0, 1.4)], 7)
            lock(m, hb2, pts, taper(3.0, 1.6, 7), 1.8, P)
        if hair in ("long", "braids"):
            pts = smooth_path([(0, HY + 1.0, 2.8), (0, HY - 6.0, 3.4), (0, HY - 13.0, 3.4), (0, HY - 17.0 * tail_len, 3.2)], 6)
            lock(m, hb, pts, taper(7.0, 5.0, 6), 1.6, P)
            for sx in (-1, 1):                                                                 # locks over the shoulders
                fp = [(sx * 3.4, HY + 0.4, -1.2), (sx * 3.6, HY - 4.0, -1.6), (sx * 3.6, HY - 9.0, -1.8)]
                lock(m, hb, fp, 1.4, 1.0, P)
        if hair == "braids":
            for sx in (-1, 1):
                pts = smooth_path([(sx * 2.8, HY - 1.6, -2.8), (sx * 2.8, HY - 6.0, -2.8), (sx * 2.9, HY - 12.0, -2.4)], 5)
                for a, bb in zip(pts, pts[1:]):
                    rod(m, hb, a, bb, 1.0, braidf(P), extend=0.3)
                m.box(hb, sx * 2.8 - 0.5, HY - 12.6, -2.9, sx * 2.8 + 0.5, HY - 11.6, -1.9, solid(P, "accent"))
        if hair == "ponytail":
            m.box(hd, -0.8, HY + 2.0, 3.0, 0.8, HY + 3.4, 4.2, solid(P, "accent"))
            pts = smooth_path([(0, HY + 2.8, 3.4), (0, HY + 2.0, 5.2), (0, HY - pony_len * 0.5, 5.6),
                               (0, HY - pony_len, 4.8)], 6)
            lock(m, hb, pts, taper(2.6, 1.6, 6), 1.8, P)
        if hair == "short":
            for sx in (-1, 1):
                m.box(hd, sx * 3.9 - 0.6, HY - 2.4, -1.0, sx * 3.9 + 0.6, HY + 1.0, 2.0, cap)       # sideburns
            m.box(hd, -3.4, HY - 3.4, 1.6, 3.4, HY + 1.0, 4.0, cap)                              # longer nape
    if deco:
        deco(m, b)
    return m, b


def drill(m, bone, root, sx, P):
    """A drill curl: a spiral of short rods winding down round a tapering axis."""
    turns, n = 3.2, 30
    for i in range(n):
        t0, t1 = i / n, (i + 1) / n
        pt = []
        for t in (t0, t1):
            r = 2.2 * (1 - 0.65 * t)
            a = 2 * math.pi * turns * t
            pt.append((root[0] + sx * (1.6 + math.cos(a) * r), root[1] - 1.0 - 15.0 * t, root[2] + 0.6 + math.sin(a) * r))
        w = max(1.0, round((2.4 - 1.2 * t0) * 2) / 2)
        rod(m, bone, pt[0], pt[1], w, hairf(P, t0, t1), extend=0.5, t2=w)
    rod(m, bone, (root[0] + sx * 1.6, root[1] - 0.5, root[2] + 0.6), (root[0] + sx * 1.6, root[1] - 14.0, root[2] + 0.6),
        2.0, hairf(P, 0.0, 1.0), extend=0.0)


# --- props for the right hand (b["hand_right"]) -----------------------------------------------------------------------
def prop_mic(m, b, P):
    h = b["hand_right"]
    rod(m, b["arm_right"], h, (h[0] + 0.2, h[1] + 3.0, h[2] - 0.6), 1.0, solid(P, "metal_dark"), extend=0.2)
    ellipsoid(m, b["arm_right"], h[0] + 0.2, h[1] + 3.4, h[2] - 0.7, 0.8, 0.8, 0.8, solid(P, "accent"), step=1)


def prop_rod(m, b, P, length, w, shader, tip=None, tip_len=0.0, up=(0.15, 1.0, -0.3)):
    """Something long held upright in the right hand (a leek, a sword, a baguette...)."""
    h = b["hand_right"]
    n = math.sqrt(sum(v * v for v in up))
    u = tuple(v / n for v in up)
    start = tuple(c - q * length * 0.25 for c, q in zip(h, u))
    end = tuple(c + q * length * 0.75 for c, q in zip(h, u))
    rod(m, b["arm_right"], start, end, w, shader, extend=0.0)
    if tip:
        tip_end = tuple(c + q * tip_len for c, q in zip(end, u))
        rod(m, b["arm_right"], end, tip_end, w, tip, extend=0.2)
    return end


# --- wings and planes ---------------------------------------------------------------------------------------------------
def wings(m, b, P, kind="feather", span=9.0, height=10.0, key="wing", key2="wing_tip", alpha=255, glow=False):
    """A pair of wings on the back (bones wing_left / wing_right, so the rig flaps them): cut-out xy planes swept
    back. kind: "feather" (a fan of feathers), "insect" (two long ovals), "fairy" (rounded petals)."""
    cx, cy, cz = 0.0, CHEST + 1.0, 2.2
    for nm, sx in (("wing_left", 1), ("wing_right", -1)):
        wb = m.bone(nm, b["body"], (sx * 0.8, cy, cz))

        def shape(u, v, kind=kind):
            """u: out from the spine (0..1), v: up (-1..1)."""
            if kind == "feather":
                if v > 0.55 - 0.25 * u or v < -1.0 + 0.9 * u * u:
                    return None
                return (u * 6.0) % 1.0
            if kind == "insect":
                a = ((u - 0.5) / 0.5) ** 2 + ((v - 0.35) / 0.55) ** 2 < 1
                bb = ((u - 0.4) / 0.4) ** 2 + ((v + 0.45) / 0.4) ** 2 < 1
                return 0.5 if a or bb else None
            if kind == "fairy":
                a = ((u - 0.5) / 0.5) ** 2 + ((v - 0.3) / 0.6) ** 2 < 1
                bb = ((u - 0.35) / 0.35) ** 2 + ((v + 0.5) / 0.38) ** 2 < 1
                return 0.5 if a or bb else None
            return 0.5

        def sh(x, y, z, face, variant, sx=sx, **k):
            p = P(variant)
            u = (sx * x - 0.8) / span
            v = (y - cy) / (height / 2)
            if not (0 <= u <= 1 and -1 <= v <= 1):
                return CLEAR
            f = shape(u, v)
            if f is None:
                return CLEAR
            c = mix(p[key], p[key2], u)
            if kind == "feather" and f < 0.12:
                c = mix(c, p.get("wing_dark", p[key]), 0.5)
            if kind in ("insect", "fairy") and (abs(v - 0.35) < 0.04 or abs(u - 0.5 * (1 - abs(v))) < 0.03):
                c = p.get("wing_dark", p[key])
            col = tuple(c) + ((alpha,) if alpha < 255 else ())
            return (col, (tuple(c) if glow else None))
        plane_xy(m, wb, sx * 0.8, sx * (0.8 + span), cy - height / 2, cy + height / 2, cz, sh,
                 rotation=(0, sx * 28, sx * 8), pivot=(sx * 0.8, cy, cz))
    return m
