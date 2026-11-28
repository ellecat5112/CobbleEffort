"""CobbleEffort regional forms: existing Pokémon lines with a form of our own (like Cobblemon's Alolan or Galarian
forms), on Cobblemon's own models with new textures, types, abilities, moves and Pokédex entries.

usage: python3 tools/newmons/regional.py --cobblemon <cobblemon>/common/src/main/resources

The aspect is "cobbleeffortian" (a flag species feature, so "caterpie cobbleeffortian" works in spawns, commands and
evolution results), the form is called "CobbleEffort". Writes:
  data/cobbleeffort/species_features/cobbleeffortian.json + species_feature_assignments/cobbleeffortian.json
  data/cobbleeffort/species_additions/<species>_cobbleeffortian.json      the form (appended to the species' forms)
  data/cobbleeffort/spawn_pool_world/regional_<line>.json                   wild spawns of the form
  assets/cobbleeffort/bedrock/pokemon/resolvers/regional/<species>.json    texture swap, order 5 (model from below)
  assets/cobbleeffort/textures/pokemon/regional/<species>/...             recoloured from Cobblemon's textures
  assets/cobbleeffort/lang/en_us.json (merged)                             Pokédex entries
  tools/readme/_new_<species>_cobbleeffortian.json                          player guide entries
  tools/preview/manifest_regional.json                                      preview manifest

Lines so far: Caterpie, Metapod, Butterfree (Bug/Poison; after the CobbleEffort Caterpie art by @MerphISC, the user's
idea: purple, poisonous, vibrant warning colours like real toxic caterpillars).
"""
from __future__ import annotations

import argparse
import colorsys
import json
import random
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent
RES = TOOLS.parent / "src" / "main" / "resources"
MOD = "cobbleeffort"
ASPECT = "cobbleeffortian"
FORM = "CobbleEffort"


def write_json(path: Path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")


# ---- textures ----------------------------------------------------------------------------------------------------------

def hsv_img(a):
    rgb = a[..., :3].astype(np.float64) / 255
    mx, mn = rgb.max(-1), rgb.min(-1)
    v = mx
    s = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-9), 0)
    d = np.maximum(mx - mn, 1e-9)
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    h = np.where(mx == r, ((g - b) / d) % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) / 6
    h = np.where(mx == mn, 0, h)
    return h * 360, s, v


def from_hsv(h, s, v):
    out = np.zeros(h.shape + (3,))
    for idx in np.ndindex(h.shape):
        out[idx] = colorsys.hsv_to_rgb((h[idx] / 360) % 1, min(1, max(0, s[idx])), min(1, max(0, v[idx])))
    return (out * 255).round().astype(np.uint8)


def recolour(a, rules):
    """rules: list of (mask function(h, s, v) -> bool array, (hue, sat_mul, val_mul)); the first match wins."""
    h, s, v = hsv_img(a)
    nh, ns, nv = h.copy(), s.copy(), v.copy()
    done = np.zeros(h.shape, bool) | (a[..., 3] == 0)
    for test, (hue, sm, vm) in rules:
        m = test(h, s, v) & ~done
        nh[m] = hue
        ns[m] = s[m] * sm if sm > 0 else -sm
        nv[m] = v[m] * vm
        done |= m
    out = a.copy()
    out[..., :3] = from_hsv(nh, ns, nv)
    return out


def spots(a, mask, colour, seed, density, size=2, rim=None):
    """Warning spots: size x size blobs of `colour` on texels where mask is true, a little apart."""
    rnd = random.Random(seed)
    ys, xs = np.nonzero(mask)
    taken = np.zeros(mask.shape, bool)
    n = int(len(xs) * density / (size * size))
    for _ in range(n * 6):
        if n <= 0 or len(xs) == 0:
            break
        i = rnd.randrange(len(xs))
        y, x = ys[i], xs[i]
        y0, x0 = y - (size - 1) // 2, x - (size - 1) // 2
        sl = (slice(max(0, y0 - 1), y0 + size + 1), slice(max(0, x0 - 1), x0 + size + 1))
        if taken[sl].any():
            continue
        blob = (slice(max(0, y0), y0 + size), slice(max(0, x0), x0 + size))
        if not mask[blob].all():
            continue
        a[blob][..., :3] = colour
        if rim is not None:
            ring = np.zeros(mask.shape, bool)
            ring[sl] = True
            ring[blob] = False
            ring &= mask
            a[ring, :3] = rim
        taken[sl] = True
        n -= 1
    return a


GREEN = lambda h, s, v: (h > 55) & (h < 175) & (s > 0.15)
RED = lambda h, s, v: ((h < 18) | (h > 335)) & (s > 0.35)
BLUEPURPLE = lambda h, s, v: (h > 195) & (h < 285) & (s > 0.15)
CYAN = lambda h, s, v: (h >= 160) & (h <= 195) & (s > 0.15)
PINKRED = lambda h, s, v: ((h > 300) | (h < 18)) & (s > 0.3)
WHITE = lambda h, s, v: (s < 0.18) & (v > 0.5)
DARK = lambda h, s, v: (s < 0.25) & (v <= 0.5)


def paint_caterpie(a, shiny):
    if not shiny:
        return recolour(a, [(GREEN, (286, 0.85, 0.92)), (RED, (342, -0.42, 1.18))])
    return recolour(a, [(GREEN, (222, 0.95, 0.95)), (RED, (24, -0.85, 1.15))])


def paint_metapod(a, shiny):
    base = recolour(a, [(GREEN, (284, 0.85, 0.85) if not shiny else (220, 0.95, 0.85))])
    h, s, v = hsv_img(a)
    shell = GREEN(h, s, v) & (a[..., 3] > 0)
    spot, rim = ((255, 204, 51), (214, 112, 30)) if not shiny else ((255, 150, 40), (200, 70, 20))
    return spots(base, shell, spot, 11 if not shiny else 12, 0.16, size=2)


def paint_butterfree(a, shiny):
    h, s, v = hsv_img(a)
    wing = WHITE(h, s, v) & (a[..., 3] > 0)
    if not shiny:
        rules = [(WHITE, (284, -0.55, 0.9)), (DARK, (285, -0.45, 0.55)), (BLUEPURPLE, (276, 1.1, 0.78)),
                 (CYAN, (330, -0.5, 1.05)), (PINKRED, (50, -0.85, 1.25))]
        spot = (255, 210, 60)
    else:
        rules = [(WHITE, (188, -0.6, 0.92)), (DARK, (215, -0.4, 0.5)), (BLUEPURPLE, (232, 1.1, 0.7)),
                 (CYAN, (28, -0.6, 1.05)), (PINKRED, (24, -0.85, 1.2))]
        spot = (255, 140, 40)
    out = recolour(a, rules)
    # brighter warning bands where the wing grows lighter toward its tips, then yellow spots
    return spots(out, wing & (v > 0.8), spot, 21 if not shiny else 22, 0.07, size=2)


def geo_rects(geo):
    """{bone name: [(face rects for each cube)]}; each entry {face: (x, y, w, h)} in texture pixels (box UV)."""
    g = geo["minecraft:geometry"][0]
    out = {}
    for b in g["bones"]:
        for c in b.get("cubes", []):
            if not isinstance(c.get("uv"), list):
                continue
            (u, v), (w, h, d) = c["uv"], [int(round(x)) for x in c["size"]]
            out.setdefault(b["name"], []).append({
                "up": (u + d, v, w, d), "down": (u + d + w, v, w, d), "east": (u, v + d, d, h),
                "north": (u + d, v + d, w, h), "west": (u + d + w, v + d, d, h), "south": (u + 2 * d + w, v + d, w, h)})
    return out


def fill(a, rect, colour, mask=None):
    x, y, w, h = rect
    for yy in range(max(0, y), min(a.shape[0], y + h)):
        for xx in range(max(0, x), min(a.shape[1], x + w)):
            if a[yy, xx, 3] == 0:
                continue
            if mask is None or mask(xx - x, yy - y, w, h):
                a[yy, xx, :3] = colour
    return a


def paint_mudbray(a, shiny, geo):
    """The emo CobbleEffort Mudbray: a near-black body with white skeleton markings (ribs, leg bones), a white skull
    face, a black side-swept fringe with a purple streak, grey hooves and a black tail with red X marks."""
    dark_h = 238 if not shiny else 330
    out = recolour(a, [(lambda h, s, v: s < 0.16, (270, -0.14, 0.3)),                        # grey mane/hooves: black
                       (lambda h, s, v: s >= 0.16, (dark_h, -0.3, 0.3))])                   # the rest: navy-black
    r = geo_rects(geo)
    bone, grey = (236, 234, 228), (110, 110, 120)
    red = (214, 52, 52) if not shiny else (60, 150, 230)
    streak = (120, 70, 170) if not shiny else (230, 80, 140)
    for cube in r.get("torso", []):                                                   # ribs on both flanks
        for f in ("east", "west"):
            fill(out, cube[f], bone, lambda x, y, w, h: 2 <= x <= w - 3 and x % 2 == 1 and 0 < y < h - 1)
        fill(out, cube["up"], bone, lambda x, y, w, h: x == w // 2 and y % 2 == 0)     # spine
    for cube in r.get("torso", []):
        fill(out, cube["north"], bone, lambda x, y, w, h: x == w // 2)                # breastbone
    for name in ("ear_left", "ear_right", "ear_left2", "ear_right2"):
        for cube in r.get(name, []):
            fill(out, cube["north"], streak, lambda x, y, w, h: x == w // 2)          # purple inner ears
    for cube in r.get("head", [])[:1]:
        fill(out, cube["north"], bone)                                                # white skull face
        for f in ("east", "west"):
            fill(out, cube[f], bone, lambda x, y, w, h: y >= h // 2)
    for name in ("muzzle",):
        for cube in r.get(name, []):
            for f in cube:
                fill(out, cube[f], bone)
    for name in ("eye_left", "eye_right", "pupil_left", "pupil_right"):
        for cube in r.get(name, []):
            for f in cube:
                fill(out, cube[f], (16, 14, 20) if "eye_" in name else red)           # hollow eyes, red pupils
    for name in ("hair_left", "hair_right", "hair_left2", "hair_right2", "head_mane_left", "head_mane_left2"):
        for cube in r.get(name, []):
            for f in cube:
                fill(out, cube[f], streak, lambda x, y, w, h: x == w // 2)            # purple streak in the fringe
    for leg in ("front_left", "front_right", "back_left", "back_right"):
        for cube in r.get(f"leg_{leg}", []):
            fill(out, cube["north"], bone, lambda x, y, w, h: x == w // 2)            # bone down the upper leg
        for cube in r.get(f"leg_{leg}2", []):
            for f in cube:
                fill(out, cube[f], bone)                                              # white lower leg bones
        for cube in r.get(f"leg_{leg}3", []):
            for f in cube:
                fill(out, cube[f], grey)                                              # grey hooves
    for name in ("tail2", "tail3"):
        for cube in r.get(name, []):
            for f in ("up", "down"):
                fill(out, cube[f], red, lambda x, y, w, h: abs((x % 3) - 1) == abs(y - h // 2) % 2 and x % 3 != 2)
    return out


# ---- forms ------------------------------------------------------------------------------------------------------------

# the deep-sea squid Tentacool line: its poison moves become dark ones, ink and hooks
SQUID_REPLACE = {"poisonsting": "bite", "acid": "snarl", "acidarmor": "suckerpunch", "poisonjab": "nightslash",
                 "sludgewave": "darkpulse", "supersonic": "confuseray"}
SQUID_DROP = ["acidspray", "crosspoison", "gunkshot", "sludgebomb", "toxic", "toxicspikes", "venoshock",
              "corrosivegas", "venomdrench"]
SQUID_ADD = ["tm:darkpulse", "tm:nightslash", "tm:crunch", "tm:suckerpunch", "tm:snarl", "tm:foulplay", "tm:taunt",
             "tm:nastyplot", "28:octazooka"]

# the screw Foongus line: steel in place of poison
SCREW_REPLACE = {"toxic": "gyroball", "clearsmog": "mirrorshot", "bide": "metalclaw"}
SCREW_DROP = ["sludgebomb", "venoshock", "toxic", "gastroacid"]
SCREW_ADD = ["tm:flashcannon", "tm:irondefense", "tm:gyroball", "tm:ironhead", "tm:metalclaw", "tm:drillrun",
             "tm:metalsound", "tm:smartstrike", "tm:steelroller"]

UFO_REPLACE = {"magnetbomb": "confusion", "gyroball": "psybeam", "flashcannon": "psychic", "metalsound": "futuresight",
               "mirrorshot": "confuseray"}
UFO_DROP = ["irondefense", "steelbeam", "heavyslam", "steelroller", "ironhead", "metalclaw", "smartstrike", "mirrorcoat"]
UFO_ADD = ["tm:psychic", "tm:psyshock", "tm:calmmind", "tm:futuresight", "tm:shadowball", "tm:dazzlinggleam",
           "tm:trickroom", "tm:storedpower", "tm:psychicterrain", "tm:expandingforce", "tm:psybeam", "tm:confuseray"]
UFO_NIGHT = {"biomes": ["#cobblemon:is_desert", "#cobblemon:is_badlands", "#cobblemon:is_plains"], "canSeeSky": True,
             "timeRange": "night"}

# the hellfire Gastly line (Ghost/Fire, after @tomats_art's art): its poison moves become fire ones
FIRE_REPLACE = {"sludgebomb": "flamethrower", "sludgewave": "heatwave", "venoshock": "incinerate", "toxic": "willowisp",
                "clearsmog": "ember", "poisongas": "willowisp", "smog": "ember", "poisonjab": "firepunch",
                "gunkshot": "flareblitz", "acidspray": "flamecharge", "toxicspikes": "willowisp", "corrosivegas": "heatwave"}
FIRE_ADD = ["tm:flamethrower", "tm:fireblast", "tm:overheat", "tm:heatwave", "tm:mysticalfire", "tm:flamecharge",
            "tm:sunnyday", "tm:burningjealousy", "tm:infernalparade", "tm:willowisp", "tm:firespin", "1:ember"]
HELLFIRE = [("grounded", {"timeRange": "night", "canSeeSky": True,
                          "biomes": ["#cobblemon:is_badlands", "#cobblemon:is_desert", "#cobblemon:is_savanna"]}),
            ("grounded", {"dimensions": ["minecraft:the_nether"], "biomes": ["#minecraft:is_nether"]})]

# the Nidoran line (Fire/Dragon, the user's "Kiruvian" art): poison moves become fire and dragon ones
NIDO_REPLACE = {"poisonsting": "ember", "toxicspikes": "firespin", "toxic": "willowisp", "poisonjab": "firefang",
                "poisontail": "dragontail", "sludgebomb": "flamethrower", "sludgewave": "heatwave",
                "venoshock": "dragonbreath", "venomdrench": "scaryface"}
NIDO_DROP = []
NIDO_ADD = ["tm:flamethrower", "tm:fireblast", "tm:flamecharge", "tm:dragonclaw", "tm:dragonpulse", "tm:outrage",
            "tm:willowisp", "tm:firefang", "tm:dragontail", "tm:scaleshot", "tm:heatwave", "tm:breakingswipe"]


SHROOM_REPLACE = {"poisonpowder": "hypnosis", "sludgebomb": "psychic", "venoshock": "psybeam", "toxic": "calmmind",
                  "acidspray": "confusion", "sludge": "confusion", "poisonjab": "zenheadbutt"}
SHROOM_DROP = []
SHROOM_ADD = ["egg:spore", "tm:psychic", "tm:psyshock", "tm:dreameater", "tm:calmmind", "tm:psychicnoise",
              "tm:dazzlinggleam", "tm:energyball"]
SHROOM_SPAWN = {"canSeeSky": True, "biomes": ["minecraft:mushroom_fields", "minecraft:dark_forest"]}


def NIDO_SPAWNS(bucket, level, weight):
    return [("grounded", {"biomes": ["#cobblemon:is_badlands", "#cobblemon:is_volcanic"], "canSeeSky": True},
             bucket, level, weight),
            ("grounded", {"biomes": ["#cobblemon:is_savanna"], "canSeeSky": True}, bucket, level, weight * 0.5)]


LINE = {
    "slugma": {
        "folder": "0218_slugma", "generation": 2, "box": "slugma_cobbleeffortian",
        "types": ("poison", "fire"), "abilities": ["stench", "flamebody", "h:liquidooze"],
        "moves_add": ["1:smog", "8:acidspray", "16:clearsmog", "24:sludge", "29:toxic", "36:sludgebomb", "43:gunkshot",
                      "tm:sludgebomb", "tm:sludgewave", "tm:toxic", "tm:venoshock", "tm:toxicspikes", "tm:acidspray",
                      "tm:gunkshot", "tm:poisonjab", "tm:corrosivegas"],
        "evolve": ("cobbleeffort:petroil", "garbage_bag", ["sludgebomb"]),
        "entry": ("It oozes up out of tar pits, a slug of burning oil. The rainbow sheen on its skin is a film of fuel; "
                  "it flares up whenever the Pokémon gets angry, and the smell lingers for days."),
        "look": "a slug of oily sludge rising from a lime puddle to a wavy drippy cap, its edges burning with a glowing oil-slick rainbow",
        "spawns": [("grounded", {"canSeeSky": True, "biomes": ["#cobblemon:is_badlands"],
                                 "neededNearbyBlocks": ["minecraft:lava"]}, "rare", "10-30", 1.0),
                   ("grounded", {"dimensions": ["minecraft:the_nether"], "biomes": ["minecraft:basalt_deltas"]},
                    "uncommon", "15-35", 2.0)],
        # around CobbleEffort: Kanto's tar (its tar pit structures and tar lakes): most of them live there
        "spawns_kanto": [("grounded", {"structures": ["cobbleeffort_kanto:tar_pit"]}, "common", "10-35", 12.0),
                         ("grounded", {"neededNearbyBlocks": ["cobbleeffort_kanto:tar"]}, "common", "10-35", 8.0)],
        "how_where": "tar pits and tar lakes (with CobbleEffort: Kanto), rarely near lava in badlands, and in the "
                     "Nether's basalt deltas",
        "shiny_note": "Shiny: violet sludge on a gold puddle.",
    },
    "gastly": {
        "folder": "0092_gastly", "box": "gastly_cobbleeffortian",
        "types": ("ghost", "fire"), "abilities": ["levitate", "h:flamebody"],
        "moves_replace": FIRE_REPLACE, "moves_add": FIRE_ADD,
        "evolve": ("haunter", 25, ["flamecharge"]),
        "entry": ("A cyclops ball of hellfire wrapped in burning gas. It drifts over badlands and deserts on hot nights, "
                  "and anything that breathes its gas feels faint and feverish for days."),
        "look": "a red ball with one horn and yellow spots, a big white cyclops eye and a fanged purple mouth, in a cloud of glowing yellow-orange flame gas",
        "spawns": [(HELLFIRE[0][0], HELLFIRE[0][1], "uncommon", "10-28", 5.0), (HELLFIRE[1][0], HELLFIRE[1][1], "common", "15-30", 6.0)],
        "how_where": "badlands, deserts and savannas at night, and all over the Nether",
        "shiny_note": "Shiny: a blue ball in pale cyan flame.",
    },
    "haunter": {
        "folder": "0093_haunter", "box": "haunter_cobbleeffortian",
        "types": ("ghost", "fire"), "abilities": ["levitate", "h:flamebody"],
        "moves_replace": FIRE_REPLACE, "moves_add": FIRE_ADD + ["30:infernalparade"],
        "evolve": ("gengar", "trade", ["shadowpunch"]),
        "entry": ("It licks its prey with its long, ice-cold blue tongue, and the victim shivers even as the flames on its "
                  "sides scorch the grass. Its floating hands can grab you from across a room."),
        "look": "a round red head with two curved horns, one glaring eye and a jagged mouth trailing a long blue ghost tongue, flame wings and two floating clawed hands",
        "spawns": [(HELLFIRE[0][0], HELLFIRE[0][1], "rare", "25-40", 1.0), (HELLFIRE[1][0], HELLFIRE[1][1], "uncommon", "25-40", 2.0)],
        "how_where": "badlands, deserts and savannas at night, and the Nether",
        "shiny_note": "Shiny: blue with pale cyan flames and a pink tongue.",
    },
    "gengar": {
        "folder": "0094_gengar", "box": "gengar_cobbleeffortian",
        "types": ("ghost", "fire"), "abilities": ["cursedbody", "h:flashfire"],
        "moves_replace": FIRE_REPLACE, "moves_add": FIRE_ADD + ["1:infernalparade", "tm:flareblitz"],
        "evolve": None,
        "entry": ("Its third eye sees the souls of the living. On the hottest nights its mane of hellfire flares up, and it "
                  "grins as it chases the shadows of travellers through the badlands."),
        "look": "a squat orange body with a huge toothy grin, a black bat-winged mask with two yellow eyes and a third on its forehead, two red horns and a wild red-and-yellow flame mane",
        "spawns": [(HELLFIRE[1][0], HELLFIRE[1][1], "ultra-rare", "40-55", 0.3)],
        "how_where": "the Nether (or trade a CobbleEffortian Haunter)",
        "shiny_note": "Shiny: pale blue with cyan flames.",
    },
    "caterpie": {
        "folder": "0010_caterpie", "paint": paint_caterpie, "types": ("bug", "poison"),
        "abilities": ["poisonpoint", "h:runaway"],
        "moves_add": ["5:poisonsting", "tm:toxic", "tm:venoshock", "tm:acidspray"],
        "evolve": ("metapod", 7, ["acidarmor"]),
        "entry": ("Its purple body warns every bird Pokémon away: it is laced with poison from the toxic leaves it "
                  "eats. When something comes too close it rears up and flicks out its pink, forked feeler, "
                  "which oozes a stinging, foul-smelling liquid."),
        "look": "purple with a pink forked feeler, a cream belly and a curled yellow tail tip",
        "spawn": ("common", "2-10", 5.0, ["#cobblemon:is_jungle", "#cobblemon:is_swamp", "minecraft:flower_forest",
                                          "minecraft:dark_forest"]),
        "how_where": "jungles, swamps, flower forests and dark forests",
    },
    "metapod": {
        "folder": "0011_metapod", "paint": paint_metapod, "types": ("bug", "poison"),
        "abilities": ["poisonpoint", "h:shedskin"],
        "moves_add": ["1:acidarmor", "1:poisonsting", "tm:toxic", "tm:venoshock"],
        "evolve": ("butterfree", 10, ["acidspray"]),
        "entry": ("Its shell is studded with bright yellow spots that shout poison to anything that would eat it. "
                  "Inside, the toxins it gathered as a Caterpie are being brewed into wing scales."),
        "look": "a purple shell studded with bright yellow warning spots",
        "spawn": ("uncommon", "7-15", 2.0, ["#cobblemon:is_jungle", "#cobblemon:is_swamp", "minecraft:flower_forest"]),
        "how_where": "jungles, swamps and flower forests",
    },
    "butterfree": {
        "folder": "0012_butterfree", "paint": paint_butterfree, "types": ("bug", "poison"),
        "abilities": ["poisontouch", "h:tintedlens"],
        "moves_replace": {"gust": "acidspray", "confusion": "acid", "psybeam": "venoshock", "airslash": "sludgebomb",
                          "whirlwind": "toxic", "tailwind": "toxicspikes"},
        "moves_add": ["tm:sludgebomb", "tm:venoshock", "tm:toxic", "tm:toxicspikes", "tm:sludgewave", "tm:acidspray"],
        "evolve": None,
        "entry": ("Its wings shine violet and gold so no predator forgets them: one taste of their scales leaves a "
                  "bird Pokémon numb for days. Flocks of them drift over jungle canopies, and the trees they rest in "
                  "turn faintly purple."),
        "look": "violet wings with dark veins and yellow warning spots, a plum body and yellow eyes",
        "spawn": ("rare", "10-30", 0.8, ["#cobblemon:is_jungle", "minecraft:flower_forest"]),
        "how_where": "jungles and flower forests", "model": "cobblemon:butterfree_male.geo",
    },
    "mudbray": {
        "folder": "0749_mudbray", "paint": paint_mudbray, "geo": "0749_mudbray/mudbray.geo.json", "generation": 7,
        "model": "cobblemon:mudbray.geo",
        "types": ("dark",), "abilities": ["moody", "stamina", "h:innerfocus"],
        "moves_replace": {"mudslap": "bite", "mudsport": "faketears", "rototiller": "leer", "bulldoze": "assurance",
                          "strength": "nightslash", "highhorsepower": "suckerpunch", "earthquake": "darkpulse",
                          "megakick": "foulplay"},
        "moves_add": ["tm:darkpulse", "tm:nightslash", "tm:foulplay", "tm:snarl", "tm:taunt", "tm:faketears",
                      "tm:willowisp", "tm:flamecharge", "tm:firefang"],
        "evolve": ("cobbleeffort:ignitemare", 30, ["flamecharge"]),
        "entry": ("It dyes its mane black, lets its fringe fall over its eyes and wears the pattern of a skeleton on "
                  "its hide. It sulks in the shadows and kicks at anyone who calls it a phase."),
        "look": "near-black with white skeleton markings, a white skull face, a black side-swept fringe with a purple "
                "streak and a black tail with red X marks",
        "spawn": ("uncommon", "5-28", 2.0, ["minecraft:dark_forest", "#cobblemon:is_badlands", "#cobblemon:is_spooky"]),
        "how_where": "dark forests, badlands and spooky biomes",
        "shiny_note": "Shiny: crimson-black with blue marks.",
    },
    "magnemite": {
        "folder": "0081_magnemite", "box": "magnemite_cobbleeffortian",
        "types": ("electric", "psychic"), "abilities": ["levitate", "analytic", "h:telepathy"],
        "moves_replace": UFO_REPLACE, "moves_drop": UFO_DROP, "moves_add": UFO_ADD,
        "evolve": ("magneton", 30, ["confuseray"]),
        "entry": ("Lights in the night sky over the desert are often swarms of these little saucers. They hum as they "
                  "drift, and they lift curious objects up in their tractor beams to study them with their one big eye."),
        "look": "a little silver flying saucer with a domed top, one big glowing green eye, an antenna and a yellow tractor beam",
        "spawns": [("grounded", UFO_NIGHT, "uncommon", "5-28", 3.0)],
        "how_where": "deserts, badlands and plains, at night",
        "shiny_note": "Shiny: a gold saucer with a violet eye.",
    },
    "magneton": {
        "folder": "0082_magneton", "box": "magneton_cobbleeffortian",
        "types": ("electric", "psychic"), "abilities": ["levitate", "analytic", "h:telepathy"],
        "moves_replace": UFO_REPLACE, "moves_drop": UFO_DROP, "moves_add": UFO_ADD,
        "evolve": ("cobbleeffort:magnalien", 45, ["psychic"]),
        "entry": ("Three saucers linked by a ring of light. They talk to each other without a sound, and the ring "
                  "spins faster the more they agree."),
        "look": ("three linked silver saucers with green eyes and antennae, two magnets in the middle one, and a "
                 "spinning ring of rainbow light"),
        "spawns": [("grounded", UFO_NIGHT, "rare", "30-44", 0.8)],
        "how_where": "deserts, badlands and plains, at night",
        "shiny_note": "Shiny: gold hulls with violet eyes.",
    },
    "bulbasaur": {
        "folder": "0001_bulbasaur", "box": "bulbasaur_cobbleeffortian", "generation": 1,
        "types": ("grass", "psychic"), "abilities": ["overgrow", "h:effectspore"],
        "moves_replace": SHROOM_REPLACE, "moves_drop": SHROOM_DROP, "moves_add": SHROOM_ADD + ["1:confusion"],
        "evolve": ("ivysaur", 16, []),
        "entry": ("The little mushrooms on its back puff out spores that smell of rain. Anyone who breathes them in "
                  "dreams of deep, quiet forests, so it naps wherever it likes and nobody minds."),
        "look": ("a squat teal mushroom frog with a wide head, big green eyes, an open pink mouth, orange joint pads, "
                 "red-orange toes and small cream mushroom cones on its back"),
        "spawns": [("grounded", SHROOM_SPAWN, "rare", "5-15", 1.5)],
        "how_where": "mushroom fields and dark forests (or as a starter, on the CobbleEffort Regional page)",
        "shiny_note": "Shiny: moonlit blue (aqua skin, violet pads, cobalt caps).",
    },
    "ivysaur": {
        "folder": "0002_ivysaur", "box": "ivysaur_cobbleeffortian", "generation": 1,
        "types": ("grass", "psychic"), "abilities": ["overgrow", "h:effectspore"],
        "moves_replace": SHROOM_REPLACE, "moves_drop": SHROOM_DROP, "moves_add": SHROOM_ADD + ["1:confusion", "20:psybeam"],
        "evolve": ("venusaur", 32, []),
        "entry": ("Its body has turned to firm mushroom flesh. The speckled cap on its back glitters at night, and its "
                  "spores lull foes into a doze before it ever needs to fight."),
        "look": ("a cream mushroom-flesh frog with muscly gilled lumps, cream cones round a tall speckled red "
                 "mushroom cap, a green head with red cheek rings round orange eyes and red-orange feet"),
        "spawns": [("grounded", SHROOM_SPAWN, "ultra-rare", "16-31", 0.6)],
        "how_where": "mushroom fields and dark forests",
        "shiny_note": "Shiny: moonlit blue (aqua skin, violet pads, cobalt caps).",
    },
    "venusaur": {
        "folder": "0003_venusaur", "box": "venusaur_cobbleeffortian", "generation": 1,
        "types": ("grass", "psychic"), "abilities": ["slumberingaura", "h:effectspore"],
        "moves_replace": SHROOM_REPLACE, "moves_drop": SHROOM_DROP,
        "moves_add": SHROOM_ADD + ["1:confusion", "1:psychic", "36:psyshock", "tm:sleeptalk"],
        "evolve": None,
        "entry": ("A cloud of sparkling spores hangs round the caps on its back. Within moments of it appearing, every "
                  "creature nearby sinks into a deep sleep, which it guards in silence until they wake."),
        "look": ("a massive cream mushroom-flesh beast with a cluster of speckled strawberry-red caps, pale horn-cones, "
                 "leaf sprigs at its elbows, a green head with red cheek rings round glowing red eyes and red-tipped feet"),
        "spawns": [("grounded", SHROOM_SPAWN, "ultra-rare", "32-50", 0.25)],
        "how_where": "mushroom fields and dark forests (very rarely)",
        "shiny_note": "Shiny: moonlit blue (aqua skin, violet pads, cobalt caps).",
    },
    "tentacool": {
        "folder": "0072_tentacool", "box": "tentacool_cobbleeffortian",
        "types": ("water", "dark"), "abilities": ["illuminate", "suctioncups", "h:sniper"],
        "moves_replace": SQUID_REPLACE, "moves_drop": SQUID_DROP, "moves_add": SQUID_ADD,
        "evolve": ("tentacruel", 30, ["nightslash"]),
        "entry": ("It lives in the dark of the deep sea, where it lures prey with the blue rings glowing on its "
                  "mantle. The hooked rings on its two long tentacles never let go of what they catch."),
        "look": ("a little deep-sea squid: a purple mantle with glowing blue ring photophores and a spiky tip, a yellow "
                 "head with big slit-pupilled yellow eyes, short arms and two long tentacles with hooked ring clubs"),
        "spawns": [("submerged", {"biomes": ["#cobblemon:is_deep_ocean"], "maxSkyLight": 7}, "uncommon", "15-34", 6.0),
                   ("submerged", {"biomes": ["#cobblemon:is_deep_ocean"]}, "rare", "15-34", 1.0)],
        "how_where": "the depths of deep oceans (mostly in the dark, far below the surface)",
        "shiny_note": "Shiny: a crimson mantle with a pale peach head and arms.",
    },
    "tentacruel": {
        "folder": "0073_tentacruel", "box": "tentacruel_cobbleeffortian",
        "types": ("water", "dark"), "abilities": ["illuminate", "suctioncups", "h:sniper"],
        "moves_replace": SQUID_REPLACE, "moves_drop": SQUID_DROP, "moves_add": SQUID_ADD + ["tm:liquidation"],
        "evolve": None,
        "entry": ("A giant of the abyss. The tips of its eight arms glow like a swarm of fireflies to dazzle its prey, "
                  "and it seizes it with the dark hooks on its tentacle clubs. Its eyes are the largest of any "
                  "Pokémon that lives in the sea."),
        "look": ("a big deep-sea squid: a long purple mantle with two fins and glowing blue ring photophores, great "
                 "slit-pupilled yellow eyes, eight arms with glowing blue tips and two long tentacles with hooked clubs"),
        "spawns": [("submerged", {"biomes": ["#cobblemon:is_deep_ocean"], "maxSkyLight": 7}, "rare", "30-50", 1.5)],
        "how_where": "the depths of deep oceans (in the dark, far below the surface)",
        "shiny_note": "Shiny: a crimson mantle with a pale peach head and arms.",
    },
    "foongus": {
        "folder": "0590_foongus", "box": "foongus_cobbleeffortian", "generation": 5,
        "types": ("grass", "steel"), "abilities": ["effectspore", "ironbarbs", "h:regenerator"],
        "moves_replace": SCREW_REPLACE, "moves_drop": SCREW_DROP, "moves_add": SCREW_ADD,
        "evolve": ("amoonguss", 39, ["gyroball"]),
        "entry": ("It burrows into the ground by spinning on the spot, and pokes up its steel cap looking just like a "
                  "screw that someone dropped. Miners who try to pick it up get a face full of spores."),
        "look": ("a little screw mushroom: a steel Phillips-head dome cap with rivets, a round white body with swirly "
                 "eyes and a cheery mouth, two threaded screw arms and little copper feet"),
        "spawns": [("grounded", {"canSeeSky": False, "maxY": 40, "biomes": ["#cobblemon:is_overworld"]},
                    "uncommon", "10-30", 4.0),
                   ("grounded", {"canSeeSky": False, "biomes": ["#cobblemon:is_overworld"],
                                 "structures": ["minecraft:mineshaft", "minecraft:mineshaft_mesa"]}, "common", "10-30", 8.0)],
        "how_where": "caves deep underground and in abandoned mineshafts",
        "shiny_note": "Shiny: a brass screw.",
    },
    "amoonguss": {
        "folder": "0591_amoonguss", "box": "amoonguss_cobbleeffortian", "generation": 5,
        "types": ("grass", "steel"), "abilities": ["effectspore", "ironbarbs", "h:regenerator"],
        "moves_replace": SCREW_REPLACE, "moves_drop": SCREW_DROP, "moves_add": SCREW_ADD + ["tm:heavyslam", "tm:steelbeam"],
        "evolve": None,
        "entry": ("It screws itself deep into rock with its two threaded arms and stays there for years. Old mines are "
                  "held up by colonies of them, and a miner who pulls one out may bring the tunnel down."),
        "look": ("a big screw mushroom: a broad steel Phillips-head cap over a hex nut collar, a stout white body with "
                 "swirly eyes and a wide grin, two long threaded screw arms and copper feet"),
        "spawns": [("grounded", {"canSeeSky": False, "maxY": 30, "biomes": ["#cobblemon:is_overworld"]},
                    "rare", "39-55", 1.0),
                   ("grounded", {"canSeeSky": False, "biomes": ["#cobblemon:is_overworld"],
                                 "structures": ["minecraft:mineshaft", "minecraft:mineshaft_mesa"]}, "uncommon", "39-55", 2.0)],
        "how_where": "caves deep underground and in abandoned mineshafts",
        "shiny_note": "Shiny: a brass screw.",
    },
    "kyogre": {
        "folder": "0382_kyogre", "box": "kyogre_cobbleeffortian", "generation": 3,
        "types": ("ground",), "abilities": ["drizzle", "h:eartheater"],
        "moves_replace": {"waterpulse": "mudshot", "aquatail": "highhorsepower", "originpulse": "thousandwaves",
                          "sheercold": "fissure", "aquaring": "shoreup", "hydropump": "earthpower",
                          "waterspout": "earthquake"},
        "moves_add": ["1:mudslap", "tm:earthquake", "tm:earthpower", "tm:mudshot", "tm:bulldoze", "tm:stealthrock",
                      "tm:sandstorm", "tm:spikes", "tm:stompingtantrum", "tm:highhorsepower", "tm:scorchingsands"],
        "evolve": None,
        # a mud fish: it drags itself over land on its fins (Mega Showdown's Kyogre avoids land)
        "behaviour": {"moving": {"walk": {"canWalk": True, "avoidsLand": False}, "swim": {"canBreatheUnderwater": True}}},
        "entry": ("It sleeps for centuries buried in the mud of the great swamps. When it wakes, its rains turn the land "
                  "to mire, and it drags itself through the mud it made on its great fins, its veins glowing."),
        "look": ("a giant mud fish: a broad mud-brown whale body with a khaki belly, a back caked in cracked dried mud, "
                 "glowing ochre veins along its flanks and fins, a flat catfish head with drooping barbels, mudskipper "
                 "eyes bulging on top, great pectoral fins it walks on and four tail flukes"),
        "spawns": [("grounded", {"biomes": ["#cobblemon:is_swamp"], "isRaining": True}, "ultra-rare", "70-75", 0.6),
                   ("surface", {"biomes": ["#cobblemon:is_swamp"], "isRaining": True}, "ultra-rare", "70-75", 0.3)],
        "how_where": "swamps and mangroves, only while it rains",
        "shiny_note": "Shiny: grey clay with teal veins.",
    },
    "groudon": {
        "folder": "0383_groudon", "box": "groudon_cobbleeffortian", "generation": 3,
        "types": ("steel", "fire"), "abilities": ["drought", "h:steelworker"],
        "moves_replace": {"mudshot": "metalclaw", "precipiceblades": "gigatonhammer", "earthpower": "flashcannon",
                          "earthquake": "heavyslam", "fissure": "steelbeam"},
        "moves_add": ["tm:ironhead", "tm:heavyslam", "tm:flashcannon", "tm:irondefense", "tm:steelbeam", "tm:metalclaw",
                      "tm:gyroball", "tm:flamethrower", "tm:heatcrash"],
        "evolve": None,
        "entry": ("Its body is armour forged in the heat of the earth's core, and magma glows through every seam. When "
                  "it raises the sun, iron runs molten from the rocks around it, and it swings its tail blade like a "
                  "smith's hammer."),
        "look": ("a hunched titan in white steel armour joined by glowing red seams: a slatted steel visor over a red "
                 "face, black cheek guards, a slate-blue chest, bronze belly bands, white gauntlets with black claws and "
                 "a bolted bronze tail curling up to a crescent blade"),
        "spawns": [("grounded", {"biomes": ["#cobblemon:is_badlands"], "canSeeSky": True, "timeRange": "day"},
                    "ultra-rare", "70-75", 0.5),
                   ("grounded", {"dimensions": ["minecraft:the_nether"],
                                 "biomes": ["minecraft:basalt_deltas", "minecraft:nether_wastes"]}, "ultra-rare", "70-75", 0.3)],
        "how_where": "badlands by day, and the Nether's basalt deltas and wastes",
        "shiny_note": "Shiny: gunmetal plates with blue-hot seams and a gold tail.",
    },
    "rayquaza": {
        "folder": "0384_rayquaza", "box": "rayquaza_cobbleeffortian", "generation": 3,
        "types": ("flying",), "abilities": ["airlock", "h:galewings"],
        "moves_replace": {"twister": "gust", "dragondance": "tailwind", "dragonpulse": "skyattack",
                          "outrage": "bravebird"},
        "moves_add": ["tm:bravebird", "tm:hurricane", "tm:tailwind", "tm:roost", "tm:skyattack", "tm:acrobatics",
                      "tm:aerialace", "tm:airslash", "tm:uturn"],
        "evolve": None,
        "entry": ("Far longer than any Rayquaza, it has never once touched the ground. It sleeps coiled on the wind high "
                  "above the peaks, and when it uncoils, the storms it rides stretch from one horizon to the other."),
        "look": ("a far longer Rayquaza wound in coils: a white front half traced with glowing red hexagon chains and a "
                 "fiery chest crack, white blades fanning back from its shoulders, two red ribbons of hexagonal links "
                 "from its head, and a black rear half ringed with glowing yellow circles and red-rimmed hexagonal fins"),
        "spawns": [("grounded", {"biomes": ["#cobblemon:is_peak"], "canSeeSky": True, "minY": 150}, "ultra-rare", "70-75", 0.5),
                   ("grounded", {"biomes": ["#cobblemon:is_sky"], "canSeeSky": True}, "ultra-rare", "70-75", 0.3)],
        "how_where": "mountain peaks above y 150, and the sky",
        "shiny_note": "Shiny: the halves swap: a black front with gold chains, white coils with red rings.",
    },
    "nidoranm": {
        "folder": "0032_nidoranm", "box": "nidoranm_cobbleeffortian", "generation": 1,
        "types": ("fire", "dragon"), "abilities": ["flamebody", "rivalry", "h:hustle"],
        "moves_replace": NIDO_REPLACE, "moves_drop": NIDO_DROP,
        "moves_add": NIDO_ADD + ["12:dragonbreath", "32:flamecharge"],
        "evolve": ("nidorino", 16, ["dragonbreath"]),
        "entry": ("The magma in its rump keeps it warm through the coldest nights. When it senses danger it raises the "
                  "red spines on its back, and they glow hot enough to blister a paw that touches them."),
        "look": ("a little charcoal beast with spiky fur, big red-edged ears, an orange-gold eye under a glowing red "
                 "mark, small white fangs, red dorsal spines and a big round magma-red rump"),
        "spawns": NIDO_SPAWNS("uncommon", "8-24", 6.0),
        "how_where": "badlands, savannas and volcanic biomes",
        "shiny_note": "Shiny: midnight blue with azure plates and cyan-glowing patches.",
    },
    "nidorino": {
        "folder": "0033_nidorino", "box": "nidorino_cobbleeffortian", "generation": 1,
        "types": ("fire", "dragon"), "abilities": ["flamebody", "rivalry", "h:hustle"],
        "moves_replace": NIDO_REPLACE, "moves_drop": NIDO_DROP,
        "moves_add": NIDO_ADD + ["18:dragonbreath", "40:flamecharge", "60:dragonclaw"],
        "evolve": ("nidoking", "moon_stone", ["dragonrush"]),
        "entry": ("Its quartz horn grows from a seam of magma in its skull and glows when it charges. It picks fights "
                  "with anything bigger than itself, and the scorch marks on the rocks show where it won."),
        "look": ("a charcoal beast with spiky head fur, a big round peach-lined ear, a translucent quartz horn, an "
                 "orange-gold eye, an open mouth with white fangs, a dark-red chest plate and glowing magma patches"),
        "spawns": NIDO_SPAWNS("rare", "18-36", 2.0),
        "how_where": "badlands, savannas and volcanic biomes",
        "shiny_note": "Shiny: midnight blue with azure plates and cyan-glowing patches.",
    },
    "nidoking": {
        "folder": "0034_nidoking", "box": "nidoking_cobbleeffortian", "generation": 1,
        "types": ("fire", "dragon"), "abilities": ["flamebody", "rivalry", "h:sheerforce"],
        "moves_replace": NIDO_REPLACE, "moves_drop": NIDO_DROP,
        "moves_add": NIDO_ADD + ["1:dragonrush", "1:dragonclaw", "1:flamecharge", "1:dragonbreath", "tm:dragondance"],
        "evolve": None,
        "entry": ("Quartz crystals grow down its back as the magma inside it cools, and the oldest ones are taller than a "
                  "person. It walks on its stone-armoured fists, and one blow of them splits a boulder in two."),
        "look": ("a huge hunched charcoal brute on massive forearms armoured in pale hexagonal stone, translucent quartz "
                 "crystals down its back, a spiky crest, cream crescent ears, a grimace of cream teeth, a grey belly, "
                 "white claws and a long thick tail curving up"),
        "spawns": NIDO_SPAWNS("ultra-rare", "36-55", 0.5),
        "how_where": "badlands and volcanic biomes",
        "shiny_note": "Shiny: midnight blue with azure plates and cyan-glowing patches.",
    },
}
REGIONAL_STARTERS = ["bulbasaur"]
SHINY_NOTE = "Shiny: electric blue with orange (feeler, spots and eyes) and teal wings."
ABILITY_NAMES = {"stench": "Stench", "liquidooze": "Liquid Ooze", "flamebody": "Flame Body", "cursedbody": "Cursed Body", "flashfire": "Flash Fire", "suctioncups": "Suction Cups", "effectspore": "Effect Spore", "ironbarbs": "Iron Barbs", "poisonpoint": "Poison Point", "runaway": "Run Away", "shedskin": "Shed Skin",
                 "poisontouch": "Poison Touch", "tintedlens": "Tinted Lens", "innerfocus": "Inner Focus",
                 "drizzle": "Drizzle", "eartheater": "Earth Eater", "drought": "Drought", "steelworker": "Steelworker",
                 "airlock": "Air Lock", "galewings": "Gale Wings", "rivalry": "Rivalry", "hustle": "Hustle",
                 "sheerforce": "Sheer Force", "overgrow": "Overgrow", "slumberingaura": "Slumbering Aura"}


def box_module(name):
    """One of our box models (tools/newmons/models/<name>.py), for a form with a model of its own."""
    import importlib.util
    import build  # noqa: F401  (puts the box-model toolkit on sys.path)
    spec = importlib.util.spec_from_file_location(f"regional_{name}", HERE / "models" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def base_layer_names(cob, sp, folder):
    """Every layer name Cobblemon's resolvers give the species (switched off on a form with its own model, since
    Cobblemon merges layers by name)."""
    names = set()
    for f in (cob / "assets" / "cobblemon" / "bedrock" / "pokemon" / "resolvers" / folder).glob("*.json"):
        for v in json.loads(f.read_text()).get("variations", []):
            names |= {l["name"] for l in v.get("layers", [])}
    import zipfile                                         # and the stack's mods (Mega Showdown: Kyogre, Groudon)
    for jar in sorted((TOOLS / "compat" / "jars").glob("*.jar")):
        with zipfile.ZipFile(jar) as z:
            for n in z.namelist():
                if n.startswith(f"assets/cobblemon/bedrock/pokemon/resolvers/{folder}/") and n.endswith(".json"):
                    try:
                        for v in json.loads(z.read(n)).get("variations", []):
                            names |= {l["name"] for l in v.get("layers", [])}
                    except ValueError:
                        pass
    return sorted(names)


def form_json(sp, species, c):
    moves = list(species["moves"])
    rep = c.get("moves_replace", {})
    moves = [m.split(":")[0] + ":" + rep.get(m.split(":", 1)[1], m.split(":", 1)[1]) for m in moves]
    drop = set(c.get("moves_drop", []))
    moves = [m for m in moves if m.split(":", 1)[1] not in drop]
    for m in c.get("moves_add", []):
        if m not in moves:
            moves.append(m)
    seen, out = set(), []
    for m in moves:
        if m not in seen:
            seen.add(m)
            out.append(m)
    f = {"name": FORM, "primaryType": c["types"][0], "aspects": [ASPECT],
         "labels": [f"gen{c.get('generation', 1)}", "cobbleeffort_regional"], "abilities": c["abilities"], "moves": out,
         "pokedex": [f"{MOD}.species.{sp}-{ASPECT}.desc"], "battleOnly": False}
    if len(c["types"]) > 1:
        f["secondaryType"] = c["types"][1]
    if c.get("box"):                                       # a model of its own: its size and hitbox too
        hand = box_module(c["box"])
        f["baseScale"] = hand.SCALE
        f["hitbox"] = {"width": hand.HITBOX[0], "height": hand.HITBOX[1], "fixed": False}
    if c.get("behaviour"):                                 # e.g. a mud fish that walks on land
        f["behaviour"] = c["behaviour"]
    if c["evolve"]:
        res, lvl, learn = c["evolve"]
        # into the next CobbleEffort form, or (a namespaced id) into a species of its own, like Sirfetch'd;
        # lvl "trade" = a trade evolution (Haunter -> Gengar)
        result = res if ":" in res else f"{res} {ASPECT}"
        if isinstance(lvl, str) and lvl.endswith("_stone"):   # an evolution stone used on it (Nidorino's Moon Stone)
            f["evolutions"] = [{"id": f"{sp}_{res.split(':')[-1]}_{ASPECT}", "variant": "item_interact",
                                "result": result, "consumeHeldItem": False, "learnableMoves": learn,
                                "requiredContext": f"cobblemon:{lvl}"}]
        elif lvl == "garbage_bag":                        # used on it: the Garbage Bag (garbage.py)
            import garbage
            f["evolutions"] = [{"id": f"{sp}_{res.split(':')[-1]}_{ASPECT}", "variant": "item_interact",
                                "result": result, "consumeHeldItem": False, "learnableMoves": learn,
                                "requiredContext": garbage.evolution_context()}]
        else:
            f["evolutions"] = [{"id": f"{sp}_{res.split(':')[-1]}_{ASPECT}", "variant": "trade" if lvl == "trade" else "level_up",
                                "result": result, "consumeHeldItem": False, "learnableMoves": learn,
                                "requirements": [] if lvl == "trade" else [{"variant": "level", "minLevel": lvl}]}]
    else:
        f["evolutions"] = []
    return f


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cobblemon", type=Path, required=True)
    a = ap.parse_args()
    cob = a.cobblemon
    data = RES / "data" / MOD
    lang_path = RES / "assets" / MOD / "lang" / "en_us.json"
    lang = json.loads(lang_path.read_text())
    write_json(data / "species_features" / f"{ASPECT}.json",
               {"keys": [ASPECT], "type": "flag", "isAspect": True, "default": False})
    write_json(data / "species_feature_assignments" / f"{ASPECT}.json", {"pokemon": list(LINE), "features": [ASPECT]})
    manifest, spawns = [], []
    for sp, c in LINE.items():
        species = json.loads((cob / "data" / "cobblemon" / "species" / f"generation{c.get('generation', 1)}" /
                              f"{sp}.json").read_text())
        geo = json.loads((cob / "assets" / "cobblemon" / "bedrock" / "pokemon" / "models" / c["geo"]).read_text()) \
            if c.get("geo") else None
        write_json(data / "species_additions" / f"{sp}_{ASPECT}.json",
                   {"target": f"cobblemon:{sp}", "forms": [form_json(sp, species, c)]})
        lang[f"{MOD}.species.{sp}-{ASPECT}.desc"] = c["entry"]
        tex = lambda sfx: f"{MOD}:textures/pokemon/regional/{c['folder']}/{sp}_{ASPECT}{sfx}.png"
        man_layers = {"": [], "_shiny": []}
        if c.get("box"):                                   # a model of its own (one of our box models)
            import build as nb
            name = f"{sp}_{ASPECT}"
            r = nb.write_model_assets(name, box_module(c["box"]), f"regional/{c['folder']}")
            off = [{"name": n, "enabled": False} for n in base_layer_names(cob, sp, c["folder"])]
            variations = [{"aspects": [ASPECT], "poser": f"{MOD}:{name}", "model": f"{MOD}:{name}.geo",
                           "texture": tex(""), "layers": off + r["layers"][""]},
                          {"aspects": [ASPECT, "shiny"], "texture": tex("_shiny"), "layers": off + r["layers"]["_shiny"]}]
            for sfx in man_layers:                         # the preview's layers: the glow and/or the translucent shell
                names = {l["name"] for l in r["layers"][sfx]}
                man_layers[sfx] = ([{"original": None, "emissive": True, "retextured": tex(f"{sfx}_glow_0")}]
                                   if "cobbleeffort_glow" in names else []) + \
                                  ([{"original": None, "emissive": False, "retextured": tex(f"{sfx}_shell")}]
                                   if "cobbleeffort_shell" in names else [])
        else:
            tex_dir = RES / "assets" / MOD / "textures" / "pokemon" / "regional" / c["folder"]
            tex_dir.mkdir(parents=True, exist_ok=True)
            src = cob / "assets" / "cobblemon" / "textures" / "pokemon" / c["folder"]
            for shiny, sfx in ((False, ""), (True, "_shiny")):
                img = np.array(Image.open(src / f"{sp}.png").convert("RGBA"))
                out = c["paint"](img, shiny, geo) if geo else c["paint"](img, shiny)
                Image.fromarray(out, "RGBA").save(tex_dir / f"{sp}_{ASPECT}{sfx}.png", optimize=True)
            variations = [{"aspects": [ASPECT], "texture": tex("")}, {"aspects": [ASPECT, "shiny"], "texture": tex("_shiny")}]
        write_json(RES / "assets" / MOD / "bedrock" / "pokemon" / "resolvers" / "regional" / f"{sp}_{ASPECT}.json", {
            "species": f"cobblemon:{sp}", "order": 5, "variations": variations})
        if c.get("spawns"):                                # full rules: (position, condition, bucket, level, weight)
            for i, (pos, cond, bucket, level, weight) in enumerate(c["spawns"]):
                spawns.append({"id": f"{sp}-{ASPECT}-{i + 1}", "pokemon": f"{sp} {ASPECT}",
                               "presets": ["water"] if pos == "submerged" else ["natural"], "type": "pokemon",
                               "spawnablePositionType": pos, "bucket": bucket, "level": level, "weight": weight,
                               "condition": cond})
            bucket = c["spawns"][0][2]
        else:
            bucket, level, weight, biomes = c["spawn"]
            spawns.append({"id": f"{sp}-{ASPECT}", "pokemon": f"{sp} {ASPECT}", "presets": ["natural"], "type": "pokemon",
                           "spawnablePositionType": "grounded", "bucket": bucket, "level": level, "weight": weight,
                           "condition": {"canSeeSky": True, "biomes": biomes}})
        dex = species["nationalPokedexNumber"]
        s = species["baseStats"]
        write_json(TOOLS / "readme" / f"_new_{sp}_{ASPECT}.json", {
            "dex": dex, "name": f"{species['name']} (CobbleEffort form)", "types": " / ".join(t.title() for t in c["types"]),
            "ability": " / ".join(ABILITY_NAMES.get(x.removeprefix("h:"), x.removeprefix("h:").title())
                                  + (" (hidden)" if x.startswith("h:") else "") for x in c["abilities"]),
            "look": c["look"], "entry": c["entry"],
            "how": [f"Wild: {bucket} in {c['how_where']}."] +
                   ([(f"Evolves into {c['evolve'][0].split(':')[-1].title()} when you use a Garbage Bag on it "
                      "(a rare drop from Garbodor)." if c["evolve"][1] == "garbage_bag"
                      else f"Evolves into the CobbleEffort {c['evolve'][0].title()} when traded." if c["evolve"][1] == "trade"
                      else (f"Evolves into the CobbleEffort {c['evolve'][0].title()} when you use a "
                            f"{c['evolve'][1].replace('_', ' ').title()} on it.")
                      if isinstance(c["evolve"][1], str) and c["evolve"][1].endswith("_stone")
                      else f"Evolves into {c['evolve'][0].split(':')[1].title()} at level {c['evolve'][1]}." if ":" in c["evolve"][0]
                      else f"Evolves into the CobbleEffort {c['evolve'][0].title()} at level {c['evolve'][1]}.")]
                    if c["evolve"] else []),
            "stats": [s["hp"], s["attack"], s["defence"], s["special_attack"], s["special_defence"], s["speed"]]})
        model = f"{MOD}:{sp}_{ASPECT}.geo" if c.get("box") else c.get("model", f"cobblemon:{sp}.geo")
        has_orig = (cob / "assets" / "cobblemon" / "textures" / "pokemon" / c["folder"] / f"{sp}.png").exists()
        manifest.append({"species": f"{sp}_{ASPECT}", "folder": c["folder"], "model": model,
                         "original": f"cobblemon:textures/pokemon/{c['folder']}/{sp}.png" if has_orig else None, "retextured": tex(""),
                         "layers": man_layers[""]})
        manifest.append({"species": f"{sp}_{ASPECT}_shiny", "folder": c["folder"], "model": model,
                         "original": f"cobblemon:textures/pokemon/{c['folder']}/{sp}_shiny.png" if has_orig else None,
                         "retextured": tex("_shiny"),
                         "layers": man_layers["_shiny"]})
    kanto_spawns = []
    for sp, c in LINE.items():                         # spawns that need CobbleEffort: Kanto (its tar)
        for i, (pos, cond, bucket, level, weight) in enumerate(c.get("spawns_kanto", [])):
            kanto_spawns.append({"id": f"{sp}-{ASPECT}-kanto-{i + 1}", "pokemon": f"{sp} {ASPECT}", "presets": ["natural"],
                                 "type": "pokemon", "spawnablePositionType": pos, "bucket": bucket, "level": level,
                                 "weight": weight, "condition": cond})
    trubbish_crew = [{"pokemon": "cobbleeffort:petroil", "weight": 10.0, "levelRange": "38-55", "maxTimes": 1,
                      "isLeader": True, "isFollower": False},
                     {"pokemon": "trubbish", "weight": 30.0, "levelRange": "30-45", "levelRangeOffset": "-3-3",
                      "maxTimes": 4, "isLeader": False, "isFollower": True}]
    kanto_spawns.append({"id": "petroil-tar-pit-herd", "presets": ["natural"], "type": "pokemon-herd", "bucket": "rare",
                         "spawnablePositionType": "grounded", "maxHerdSize": 5, "levelRange": "38-55", "weight": 3.0,
                         "condition": {"structures": ["cobbleeffort_kanto:tar_pit"]}, "herdablePokemon": trubbish_crew})
    spawns.append({"id": "petroil-badlands-herd", "presets": ["natural"], "type": "pokemon-herd", "bucket": "ultra-rare",
                   "spawnablePositionType": "grounded", "maxHerdSize": 5, "levelRange": "38-55", "weight": 0.5,
                   "condition": {"canSeeSky": True, "biomes": ["#cobblemon:is_badlands"],
                                 "neededNearbyBlocks": ["minecraft:lava"]}, "herdablePokemon": trubbish_crew})
    write_json(data / "spawn_pool_world" / "regional_kanto.json",
               {"enabled": True, "neededInstalledMods": ["cobbleeffort_kanto"], "neededUninstalledMods": [],
                "spawns": kanto_spawns})
    import garbage
    gen5 = cob / "data" / "cobblemon" / "species" / "generation5"
    garbodor = json.loads((gen5 / "garbodor.json").read_text())
    drops = dict(garbodor["drops"])
    drops["entries"] = list(drops["entries"]) + [garbage.drop_entry()]
    write_json(data / "species_additions" / "garbodor_garbage_bag.json", {"target": "cobblemon:garbodor", "drops": drops})
    trubbish = json.loads((gen5 / "trubbish.json").read_text())
    behaviour = json.loads(json.dumps(trubbish["behaviour"]))   # Trubbish follow Petroil (its entourage)
    herd = behaviour.setdefault("herd", {"maxSize": 4, "toleratedLeaders": []})
    herd["maxSize"] = max(herd.get("maxSize", 2), 4)
    herd["toleratedLeaders"] = herd.get("toleratedLeaders", []) + [{"pokemon": "cobbleeffort:petroil", "tier": 1}]
    write_json(data / "species_additions" / "trubbish_petroil.json", {"target": "cobblemon:trubbish", "behaviour": behaviour})
    old = data / "spawn_pool_world" / "regional_caterpie.json"
    if old.exists():
        old.unlink()
    write_json(data / "spawn_pool_world" / "regional.json",
               {"enabled": True, "neededInstalledMods": [], "neededUninstalledMods": [], "spawns": spawns})
    import build as nb
    ab = nb.CUSTOM_ABILITIES["slumberingaura"]                 # Venusaur's ability (also written by build.py)
    (data / "abilities").mkdir(parents=True, exist_ok=True)
    (data / "abilities" / "slumberingaura.js").write_text(ab["js"])
    lang["cobblemon.ability.slumberingaura"] = ab["name"]
    lang["cobblemon.ability.slumberingaura.desc"] = ab["lang"]
    write_json(data / "starters" / "regional.json", {         # a starter page of CobbleEffort regional forms
        "name": "CobbleEffort Regional", "order": -96,
        "displayName": "cobbleeffort.starterselection.category.regional",
        "pokemon": [f"{m} {ASPECT} level=10" for m in REGIONAL_STARTERS]})
    lang["cobbleeffort.starterselection.category.regional"] = "CobbleEffort Regional"
    lang_path.write_text(json.dumps(lang, indent=2, ensure_ascii=False) + "\n")
    write_json(TOOLS / "preview" / "manifest_regional.json", manifest)
    print(f"regional forms: {', '.join(LINE)} ({ASPECT})")


if __name__ == "__main__":
    main()
