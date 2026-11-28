#!/usr/bin/env python3
"""
CobbleEffort's own Pokémon: original species designed by the user (idea and look) and finished here (names, Pokédex
entries, stats, moves, models). Each model is hand-built from boxes in Cobblemon's style
(tools/newmons/models/<species>.py on tools/megas/_boxmodel.py, shared rig tools/megas/_rig.py).

Everything is in the cobbleeffort namespace (species cobbleeffort:<name>, Showdown id cobbleeffort<name>):

  data/cobbleeffort/species/<line>/<name>.json                 the species (implemented, evolutions, moves, drops)
  data/cobbleeffort/spawn_pool_world/<name>.json               where it spawns
  data/cobbleeffort/dex_entries/pokemon/<name>.json            its Pokédex entry
  data/cobbleeffort/dexes/cobbleeffort.json                    the CobbleEffort Pokédex (a sub-dex)...
  data/cobbleeffort/dex_additions/national.json                ...added to the National Pokédex
  assets/cobbleeffort/... model, textures, animations, poser, resolver (order 0)
  assets/cobbleeffort/lang/en_us.json                          names and Pokédex text

National Pokédex numbers start at 3001 (nothing in the mod stack uses 3000-3999).

Usage: python3 tools/newmons/build.py
"""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent
sys.path.insert(0, str(HERE / "models"))
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(TOOLS / "megas"))
sys.path.insert(0, str(TOOLS / "models"))
from _anim import write_json  # noqa: E402
from _rig import animations, poser  # noqa: E402

ROOT = TOOLS.parent
RES = ROOT / "src" / "main" / "resources"
CORE_RES = RES
# the Digimon (label "digimon") live in the CobbleEffort: Digital add-on's jar (same cobbleeffort ids, so caught ones
# survive); build.py switches RES to this tree while it writes one
DIGI_RES = ROOT / "digital" / "common" / "src" / "main" / "resources"
DIGI_NS = "cobbleeffort_digital"
MOD = "cobbleeffort"


def stats(hp, atk, de, spa, spd, spe):
    return {"hp": hp, "attack": atk, "defence": de, "special_attack": spa, "special_defence": spd, "speed": spe}


def evs(**kw):
    return {k: kw.get(k, 0) for k in ("hp", "attack", "defence", "special_attack", "special_defence", "speed")}


def spawn(sid, bucket, level, weight, condition, anticondition=None, position="grounded"):
    s = {"id": sid, "pokemon": None, "presets": ["natural"], "type": "pokemon", "spawnablePositionType": position,
         "bucket": bucket, "level": level, "weight": weight, "condition": condition}
    if anticondition:
        s["anticondition"] = anticondition
    return s


UNDERGROUND = {"minSkyLight": 0, "maxSkyLight": 7}

# --- the dentistry line --------------------------------------------------------------------------------------------

DENTAL_TM = ["crunch", "thief", "protect", "rest", "substitute", "facade", "snarl", "darkpulse", "irondefense",
             "ironhead", "psychicfangs", "firefang", "icefang", "thunderfang", "poisonfang", "knockoff", "foulplay",
             "taunt", "torment", "endure", "sleeptalk", "snore", "stealthrock", "spikes", "rockslide", "rocktomb",
             "payback", "screech", "bulldoze", "terablast", "swagger", "toxic", "round"]
DENTAL_TM_STEEL = ["heavyslam", "gyroball", "metalsound", "flashcannon", "bodypress", "steelroller"]
DENTAL_TM_FINAL = ["gigaimpact", "hyperbeam", "steelbeam", "throatchop", "earthquake"]
DENTAL_EGG = ["suckerpunch", "curse", "feint", "pursuit", "counter", "hyperfang"]
DENTAL_EARLY = [(1, "tackle"), (1, "leer"), (5, "bite"), (9, "scaryface"), (12, "snarl"), (15, "poisonfang"),
                (18, "assurance"), (21, "payback")]

SPECIES = {
    "cavitot": {
        "dex": 3001, "name": "Cavitot", "line": "dentistry", "types": ["dark"],
        "abilities": ["strongjaw", "stench", "h:stakeout"], "ability_names": "Strong Jaw / Stench / Stakeout (hidden)",
        "stats": stats(50, 65, 60, 30, 45, 50), "ev": evs(attack=1), "catch": 190, "exp": 58, "friendship": 50,
        "height": 7, "weight": 185, "shoulder": True, "walk": 0.2, "egg_groups": ["mineral"],
        "moves": DENTAL_EARLY + [(25, "crunch"), (29, "jawlock"), (33, "lashout"), (37, "superfang"), (41, "hyperfang")],
        "tm": DENTAL_TM, "egg": DENTAL_EGG,
        "evolve": ("amalgum", 24, ["metalclaw"]),
        "drops": [("minecraft:bone_meal", "1-2", None), ("minecraft:sugar", "0-1", None),
                  ("cobblemon:razor_fang", None, 2.5), ("cobblemon:black_glasses", None, 2.5)],
        "entry": ("It started out as a baby tooth that was never brushed. The cavity in its crown aches all the time, "
                  "which is why it always looks so grumpy. It can't resist sweets, even though they make the ache "
                  "worse."),
        "spawns": [
            spawn("cavitot-sweet", "common", "4-20", 6.0,
                  {"canSeeSky": True, "biomes": ["#cobblemon:is_overworld"], "neededNearbyBlocks": ["minecraft:sugar_cane"]}),
            spawn("cavitot-caves", "common", "6-22", 9.0, dict(UNDERGROUND, biomes=["minecraft:dripstone_caves"])),
            spawn("cavitot-underground", "uncommon", "6-22", 3.0, dict(UNDERGROUND, biomes=["#cobblemon:is_overworld"])),
            spawn("cavitot-village", "uncommon", "5-18", 6.0,
                  {"timeRange": "night", "biomes": ["#cobblemon:is_overworld"], "structures": ["#minecraft:village"]}),
        ],
        "how": ["Wild: common near sugar cane (sugar rots teeth) and in Dripstone Caves, uncommon underground and in "
                "villages at night.", "Evolves into Amalgum at level 24."],
    },
    "amalgum": {
        "dex": 3002, "name": "Amalgum", "line": "dentistry", "types": ["dark", "steel"],
        "abilities": ["strongjaw", "sturdy", "h:stakeout"], "ability_names": "Strong Jaw / Sturdy / Stakeout (hidden)",
        "stats": stats(65, 85, 95, 40, 60, 55), "ev": evs(defence=2), "catch": 90, "exp": 144, "friendship": 50,
        "height": 11, "weight": 724, "shoulder": False, "walk": 0.25, "egg_groups": ["mineral"],
        "moves": [(1, "metalclaw"), (1, "irondefense")] + DENTAL_EARLY +
                 [(27, "crunch"), (31, "jawlock"), (35, "ironhead"), (39, "lashout"), (43, "superfang"), (47, "metalburst")],
        "tm": DENTAL_TM + DENTAL_TM_STEEL, "egg": DENTAL_EGG,
        "evolve": ("orthodread", 42, ["spikyshield"]),
        "drops": [("minecraft:bone_meal", "1-2", None), ("minecraft:iron_nugget", "1-4", None),
                  ("cobblemon:metal_coat", None, 2.5), ("cobblemon:razor_fang", None, 2.5)],
        "entry": ("Three Cavitot that had their cavities filled and fused into one. The metal in their fillings makes "
                  "it tough to crack, but all three of its faces still frown. It gnaws on iron ore to keep its caps "
                  "shiny."),
        "spawns": [
            spawn("amalgum-caves", "uncommon", "24-40", 4.0, dict(UNDERGROUND, biomes=["minecraft:dripstone_caves"])),
            spawn("amalgum-deep", "rare", "26-42", 3.0, dict(UNDERGROUND, biomes=["#cobblemon:is_deep_dark"])),
        ],
        "how": ["Evolve Cavitot at level 24.", "Wild: uncommon in Dripstone Caves, rare in the Deep Dark."],
    },
    "orthodread": {
        "dex": 3003, "name": "Orthodread", "line": "dentistry", "types": ["dark", "steel"],
        "abilities": ["strongjaw", "ironbarbs", "h:stakeout"], "ability_names": "Strong Jaw / Iron Barbs / Stakeout (hidden)",
        "stats": stats(85, 120, 120, 50, 80, 70), "ev": evs(attack=2, defence=1), "catch": 45, "exp": 250,
        "friendship": 50, "height": 18, "weight": 2050, "shoulder": False, "walk": 0.35, "egg_groups": ["mineral"],
        "moves": [(1, "metalclaw"), (1, "irondefense"), (1, "spikyshield")] + DENTAL_EARLY +
                 [(27, "crunch"), (31, "jawlock"), (35, "ironhead"), (39, "lashout"), (42, "spikyshield"),
                  (46, "superfang"), (50, "heavyslam"), (55, "metalburst"), (60, "throatchop")],
        "tm": DENTAL_TM + DENTAL_TM_STEEL + DENTAL_TM_FINAL, "egg": DENTAL_EGG,
        "evolve": None,
        "drops": [("minecraft:bone_meal", "1-3", None), ("minecraft:iron_ingot", "1-2", None),
                  ("cobblemon:metal_coat", None, 5.0), ("cobblemon:razor_fang", None, 5.0)],
        "entry": ("Eight teeth held together by braces it can never take off. It scuttles through dark caves on its "
                  "steel legs and its bite can crunch through iron. The braces put it in a foul mood, and it takes "
                  "that out on anyone it meets."),
        "spawns": [
            spawn("orthodread-deep", "ultra-rare", "42-60", 2.0, dict(UNDERGROUND, biomes=["#cobblemon:is_deep_dark"])),
            spawn("orthodread-caves", "ultra-rare", "42-60", 1.0, dict(UNDERGROUND, biomes=["minecraft:dripstone_caves"])),
        ],
        "how": ["Evolve Amalgum at level 42.", "Wild: very rare in the Deep Dark and Dripstone Caves."],
    },
}
LINES = {"dentistry": ["cavitot", "amalgum", "orthodread"]}

# --- the coal butterfly line (the CobbleEffort starter) --------------------------------------------------------------

COAL_TM = ["protect", "rest", "substitute", "facade", "sleeptalk", "snore", "endure", "flamecharge", "flamethrower",
           "fireblast", "willowisp", "sunnyday", "overheat", "heatwave", "bugbuzz", "uturn", "strugglebug", "pounce",
           "lunge", "terablast", "temperflare", "scaryface", "stringshot", "bugbite", "firefang", "solarbeam",
           "round", "swagger", "toxic", "dig"]
COAL_TM_COCOON = ["irondefense", "harden", "bodypress"]
COAL_TM_FINAL = ["xscissor", "tailwind", "airslash", "acrobatics", "gigaimpact", "hyperbeam", "rockblast", "flareblitz",
                 "skittersmack", "leechlife", "dualwingbeat", "hurricane"]
COAL_EGG = ["firstimpression", "stickyweb", "firespin", "morningsun", "infestation", "megahorn"]
COAL_EARLY = [(1, "tackle"), (1, "stringshot"), (4, "ember"), (8, "bugbite"), (12, "smokescreen"), (15, "flamecharge")]
STARTER = dict(male=0.875, egg_groups=["bug"], catch=45, friendship=50, abilities=["blaze", "h:skilllink"],
               ability_names="Blaze / Skill Link (hidden)")

SPECIES.update({
    "coalarva": {
        "dex": 3004, "name": "Coalarva", "line": "coal_butterfly", "types": ["fire", "bug"], **STARTER,
        "stats": stats(45, 55, 50, 49, 50, 60), "ev": evs(speed=1), "exp": 62,
        "height": 4, "weight": 120, "shoulder": True, "walk": 0.22,
        "moves": COAL_EARLY + [(19, "firefang"), (23, "strugglebug"), (27, "incinerate"), (31, "lunge"),
                               (36, "firespin"), (40, "flareblitz")],
        "tm": COAL_TM, "egg": COAL_EGG,
        "evolve": ("cinderoon", 16, ["harden"]),
        "drops": [("minecraft:coal", "1-2", None), ("minecraft:charcoal", "0-1", None), ("cobblemon:charcoal_stick", None, 5.0)],
        "entry": ("It lives in caves deep underground where coal seams run thick, and it eats nothing but coal. A "
                  "special organ in its abdomen turns the minerals it swallows into heat, which is why its tail end "
                  "always glows."),
        "spawns": [
            spawn("coalarva-coal", "ultra-rare", "5-15", 1.0,
                  dict(UNDERGROUND, biomes=["#cobblemon:is_overworld"], neededNearbyBlocks=["#minecraft:coal_ores"])),
        ],
        "how": ["The CobbleEffort starter: pick it at the starter screen (its own CobbleEffort page, after Cobblemon's "
                "regions).", "Wild: very rare underground next to coal ore.", "Evolves into Cinderoon at level 16."],
    },
    "cinderoon": {
        "dex": 3005, "name": "Cinderoon", "line": "coal_butterfly", "types": ["fire", "bug"], **STARTER,
        "stats": stats(60, 45, 95, 60, 85, 60), "ev": evs(defence=2), "exp": 142,
        "height": 10, "weight": 385, "shoulder": False, "walk": 0.12,
        "moves": [(1, "harden")] + COAL_EARLY + [(16, "harden"), (20, "incinerate"), (24, "irondefense"),
                                                (28, "firespin"), (32, "lunge"), (35, "burningbulwark")],
        "tm": COAL_TM + COAL_TM_COCOON, "egg": COAL_EGG,
        "evolve": ("gatterfly", 36, ["machinegunstinger"]),
        "drops": [("minecraft:coal", "1-3", None), ("minecraft:charcoal", "1-2", None), ("cobblemon:charcoal_stick", None, 10.0)],
        "entry": ("Once it has eaten enough coal, it wraps its soft body in a cocoon of cinders. The ash is thin enough "
                  "to see the Coalarva curled up inside, and it can burn some of it away to hurl a blast of fire at "
                  "anything that disturbs it."),
        "spawns": [],
        "how": ["Evolve Coalarva at level 16."],
    },
    "gatterfly": {
        "dex": 3006, "name": "Gatterfly", "line": "coal_butterfly", "types": ["fire", "bug"], **STARTER,
        "stats": stats(78, 115, 80, 104, 75, 82), "ev": evs(attack=3), "exp": 265,
        "height": 17, "weight": 1250, "shoulder": False, "walk": 0.3, "fly": True,
        "moves": [(1, "machinegunstinger"), (1, "harden")] + COAL_EARLY +
                 [(16, "harden"), (20, "incinerate"), (24, "irondefense"), (28, "firespin"), (32, "lunge"),
                  (36, "machinegunstinger"), (40, "flamethrower"), (44, "uturn"), (48, "heatwave"),
                  (52, "quiverdance"), (56, "flareblitz"), (62, "megahorn")],
        "tm": COAL_TM + COAL_TM_COCOON + COAL_TM_FINAL, "egg": COAL_EGG,
        "evolve": None,
        "drops": [("minecraft:coal", "2-4", None), ("minecraft:blaze_powder", "0-2", None),
                  ("cobblemon:charcoal_stick", None, 15.0)],
        "entry": ("Its arms have become guns that spray stingers so fast and so hot they glow, and its wings are made "
                  "of fire. Besides fighting with them, it melts stone with its flames to build its nest."),
        "spawns": [],
        "how": ["Evolve Cinderoon at level 36. Learns its own move, Machine Gun Stinger, when it evolves."],
    },
})
LINES["coal_butterfly"] = ["coalarva", "cinderoon", "gatterfly"]

# --- the mantis line ------------------------------------------------------------------------------------------------

MANTIS_TM = ["protect", "rest", "substitute", "facade", "sleeptalk", "snore", "endure", "swordsdance", "xscissor",
             "leafblade", "seedbomb", "bulletseed", "energyball", "gigadrain", "grassknot", "trailblaze", "bugbuzz",
             "uturn", "lunge", "pounce", "falseswipe", "focusenergy", "agility", "brickbreak", "aerialace", "nightslash",
             "knockoff", "terablast", "sunnyday", "leechlife", "skittersmack", "magicalleaf", "round", "toxic"]
MANTIS_TM_MAW = ["crunch", "poisonjab", "throatchop", "firstimpression", "solarblade", "leafstorm", "closecombat"]
MANTIS_TM_GHOST = ["shadowball", "shadowclaw", "phantomforce", "poltergeist", "hex", "willowisp", "focusblast",
                   "gigaimpact", "hyperbeam", "earthquake", "spite", "nightshade"]
MANTIS_EGG = ["hypnosis", "feint", "quickguard", "leechseed", "defog", "dynamicpunch"]
MANTIS_EARLY = [(1, "leer"), (1, "furycutter"), (4, "absorb"), (7, "quickattack"), (10, "razorleaf"),
                (13, "bugbite"), (16, "grasswhistle"), (19, "falseswipe")]
MANTIS = dict(male=0.5, egg_groups=["bug", "grass"], friendship=50, abilities=["blindsight", "h:sniper"],
              ability_names="Blindsight (its own: every move it uses hits) / Sniper (hidden)")

SPECIES.update({
    "prayling": {
        "dex": 3007, "name": "Prayling", "line": "mantis", "types": ["grass", "bug"], **MANTIS,
        "stats": stats(45, 60, 40, 35, 40, 55), "ev": evs(attack=1), "catch": 190, "exp": 55,
        "height": 4, "weight": 22, "shoulder": True, "walk": 0.25,
        "moves": MANTIS_EARLY + [(22, "megadrain"), (25, "xscissor"), (28, "slash"), (31, "leafblade"),
                                 (35, "swordsdance"), (40, "powerwhip"), (45, "megahorn")],
        "tm": MANTIS_TM, "egg": MANTIS_EGG,
        "evolve": ("mawntis", 22, ["crunch"]),
        "drops": [("minecraft:wheat_seeds", "0-2", None), ("minecraft:oak_leaves", "0-1", None),
                  ("cobblemon:miracle_seed", None, 2.5)],
        "entry": ("It is born without eyes, yet it never misses. It feels the faintest stir of air through its leafy "
                  "feelers and knows exactly where its prey is, then holds its little forelegs together and waits."),
        "spawns": [
            spawn("prayling-jungle", "common", "3-18", 8.0, {"canSeeSky": True, "biomes": ["#cobblemon:is_jungle"]}),
            spawn("prayling-flowers", "uncommon", "3-18", 5.0, {"canSeeSky": True, "biomes": ["minecraft:flower_forest", "minecraft:meadow"]}),
            spawn("prayling-forest", "uncommon", "3-18", 2.0, {"canSeeSky": True, "biomes": ["#cobblemon:is_forest"]}),
        ],
        "how": ["Wild: common in jungles, uncommon in flower forests, meadows and forests.", "Evolves into Mawntis at level 22."],
    },
    "mawntis": {
        "dex": 3008, "name": "Mawntis", "line": "mantis", "types": ["grass", "bug"], **MANTIS,
        "stats": stats(65, 95, 65, 45, 60, 80), "ev": evs(attack=2), "catch": 90, "exp": 147,
        "height": 11, "weight": 380, "shoulder": False, "walk": 0.32,
        "moves": [(1, "crunch")] + MANTIS_EARLY +
                 [(22, "crunch"), (25, "xscissor"), (29, "nightslash"), (33, "leafblade"), (37, "swordsdance"),
                  (41, "powerwhip"), (46, "megahorn"), (51, "firstimpression")],
        "tm": MANTIS_TM + MANTIS_TM_MAW, "egg": MANTIS_EGG,
        "evolve": ("mantasma", 40, ["poltergeist"], [{"variant": "time_range", "range": "night"}]),
        "drops": [("minecraft:wheat_seeds", "1-3", None), ("minecraft:bone", "0-1", None), ("cobblemon:miracle_seed", None, 5.0)],
        "entry": ("Its head has split into a maw full of fangs, and a second set of legs lets it run down prey in "
                  "the undergrowth. It still has no eyes, but its scythes find their mark every time."),
        "spawns": [spawn("mawntis-jungle", "rare", "22-38", 3.0, {"canSeeSky": True, "biomes": ["#cobblemon:is_jungle"]})],
        "how": ["Evolve Prayling at level 22.", "Wild: rare in jungles."],
    },
    "mantasma": {
        "dex": 3009, "name": "Mantasma", "line": "mantis", "types": ["grass", "ghost"], **MANTIS,
        "stats": stats(90, 130, 90, 70, 85, 75), "ev": evs(attack=3), "catch": 45, "exp": 270,
        "height": 35, "weight": 2100, "shoulder": False, "walk": 0.3,
        "moves": [(1, "poltergeist"), (1, "crunch")] + MANTIS_EARLY +
                 [(22, "crunch"), (25, "xscissor"), (29, "nightslash"), (33, "leafblade"), (37, "swordsdance"),
                  (40, "poltergeist"), (44, "shadowclaw"), (48, "powerwhip"), (52, "megahorn"), (56, "phantomforce"),
                  (60, "dynamicpunch"), (64, "hypnosis"), (70, "guillotine")],
        "tm": MANTIS_TM + MANTIS_TM_MAW + MANTIS_TM_GHOST, "egg": MANTIS_EGG,
        "evolve": None,
        "drops": [("minecraft:bone", "1-3", None), ("minecraft:phantom_membrane", "0-1", None),
                  ("cobblemon:spell_tag", None, 5.0), ("cobblemon:miracle_seed", None, 5.0)],
        "entry": ("A Mawntis that hunted on a moonless night and came back as something else. It towers over the "
                  "trees, its grin glows in the dark, and its ghostly scythes cut through anything without ever "
                  "missing. Even so, it still clasps its forelegs together the way it did as a Prayling."),
        "spawns": [spawn("mantasma-night", "ultra-rare", "40-60", 1.0,
                         {"canSeeSky": True, "timeRange": "night", "biomes": ["minecraft:dark_forest", "#cobblemon:is_jungle"]})],
        "how": ["Evolve Mawntis at level 40 or higher at night.", "Wild: very rare in dark forests and jungles at night."],
    },
})
LINES["mantis"] = ["prayling", "mawntis", "mantasma"]

# --- the mummy line (the CobbleEffort water starter) ----------------------------------------------------------------

MUMMY_TM = ["protect", "rest", "substitute", "facade", "sleeptalk", "snore", "endure", "waterpulse", "surf",
            "hydropump", "raindance", "scald", "chillingwater", "liquidation", "bugbuzz", "uturn", "strugglebug",
            "pounce", "lunge", "terablast", "stringshot", "bugbite", "icebeam", "blizzard", "icywind", "shadowball",
            "hex", "curse", "round", "toxic", "sandstorm", "brine"]
MUMMY_TM_COCOON = ["irondefense", "harden", "bodypress"]
MUMMY_TM_FINAL = ["xscissor", "swordsdance", "aquacutter", "leafblade", "nightslash", "aerialace", "agility",
                  "gigaimpact", "hyperbeam", "wavecrash", "leechlife", "focusenergy", "psychocut"]
MUMMY_EGG = ["destinybond", "aquaring", "stickyweb", "mirrorcoat", "haze", "infestation"]
MUMMY_EARLY = [(1, "tackle"), (1, "stringshot"), (4, "watergun"), (8, "bugbite"), (11, "curse"), (14, "bubblebeam")]
MUMMY = dict(male=0.875, egg_groups=["bug", "water_1"], catch=45, friendship=50, abilities=["pharaohscurse", "h:torrent"],
             ability_names="Pharaoh's Curse (its own: once per battle, survives a knockout at half health with +2 Attack "
                           "and Sp. Atk) / Torrent (hidden)")

SPECIES.update({
    "mumpillar": {
        "dex": 3010, "name": "Mumpillar", "line": "mummy", "types": ["water", "bug"], **MUMMY,
        "stats": stats(50, 52, 48, 52, 57, 50), "ev": evs(special_defence=1), "exp": 62,
        "height": 4, "weight": 95, "shoulder": True, "walk": 0.2,
        "moves": MUMMY_EARLY + [(18, "waterpulse"), (22, "strugglebug"), (26, "hex"), (30, "aquatail"),
                                (34, "lunge"), (38, "hydropump")],
        "tm": MUMMY_TM, "egg": MUMMY_EGG,
        "evolve": ("sarcoon", 16, ["harden"]),
        "drops": [("minecraft:string", "1-2", None), ("minecraft:paper", "0-1", None), ("cobblemon:mystic_water", None, 5.0)],
        "entry": ("It wraps itself in strips of silk soaked in river water and never takes them off. Old tales say "
                  "anyone who unwraps one is cursed, and that it cannot be finished off: struck down, it rises again "
                  "angrier than before."),
        "spawns": [
            spawn("mumpillar-oasis", "ultra-rare", "5-15", 1.0,
                  {"canSeeSky": True, "biomes": ["#cobblemon:is_desert"], "neededNearbyBlocks": ["minecraft:water"]}),
        ],
        "how": ["A CobbleEffort starter: pick it at the starter screen (the CobbleEffort page, with Coalarva).",
                "Wild: very rare in deserts next to water (an oasis).", "Evolves into Sarcoon at level 16."],
    },
    "sarcoon": {
        "dex": 3011, "name": "Sarcoon", "line": "mummy", "types": ["water", "bug"], **MUMMY,
        "stats": stats(65, 55, 100, 55, 90, 40), "ev": evs(defence=2), "exp": 142,
        "height": 10, "weight": 410, "shoulder": False, "walk": 0.1,
        "moves": [(1, "harden")] + MUMMY_EARLY + [(16, "harden"), (20, "aquaring"), (24, "irondefense"),
                                                 (28, "waterpulse"), (32, "hex"), (35, "lunge")],
        "tm": MUMMY_TM + MUMMY_TM_COCOON, "egg": MUMMY_EGG,
        "evolve": ("pharantis", 36, ["liquidation"]),
        "drops": [("minecraft:string", "1-3", None), ("minecraft:gold_nugget", "1-3", None), ("cobblemon:mystic_water", None, 10.0)],
        "entry": ("Its silk hardens into a coffin painted like a pharaoh's. It lies still for weeks, but anything "
                  "foolish enough to pry at the lid wakes the curse, and the case's eyes light up."),
        "spawns": [],
        "how": ["Evolve Mumpillar at level 16."],
    },
    "pharantis": {
        "dex": 3012, "name": "Pharantis", "line": "mummy", "types": ["water", "bug"], **MUMMY,
        "stats": stats(75, 110, 70, 100, 74, 105), "ev": evs(speed=3), "exp": 265,
        "height": 16, "weight": 620, "shoulder": False, "walk": 0.38,
        "moves": [(1, "liquidation"), (1, "harden")] + MUMMY_EARLY +
                 [(16, "harden"), (20, "aquaring"), (24, "irondefense"), (28, "waterpulse"), (32, "hex"),
                  (36, "liquidation"), (40, "aquacutter"), (44, "xscissor"), (48, "swordsdance"), (52, "uturn"),
                  (56, "wavecrash"), (62, "megahorn")],
        "tm": MUMMY_TM + MUMMY_TM_COCOON + MUMMY_TM_FINAL, "egg": MUMMY_EGG,
        "evolve": None,
        "drops": [("minecraft:gold_ingot", "0-2", None), ("minecraft:string", "1-3", None),
                  ("cobblemon:mystic_water", None, 15.0)],
        "entry": ("It rules the river valleys with a crook of gold at the end of each scythe, and moves so fast its "
                  "foes never see it strike. Those who think they have defeated it soon learn about the pharaoh's "
                  "curse."),
        "spawns": [],
        "how": ["Evolve Sarcoon at level 36. Learns Liquidation when it evolves."],
    },
})
LINES["mummy"] = ["mumpillar", "sarcoon", "pharantis"]

# --- route one: two bugs, two birds and a rodent ---------------------------------------------------------------------

BASIC_TM = ["protect", "rest", "substitute", "facade", "sleeptalk", "snore", "endure", "terablast", "round", "toxic"]
ROUTE = dict(friendship=70)
PLAINS = ["#cobblemon:is_plains", "#cobblemon:is_grassland"]


def route_spawn(sid, bucket, level, weight, biomes, **cond):
    return spawn(sid, bucket, level, weight, dict({"canSeeSky": True, "biomes": biomes}, **cond))


SPIDER_TM = BASIC_TM + ["bugbuzz", "uturn", "pounce", "lunge", "strugglebug", "stringshot", "bugbite", "energyball",
                        "gigadrain", "bulletseed", "seedbomb", "grassknot", "trailblaze", "sunnyday", "stickyweb",
                        "leechlife", "skittersmack", "infestation"]
SPIDER_EARLY = [(1, "tackle"), (1, "stringshot"), (5, "absorb"), (9, "bugbite"), (13, "leechseed"), (17, "bulletseed")]
KNIFE_TM = BASIC_TM + ["xscissor", "uturn", "bugbuzz", "aerialace", "steelwing", "ironhead", "flashcannon",
                       "swordsdance", "agility", "falseswipe", "knockoff", "nightslash", "psychocut", "smartstrike",
                       "pounce", "lunge", "bugbite", "strugglebug", "irondefense"]
KNIFE_TM_FLY = ["airslash", "aircutter", "tailwind", "acrobatics", "dualwingbeat", "steelbeam", "gigaimpact", "hyperbeam"]
CARD_TM = BASIC_TM + ["aerialace", "airslash", "acrobatics", "uturn", "dualwingbeat", "bravebird", "tailwind", "roost",
                      "defog", "fly", "steelwing", "dazzlinggleam", "drainingkiss", "playrough", "moonblast", "charm",
                      "mistyterrain", "swift"]
CARD_TM_HAWK = ["heatwave", "hurricane", "gigaimpact", "hyperbeam", "skyattack"]
DUCK_TM = BASIC_TM + ["surf", "waterpulse", "hydropump", "raindance", "scald", "chillingwater", "icebeam", "icywind",
                      "aerialace", "airslash", "acrobatics", "uturn", "fly", "roost", "defog", "tailwind", "bravebird",
                      "hypervoice", "bodyslam"]
DUCK_TM_GOOSE = ["liquidation", "wavecrash", "gigaimpact", "hyperbeam", "hurricane"]
RAT_TM = BASIC_TM + ["bulletseed", "seedbomb", "energyball", "gigadrain", "grassknot", "trailblaze", "solarbeam",
                     "sunnyday", "bodyslam", "crunch", "superfang", "dig", "thief", "uturn", "swagger", "irontail"]
RAT_TM_KING = ["gigaimpact", "hyperbeam", "leafstorm", "woodhammer"]

SPECIES.update({
    "pipider": {
        "dex": 3013, "name": "Pipider", "line": "route_one", "types": ["bug", "grass"], **ROUTE, "male": 0.5,
        "egg_groups": ["bug", "grass"], "abilities": ["shellarmor", "swarm", "h:seedsower"],
        "ability_names": "Shell Armor / Swarm / Seed Sower (hidden)",
        "stats": stats(40, 40, 50, 25, 35, 30), "ev": evs(defence=1), "catch": 255, "exp": 39,
        "height": 1, "weight": 2, "shoulder": True, "walk": 0.18,
        "moves": SPIDER_EARLY + [(21, "stickyweb"), (25, "megadrain")],
        "tm": SPIDER_TM, "egg": ["ragepowder", "worryseed", "synthesis", "firstimpression", "spiderweb"],
        "evolve": ("blanketula", 14, ["cottonguard"]),
        "drops": [("minecraft:wheat_seeds", "1-2", None), ("minecraft:string", "0-1", None)],
        "entry": ("One of the smallest Pokémon there is: it fits on a fingertip. It hides under a seed it found and "
                  "carries it everywhere like a shell, and when it is frightened it tucks its legs in and pretends to "
                  "be an ordinary seed."),
        "spawns": [route_spawn("pipider-plains", "common", "2-10", 9.0, PLAINS + ["#cobblemon:is_forest"])],
        "how": ["Wild: common in plains, grasslands and forests.", "Evolves into Blanketula at level 14."],
    },
    "blanketula": {
        "dex": 3014, "name": "Blanketula", "line": "route_one", "types": ["bug", "grass"], **ROUTE, "male": 0.5,
        "egg_groups": ["bug", "grass"], "abilities": ["shellarmor", "swarm", "h:seedsower"],
        "ability_names": "Shell Armor / Swarm / Seed Sower (hidden)",
        "stats": stats(65, 80, 75, 45, 70, 55), "ev": evs(defence=2), "catch": 120, "exp": 140,
        "height": 5, "weight": 85, "shoulder": False, "walk": 0.25,
        "moves": [(1, "cottonguard")] + SPIDER_EARLY + [(14, "cottonguard"), (20, "stickyweb"), (24, "megadrain"),
                                                     (28, "seedbomb"), (33, "lunge"), (38, "gigadrain"), (44, "leafblade")],
        "tm": SPIDER_TM + ["xscissor", "solarbeam", "poisonjab", "leafblade"],
        "egg": ["ragepowder", "worryseed", "synthesis", "firstimpression", "spiderweb"],
        "evolve": None,
        "drops": [("minecraft:string", "1-2", None), ("minecraft:oak_leaves", "0-1", None), ("cobblemon:miracle_seed", None, 2.5)],
        "entry": ("When it outgrows its seed it picks out a big leaf and never lets go of it again. It sleeps wrapped "
                  "up in it, hides under it when anything startles it, and grows very upset if the leaf is taken away."),
        "spawns": [route_spawn("blanketula-forest", "uncommon", "14-24", 3.0, ["#cobblemon:is_forest"])],
        "how": ["Evolve Pipider at level 14.", "Wild: uncommon in forests."],
    },
    "shivnymph": {
        "dex": 3015, "name": "Shivnymph", "line": "route_one", "types": ["bug", "steel"], **ROUTE, "male": 0.5,
        "egg_groups": ["bug"], "abilities": ["sharpness", "swarm", "h:speedboost"],
        "ability_names": "Sharpness / Swarm / Speed Boost (hidden)",
        "stats": stats(40, 50, 40, 20, 30, 45), "ev": evs(attack=1), "catch": 255, "exp": 39,
        "height": 3, "weight": 30, "shoulder": True, "walk": 0.22,
        "moves": [(1, "furycutter"), (1, "leer"), (4, "bugbite")],
        "tm": KNIFE_TM, "egg": ["quickguard", "feint", "defog", "pursuit"],
        "evolve": ("sheathalis", 7, ["harden"]),
        "drops": [("minecraft:iron_nugget", "1-2", None)],
        "entry": ("It hatches near water with a tiny blade already at the end of its tail. It keeps the edge sharp by "
                  "scraping it on river stones, and flicks it at anything that comes too close."),
        "spawns": [route_spawn("shivnymph-river", "common", "2-8", 8.0, ["#cobblemon:is_river", "#cobblemon:is_freshwater"] + PLAINS)],
        "how": ["Wild: common by rivers and in plains.", "Evolves into Sheathalis at level 7."],
    },
    "sheathalis": {
        "dex": 3016, "name": "Sheathalis", "line": "route_one", "types": ["bug", "steel"], **ROUTE, "male": 0.5,
        "egg_groups": ["bug"], "abilities": ["sharpness", "swarm", "h:speedboost"],
        "ability_names": "Sharpness / Swarm / Speed Boost (hidden)",
        "stats": stats(45, 35, 85, 25, 50, 25), "ev": evs(defence=2), "catch": 120, "exp": 72,
        "height": 6, "weight": 200, "shoulder": False, "walk": 0.08,
        "moves": [(1, "harden"), (1, "irondefense"), (1, "furycutter"), (1, "leer"), (4, "bugbite"), (7, "harden")],
        "tm": KNIFE_TM, "egg": ["quickguard", "feint", "defog", "pursuit"],
        "evolve": ("cutlassfly", 10, ["xscissor"]),
        "drops": [("minecraft:iron_nugget", "1-3", None), ("minecraft:stick", "1-2", None)],
        "entry": ("Its cocoon hardens into something like a block of wood with knife handles sticking out of it. The "
                  "blades inside are its new wings growing, and it peeks out of the front to keep watch."),
        "spawns": [route_spawn("sheathalis-river", "uncommon", "7-12", 3.0, ["#cobblemon:is_river"] + PLAINS)],
        "how": ["Evolve Shivnymph at level 7.", "Wild: uncommon by rivers and in plains."],
    },
    "cutlassfly": {
        "dex": 3017, "name": "Cutlassfly", "line": "route_one", "types": ["bug", "steel"], **ROUTE, "male": 0.5,
        "egg_groups": ["bug"], "abilities": ["sharpness", "swarm", "h:speedboost"],
        "ability_names": "Sharpness / Swarm / Speed Boost (hidden)",
        "stats": stats(70, 110, 80, 40, 60, 115), "ev": evs(attack=2, speed=1), "catch": 45, "exp": 178,
        "height": 16, "weight": 480, "shoulder": False, "walk": 0.35, "fly": True,
        "moves": [(1, "xscissor"), (1, "furycutter"), (1, "leer"), (1, "bugbite"), (1, "harden"), (10, "xscissor"),
                  (12, "metalclaw"), (15, "aerialace"), (18, "slash"), (22, "aircutter"), (26, "nightslash"),
                  (30, "swordsdance"), (34, "airslash"), (38, "agility"), (42, "smartstrike"), (46, "uturn"),
                  (52, "bugbuzz")],
        "tm": KNIFE_TM + KNIFE_TM_FLY, "egg": ["quickguard", "feint", "defog", "pursuit"],
        "evolve": None,
        "drops": [("minecraft:iron_ingot", "0-1", None), ("minecraft:iron_nugget", "2-4", None)],
        "entry": ("Its wings are blades sharp enough to slice falling leaves in two. It hovers perfectly still over "
                  "rivers, then darts away faster than the eye can follow, leaving cut reeds behind it."),
        "spawns": [route_spawn("cutlassfly-river", "rare", "15-30", 1.5, ["#cobblemon:is_river", "#cobblemon:is_swamp"])],
        "how": ["Evolve Sheathalis at level 10.", "Wild: rare by rivers and in swamps."],
    },
    "cardling": {
        "dex": 3018, "name": "Cardling", "line": "route_one", "types": ["fairy", "flying"], **ROUTE, "male": 0.5,
        "egg_groups": ["flying", "fairy"], "abilities": ["keeneye", "cutecharm", "h:pixilate"],
        "ability_names": "Keen Eye / Cute Charm / Pixilate (hidden)",
        "stats": stats(40, 40, 40, 45, 50, 60), "ev": evs(speed=1), "catch": 255, "exp": 50,
        "height": 3, "weight": 18, "shoulder": True, "walk": 0.25, "fly": True,
        "moves": [(1, "peck"), (1, "growl"), (4, "disarmingvoice"), (7, "quickattack"), (10, "fairywind"),
                  (13, "gust"), (16, "sweetkiss"), (19, "wingattack"), (24, "drainingkiss"), (28, "featherdance")],
        "tm": CARD_TM, "egg": ["mirrormove", "featherdance", "babydolleyes", "wish", "pursuit"],
        "evolve": ("rubraptor", 22, ["airslash"]),
        "drops": [("minecraft:feather", "1-2", None), ("minecraft:red_dye", "0-1", None)],
        "entry": ("It sings sweetly from the branches at dawn, and its song is said to bring good luck to anyone who "
                  "hears it first thing in the morning. It is tiny, round and fearless."),
        "spawns": [route_spawn("cardling-forest", "common", "2-12", 9.0, ["#cobblemon:is_forest"] + PLAINS)],
        "how": ["Wild: common in forests, plains and grasslands.", "Evolves into Rubraptor at level 22."],
    },
    "rubraptor": {
        "dex": 3019, "name": "Rubraptor", "line": "route_one", "types": ["fairy", "flying"], **ROUTE, "male": 0.5,
        "egg_groups": ["flying", "fairy"], "abilities": ["keeneye", "cutecharm", "h:pixilate"],
        "ability_names": "Keen Eye / Cute Charm / Pixilate (hidden)",
        "stats": stats(70, 80, 65, 85, 70, 95), "ev": evs(speed=2), "catch": 90, "exp": 170,
        "height": 11, "weight": 260, "shoulder": False, "walk": 0.3, "fly": True,
        "moves": [(1, "airslash"), (1, "peck"), (1, "growl"), (4, "disarmingvoice"), (7, "quickattack"),
                  (10, "fairywind"), (13, "gust"), (16, "sweetkiss"), (19, "wingattack"), (22, "airslash"),
                  (25, "dazzlinggleam"), (29, "agility"), (33, "roost"), (37, "playrough"), (42, "bravebird"),
                  (47, "moonblast"), (52, "hurricane")],
        "tm": CARD_TM + CARD_TM_HAWK, "egg": ["mirrormove", "featherdance", "babydolleyes", "wish", "pursuit"],
        "evolve": None,
        "drops": [("minecraft:feather", "2-3", None), ("minecraft:red_dye", "1-2", None)],
        "entry": ("A proud hawk that guards its territory from the treetops. Its red wings flash like a warning as it "
                  "dives, yet it is gentle with Pokémon smaller than itself and shares its catch with them."),
        "spawns": [route_spawn("rubraptor-forest", "rare", "22-35", 1.5, ["#cobblemon:is_forest", "#cobblemon:is_hills"])],
        "how": ["Evolve Cardling at level 22.", "Wild: rare in forests and hills."],
    },
    "squeakling": {
        "dex": 3020, "name": "Squeakling", "line": "route_one", "types": ["water", "flying"], **ROUTE, "male": 0.5,
        "egg_groups": ["water_1", "flying"], "abilities": ["waterveil", "owntempo", "h:unaware"],
        "ability_names": "Water Veil / Own Tempo / Unaware (hidden)",
        "stats": stats(45, 35, 45, 40, 45, 45), "ev": evs(hp=1), "catch": 255, "exp": 52,
        "height": 2, "weight": 15, "shoulder": True, "walk": 0.2, "swims": True,
        "moves": [(1, "tackle"), (1, "watergun"), (4, "growl"), (7, "wingattack"), (10, "aquajet"), (14, "featherdance"),
                  (18, "bubblebeam"), (22, "airslash"), (26, "aquaring")],
        "tm": DUCK_TM, "egg": ["bellydrum", "soak", "aquaring", "mirrorcoat", "brine"],
        "evolve": ("elastigoose", 25, ["uproar"]),
        "drops": [("minecraft:feather", "0-1", None), ("minecraft:slime_ball", "0-1", None)],
        "entry": ("It bobs along on rivers and ponds without a care, and squeaks whenever it is squeezed. Its body is "
                  "light and springy, so it never sinks, however rough the water."),
        "spawns": [spawn("squeakling-water", "common", "2-12", 9.0,
                         {"canSeeSky": True, "biomes": ["#cobblemon:is_river", "#cobblemon:is_freshwater", "#cobblemon:is_swamp"]},
                         position="surface")],
        "how": ["Wild: common floating on rivers, ponds and swamps.", "Evolves into Elastigoose at level 25."],
    },
    "elastigoose": {
        "dex": 3021, "name": "Elastigoose", "line": "route_one", "types": ["water", "flying"], **ROUTE, "male": 0.5,
        "egg_groups": ["water_1", "flying"], "abilities": ["waterveil", "owntempo", "h:unaware"],
        "ability_names": "Water Veil / Own Tempo / Unaware (hidden)",
        "stats": stats(80, 70, 70, 80, 70, 75), "ev": evs(hp=1, special_attack=1), "catch": 90, "exp": 165,
        "height": 15, "weight": 220, "shoulder": False, "walk": 0.3, "fly": True, "swims": True,
        "moves": [(1, "uproar"), (1, "tackle"), (1, "watergun"), (4, "growl"), (7, "wingattack"), (10, "aquajet"),
                  (14, "featherdance"), (18, "bubblebeam"), (22, "airslash"), (25, "uproar"), (29, "aquaring"),
                  (33, "hypervoice"), (38, "bravebird"), (44, "hydropump"), (50, "boomburst")],
        "tm": DUCK_TM + DUCK_TM_GOOSE, "egg": ["bellydrum", "soak", "aquaring", "mirrorcoat", "brine"],
        "evolve": None,
        "drops": [("minecraft:feather", "1-2", None), ("minecraft:slime_ball", "1-2", None)],
        "entry": ("Its neck stretches like rubber, letting it snatch food from the riverbed or honk right in a foe's "
                  "face from far away. Its honk is so loud it can be heard three valleys over."),
        "spawns": [spawn("elastigoose-water", "uncommon", "25-38", 3.0,
                         {"canSeeSky": True, "biomes": ["#cobblemon:is_river", "#cobblemon:is_freshwater", "#cobblemon:is_swamp"]},
                         position="surface")],
        "how": ["Evolve Squeakling at level 25.", "Wild: uncommon on rivers, ponds and swamps."],
    },
    "raddent": {
        "dex": 3022, "name": "Raddent", "line": "route_one", "types": ["grass", "normal"], **ROUTE, "male": 0.5,
        "egg_groups": ["field", "grass"], "abilities": ["runaway", "harvest", "h:guts"],
        "ability_names": "Run Away / Harvest / Guts (hidden)",
        "stats": stats(35, 56, 35, 25, 35, 72), "ev": evs(speed=1), "catch": 255, "exp": 51,
        "height": 3, "weight": 40, "shoulder": True, "walk": 0.32,
        "moves": [(1, "tackle"), (1, "tailwhip"), (4, "quickattack"), (7, "absorb"), (10, "bite"), (13, "bulletseed"),
                  (16, "hyperfang"), (19, "megadrain"), (23, "crunch"), (27, "seedbomb"), (31, "suckerpunch"),
                  (35, "superfang"), (40, "endeavor")],
        "tm": RAT_TM, "egg": ["finalgambit", "revenge", "switcheroo", "uproar", "leechseed"],
        "evolve": ("rattlebunch", 20, ["hornleech"]),
        "drops": [("minecraft:beetroot", "0-1", None), ("minecraft:beetroot_seeds", "1-2", None)],
        "entry": ("It plants itself in a vegetable patch and pretends to be a radish until the farmer goes home, then "
                  "nibbles everything in sight. Pull on its leaves and it squeaks and bolts."),
        "spawns": [route_spawn("raddent-plains", "common", "2-12", 10.0, PLAINS + ["#cobblemon:is_forest"]),
                   route_spawn("raddent-farms", "common", "2-12", 6.0, ["#cobblemon:is_overworld"],
                               structures=["#minecraft:village"])],
        "how": ["Wild: common in plains, grasslands, forests and villages.", "Evolves into Rattlebunch at level 20."],
    },
    "rattlebunch": {
        "dex": 3023, "name": "Rattlebunch", "line": "route_one", "types": ["grass", "normal"], **ROUTE, "male": 0.5,
        "egg_groups": ["field", "grass"], "abilities": ["runaway", "harvest", "h:guts"],
        "ability_names": "Run Away / Harvest / Guts (hidden)",
        "stats": stats(75, 88, 70, 50, 70, 97), "ev": evs(speed=2), "catch": 127, "exp": 145,
        "height": 8, "weight": 180, "shoulder": False, "walk": 0.35,
        "moves": [(1, "hornleech"), (1, "tackle"), (1, "tailwhip"), (4, "quickattack"), (7, "absorb"), (10, "bite"),
                  (13, "bulletseed"), (16, "hyperfang"), (19, "megadrain"), (20, "hornleech"), (24, "crunch"),
                  (28, "seedbomb"), (32, "suckerpunch"), (36, "superfang"), (41, "woodhammer"), (46, "endeavor")],
        "tm": RAT_TM + RAT_TM_KING, "egg": ["finalgambit", "revenge", "switcheroo", "uproar", "leechseed"],
        "evolve": None,
        "drops": [("minecraft:beetroot", "1-3", None), ("minecraft:string", "0-1", None)],
        "entry": ("Several Raddent whose leaves grew tangled together in the same patch, tied fast with a farmer's "
                  "twine. They argue constantly about which way to run, but when they agree, nothing can catch them."),
        "spawns": [route_spawn("rattlebunch-plains", "rare", "20-32", 1.5, PLAINS)],
        "how": ["Evolve Raddent at level 20.", "Wild: rare in plains and grasslands."],
    },
})
LINES["route_one"] = ["pipider", "blanketula", "shivnymph", "sheathalis", "cutlassfly", "cardling", "rubraptor",
                      "squeakling", "elastigoose", "raddent", "rattlebunch"]

# --- fossils: the tar line and the Prototaxites line (revived at Cobblemon's Restoration Tank; tools/newmons/fossils.py)

TAR_TM = BASIC_TM + ["rockslide", "rocktomb", "stoneedge", "stealthrock", "sandstorm", "ancientpower", "earthquake",
                     "bulldoze", "mudshot", "sludgebomb", "gunkshot", "bodyslam", "bodypress", "irondefense", "curse",
                     "painsplit", "spite", "rest"]
TAR_TM_FINAL = ["dragonclaw", "outrage", "crunch", "gigaimpact", "hyperbeam", "meteorbeam", "heavyslam", "dragontail",
                "headsmash"]
TAR_EGG = ["memento", "acidarmor", "stockpile", "swallow", "spitup", "curse"]
TAR_EARLY = [(1, "tackle"), (1, "harden"), (5, "mudslap"), (9, "rockthrow"), (13, "bonerush"), (17, "tarshot"),
             (21, "ancientpower"), (25, "headbutt"), (29, "rockslide"), (33, "sludgebomb"), (37, "bonemerang"),
             (41, "stoneedge")]
TAR = dict(male=0.875, egg_groups=["amorphous", "mineral"], friendship=50, abilities=["gooey", "stickyhold", "h:rockhead"],
           ability_names="Gooey / Sticky Hold / Rock Head (hidden)", labels=["fossil"])
SPIRE_TM = BASIC_TM + ["powergem", "meteorbeam", "sludgebomb", "venoshock", "earthpower", "gigadrain", "energyball",
                       "stealthrock", "toxicspikes", "irondefense", "rockslide", "stoneedge", "sandstorm", "trickroom",
                       "solarbeam", "grassknot", "bulldoze", "earthquake", "bodypress", "gyroball", "sludgewave",
                       "acidspray", "leechseed"]
SPIRE_TM_FINAL = ["gigaimpact", "hyperbeam", "solarblade"]
SPIRE_EGG = ["spore", "strengthsap", "ragepowder", "curse", "ingrain"]
SPIRE_EARLY = [(1, "tackle"), (1, "absorb"), (5, "rockthrow"), (9, "leechseed"), (13, "acid"), (17, "megadrain"),
               (21, "ancientpower"), (25, "venoshock"), (29, "gigadrain"), (33, "powergem")]
SPIRE = dict(male=0.5, egg_groups=["mineral", "grass"], friendship=50, abilities=["paleomycelium", "h:effectspore"],
             ability_names="Paleomycelium (its own: Grass moves get STAB; immune to Leech Seed, powder and spore moves) "
                           "/ Effect Spore (hidden)", labels=["fossil"])

SPECIES.update({
    "petroleodd": {
        "dex": 3024, "name": "Petroleodd", "line": "fossil", "types": ["rock"], **TAR,
        "stats": stats(70, 60, 80, 55, 65, 30), "ev": evs(defence=1), "catch": 45, "exp": 72,
        "height": 6, "weight": 410, "shoulder": False, "walk": 0.16,
        "moves": TAR_EARLY + [(48, "headsmash")], "tm": TAR_TM, "egg": TAR_EGG,
        "evolve": ("petroleossil", 45, ["dragonrush"], [{"variant": "held_item", "itemCondition": "cobblemon:kings_rock"}]),
        "consume": True,
        "drops": [("minecraft:coal", "1-2", None), ("minecraft:bone", "1-2", None), ("minecraft:black_dye", "0-1", None)],
        "entry": ("A pile of tar from the bottom of an ancient tar pit, brought back to life with the bones of old "
                  "Pokémon still inside it. It is sleepy and slow, and anything that touches it comes away stuck."),
        "spawns": [],
        "how": ["Revive a Bucket of Tar at a Fossil Analyzer (needs CobbleEffort: Kanto). Tar is a sticky black fluid "
                "that pools in tar lakes on the surface of badlands, deserts, savannas and swamps, underground, and in "
                "tar pits deep underground (around y -30): scoop it up with an empty bucket.",
                "Evolves into Petroleossil at level 45 while holding a King's Rock."],
    },
    "petroleossil": {
        "dex": 3025, "name": "Petroleossil", "line": "fossil", "types": ["rock", "dragon"], **TAR,
        "stats": stats(110, 115, 110, 75, 90, 40), "ev": evs(hp=1, attack=2), "catch": 45, "exp": 270,
        "height": 40, "weight": 4200, "shoulder": False, "walk": 0.22,
        "moves": [(1, "dragonrush")] + TAR_EARLY + [(45, "dragonrush"), (50, "crunch"), (55, "earthquake"),
                                                   (60, "headsmash"), (66, "gunkshot")],
        "tm": TAR_TM + TAR_TM_FINAL, "egg": TAR_EGG, "evolve": None,
        "drops": [("minecraft:coal_block", "0-1", None), ("minecraft:bone", "2-4", None), ("minecraft:bone_block", "0-1", None)],
        "entry": ("Holding a King's Rock, Petroleodd swallows tar and sludge until it becomes a mountain of it, with "
                  "the fossil skull of an ancient tyrant floating up through the middle. It roars through its jaws."),
        "spawns": [],
        "how": ["Evolve Petroleodd at level 45 while it holds a King's Rock (the King's Rock is used up)."],
    },
    "mycolith": {
        "dex": 3026, "name": "Mycolith", "line": "fossil", "types": ["rock", "poison"], **SPIRE,
        "stats": stats(80, 50, 90, 65, 60, 20), "ev": evs(defence=1), "catch": 45, "exp": 72,
        "height": 11, "weight": 839, "shoulder": False, "walk": 0.12,
        "moves": SPIRE_EARLY + [(34, "devoniandrift")], "tm": SPIRE_TM, "egg": SPIRE_EGG,
        "evolve": ("taxitower", 38, ["devoniandrift"]),
        "drops": [("minecraft:tuff", "1-2", None), ("minecraft:brown_mushroom", "0-2", None)],
        "entry": ("Revived from the Spire Fossil. Over 400 million years ago, fields of Mycolith dominated the barren "
                  "land before true trees ever took root. Researchers originally mistook its fossilized remains for "
                  "ancient timber."),
        "spawns": [],
        "how": ["Revive a Spire Fossil at a Restoration Tank. Spire Fossils are found by brushing the suspicious gravel "
                "round petrified spire stumps in forests and swamps.", "Evolves into Taxitower at level 38."],
    },
    "taxitower": {
        "dex": 3027, "name": "Taxitower", "line": "fossil", "types": ["rock", "poison"], **SPIRE,
        "stats": stats(115, 70, 125, 95, 85, 25), "ev": evs(defence=2, hp=1), "catch": 45, "exp": 265,
        "height": 80, "weight": 6441, "shoulder": False, "walk": 0.08,
        "moves": [(1, "devoniandrift")] + SPIRE_EARLY + [(38, "devoniandrift"), (42, "sludgebomb"), (46, "earthpower"),
                                                        (50, "strengthsap"), (55, "meteorbeam"), (60, "synthesis")],
        "tm": SPIRE_TM + SPIRE_TM_FINAL, "egg": SPIRE_EGG, "evolve": None,
        "drops": [("minecraft:tuff", "2-4", None), ("minecraft:brown_mushroom", "1-3", None), ("minecraft:glowstone_dust", "0-2", None)],
        "entry": ("Towering over ancient swamps, Taxitower absorbed nutrients from the surrounding soil through miles "
                  "of underground threads. When threatened, it releases blinding clouds of prehistoric spores that "
                  "haven't been breathed in eons."),
        "spawns": [],
        "how": ["Evolve Mycolith at level 38."],
    },
})
LINES["fossil"] = ["petroleodd", "petroleossil", "mycolith", "taxitower"]

# --- the jerboa mice: CobbleEffort's Pikachu-like mice (design by NyonTox, used with permission) ----------------------

JERB_TM = BASIC_TM + ["thunderbolt", "thunder", "thunderwave", "voltswitch", "wildcharge", "chargebeam", "electroball",
                      "eerieimpulse", "electricterrain", "psychic", "psyshock", "futuresight", "calmmind", "reflect",
                      "lightscreen", "trick", "trickroom", "psychicterrain", "shadowball", "irontail", "dig", "uturn",
                      "swift", "nastyplot", "encore", "charm", "thief", "zenheadbutt", "grassknot", "dazzlinggleam"]
JERB_TM_FINAL = ["gigaimpact", "hyperbeam", "expandingforce", "risingvoltage", "focusblast"]
JERB_EGG = ["wish", "fakeout", "encore", "charm", "tickle", "disarmingvoice"]
JERB_LEARN = [(1, "thundershock"), (1, "tailwhip"), (1, "confusion"), (4, "quickattack"), (7, "hypnosis"),
              (10, "nuzzle"), (13, "psybeam"), (16, "spark"), (19, "doublekick"), (22, "zenheadbutt"),
              (26, "discharge"), (30, "psychic"), (34, "thunderbolt"), (38, "agility"), (42, "calmmind"), (46, "thunder")]
JERB = dict(male=0.5, egg_groups=["field", "fairy"], friendship=70, abilities=["static", "synchronize", "h:levitate"],
            ability_names="Static / Synchronize / Levitate (hidden)", fly=True)

SPECIES.update({
    "jerbolt": {
        "dex": 3028, "name": "Jerbolt", "line": "jerboa", "types": ["electric", "psychic"], **JERB,
        "stats": stats(40, 45, 35, 60, 45, 85), "ev": evs(speed=2), "catch": 190, "exp": 112,
        "height": 3, "weight": 25, "shoulder": True, "walk": 0.35,
        "moves": JERB_LEARN, "tm": JERB_TM, "egg": JERB_EGG,
        "evolve": None, "evolve_stone": ("mesmerboa", "cobblemon:thunder_stone", ["psychicnoise"]),
        "drops": [("minecraft:glowstone_dust", "0-1", None), ("minecraft:sand", "0-1", None), ("cobblemon:thunder_stone", None, 1.0)],
        "entry": ("It floats over desert dunes at night with its tail curled round it in a ring. Anything that stares "
                  "at the turning ring for long falls into a daze, and Jerbolt hops off with its food."),
        "spawns": [
            route_spawn("jerbolt-desert", "uncommon", "5-25", 5.0, ["#cobblemon:is_desert"], timeRange="night"),
            route_spawn("jerbolt-badlands", "uncommon", "5-25", 3.0, ["#cobblemon:is_badlands", "#cobblemon:is_savanna"], timeRange="night"),
        ],
        "how": ["Wild: uncommon in deserts, badlands and savannas at night.", "Evolves into Mesmerboa when a Thunder Stone is used on it."],
    },
    "mesmerboa": {
        "dex": 3029, "name": "Mesmerboa", "line": "jerboa", "types": ["electric", "psychic"], **JERB,
        "stats": stats(60, 65, 55, 105, 85, 125), "ev": evs(speed=2, special_attack=1), "catch": 75, "exp": 218,
        "height": 7, "weight": 140, "shoulder": False, "walk": 0.4,
        "moves": [(1, "psychicnoise")] + JERB_LEARN + [(50, "psychicterrain"), (55, "risingvoltage"), (60, "expandingforce")],
        "tm": JERB_TM + JERB_TM_FINAL, "egg": JERB_EGG, "evolve": None,
        "drops": [("minecraft:glowstone_dust", "1-2", None), ("cobblemon:thunder_stone", None, 2.5)],
        "entry": ("Its tail is so long it never touches the ground: it hangs round Mesmerboa in a great ring that "
                  "crackles with electricity. Spun fast, the ring can put a whole herd of Pokémon to sleep at once."),
        "spawns": [route_spawn("mesmerboa-desert", "rare", "25-40", 1.5, ["#cobblemon:is_desert"], timeRange="night")],
        "how": ["Use a Thunder Stone on Jerbolt. It learns Psychic Noise when it evolves.",
                "Wild: rare in deserts at night."],
    },
})
LINES["jerboa"] = ["jerbolt", "mesmerboa"]

# --- the land sharks: CobbleEffort's pseudo-legendary ------------------------------------------------------------------

SHARK_TM = BASIC_TM + ["flamethrower", "fireblast", "firefang", "firepunch", "flamecharge", "willowisp", "sunnyday",
                       "overheat", "heatwave", "temperflare", "ironhead", "irondefense", "flashcannon", "heavyslam",
                       "metalclaw", "earthquake", "dig", "rockslide", "stoneedge", "crunch", "psychicfangs",
                       "thunderfang", "dragonclaw", "swordsdance", "bulkup", "bodypress", "bodyslam", "stealthrock",
                       "sandstorm", "rocktomb", "bulldoze", "scaryface", "thief"]
SHARK_TM_BIG = ["outrage", "closecombat", "brickbreak", "dragontail", "focusblast", "poweruppunch", "thunderpunch"]
SHARK_TM_FINAL = ["gigaimpact", "hyperbeam", "steelbeam", "flareblitz", "meteorbeam"]
SHARK_EGG = ["aquajet", "scaleshot", "bellydrum", "doubleedge", "outrage", "dragontail"]
SHARK_LEARN = [(1, "tackle"), (1, "leer"), (4, "ember"), (8, "bite"), (12, "metalclaw"), (16, "firefang"),
               (20, "irondefense"), (24, "flamewheel"), (28, "crunch"), (32, "ironhead"), (36, "firelash")]
SHARK = dict(male=0.5, egg_groups=["monster", "dragon"], friendship=50, catch=45, growth="slow",
             abilities=["roughskin", "flashfire", "h:toughclaws"],
             ability_names="Rough Skin / Flash Fire / Tough Claws (hidden)", labels=["pseudo_legendary"])

SPECIES.update({
    "sharkindle": {
        "dex": 3030, "name": "Sharkindle", "line": "landshark", "types": ["steel", "fire"], **SHARK,
        "stats": stats(55, 70, 55, 40, 45, 35), "ev": evs(attack=1), "exp": 60,
        "height": 7, "weight": 300, "shoulder": False, "walk": 0.3,
        "moves": SHARK_LEARN + [(40, "flareblitz")], "tm": SHARK_TM, "egg": SHARK_EGG,
        "evolve": ("forgnash", 40, ["crushclaw"]),
        "drops": [("minecraft:iron_nugget", "1-3", None), ("minecraft:blaze_powder", "0-1", None)],
        "entry": ("It swims through the ground near lava as easily as a shark through water, its orange fins glowing "
                  "where they cut through the hot rock. Its bite can dent iron."),
        "spawns": [route_spawn("sharkindle-volcanic", "ultra-rare", "15-30", 1.0, ["#cobblemon:is_volcanic", "#cobblemon:is_badlands"]),
                   spawn("sharkindle-lava", "ultra-rare", "15-30", 1.0,
                         dict(UNDERGROUND, biomes=["#cobblemon:is_overworld"], neededNearbyBlocks=["minecraft:lava"]))],
        "how": ["Wild: very rare in volcanic biomes and badlands, and underground near lava.",
                "Evolves into Forgnash at level 40."],
    },
    "forgnash": {
        "dex": 3031, "name": "Forgnash", "line": "landshark", "types": ["steel", "fire"], **SHARK,
        "stats": stats(70, 100, 80, 55, 60, 55), "ev": evs(attack=2), "exp": 144,
        "height": 14, "weight": 1200, "shoulder": False, "walk": 0.3,
        "moves": [(1, "crushclaw")] + SHARK_LEARN + [(40, "crushclaw"), (44, "firepunch"), (48, "ironhead"),
                                                    (52, "flareblitz"), (56, "swordsdance")],
        "tm": SHARK_TM + SHARK_TM_BIG, "egg": SHARK_EGG,
        "evolve": ("magmalodon", 60, ["heatcrash"]),
        "drops": [("minecraft:iron_ingot", "0-1", None), ("minecraft:blaze_powder", "1-2", None)],
        "entry": ("Once it stands on two legs, the fire inside it bursts out through its back. It hammers metal ore "
                  "with its claws to sharpen them, and the sparks fly like a forge."),
        "spawns": [route_spawn("forgnash-volcanic", "ultra-rare", "40-55", 0.5, ["#cobblemon:is_volcanic"])],
        "how": ["Evolve Sharkindle at level 40.", "Wild: extremely rare in volcanic biomes."],
    },
    "magmalodon": {
        "dex": 3032, "name": "Magmalodon", "line": "landshark", "types": ["steel", "fire"], **SHARK,
        "stats": stats(108, 135, 105, 80, 85, 87), "ev": evs(attack=3), "exp": 300,
        "height": 24, "weight": 3500, "shoulder": False, "walk": 0.3,
        "moves": [(1, "heatcrash"), (1, "crushclaw")] + SHARK_LEARN +
                 [(40, "crushclaw"), (44, "firepunch"), (48, "ironhead"), (52, "flareblitz"), (56, "swordsdance"),
                  (60, "heatcrash"), (65, "heavyslam"), (70, "shiftgear"), (76, "overheat")],
        "tm": SHARK_TM + SHARK_TM_BIG + SHARK_TM_FINAL, "egg": SHARK_EGG, "evolve": None,
        "drops": [("minecraft:iron_ingot", "1-3", None), ("minecraft:magma_cream", "1-2", None)],
        "entry": ("Its body burns hotter than a smelter, and the smoke pouring off its head hangs down its back like "
                  "dreadlocks. A single bite from its huge jaws can tear through a steel girder."),
        "spawns": [],
        "how": ["Evolve Forgnash at level 60."],
    },
})
LINES["landshark"] = ["sharkindle", "forgnash", "magmalodon"]

# --- Jormbuoy and Jorminous (from the Zorneo x Norden region fakemon series, used with the creators' permission) -----

JORM_TM = BASIC_TM + ["surf", "waterfall", "waterpulse", "hydropump", "raindance", "scald", "chillingwater", "icebeam",
                      "icywind", "blizzard", "liquidation", "dive", "whirlpool", "bodyslam", "irontail", "crunch",
                      "ironhead", "irondefense", "flipturn"]
JORM_TM_FINAL = ["shadowball", "hex", "phantomforce", "shadowclaw", "willowisp", "nightshade", "curse", "painsplit",
                 "dragonpulse", "outrage", "hurricane", "gigaimpact", "hyperbeam"]
JORM_EGG = ["dragontail", "aquaring", "mist", "haze", "octazooka"]
JORM_LEARN = [(1, "tackle"), (1, "watergun"), (4, "withdraw"), (8, "aquajet"), (12, "bite"), (16, "waterpulse"),
              (20, "wrap"), (24, "aquaring"), (28, "brine"), (32, "crunch"), (36, "aquatail"), (40, "hydropump")]
JORM = dict(male=0.5, egg_groups=["water_2", "dragon"], friendship=50, abilities=["swiftswim", "shellarmor", "h:cursedbody"],
            ability_names="Swift Swim / Shell Armor / Cursed Body (hidden)", aquatic=True)

SPECIES.update({
    "jormbuoy": {
        "dex": 3033, "name": "Jormbuoy", "line": "jorm", "types": ["water"], **JORM,
        "stats": stats(60, 50, 65, 60, 60, 45), "ev": evs(defence=1), "catch": 120, "exp": 66,
        "height": 7, "weight": 220, "shoulder": False, "walk": 0.2,
        "moves": JORM_LEARN, "tm": JORM_TM, "egg": JORM_EGG,
        "evolve": None, "evolve_stone": ("jorminous", "cobblemon:dusk_stone", ["hex"], [{"variant": "level", "minLevel": 45}]),
        "drops": [("minecraft:oak_planks", "0-2", None), ("minecraft:string", "0-1", None)],
        "entry": ("It bobs along on cold seas under a hull of old ship's timbers, shields lined up along its sides. "
                  "Sailors used to tie their boats to it, mistaking it for a buoy, until it swam away with them."),
        "spawns": [spawn("jormbuoy-ocean", "uncommon", "10-35", 4.0,
                         {"canSeeSky": True, "biomes": ["#cobblemon:is_cold_ocean", "#cobblemon:is_ocean"]}, position="surface")],
        "how": ["Wild: uncommon floating on oceans, especially cold ones.",
                "Evolves into Jorminous when a Dusk Stone is used on it at level 45 or higher."],
    },
    "jorminous": {
        "dex": 3034, "name": "Jorminous", "line": "jorm", "types": ["water", "ghost"], **JORM,
        "stats": stats(95, 90, 95, 100, 90, 70), "ev": evs(special_attack=2, hp=1), "catch": 45, "exp": 245,
        "height": 70, "weight": 3000, "shoulder": False, "walk": 0.3,
        "moves": [(1, "hex")] + JORM_LEARN + [(45, "hex"), (48, "shadowball"), (52, "dragonpulse"), (56, "phantomforce"),
                                             (62, "wavecrash")],
        "tm": JORM_TM + JORM_TM_FINAL, "egg": JORM_EGG, "evolve": None,
        "drops": [("minecraft:oak_planks", "1-3", None), ("minecraft:phantom_membrane", "0-1", None)],
        "entry": ("The ghost of a sunken raiding ship that has become a great sea serpent. When it rises out of the fog "
                  "with its shields gleaming and its oars beating, whole fleets turn back to shore."),
        "spawns": [spawn("jorminous-deep", "ultra-rare", "45-60", 1.0,
                         {"canSeeSky": True, "timeRange": "night", "biomes": ["#cobblemon:is_deep_ocean"]}, position="surface")],
        "how": ["Use a Dusk Stone on Jormbuoy at level 45 or higher. It learns Hex when it evolves.",
                "Wild: very rare on deep oceans at night."],
    },
})
LINES["jorm"] = ["jormbuoy", "jorminous"]

# --- Type: Error: an evil, bipedal Type: Null built for attack and speed, with the "Error" typing ----------------------

ERROR_TM = BASIC_TM + ["gigaimpact", "hyperbeam", "swordsdance", "bulkup", "agility", "uturn", "knockoff", "crunch",
                       "ironhead", "xscissor", "closecombat", "brickbreak", "shadowclaw", "nightslash", "aerialace",
                       "rockslide", "earthquake", "irontail", "thief", "taunt", "snarl", "scaryface", "bodyslam",
                       "doubleedge", "takedown", "facade", "lashout", "throatchop"]

SPECIES.update({
    "typeerror": {
        "dex": 3035, "name": "Type: Error", "line": "error", "types": ["normal"],
        "male": -1, "egg_groups": ["undiscovered"], "friendship": 0, "catch": 3, "labels": ["legendary"],
        "abilities": ["systemerror", "h:systemerror"],
        "ability_names": "System Error (its own: makes it Error type in battle)",
        "stats": stats(80, 130, 60, 90, 60, 114), "ev": evs(attack=2, speed=1), "exp": 218,
        "height": 19, "weight": 1205, "shoulder": False, "walk": 0.42, "growth": "slow",
        "moves": [(1, "tackle"), (1, "leer"), (1, "scaryface"), (5, "quickattack"), (10, "pursuit"), (15, "slash"),
                  (20, "crushclaw"), (25, "nightslash"), (30, "ironhead"), (35, "xscissor"), (40, "doubleedge"),
                  (45, "swordsdance"), (50, "extremespeed"), (55, "closecombat"), (60, "gigaimpact")],
        "tm": ERROR_TM, "egg": [], "evolve": None,
        "drops": [("minecraft:iron_ingot", "1-2", None), ("minecraft:redstone", "1-3", None)],
        "entry": ("A failed experiment built to be faster and deadlier than any other. The mask clamped over its head "
                  "keeps its corrupted power in check. Its type cannot be read: every attack hits it the same, except "
                  "the most ordinary ones."),
        "spawns": [spawn("typeerror-deepdark", "ultra-rare", "50-60", 0.5, dict(UNDERGROUND, biomes=["#cobblemon:is_deep_dark"]))],
        "how": ["Wild: extremely rare in the Deep Dark (level 50-60). Genderless; it cannot breed."],
    },
})
LINES["error"] = ["typeerror"]

# --- Tanhyll: a two-legged anteater (the user's idea and concept art; the art's own name) -----------------------------

TANHYLL_TM = BASIC_TM + ["bodyslam", "bulkup", "brickbreak", "closecombat", "drainpunch", "dig", "earthquake",
                         "rockslide", "shadowclaw", "ironhead", "knockoff", "gigaimpact", "hyperbeam", "swordsdance",
                         "firepunch", "thunderpunch", "icepunch", "poweruppunch", "lowkick", "rocktomb", "bulldoze",
                         "taunt", "thief", "uturn", "facade", "aerialace", "irontail", "focusblast", "superpower"]

SPECIES.update({
    "tanhyll": {
        "dex": 3036, "name": "Tanhyll", "line": "tanhyll", "types": ["normal", "fighting"],
        "male": 0.5, "egg_groups": ["field"], "friendship": 50, "catch": 75,
        "abilities": ["insectivore", "h:scrappy"],
        "ability_names": "Insectivore (its own: its attacks are 4x super effective on Bug types) / Scrappy (hidden)",
        "stats": stats(90, 115, 75, 55, 70, 85), "ev": evs(attack=2), "exp": 172,
        "height": 16, "weight": 700, "shoulder": False, "walk": 0.3,
        "moves": [(1, "scratch"), (1, "leer"), (5, "lick"), (9, "furyswipes"), (13, "rapidspin"), (17, "lowsweep"),
                  (21, "slash"), (25, "crushclaw"), (29, "brickbreak"), (33, "focusenergy"), (37, "hammerarm"),
                  (41, "slackoff"), (46, "closecombat"), (52, "superpower")],
        "tm": TANHYLL_TM, "egg": ["curse", "counter", "feint", "doublekick", "suckerpunch"], "evolve": None,
        "drops": [("minecraft:white_wool", "0-1", None), ("cobblemon:black_belt", None, 2.5)],
        "entry": ("It stands up on its hind legs to tear open Bug Pokémon nests with its huge claws, then slurps up "
                  "everything inside with its long hooked tongue. Bug Pokémon flee at its very scent."),
        "spawns": [route_spawn("tanhyll-savanna", "uncommon", "20-40", 3.0, ["#cobblemon:is_savanna", "#cobblemon:is_jungle"]),
                   route_spawn("tanhyll-forest", "rare", "20-40", 1.5, ["#cobblemon:is_forest", "#cobblemon:is_badlands"])],
        "how": ["Wild: uncommon in savannas and jungles, rare in forests and badlands."],
    },
})
LINES["tanhyll"] = ["tanhyll"]

# --- the kickboxing apes: skull and tiki looks -------------------------------------------------------------------------

TIKI_TM = BASIC_TM + ["bodyslam", "bulkup", "brickbreak", "closecombat", "drainpunch", "dig", "rockslide", "knockoff",
                      "firepunch", "thunderpunch", "icepunch", "poweruppunch", "lowkick", "lowsweep", "rocktomb",
                      "bulldoze", "taunt", "thief", "uturn", "facade", "aerialace", "acrobatics", "trailblaze",
                      "reversal", "coaching", "focusblast", "superpower", "scaryface"]
TIKI_TM_BIG = ["earthquake", "gigaimpact", "hyperbeam", "irontail", "stoneedge"]
TIKI_LEARN = [(1, "tackle"), (1, "leer"), (4, "rocksmash"), (8, "doublekick"), (12, "machpunch"), (16, "lowkick"),
              (20, "feint"), (24, "jumpkick"), (28, "megakick"), (32, "bulkup")]
TIKI = dict(male=0.75, egg_groups=["field", "human_like"], friendship=50, abilities=["ironfist", "reckless", "h:scrappy"],
            ability_names="Iron Fist / Reckless / Scrappy (hidden)")

SPECIES.update({
    "tikimp": {
        "dex": 3037, "name": "Tikimp", "line": "tiki", "types": ["normal", "fighting"], **TIKI,
        "stats": stats(55, 75, 45, 35, 45, 70), "ev": evs(attack=1), "catch": 150, "exp": 64,
        "height": 6, "weight": 160, "shoulder": True, "walk": 0.35,
        "moves": TIKI_LEARN, "tm": TIKI_TM, "egg": ["counter", "fakeout", "vacuumwave", "encore", "tripleaxel"],
        "evolve": ("tikilla", 32, ["highjumpkick"]),
        "drops": [("minecraft:bone", "0-1", None), ("minecraft:bamboo", "0-2", None)],
        "entry": ("It paints its face like a skull to scare off bigger Pokémon, then kickboxes anything that isn't "
                  "scared. It practises its kicks on bamboo all day long and never seems to tire."),
        "spawns": [route_spawn("tikimp-jungle", "uncommon", "10-28", 4.0, ["#cobblemon:is_jungle", "#cobblemon:is_bamboo"]),
                   route_spawn("tikimp-island", "uncommon", "10-28", 3.0, ["#cobblemon:is_tropical_island", "#cobblemon:is_beach"])],
        "how": ["Wild: uncommon in jungles, bamboo jungles, beaches and tropical islands.", "Evolves into Tikilla at level 32."],
    },
    "tikilla": {
        "dex": 3038, "name": "Tikilla", "line": "tiki", "types": ["normal", "fighting"], **TIKI,
        "stats": stats(85, 125, 80, 50, 70, 95), "ev": evs(attack=2), "catch": 60, "exp": 175,
        "height": 20, "weight": 1450, "shoulder": False, "walk": 0.32,
        "moves": [(1, "highjumpkick")] + TIKI_LEARN + [(32, "highjumpkick"), (36, "tropkick"), (40, "megapunch"),
                                                      (44, "closecombat"), (50, "hammerarm"), (56, "gigaimpact")],
        "tm": TIKI_TM + TIKI_TM_BIG, "egg": ["counter", "fakeout", "vacuumwave", "encore", "tripleaxel"], "evolve": None,
        "drops": [("minecraft:bone", "1-2", None), ("minecraft:bamboo", "1-3", None)],
        "entry": ("Its fists have grown as big as tiki masks, and it carves faces into them to look fiercer. It leads "
                  "its troop with thundering kicks and shakes its great white mane to warn rivals away."),
        "spawns": [route_spawn("tikilla-jungle", "rare", "32-50", 1.5, ["#cobblemon:is_jungle", "#cobblemon:is_tropical_island"])],
        "how": ["Evolve Tikimp at level 32. It learns High Jump Kick when it evolves.", "Wild: rare in jungles and on tropical islands."],
    },
})
LINES["tiki"] = ["tikimp", "tikilla"]

# --- the sensing rodents: eyes always closed, they feel their way with long whiskers ------------------------------------

SENSE_TM = BASIC_TM + ["swift", "dig", "thief", "uturn", "takedown", "bodyslam", "doubleedge", "crunch", "superfang",
                       "endeavor", "charm", "faketears", "thunderwave", "shadowball", "irontail", "zenheadbutt",
                       "grassknot", "trailblaze", "thunderbolt", "icebeam", "hypervoice", "suckerpunch", "playrough"]
SENSE_TM_BIG = ["gigaimpact", "hyperbeam", "psychicfangs", "thunderfang", "icefang", "firefang"]
SENSE_LEARN = [(1, "tackle"), (1, "tailwhip"), (3, "foresight"), (6, "quickattack"), (9, "bite"), (12, "detect"),
               (15, "focusenergy"), (18, "hyperfang"), (21, "mindreader")]
SENSE = dict(male=0.5, egg_groups=["field"], friendship=70, abilities=["frisk", "anticipation", "h:hustle"],
             ability_names="Frisk / Anticipation / Hustle (hidden)", egg=["counter", "reversal", "finalgambit", "screech",
                                                                         "lastresort", "uproar"])

SPECIES.update({
    "mousense": {
        "dex": 3039, "name": "Mousense", "line": "sense", "types": ["normal"], **SENSE,
        "stats": stats(40, 50, 35, 35, 40, 75), "ev": evs(speed=1), "catch": 255, "exp": 51,
        "height": 3, "weight": 25, "shoulder": True, "walk": 0.4,
        "moves": SENSE_LEARN + [(24, "crunch"), (27, "superfang"), (31, "endeavor"), (35, "doubleedge")],
        "tm": SENSE_TM, "evolve": ("sensarat", 22, ["suckerpunch"]),
        "drops": [("minecraft:string", "0-1", None), ("minecraft:wheat_seeds", "0-2", None)],
        "entry": ("Its eyes stay shut from the day it hatches. It feels its way about with its long whiskers, which can "
                  "pick up the flutter of a moth's wings across a meadow, so sneaking up on it is near impossible."),
        "spawns": [route_spawn("mousense-plains", "common", "2-22", 7.0, ["#cobblemon:is_plains", "#cobblemon:is_grassland"]),
                   route_spawn("mousense-forest", "common", "2-22", 5.0, ["#cobblemon:is_forest", "#cobblemon:is_hills"])],
        "how": ["Wild: common in plains, grasslands, forests and hills.", "Evolves into Sensarat at level 22."],
    },
    "sensarat": {
        "dex": 3040, "name": "Sensarat", "line": "sense", "types": ["normal"], **SENSE,
        "stats": stats(70, 85, 65, 50, 70, 105), "ev": evs(speed=2), "catch": 127, "exp": 145,
        "height": 6, "weight": 140, "shoulder": False, "walk": 0.38,
        "moves": [(1, "suckerpunch")] + SENSE_LEARN + [(22, "suckerpunch"), (26, "crunch"), (31, "superfang"),
                                                      (36, "endeavor"), (41, "doubleedge"), (47, "lastresort")],
        "tm": SENSE_TM + SENSE_TM_BIG, "evolve": None,
        "drops": [("minecraft:string", "1-2", None), ("minecraft:wheat_seeds", "0-3", None), ("cobblemon:silk_scarf", None, 2.5)],
        "entry": ("It sweeps its long whiskers through the dark like feelers and senses an attack before it comes, "
                  "striking first. It never opens its eyes; those who have seen them say they are as bright as stars."),
        "spawns": [route_spawn("sensarat-plains", "uncommon", "22-40", 2.5, ["#cobblemon:is_plains", "#cobblemon:is_forest"])],
        "how": ["Evolve Mousense at level 22. It learns Sucker Punch when it evolves.", "Wild: uncommon in plains and forests."],
    },
})
LINES["sense"] = ["mousense", "sensarat"]

# --- the crown moose ----------------------------------------------------------------------------------------------------

MOOSE_TM = BASIC_TM + ["bodyslam", "doubleedge", "takedown", "earthquake", "bulldoze", "stompingtantrum",
                       "highhorsepower", "rockslide", "stoneedge", "rocktomb", "ironhead", "wildcharge", "zenheadbutt",
                       "bulkup", "swordsdance", "smartstrike", "megahorn", "scaryface", "endeavor", "trailblaze",
                       "surf", "icywind", "hypervoice", "gigaimpact", "hyperbeam", "reversal", "outrage"]

SPECIES.update({
    "gigantler": {
        "dex": 3041, "name": "Gigantler", "line": "gigantler", "types": ["normal"],
        "male": 0.5, "egg_groups": ["field"], "friendship": 50, "catch": 45,
        "abilities": ["intimidate", "sapsipper", "h:sheerforce"],
        "ability_names": "Intimidate / Sap Sipper / Sheer Force (hidden)",
        "stats": stats(105, 120, 100, 50, 80, 70), "ev": evs(hp=1, attack=2), "exp": 186,
        "height": 24, "weight": 6200, "shoulder": False, "walk": 0.3,
        "moves": [(1, "tackle"), (1, "leer"), (5, "hornattack"), (10, "stomp"), (15, "headbutt"), (20, "takedown"),
                  (25, "hornleech"), (30, "bulkup"), (35, "zenheadbutt"), (40, "thrash"), (45, "headcharge"),
                  (50, "megahorn"), (56, "highhorsepower"), (62, "gigaimpact")],
        "tm": MOOSE_TM, "egg": ["doublekick", "curse", "roar", "bodypress", "workup", "rest"], "evolve": None,
        "drops": [("minecraft:leather", "1-3", None), ("minecraft:bone", "0-2", None), ("cobblemon:hard_stone", None, 5.0)],
        "entry": ("The antlers on its head grow back bigger every year, and an old bull's three crowns can span wider "
                  "than a cabin. Packs of predators turn back the moment it lowers its head, and travellers in the "
                  "northern woods take a glimpse of one as a sign of good fortune."),
        "spawns": [route_spawn("gigantler-taiga", "rare", "30-55", 2.0, ["#cobblemon:is_taiga", "#cobblemon:is_snowy_forest"]),
                   route_spawn("gigantler-swamp", "rare", "30-55", 1.0, ["#cobblemon:is_swamp", "#cobblemon:is_tundra"])],
        "how": ["Wild: rare in taigas and snowy forests, rarer in swamps and tundra."],
    },
})
LINES["gigantler"] = ["gigantler"]

# --- the hive of the fallen ---------------------------------------------------------------------------------------------

HIVE_TM = BASIC_TM + ["xscissor", "uturn", "bugbuzz", "leechlife", "lunge", "pounce", "skittersmack", "infestation",
                      "strugglebug", "shadowclaw", "shadowball", "phantomforce", "poltergeist", "hex", "willowisp",
                      "spite", "curse", "nightshade", "painsplit", "trickroom", "swordsdance", "knockoff", "nightslash",
                      "sludgebomb", "poisonjab", "gigadrain", "energyball", "seedbomb", "stoneedge", "ironhead",
                      "megahorn", "darkpulse", "scaryface", "gigaimpact", "hyperbeam", "ragepowder", "taunt",
                      "brickbreak", "agility", "smartstrike"]

SPECIES.update({
    "assoulsect": {
        "dex": 3042, "name": "Assoulsect", "line": "assoulsect", "types": ["bug", "ghost"],
        "male": -1, "egg_groups": ["undiscovered"], "friendship": 0, "catch": 25,
        "abilities": ["hivemind", "h:effectspore"],
        "ability_names": "Hive Mind (its own: a Bug-type foe's moves never harm it and strike the foe's side "
                         "instead) / Effect Spore (hidden)",
        "stats": stats(90, 125, 95, 85, 95, 70), "ev": evs(attack=2, hp=1), "exp": 270,
        "height": 22, "weight": 1666, "shoulder": False, "walk": 0.3,
        "moves": [(1, "astonish"), (1, "infestation"), (1, "strugglebug"), (6, "bugbite"), (11, "shadowsneak"),
                  (16, "stunspore"), (21, "leechlife"), (26, "hex"), (31, "xscissor"), (36, "shadowclaw"),
                  (41, "ragepowder"), (46, "phantomforce"), (51, "megahorn"), (56, "poltergeist"), (62, "memento")],
        "tm": HIVE_TM, "egg": [], "evolve": None,
        "drops": [("minecraft:spider_eye", "1-3", None), ("minecraft:brown_mushroom", "1-2", None),
                  ("minecraft:red_mushroom", "0-2", None), ("cobblemon:silver_powder", None, 10.0),
                  ("cobblemon:spell_tag", None, 5.0)],
        "entry": ("When thousands of Bug Pokémon perished, a fungus took root in what was left of them and wove "
                  "their souls into one mind. Their old heads and blades still twitch in its fog; any Bug Pokémon "
                  "that challenges it is pulled into the hive and turns on its own allies."),
        "spawns": [spawn("assoulsect-forest", "ultra-rare", "45-65", 1.0,
                         {"timeRange": "night", "biomes": ["minecraft:dark_forest", "#cobblemon:is_jungle",
                                                           "#cobblemon:is_swamp", "#cobblemon:is_mushroom"]}),
                   spawn("assoulsect-cave", "ultra-rare", "45-65", 0.6,
                         {"canSeeSky": False, "biomes": ["minecraft:lush_caves", "minecraft:deep_dark"]})],
        "how": ["Wild: very rare at night in dark forests, jungles, swamps and mushroom fields, and in lush caves "
                "and the deep dark."],
    },
})
LINES["assoulsect"] = ["assoulsect"]

# --- the brawler rodent -------------------------------------------------------------------------------------------------

CAPY_TM = BASIC_TM + ["earthquake", "bulldoze", "dig", "mudshot", "mudslap", "stompingtantrum", "highhorsepower",
                      "rockslide", "rocktomb", "stoneedge", "brickbreak", "closecombat", "bodypress", "drainpunch",
                      "bulkup", "lowkick", "lowsweep", "rocksmash", "superpower", "reversal", "crunch", "bodyslam",
                      "takedown", "doubleedge", "yawn", "amnesia", "surf", "waterpulse", "chillingwater", "endeavor",
                      "superfang", "gigaimpact", "hyperbeam", "heavyslam", "ironhead", "zenheadbutt", "bulldoze",
                      "sandstorm", "sunnyday", "raindance", "slackoff"]

SPECIES.update({
    "capybrute": {
        "dex": 3043, "name": "Capybrute", "line": "capybrute", "types": ["ground", "fighting"],
        "male": 0.5, "egg_groups": ["field"], "friendship": 70, "catch": 60,
        "abilities": ["guts", "thickfat", "h:unaware"],
        "ability_names": "Guts / Thick Fat / Unaware (hidden)",
        "stats": stats(110, 120, 105, 40, 75, 50), "ev": evs(hp=1, attack=2), "exp": 179,
        "height": 15, "weight": 1520, "shoulder": False, "walk": 0.24,
        "moves": [(1, "tackle"), (1, "mudslap"), (5, "rocksmash"), (9, "bite"), (13, "bulldoze"), (17, "yawn"),
                  (21, "brickbreak"), (25, "dig"), (29, "bodyslam"), (33, "superfang"), (37, "drainpunch"),
                  (41, "bulkup"), (45, "highhorsepower"), (50, "superpower"), (55, "closecombat"), (60, "earthquake")],
        "tm": CAPY_TM, "egg": ["slackoff", "curse", "rollout", "counter", "wideguard", "headbutt"], "evolve": None,
        "drops": [("minecraft:leather", "1-2", None), ("minecraft:wheat", "0-2", None), ("cobblemon:soft_sand", None, 4.0),
                  ("cobblemon:black_belt", None, 2.0)],
        "entry": ("It lounges by rivers as calmly as a boulder and lets other Pokémon nap on its back, but it digs "
                  "burrows through solid rock with those claws. Rile it and it charges with its head down, shrugging "
                  "off blows that would flatten a house."),
        "spawns": [route_spawn("capybrute-river", "uncommon", "25-45", 3.0, ["#cobblemon:is_river", "#cobblemon:is_swamp",
                                                                              "#cobblemon:is_savanna"]),
                   route_spawn("capybrute-hills", "uncommon", "25-45", 2.0, ["#cobblemon:is_hills", "#cobblemon:is_mountain",
                                                                              "#cobblemon:is_highlands"])],
        "how": ["Wild: uncommon by rivers, in swamps and savannas, and in hills, mountains and highlands."],
    },
})
LINES["capybrute"] = ["capybrute"]

# --- the ancient paradox of Sudowoodo -----------------------------------------------------------------------------------

ROT_TM = BASIC_TM + ["dragonclaw", "outrage", "dragonpulse", "dragontail", "scaleshot", "breakingswipe", "dracometeor",
                     "xscissor", "uturn", "lunge", "pounce", "leechlife", "bugbuzz", "megahorn", "skittersmack",
                     "woodhammer", "hornleech", "seedbomb", "bulletseed", "trailblaze", "energyball", "gigadrain",
                     "rockslide", "stoneedge", "rocktomb", "earthquake", "bulldoze", "stompingtantrum", "highhorsepower",
                     "suckerpunch", "crunch", "poisonfang", "irontail", "headsmash", "bodyslam", "takedown",
                     "doubleedge", "coil", "glare", "swordsdance", "taunt", "gigaimpact", "hyperbeam", "sunnyday"]

SPECIES.update({
    "writhingrot": {
        "dex": 3044, "name": "Writhing Rot", "line": "writhingrot", "types": ["bug", "dragon"],
        "male": -1, "egg_groups": ["undiscovered"], "friendship": 0, "catch": 10, "labels": ["paradox"],
        "abilities": ["protosynthesis"],
        "ability_names": "Protosynthesis",
        "stats": stats(95, 135, 105, 70, 75, 90), "ev": evs(attack=3), "exp": 285, "growth": "slow",
        "height": 24, "weight": 1820, "shoulder": False, "walk": 0.28,
        "moves": [(1, "wrap"), (1, "leer"), (1, "infestation"), (7, "bugbite"), (14, "dragonbreath"),
                  (21, "glare"), (28, "rockslide"), (35, "lunge"), (42, "dragonclaw"), (49, "suckerpunch"),
                  (56, "coil"), (63, "woodhammer"), (70, "firstimpression"), (77, "outrage"), (84, "headsmash")],
        "tm": ROT_TM, "egg": [], "evolve": None,
        "drops": [("minecraft:stick", "2-4", None), ("minecraft:oak_log", "0-1", None), ("minecraft:bone_meal", "1-3", None),
                  ("cobblemon:dragon_fang", None, 5.0)],
        "entry": ("An ancient Pokémon said to be the distant past of Sudowoodo, described in an old expedition "
                  "journal. Its log body is only a shell: the real Pokémon is the pale, writhing thing that lives "
                  "inside it, and it lunges out on a long neck to snatch prey."),
        "spawns": [spawn("writhingrot-forest", "ultra-rare", "50-70", 1.0,
                         {"canSeeSky": True, "biomes": ["minecraft:old_growth_birch_forest", "minecraft:old_growth_pine_taiga",
                                                        "minecraft:old_growth_spruce_taiga", "minecraft:dark_forest",
                                                        "#cobblemon:is_jungle"]})],
        "how": ["Wild: very rare in old-growth forests and taigas, dark forests and jungles."],
    },
})
LINES["writhingrot"] = ["writhingrot"]

# --- the pigs in a blanket ----------------------------------------------------------------------------------------------

BLANKET = dict(male=0.5, egg_groups=["field"], friendship=70, abilities=["thickfat", "gluttony", "h:cheekpouch"],
               ability_names="Thick Fat / Gluttony / Cheek Pouch (hidden)")
BLANKET_TM = BASIC_TM + ["bodyslam", "takedown", "doubleedge", "headbutt", "zenheadbutt", "mudslap", "mudshot",
                         "bulldoze", "dig", "yawn", "amnesia", "stockpile", "swallow", "spitup", "rollout",
                         "defensecurl", "playrough", "charm", "bite", "crunch", "heatwave", "sunnyday", "endeavor",
                         "hypervoice", "slackoff", "workup"]
BLANKET_TM_FLY = ["aerialace", "airslash", "acrobatics", "fly", "tailwind", "uturn", "roost", "bravebird",
                  "hurricane", "dualwingbeat", "gigaimpact", "hyperbeam", "defog"]
BLANKET_EARLY = [(1, "tackle"), (1, "tailwhip"), (4, "defensecurl"), (7, "mudslap"), (10, "rollout"), (13, "bite"),
                 (16, "headbutt"), (19, "stockpile"), (19, "swallow"), (22, "yawn")]

SPECIES.update({
    "wrapiglet": {
        "dex": 3045, "name": "Wrapiglet", "line": "blanket", "types": ["normal"], **BLANKET,
        "stats": stats(60, 55, 65, 35, 45, 40), "ev": evs(defence=1), "catch": 190, "exp": 64,
        "height": 6, "weight": 105, "shoulder": False, "walk": 0.2,
        "moves": BLANKET_EARLY + [(25, "bodyslam"), (29, "amnesia"), (33, "rest"), (37, "doubleedge")],
        "tm": BLANKET_TM, "egg": ["bellydrum", "curse", "slackoff", "wish", "counter"],
        "evolve": ("croissoar", 26, ["gust"]),
        "drops": [("minecraft:bread", "1-2", None), ("minecraft:porkchop", "0-1", None), ("minecraft:wheat", "0-2", None)],
        "entry": ("It wraps itself in a soft blanket of dough as soon as it hatches and naps in it the whole day long. "
                  "The dough bakes golden in the sun, and it smells so good that Pokémon follow it around."),
        "spawns": [route_spawn("wrapiglet-plains", "common", "4-24", 5.0, ["#cobblemon:is_plains", "#cobblemon:is_grassland"]),
                   spawn("wrapiglet-village", "uncommon", "4-24", 3.0,
                         {"canSeeSky": True, "biomes": ["#cobblemon:is_overworld"], "structures": ["#minecraft:village"]})],
        "how": ["Wild: common in plains and grasslands, uncommon in villages.", "Evolves into Croissoar at level 26."],
    },
    "croissoar": {
        "dex": 3046, "name": "Croissoar", "line": "blanket", "types": ["normal", "flying"], **BLANKET,
        "stats": stats(90, 90, 80, 60, 70, 95), "ev": evs(speed=2), "catch": 75, "exp": 172,
        "height": 13, "weight": 380, "shoulder": False, "walk": 0.3, "fly": True,
        "moves": [(1, "gust")] + BLANKET_EARLY + [(26, "gust"), (30, "wingattack"), (34, "bodyslam"),
                                                  (38, "airslash"), (42, "tailwind"), (47, "doubleedge"),
                                                  (52, "bravebird"), (58, "hurricane")],
        "tm": BLANKET_TM + BLANKET_TM_FLY, "egg": ["bellydrum", "curse", "slackoff", "wish", "counter"], "evolve": None,
        "drops": [("minecraft:bread", "1-3", None), ("minecraft:porkchop", "1-2", None), ("minecraft:feather", "0-1", None)],
        "entry": ("Its blanket of dough rises and bakes into a great flaky paraglider. It leaps off hilltops and rides "
                  "the warm air for miles, steering with its ears, and leaves a trail of buttery crumbs behind it."),
        "spawns": [route_spawn("croissoar-hills", "uncommon", "26-45", 2.0, ["#cobblemon:is_hills", "#cobblemon:is_plains",
                                                                              "#cobblemon:is_highlands"])],
        "how": ["Evolve Wrapiglet at level 26. It learns Gust when it evolves.",
                "Wild: uncommon in hills, plains and highlands."],
    },
})
LINES["blanket"] = ["wrapiglet", "croissoar"]

# --- the minnow fossil --------------------------------------------------------------------------------------------------

MINNOW = dict(male=0.875, egg_groups=["water_2", "mineral"], friendship=50,
              abilities=["swiftswim", "shellarmor", "h:rattled"],
              ability_names="Swift Swim / Shell Armor / Rattled (hidden)", labels=["fossil"])
MINNOW_TM = BASIC_TM + ["surf", "waterfall", "liquidation", "aquatail", "waterpulse", "chillingwater", "raindance",
                        "rockslide", "rocktomb", "stoneedge", "rockblast", "ancientpower", "stealthrock", "sandstorm",
                        "irondefense", "ironhead", "bite", "crunch", "icefang", "takedown", "doubleedge", "uturn",
                        "flipturn", "dive", "whirlpool", "icywind", "bodypress"]
MINNOW_EARLY = [(1, "watergun"), (1, "harden"), (5, "bubble"), (9, "rockthrow"), (13, "aquajet"), (17, "bite"),
                (21, "ancientpower"), (25, "rocktomb"), (29, "aquatail"), (33, "irondefense")]

SPECIES.update({
    "minnolith": {
        "dex": 3047, "name": "Minnolith", "line": "minnow", "types": ["rock", "water"], **MINNOW,
        "stats": stats(45, 50, 70, 35, 45, 55), "ev": evs(defence=1), "catch": 45, "exp": 71,
        "height": 4, "weight": 75, "shoulder": False, "walk": 0.2, "aquatic": True,
        "moves": MINNOW_EARLY + [(37, "rockslide"), (41, "liquidation")],
        "tm": MINNOW_TM, "egg": ["aquaring", "mudshot", "screech", "flail", "brine"],
        "evolve": ("placofin", 38, ["headsmash"]),
        "drops": [("minecraft:clay_ball", "1-2", None), ("minecraft:cod", "0-1", None), ("cobblemon:hard_stone", None, 5.0)],
        "entry": ("A tiny fish that swam in rivers long before any other Pokémon. Its round body is wrapped in thin "
                  "plates of armour, and schools of them darted through the shallows like scattered pebbles."),
        "spawns": [],
        "how": ["Revive a Minnow Fossil at a Restoration Tank. Minnow Fossils are found by brushing the suspicious "
                "gravel of fossil beds on the bottoms of rivers and swamps.", "Evolves into Placofin at level 38."],
    },
    "placofin": {
        "dex": 3048, "name": "Placofin", "line": "minnow", "types": ["rock", "water"], **MINNOW,
        "stats": stats(70, 105, 115, 55, 70, 80), "ev": evs(defence=2), "catch": 45, "exp": 173,
        "height": 14, "weight": 640, "shoulder": False, "walk": 0.25, "aquatic": True,
        "moves": [(1, "headsmash")] + MINNOW_EARLY + [(38, "headsmash"), (42, "rockslide"), (46, "liquidation"),
                                                      (51, "stoneedge"), (56, "wavecrash")],
        "tm": MINNOW_TM + ["gigaimpact", "hyperbeam", "hydropump", "rockpolish"], "egg": ["aquaring", "mudshot", "screech", "flail", "brine"],
        "evolve": None,
        "drops": [("minecraft:clay_ball", "1-3", None), ("minecraft:flint", "0-2", None), ("cobblemon:hard_stone", None, 8.0)],
        "entry": ("Its bullet-shaped head is armoured like a battering ram. It crept along ancient riverbeds on its little "
                  "legs, and when it charged, the force of it could crack the stones of the riverbank."),
        "spawns": [],
        "how": ["Evolve Minnolith at level 38. It learns Head Smash when it evolves."],
    },
})
LINES["minnow"] = ["minnolith", "placofin"]

# --- the eurypterid fossil (sea scorpions) ------------------------------------------------------------------------------

EURY = dict(male=0.875, egg_groups=["water_3", "bug"], friendship=50,
            abilities=["swiftswim", "battlearmor", "h:toughclaws"],
            ability_names="Swift Swim / Battle Armor / Tough Claws (hidden)", labels=["fossil"])
EURY_TM = BASIC_TM + ["xscissor", "uturn", "leechlife", "lunge", "pounce", "bugbite", "skittersmack", "furycutter",
                      "surf", "waterfall", "liquidation", "aquatail", "waterpulse", "razorshell", "chillingwater",
                      "raindance", "flipturn", "dive", "whirlpool", "swordsdance", "knockoff", "poisonjab",
                      "rockslide", "ancientpower", "stoneedge", "irondefense", "metalclaw", "crunch", "slash",
                      "brickbreak", "agility"]
EURY_EARLY = [(1, "scratch"), (1, "watergun"), (1, "harden"), (5, "furycutter"), (9, "bubblebeam"), (13, "bugbite"),
              (17, "aquajet"), (21, "metalclaw"), (25, "razorshell"), (29, "xscissor"), (33, "swordsdance")]

SPECIES.update({
    "scorpaddle": {
        "dex": 3049, "name": "Scorpaddle", "line": "eurypterid", "types": ["bug", "water"], **EURY,
        "stats": stats(50, 80, 70, 40, 45, 70), "ev": evs(attack=1), "catch": 45, "exp": 71,
        "height": 4, "weight": 62, "shoulder": False, "walk": 0.22, "aquatic": True,
        "moves": EURY_EARLY + [(37, "liquidation"), (41, "leechlife")],
        "tm": EURY_TM, "egg": ["aquaring", "screech", "flail", "knockoff", "crabhammer"],
        "evolve": ("pterygant", 40, ["crabhammer"]),
        "drops": [("minecraft:prismarine_shard", "0-1", None), ("minecraft:flint", "0-1", None),
                  ("cobblemon:mystic_water", None, 4.0)],
        "entry": ("A sea scorpion from the oldest oceans. It rows along the sea floor with its paddles and holds "
                  "its tail spike up like a warning, though the spike was only ever for show."),
        "spawns": [],
        "how": ["Revive a Telson Fossil at a Restoration Tank. Telson Fossils are found by brushing the suspicious "
                "gravel of fossil beds on the sea floor.", "Evolves into Pterygant at level 40."],
    },
    "pterygant": {
        "dex": 3050, "name": "Pterygant", "line": "eurypterid", "types": ["bug", "water"], **EURY,
        "stats": stats(75, 120, 100, 55, 70, 75), "ev": evs(attack=2), "catch": 45, "exp": 173,
        "height": 19, "weight": 1450, "shoulder": False, "walk": 0.3, "aquatic": True,
        "moves": [(1, "crabhammer")] + EURY_EARLY + [(40, "crabhammer"), (44, "leechlife"), (48, "liquidation"),
                                                     (53, "firstimpression"), (58, "wavecrash")],
        "tm": EURY_TM + ["gigaimpact", "hyperbeam", "hydropump", "megahorn"],
        "egg": ["aquaring", "screech", "flail", "knockoff", "crabhammer"], "evolve": None,
        "drops": [("minecraft:prismarine_shard", "1-2", None), ("minecraft:flint", "0-2", None),
                  ("cobblemon:mystic_water", None, 8.0)],
        "entry": ("The largest sea scorpion that ever lived. It swept its great paddles to chase down prey in "
                  "the ancient seas, and nothing that swam could outlast it."),
        "spawns": [],
        "how": ["Evolve Scorpaddle at level 40. It learns Crabhammer when it evolves."],
    },
})
LINES["eurypterid"] = ["scorpaddle", "pterygant"]

# --- the opossum mother and her joeys -----------------------------------------------------------------------------------

POSSUM_TM = BASIC_TM + ["charm", "playrough", "dazzlinggleam", "drainingkiss", "mistyterrain", "bodyslam", "takedown",
                        "doubleedge", "headbutt", "bite", "crunch", "uturn", "helpinghand", "endeavor", "faketears",
                        "hypervoice", "swift", "irontail", "thief", "knockoff", "dig", "shadowball", "psychic",
                        "calmmind", "reflect", "lightscreen", "trailblaze"]
POSSUM_EARLY = [(1, "tackle"), (1, "tailwhip"), (4, "babydolleyes"), (8, "quickattack"), (12, "playnice"),
                (16, "covet"), (20, "charm"), (24, "takedown"), (28, "wish")]

SPECIES.update({
    "obubby": {
        "dex": 3051, "name": "Obubby", "line": "possum", "types": ["normal"], "male": 0.0,
        "egg_groups": ["field", "fairy"], "friendship": 100, "abilities": ["pickup", "cutecharm", "h:friendguard"],
        "ability_names": "Pickup / Cute Charm / Friend Guard (hidden)",
        "stats": stats(55, 40, 45, 35, 45, 35), "ev": evs(hp=1), "catch": 200, "exp": 55,
        "height": 4, "weight": 32, "shoulder": True, "walk": 0.22,
        "moves": POSSUM_EARLY + [(32, "lastresort"), (36, "playrough")],
        "tm": POSSUM_TM, "egg": ["fakeout", "lifedew", "afteryou", "yawn", "followme"],
        "evolve": ("mumossum", 30, ["joeyslingshot"]),
        "drops": [("minecraft:white_wool", "0-1", None), ("minecraft:pink_dye", "0-1", None)],
        "entry": ("It clings to its mother's back for weeks after it is born, hugging its own long tail when it gets "
                  "scared. When something startles it, it flops over and plays dead, curl of hair and all."),
        "spawns": [route_spawn("obubby-forest", "common", "3-25", 4.0, ["#cobblemon:is_forest", "#cobblemon:is_plains"],
                               timeRange="night")],
        "how": ["Wild: common in forests and plains at night.", "Evolves into Mumossum at level 30, and learns "
                "Joey Slingshot when it does."],
    },
    "mumossum": {
        "dex": 3052, "name": "Mumossum", "line": "possum", "types": ["normal", "fairy"], "male": 0.0,
        "egg_groups": ["field", "fairy"], "friendship": 100, "abilities": ["cutecharm", "healer", "h:friendguard"],
        "ability_names": "Cute Charm / Healer / Friend Guard (hidden)",
        "stats": stats(105, 70, 80, 75, 95, 50), "ev": evs(hp=2), "catch": 90, "exp": 168,
        "height": 13, "weight": 410, "shoulder": False, "walk": 0.26,
        "moves": [(1, "joeyslingshot")] + POSSUM_EARLY + [(30, "joeyslingshot"), (34, "lifedew"),
                                                          (38, "bodyslam"), (42, "dazzlinggleam"), (46, "softboiled"),
                                                          (51, "moonblast"), (56, "doubleedge")],
        "tm": POSSUM_TM + ["gigaimpact", "hyperbeam", "moonblast"], "egg": ["fakeout", "lifedew", "afteryou", "yawn",
                                                                            "followme"],
        "evolve": None,
        "drops": [("minecraft:white_wool", "1-2", None), ("minecraft:pink_dye", "0-2", None),
                  ("cobblemon:silk_scarf", None, 3.0)],
        "entry": ("It carries a half dozen of its babies wherever it goes. When something threatens them it plucks "
                  "the bravest ones off its back and slings them at the enemy with its tail; they come straight back "
                  "to it, very pleased with themselves."),
        "spawns": [route_spawn("mumossum-forest", "uncommon", "30-50", 1.5, ["#cobblemon:is_forest", "#cobblemon:is_plains"],
                               timeRange="night")],
        "how": ["Evolve Obubby at level 30. It learns Joey Slingshot when it evolves.",
                "Wild: uncommon in forests and plains at night."],
    },
})
LINES["possum"] = ["obubby", "mumossum"]

# --- the energy golem that takes the type of the tuft it holds -------------------------------------------------------------

import tufts as _tufts                                          # noqa: E402

AETHER_TM = BASIC_TM + ["swift", "hypervoice", "bodyslam", "takedown", "doubleedge", "headbutt", "zenheadbutt",
                        "brickbreak", "icepunch", "firepunch", "thunderpunch", "drainpunch", "machpunch", "bulletpunch",
                        "shadowpunch", "rockslide", "ironhead", "irondefense", "calmmind", "nastyplot", "bulkup",
                        "flamethrower", "thunderbolt", "icebeam", "energyball", "psychic", "shadowball", "darkpulse",
                        "dragonpulse", "flashcannon", "sludgebomb", "earthpower", "airslash", "bugbuzz", "dazzlinggleam",
                        "powergem", "surf", "triattack", "helpinghand", "trailblaze", "reflect", "lightscreen"]

SPECIES.update({
    "aetherim": {
        "dex": 3053, "name": "Aetherim", "line": "aetherim", "types": ["normal"], "male": -1,
        "egg_groups": ["mineral"], "friendship": 70, "catch": 120,
        "abilities": ["adaptability", "h:levitate"], "ability_names": "Adaptability / Levitate (hidden)",
        "stats": stats(70, 80, 80, 80, 80, 80), "ev": evs(hp=1, defence=1, special_defence=1), "exp": 160,
        "height": 5, "weight": 120, "shoulder": True, "walk": 0.28, "fly": True,
        "forms": _tufts.forms(),
        "moves": [(1, "tackle"), (1, "growl"), (5, "swift"), (9, "headbutt"), (13, "cometpunch"), (17, "helpinghand"),
                  (21, "triattack"), (25, "bulletpunch"), (29, "calmmind"), (33, "hypervoice"), (38, "revelationdance"),
                  (44, "bodyslam"), (50, "hyperbeam")],
        "tm": AETHER_TM, "egg": [], "evolve": None,
        "drops": [("minecraft:white_wool", "0-1", None), ("minecraft:amethyst_shard", "0-1", None),
                  ("cobblemon:silk_scarf", None, 3.0)],
        "entry": ("A little golem of pure energy that shapes a body around a pearl. Give it a tuft of hair charged "
                  "with a type's energy and it soaks it up, glowing that type's colour and becoming that type."),
        "spawns": [route_spawn("aetherim-hills", "rare", "20-40", 1.0, ["#cobblemon:is_hills", "#cobblemon:is_mountain",
                                                                         "#cobblemon:is_highlands"])],
        "how": ["Wild: rare in hills, mountains and highlands.",
                "Give it an elemental Tuft (or the matching wool, or a feather for Flying) in its cosmetic slot and it "
                "becomes that type."],
    },
})
LINES["aetherim"] = ["aetherim"]

# --- the ink line: blot, inkwell, ink titan -----------------------------------------------------------------------------

INK = dict(male=0.5, egg_groups=["amorphous", "mineral"], friendship=50,
           abilities=["liquidooze", "stickyhold", "h:clearbody"],
           ability_names="Liquid Ooze / Sticky Hold / Clear Body (hidden)", growth="slow")
INK_TM = BASIC_TM + ["waterpulse", "surf", "scald", "chillingwater", "raindance", "darkpulse", "snarl", "nightslash",
                     "knockoff", "thief", "taunt", "nastyplot", "foulplay", "suckerpunch", "flashcannon",
                     "ironhead", "irondefense", "steelbeam", "metalclaw", "smartstrike", "shadowball", "sludgebomb",
                     "gunkshot", "acidspray", "haze", "toxic", "confuseray", "painsplit", "brickbreak", "xscissor"]
INK_TM_BIG = ["earthquake", "hammerarm", "crunch", "throatchop", "gigaimpact", "hyperbeam", "hydropump", "outrage",
              "heavyslam", "stoneedge", "powerwhip"]
INK_EARLY = [(1, "watergun"), (1, "smokescreen"), (4, "metalclaw"), (8, "octazooka"), (12, "pursuit"), (16, "bite"),
             (20, "mirrorshot"), (24, "nightslash"), (28, "ironhead")]

SPECIES.update({
    "incl": {
        "dex": 3054, "name": "Incl", "line": "ink", "types": ["water", "steel"], **INK,
        "stats": stats(40, 45, 55, 50, 45, 35), "ev": evs(defence=1), "catch": 45, "exp": 60,
        "height": 4, "weight": 30, "shoulder": True, "walk": 0.22,
        "moves": INK_EARLY + [(32, "darkpulse")],
        "tm": INK_TM, "egg": ["acidarmor", "spite", "memento", "aquaring", "destinybond"],
        "evolve": ("incwell", 30, ["darkpulse"]),
        "drops": [("minecraft:ink_sac", "1-2", None), ("minecraft:iron_nugget", "0-2", None)],
        "entry": ("A drop of ink that came to life on the page of an old letter. The silver pen nib it wears as a face "
                  "is sharp, and it scribbles angry lines on anything that bothers it."),
        "spawns": [route_spawn("incl-village", "rare", "10-30", 1.5, ["#cobblemon:is_overworld"],
                               structures=["#minecraft:village"], timeRange="night"),
                   spawn("incl-cave", "rare", "10-30", 1.0, {"canSeeSky": False, "biomes": ["minecraft:deep_dark",
                                                                                          "minecraft:dripstone_caves"]})],
        "how": ["Wild: rare at night in villages, and in deep-dark and dripstone caves.",
                "Evolves into Incwell at level 30."],
    },
    "incwell": {
        "dex": 3055, "name": "Incwell", "line": "ink", "types": ["dark", "steel"], **INK,
        "stats": stats(60, 75, 80, 70, 65, 50), "ev": evs(attack=1, defence=1), "catch": 45, "exp": 144,
        "height": 13, "weight": 290, "shoulder": False, "walk": 0.25,
        "moves": [(1, "darkpulse")] + INK_EARLY + [(30, "darkpulse"), (34, "knockoff"), (38, "flashcannon"),
                                                   (43, "foulplay"), (48, "nastyplot")],
        "tm": INK_TM, "egg": ["acidarmor", "spite", "memento", "aquaring", "destinybond"],
        "evolve": ("calligrimm", 50, ["crunch"]),
        "drops": [("minecraft:ink_sac", "2-3", None), ("minecraft:glass_bottle", "0-1", None),
                  ("minecraft:iron_nugget", "1-3", None)],
        "entry": ("It lives in an inkwell it found in an abandoned study and never leaves it. At night it rises out "
                  "of the well and writes threats on the walls with the tip of its nib."),
        "spawns": [],
        "how": ["Evolve Incl at level 30. It learns Dark Pulse when it evolves.", "Evolves into Calligrimm at level 50."],
    },
    "calligrimm": {
        "dex": 3056, "name": "Calligrimm", "line": "ink", "types": ["dark", "steel"], **INK,
        "stats": stats(100, 125, 110, 90, 85, 50), "ev": evs(attack=3), "catch": 25, "exp": 270,
        "height": 70, "weight": 9990, "shoulder": False, "walk": 0.22,
        "moves": [(1, "crunch")] + INK_EARLY + [(50, "crunch"), (55, "throatchop"), (60, "steelbeam"),
                                                 (65, "hammerarm"), (70, "foulplay")],
        "tm": INK_TM + INK_TM_BIG, "egg": ["acidarmor", "spite", "memento", "aquaring", "destinybond"],
        "evolve": None,
        "drops": [("minecraft:ink_sac", "4-8", None), ("minecraft:glass", "1-3", None), ("minecraft:iron_ingot", "1-3", None),
                  ("cobblemon:black_glasses", None, 8.0)],
        "entry": ("A titan of living ink, tall as a castle tower. The shards of its shattered inkwell became its fangs, "
                  "and old tales say whatever it writes with its claws comes true, so kingdoms once begged it never "
                  "to write their names."),
        "spawns": [],
        "how": ["Evolve Incwell at level 50. It learns Crunch when it evolves."],
    },
})
LINES["ink"] = ["incl", "incwell", "calligrimm"]

# --- the hollow steed (the CobbleEffort Mudbray's evolution) --------------------------------------------------------------

STEED_TM = BASIC_TM + ["flamethrower", "fireblast", "overheat", "flareblitz", "firefang", "flamecharge", "willowisp",
                       "heatwave", "burningjealousy", "temperflare", "sunnyday", "darkpulse", "nightslash", "foulplay",
                       "crunch", "lashout", "suckerpunch", "throatchop", "snarl", "taunt", "torment", "faketears",
                       "payback", "knockoff", "scaryface", "hex", "highhorsepower", "stompingtantrum", "bodyslam",
                       "doubleedge", "takedown", "closecombat", "lowkick", "irontail", "bulkup", "roar", "gigaimpact",
                       "hyperbeam", "endeavor", "agility", "spite"]

SPECIES.update({
    "ignitemare": {
        "dex": 3057, "name": "Ignitemare", "line": "steed", "types": ["dark", "fire"],
        "male": 0.5, "egg_groups": ["field"], "friendship": 50, "catch": 60,
        "abilities": ["moody", "flamebody", "h:intimidate"],
        "ability_names": "Moody / Flame Body / Intimidate (hidden)",
        "stats": stats(85, 120, 80, 85, 75, 80), "ev": evs(attack=2), "exp": 182,
        "height": 22, "weight": 1450, "shoulder": False, "walk": 0.34,
        "pre": "mudbray cobbleeffortian",
        "moves": [(1, "tackle"), (1, "leer"), (1, "bite"), (1, "faketears"), (1, "flamecharge"), (1, "ember"),
                  (8, "assurance"), (12, "doublekick"), (16, "snarl"), (20, "firefang"), (24, "nightslash"),
                  (28, "willowisp"), (34, "lashout"), (38, "flamethrower"), (42, "burningjealousy"), (46, "foulplay"),
                  (51, "flareblitz"), (56, "suckerpunch"), (62, "overheat")],
        "tm": STEED_TM, "egg": [], "evolve": None,
        "drops": [("minecraft:bone", "1-3", None), ("minecraft:charcoal", "0-2", None),
                  ("cobblemon:charcoal_stick", None, 5.0), ("cobblemon:black_glasses", None, 2.5)],
        "entry": ("When the CobbleEffort Mudbray's sulking turns to rage, its body burns away to a shadow round its "
                  "bones. It gallops through badlands at night, snorting fire, and its hollow skull glows red with "
                  "the grudges it refuses to let go."),
        "spawns": [],
        "how": ["Evolve the CobbleEffort Mudbray at level 30. It learns Flame Charge when it evolves."],
    },
})
LINES["steed"] = ["ignitemare"]

# --- the colossus (Regigigas evolved) -------------------------------------------------------------------------------------

COLOSSUS_TM = BASIC_TM + ["ancientpower", "block", "bulldoze", "drainpunch", "earthpower", "firepunch", "focuspunch",
                          "gigaimpact", "gravity", "highhorsepower", "hyperbeam", "icepunch", "icywind", "ironhead",
                          "knockoff", "rockslide", "rocksmash", "shockwave", "stompingtantrum", "stoneedge",
                          "superpower", "thunderpunch", "earthquake", "bodyslam", "doubleedge", "bodypress",
                          "heavyslam", "closecombat", "meteormash", "brickbreak", "bulkup", "wideguard", "trickroom",
                          "megapunch", "megakick", "headlongrush", "hammerarm", "dynamicpunch", "zenheadbutt"]

SPECIES.update({
    "regideity": {
        "dex": 3058, "name": "Regideity", "line": "colossus", "types": ["normal"],
        "male": -1, "egg_groups": ["undiscovered"], "friendship": 0, "catch": 3, "labels": ["legendary"],
        "abilities": ["pressure", "h:sheerforce"],
        "ability_names": "Pressure / Sheer Force (hidden)",
        "stats": stats(120, 180, 130, 95, 130, 105), "ev": evs(attack=3), "exp": 340, "growth": "slow",
        "height": 210, "weight": 9999, "shoulder": False, "walk": 0.22,
        "pre": "cobblemon:regigigas",
        # Regigigas evolves when a Nether Star is used on it (an item worthy of a god of giants)
        "evolves_from": ("cobblemon:regigigas", "regigigas_regideity",
                         {"id": "regigigas_regideity", "variant": "item_interact", "result": "cobbleeffort:regideity",
                          "consumeHeldItem": False, "learnableMoves": ["meteormash"],
                          "requiredContext": "minecraft:nether_star"}),
        "moves": [(1, "pound"), (1, "confuseray"), (1, "foresight"), (1, "dizzypunch"), (1, "cometpunch"),
                  (1, "meteormash"), (6, "payback"), (12, "facade"), (18, "stomp"), (24, "protect"), (30, "knockoff"),
                  (36, "megapunch"), (42, "bodypress"), (48, "wideguard"), (54, "zenheadbutt"), (60, "heavyslam"),
                  (66, "hammerarm"), (72, "gigaimpact"), (78, "crushgrip"), (84, "headlongrush"), (90, "judgment")],
        "tm": COLOSSUS_TM, "egg": [], "evolve": None,
        "drops": [("minecraft:gold_ingot", "2-6", None), ("minecraft:emerald", "1-3", None),
                  ("minecraft:diamond", "0-2", None), ("cobblemon:hard_stone", None, 25.0)],
        "entry": ("Legends say it towed the continents into place with its six arms and stood astride the seas while "
                  "it worked. When it walks, mountains shake as if in an earthquake, and the halos round its ring "
                  "shine brighter the longer it has been awake."),
        "spawns": [],
        "how": ["Use a Nether Star on a Regigigas. It learns Meteor Mash when it evolves."],
    },
})
LINES["colossus"] = ["regideity"]

# --- the pinbirds (they nest on rocky crags: tools/newmons/nests.py) ------------------------------------------------------

NEST = [f"{MOD}:pinbird_nest"]
NEST_BIOMES = ["minecraft:plains", "minecraft:sunflower_plains", "minecraft:meadow", "minecraft:savanna",
               "minecraft:savanna_plateau", "minecraft:windswept_savanna", "minecraft:windswept_hills",
               "minecraft:windswept_gravelly_hills"]
PIN = dict(egg_groups=["flying"], male=0.5, friendship=70, abilities=["keeneye", "bigpecks", "h:cheekpouch"],
           ability_names="Keen Eye / Big Pecks / Cheek Pouch (hidden)")
PIN_TM = BASIC_TM + ["aerialace", "airslash", "acrobatics", "uturn", "dualwingbeat", "tailwind", "roost", "defog",
                     "fly", "steelwing", "pluck", "swift", "thief", "agility", "bodyslam", "doubleedge", "hypervoice",
                     "endeavor", "workup", "sunnyday", "raindance", "takedown", "featherdance"]
PIN_TM_BIG = ["bravebird", "heatwave", "hurricane", "gigaimpact", "hyperbeam", "skyattack"]
PIN_EARLY = [(1, "tackle"), (1, "growl"), (4, "peck"), (8, "quickattack"), (12, "gust"), (15, "featherdance")]
NEST_HOW = "at pinbird nests (rocky crags topped with a great hay nest, in plains, meadows, savannas and windswept hills)"

SPECIES.update({
    "pinlet": {
        "dex": 3059, "name": "Pinlet", "line": "pinbird", "types": ["normal", "flying"], **PIN,
        "stats": stats(45, 50, 40, 30, 35, 60), "ev": evs(speed=1), "catch": 255, "exp": 50,
        "height": 4, "weight": 20, "shoulder": True, "walk": 0.24,
        "moves": PIN_EARLY + [(18, "pluck"), (21, "wingattack")],
        "tm": PIN_TM, "egg": ["mirrormove", "bravebird", "pursuit", "uproar", "roost", "doublehit"],
        "evolve": ("pinnant", 16, ["wingattack"]),
        "drops": [("minecraft:feather", "1-2", None), ("minecraft:wheat_seeds", "0-2", None)],
        "entry": ("Pinlet chicks wait in the nest with their beaks wide open, shrieking until a Pinnant drops a berry "
                  "in. The star-shaped glints in their eyes fade as they grow up."),
        "spawns": [route_spawn("pinlet-nest", "common", "3-15", 12.0, NEST_BIOMES, structures=NEST)],
        "how": [f"Wild: common {NEST_HOW}.", "Evolves into Pinnant at level 16."],
    },
    "pinnant": {
        "dex": 3060, "name": "Pinnant", "line": "pinbird", "types": ["normal", "flying"], **PIN,
        "stats": stats(65, 75, 60, 45, 50, 85), "ev": evs(speed=2), "catch": 120, "exp": 125,
        "height": 9, "weight": 230, "shoulder": False, "walk": 0.3, "fly": True,
        "moves": PIN_EARLY + [(1, "wingattack"), (20, "pluck"), (24, "agility"), (28, "aerialace"), (32, "roost"),
                              (36, "airslash")],
        "tm": PIN_TM, "egg": [], "evolve": ("pennacrest", 36, ["bravebird"]),
        "drops": [("minecraft:feather", "1-3", None), ("minecraft:sweet_berries", "0-2", None)],
        "entry": ("It trails its two long streamers like pennants as it flies between the crag and the berry bushes, "
                  "bringing food back for the chicks. Flocks tell each other apart by the bands on their streamers."),
        "spawns": [route_spawn("pinnant-nest", "uncommon", "16-32", 6.0, NEST_BIOMES, structures=NEST)],
        "how": ["Evolve Pinlet at level 16.", f"Wild: uncommon {NEST_HOW}.", "Evolves into Pennacrest at level 36."],
    },
    "pennacrest": {
        "dex": 3061, "name": "Pennacrest", "line": "pinbird", "types": ["normal", "flying"], **PIN,
        "stats": stats(90, 110, 80, 60, 75, 100), "ev": evs(attack=3), "catch": 45, "exp": 218,
        "height": 19, "weight": 600, "shoulder": False, "walk": 0.3, "fly": True,
        "moves": PIN_EARLY + [(1, "wingattack"), (1, "bravebird"), (20, "pluck"), (24, "agility"), (28, "aerialace"),
                              (32, "roost"), (38, "airslash"), (42, "doubleedge"), (47, "tailwind"), (52, "bravebird"),
                              (58, "hurricane")],
        "tm": PIN_TM + PIN_TM_BIG, "egg": [], "evolve": None,
        "drops": [("minecraft:feather", "2-4", None), ("minecraft:hay_block", "0-1", None),
                  ("cobblemon:sharp_beak", None, 2.5)],
        "entry": ("The matriarch of a crag-top nest. It broods over the chicks with its broad crest spread like a "
                  "parasol to shade them, and drives off any intruder with a storm of beating wings and lashing "
                  "streamers."),
        "spawns": [route_spawn("pennacrest-nest", "rare", "36-52", 3.0, NEST_BIOMES, structures=NEST)],
        "how": ["Evolve Pinnant at level 36. It learns Brave Bird when it evolves.", f"Wild: rare {NEST_HOW}."],
    },
})
LINES["pinbird"] = ["pinlet", "pinnant", "pennacrest"]

# --- Lesbeon, an Eevee evolution (two female Eevee in a party) ------------------------------------------------------------

LESBEON_REQ = [{"variant": "properties", "target": "gender=female"}]
SPECIES.update({
    "lesbeon": {
        "dex": 3062, "name": "Lesbeon", "line": "lesbeon", "types": ["fairy", "fighting"],
        "male": 0.0, "egg_groups": ["field"], "friendship": 70, "catch": 45,
        "abilities": ["friendguard", "h:competitive"],
        "ability_names": "Friend Guard / Competitive (hidden)",
        "stats": stats(75, 105, 65, 100, 95, 85), "ev": evs(attack=1, special_attack=1), "exp": 184,
        "height": 9, "weight": 260, "shoulder": False, "walk": 0.34,
        "pre": "cobblemon:eevee",
        # a female Eevee with another female Eevee in the party can evolve (Cobblemon checks level-up evolutions
        # every second and offers them with the Evolve button); the second one can still evolve with a Lesbeon there
        "evolves_from": ("cobblemon:eevee", "eevee_lesbeon", [
            {"id": "eevee_lesbeon", "variant": "level_up", "result": "cobbleeffort:lesbeon", "consumeHeldItem": False,
             "learnableMoves": ["doublekick"],
             "requirements": LESBEON_REQ + [{"variant": "party_member", "target": "eevee gender=female", "contains": True}]},
            {"id": "eevee_lesbeon_pair", "variant": "level_up", "result": "cobbleeffort:lesbeon", "consumeHeldItem": False,
             "learnableMoves": ["doublekick"],
             "requirements": LESBEON_REQ + [{"variant": "party_member", "target": "cobbleeffort:lesbeon", "contains": True}]}]),
        "moves": [(1, "tackle"), (1, "tailwhip"), (1, "helpinghand"), (1, "growl"), (1, "covet"), (1, "copycat"),
                  (1, "swift"), (1, "bite"), (1, "babydolleyes"), (1, "doublekick"), (5, "sandattack"),
                  (10, "quickattack"), (15, "drainingkiss"), (20, "lowsweep"), (25, "dazzlinggleam"),
                  (30, "brickbreak"), (35, "bulkup"), (40, "playrough"), (45, "lastresort"), (50, "closecombat"),
                  (55, "moonblast")],
        "tm": BASIC_TM + ["dazzlinggleam", "playrough", "moonblast", "drainingkiss", "mistyterrain", "charm",
                          "brickbreak", "closecombat", "drainpunch", "bulkup", "lowsweep", "lowkick", "superpower",
                          "aurasphere", "focusblast", "vacuumwave", "helpinghand", "swift", "bodyslam", "doubleedge",
                          "takedown", "irontail", "shadowball", "calmmind", "lightscreen", "reflect", "wish",
                          "batonpass", "alluringvoice", "hypervoice", "gigaimpact", "hyperbeam"],
        "egg": [], "evolve": None,
        "drops": [("minecraft:pink_dye", "1-2", None), ("cobblemon:love_sweet", None, 5.0)],
        "entry": ("Two Eevee that love each other evolve together into Lesbeon. It stays fiercely loyal to its "
                  "partner and protects her from anything, and the Venus marks that hang from its ears glow when "
                  "the two are close."),
        "spawns": [],
        "how": ["Put two female Eevee in your party: both get the chance to evolve into Lesbeon (accept it with the "
                "Evolve button; the second can still evolve after the first, with a Lesbeon in the party). It learns "
                "Double Kick when it evolves."],
    },
})
LINES["lesbeon"] = ["lesbeon"]

# --- Ibuprofeon, an Eevee evolution for an Eevee that survives a fight on 1 HP -------------------------------------------

IBU_CALLBACK = """'An Eevee that ends a battle on exactly 1 HP (having fought) gets the chance to evolve into Ibuprofeon.';
for_each(t.actor, c.players, {
  for_each(t.battle_pokemon, t.actor.battle_pokemon, {
    t.pokemon = t.battle_pokemon.original_pokemon;
    (t.battle_pokemon.has_faced_opponents && t.pokemon.current_hp == 1 && t.pokemon.matches('eevee')) ? {
      t.pokemon.apply('ibuprofeon_ready');
    };
  });
});
"""
SPECIES.update({
    "ibuprofeon": {
        "dex": 3063, "name": "Ibuprofeon", "line": "ibuprofeon", "types": ["poison", "normal"],
        "male": 0.875, "egg_groups": ["field"], "friendship": 70, "catch": 45,
        "abilities": ["sturdy", "h:regenerator"],
        "ability_names": "Sturdy / Regenerator (hidden)",
        "stats": stats(110, 65, 110, 60, 120, 60), "ev": evs(special_defence=2), "exp": 184,
        "height": 9, "weight": 270, "shoulder": False, "walk": 0.3,
        "pre": "cobblemon:eevee",
        # the battle_ended callback flags an Eevee that survived on 1 HP; Cobblemon checks level-up evolutions every
        # second and offers them as a choice (the Evolve button), so the flagged Eevee gets the chance to evolve
        "evolves_from": ("cobblemon:eevee", "eevee_ibuprofeon",
                         {"id": "eevee_ibuprofeon", "variant": "level_up", "result": "cobbleeffort:ibuprofeon",
                          "consumeHeldItem": False, "learnableMoves": ["lifedew"],
                          "requirements": [{"variant": "properties", "target": "ibuprofeon_ready"}]}),
        "data_files": {
            "cobbleeffort/species_features/ibuprofeon_ready.json":
                {"keys": ["ibuprofeon_ready"], "type": "flag", "isAspect": False, "default": False},
            "cobbleeffort/species_feature_assignments/ibuprofeon_ready.json":
                {"pokemon": ["eevee"], "features": ["ibuprofeon_ready"]},
            "cobblemon/callbacks/battle_ended/cobbleeffort_ibuprofeon.molang": IBU_CALLBACK,
        },
        "moves": [(1, "tackle"), (1, "tailwhip"), (1, "helpinghand"), (1, "growl"), (1, "covet"), (1, "copycat"),
                  (1, "swift"), (1, "bite"), (1, "babydolleyes"), (1, "lifedew"), (5, "sandattack"),
                  (10, "quickattack"), (15, "poisonfang"), (20, "endure"), (25, "venoshock"), (30, "recover"),
                  (35, "toxic"), (40, "sludgebomb"), (45, "healbell"), (50, "painsplit"), (55, "lastresort")],
        "tm": BASIC_TM + ["sludgebomb", "venoshock", "toxicspikes", "poisonjab", "gunkshot", "acidspray", "clearsmog",
                          "recover", "painsplit", "healbell", "wish", "protect", "endure", "reflect", "lightscreen",
                          "calmmind", "irondefense", "bodyslam", "doubleedge", "takedown", "swift", "shadowball",
                          "batonpass", "yawn", "haze", "bodypress", "gigaimpact", "hyperbeam"],
        "egg": [], "evolve": None,
        "drops": [("minecraft:paper", "1-2", None), ("cobblemon:potion", None, 10.0), ("cobblemon:full_heal", None, 2.5)],
        "entry": ("An Eevee that hung on at the very edge of fainting evolved into Ibuprofeon. It is never without its "
                  "bandages, and the pills on its tail ease the pain of any Pokémon that curls up beside it."),
        "spawns": [],
        "how": ["An Eevee that ends a battle on exactly 1 HP gets the chance to evolve into Ibuprofeon (accept it with "
                "the Evolve button). It learns Life Dew when it evolves."],
    },
})
LINES["ibuprofeon"] = ["ibuprofeon"]

# --- the imitator crabs: claws that imitate the heads of dangerous Pokémon ------------------------------------------------

CRAB = dict(egg_groups=["bug", "water_3"], male=0.5, friendship=50)
CRAB_TM = BASIC_TM + ["xscissor", "bugbite", "lunge", "pounce", "furycutter", "crunch", "firefang", "icefang",
                      "thunderfang", "psychicfangs", "rocktomb", "rockslide", "stoneedge", "irondefense", "swordsdance",
                      "knockoff", "bulldoze", "dig", "surf", "liquidation", "razorshell", "brine", "endure", "scaryface",
                      "brickbreak"]
CRAB_EARLY = [(1, "harden"), (1, "bite"), (4, "bugbite"), (8, "rockthrow"), (12, "furycutter"), (16, "rocktomb"),
              (20, "crunch")]
CRAB_ROCKY = ["#cobblemon:is_beach", "minecraft:stony_shore", "minecraft:mangrove_swamp", "#cobblemon:is_badlands"]

SPECIES.update({
    "tyrucrab": {
        "dex": 3064, "name": "Tyrucrab", "line": "mimic_crab", "types": ["bug", "rock"], **CRAB, "catch": 120,
        "abilities": ["strongjaw", "shellarmor", "h:intimidate"],
        "ability_names": "Strong Jaw / Shell Armor / Intimidate (hidden)",
        "stats": stats(50, 75, 70, 30, 40, 45), "ev": evs(attack=1), "exp": 66,
        "height": 5, "weight": 120, "shoulder": False, "walk": 0.28,
        "moves": CRAB_EARLY + [(24, "xscissor"), (28, "rockslide")],
        "tm": CRAB_TM, "egg": ["dragontail", "ancientpower", "crabhammer", "metalclaw", "rockpolish"],
        "evolve": ("crabgron", 32, ["metalclaw"]),
        "drops": [("minecraft:bone", "0-2", None), ("minecraft:orange_dye", "0-1", None)],
        "entry": ("To scare off predators it holds up its right claw, which has grown into the shape of a fearsome "
                  "tyrannosaur's head. The jaw snaps like a pincer, and a Tyrucrab that fools a foe once never stops "
                  "boasting about it."),
        "spawns": [route_spawn("tyrucrab-shore", "uncommon", "8-24", 3.0, CRAB_ROCKY)],
        "how": ["Wild: uncommon on beaches, stony shores, mangrove swamps and in badlands.",
                "Evolves into Crabgron at level 32."],
    },
    "crabgron": {
        "dex": 3065, "name": "Crabgron", "line": "mimic_crab", "types": ["bug", "steel"], **CRAB, "catch": 60,
        "abilities": ["strongjaw", "shellarmor", "h:intimidate"],
        "ability_names": "Strong Jaw / Shell Armor / Intimidate (hidden)",
        "stats": stats(65, 100, 100, 40, 55, 55), "ev": evs(attack=1, defence=1), "exp": 158,
        "height": 10, "weight": 860, "shoulder": False, "walk": 0.3,
        "moves": CRAB_EARLY + [(1, "metalclaw"), (24, "xscissor"), (28, "rockslide"), (32, "ironhead"),
                               (38, "irondefense"), (44, "heavyslam")],
        "tm": CRAB_TM + ["ironhead", "heavyslam", "flashcannon", "steelbeam", "metalclaw", "smartstrike"],
        "egg": [], "evolve": ("primaclaw", 50, ["headlongrush"]),
        "drops": [("minecraft:iron_nugget", "1-4", None), ("cobblemon:metal_coat", None, 2.5)],
        "entry": ("As it grows, its claw takes on the look of an iron-armoured beast, horns and all. Crabgron bang "
                  "their helmet-claws on rocks at night so that anything listening believes a whole herd is near."),
        "spawns": [route_spawn("crabgron-shore", "rare", "32-45", 1.0, CRAB_ROCKY)],
        "how": ["Evolve Tyrucrab at level 32. It learns Metal Claw when it evolves.",
                "Wild: rare on beaches, stony shores, mangrove swamps and in badlands.",
                "Evolves into Primaclaw at level 50."],
    },
    "primaclaw": {
        "dex": 3066, "name": "Primaclaw", "line": "mimic_crab", "types": ["bug", "ground"], **CRAB, "catch": 30,
        "abilities": ["primalmimicry", "strongjaw", "h:intimidate"],
        "ability_names": "Primal Mimicry (its own: its Water-type moves get the same-type bonus too) / Strong Jaw / "
                         "Intimidate (hidden)",
        "stats": stats(85, 130, 115, 65, 75, 65), "ev": evs(attack=3), "exp": 248, "growth": "medium_slow",
        "height": 16, "weight": 1800, "shoulder": False, "walk": 0.28,
        "moves": CRAB_EARLY + [(1, "metalclaw"), (1, "headlongrush"), (24, "xscissor"), (28, "rockslide"),
                               (32, "ironhead"), (38, "crabhammer"), (44, "earthquake"), (50, "headlongrush"),
                               (56, "wavecrash"), (62, "precipiceblades")],
        "tm": CRAB_TM + ["earthquake", "highhorsepower", "earthpower", "stompingtantrum", "wavecrash", "hydropump",
                         "aquatail", "ironhead", "heavyslam", "gigaimpact", "hyperbeam", "sandstorm", "raindance",
                         "sunnyday"],
        "egg": [], "evolve": None,
        "drops": [("minecraft:iron_ingot", "0-2", None), ("minecraft:prismarine_shard", "1-3", None),
                  ("minecraft:red_sand", "1-3", None)],
        "entry": ("Its two claws imitate the ancient titans of land and sea so perfectly that the sight of a Primaclaw "
                  "on the shore once sent whole villages fleeing inland. The crab itself is tiny, hiding between the "
                  "two great heads."),
        "spawns": [],
        "how": ["Evolve Crabgron at level 50. It learns Headlong Rush when it evolves."],
    },
})
LINES["mimic_crab"] = ["tyrucrab", "crabgron", "primaclaw"]

# the dragon beetle line (Larvorub, Ovarupa, Dracarabo): art by @artworks218_ (Ozera region), names kept, used with the
# creator's permission
SCARAB = dict(egg_groups=["bug", "dragon"], male=0.5, friendship=50, growth="medium_slow",
              abilities=["swarm", "shedskin", "h:strongjaw"], ability_names="Swarm / Shed Skin / Strong Jaw (hidden)")
SCARAB_TM = BASIC_TM + ["xscissor", "bugbite", "lunge", "pounce", "strugglebug", "bugbuzz", "uturn", "stringshot",
                        "dragonclaw", "dragonpulse", "dragontail", "breakingswipe", "scaleshot", "crunch", "irondefense",
                        "bulldoze", "rocktomb", "rockslide", "bodyslam", "sunnyday"]
SCARAB_TM_ADULT = ["megahorn", "firstimpression", "outrage", "earthquake", "stoneedge", "dragondance", "swordsdance",
                   "firefang", "thunderfang", "psychicfangs", "dracometeor", "scaryface", "gigaimpact", "hyperbeam"]
SCARAB_EARLY = [(1, "tackle"), (1, "stringshot"), (5, "bugbite"), (9, "dragonbreath"), (13, "bite"),
                (17, "strugglebug")]
SCARAB_WILD = ["#cobblemon:is_jungle", "#cobblemon:is_savanna"]
SPECIES.update({
    "larvorub": {
        "dex": 3067, "name": "Larvorub", "line": "dragon_beetle", "types": ["bug"], **SCARAB, "catch": 190,
        "stats": stats(50, 60, 55, 30, 35, 30), "ev": evs(defence=1), "exp": 58,
        "height": 5, "weight": 62, "shoulder": False, "walk": 0.16,
        "moves": SCARAB_EARLY + [(20, "harden")],
        "tm": SCARAB_TM, "egg": ["dragondance", "firstimpression", "stickyweb", "megahorn"],
        "evolve": ("ovarupa", 20, ["harden"]),
        "drops": [("minecraft:string", "0-2", None), ("cobblemon:silver_powder", None, 2.5)],
        "entry": ("It tunnels through rotting logs on the jungle floor and eats anything softer than its horns. When "
                  "something startles it, it rears up and points those horns, though they are still too soft to hurt."),
        "spawns": [route_spawn("larvorub-wild", "common", "3-20", 8.0, SCARAB_WILD)],
        "how": ["Wild: common in jungles and savannas.", "Evolves into Ovarupa at level 20."],
    },
    "ovarupa": {
        "dex": 3068, "name": "Ovarupa", "line": "dragon_beetle", "types": ["bug", "dragon"], **SCARAB, "catch": 90,
        "stats": stats(65, 70, 115, 45, 75, 30), "ev": evs(defence=2), "exp": 145,
        "height": 10, "weight": 480, "shoulder": False, "walk": 0.06,
        "moves": SCARAB_EARLY + [(1, "harden"), (20, "harden"), (24, "irondefense"), (28, "dragontail"),
                                 (33, "xscissor"), (38, "dragonpulse")],
        "tm": SCARAB_TM, "egg": [], "evolve": ("dracarabo", 42, ["dragonrush"]),
        "drops": [("minecraft:orange_dye", "1-2", None), ("minecraft:string", "0-2", None)],
        "entry": ("Inside its hard orange casing its whole body is being rebuilt. The horn grows out through the top "
                  "first, and anything that pokes the casing gets jabbed with it."),
        "spawns": [route_spawn("ovarupa-wild", "uncommon", "20-38", 2.5, SCARAB_WILD)],
        "how": ["Evolve Larvorub at level 20. It learns Harden when it evolves.",
                "Wild: uncommon in jungles and savannas.", "Evolves into Dracarabo at level 42."],
    },
    "dracarabo": {
        "dex": 3069, "name": "Dracarabo", "line": "dragon_beetle", "types": ["bug", "dragon"], **SCARAB, "catch": 45,
        "stats": stats(90, 135, 105, 65, 80, 70), "ev": evs(attack=3), "exp": 270,
        "height": 18, "weight": 1250, "shoulder": False, "walk": 0.3,
        "moves": SCARAB_EARLY + [(1, "harden"), (1, "dragonrush"), (24, "irondefense"), (28, "dragontail"),
                                 (33, "xscissor"), (38, "crunch"), (42, "dragonrush"), (48, "megahorn"),
                                 (54, "dragondance"), (60, "outrage")],
        "tm": SCARAB_TM + SCARAB_TM_ADULT, "egg": [], "evolve": None,
        "drops": [("cobblemon:dragon_fang", None, 5.0), ("minecraft:orange_dye", "1-3", None),
                  ("minecraft:bone", "0-1", None)],
        "entry": ("The horn on its head grows into the shape of a dragon's skull, jaws and all. It charges with the "
                  "jaws wide open, and the snap when they close can be heard right across the savanna."),
        "spawns": [route_spawn("dracarabo-wild", "rare", "42-55", 0.6, ["#cobblemon:is_jungle"])],
        "how": ["Evolve Ovarupa at level 42. It learns Dragon Rush when it evolves.", "Wild: rare in jungles."],
    },
})
LINES["dragon_beetle"] = ["larvorub", "ovarupa", "dracarabo"]

# the whip crab line (Whippersnap, Karkuttle): Zorneo region commission art by @RedmondJake, names kept (Zorneo region
# designs are used with the creators' permission)
WHIP = dict(egg_groups=["bug", "water_3"], male=0.5, friendship=50, growth="medium_fast",
            abilities=["longreach", "keeneye", "h:sniper"],
            ability_names="Long Reach / Keen Eye / Sniper (hidden)")
WHIP_TM = BASIC_TM + ["xscissor", "bugbite", "lunge", "pounce", "strugglebug", "bugbuzz", "uturn", "furycutter",
                      "leechlife", "skittersmack", "nightslash", "knockoff", "thief", "falseswipe", "swordsdance",
                      "agility", "crunch", "poisonjab", "brickbreak", "aerialace", "liquidation", "razorshell"]
WHIP_TM_ADULT = ["firstimpression", "megahorn", "throatchop", "leechlife", "gigaimpact", "hyperbeam", "crabhammer"]
WHIP_EARLY = [(1, "leer"), (1, "furycutter"), (5, "bugbite"), (9, "quickattack"), (13, "feint"),
              (17, "skittersmack"), (21, "nightslash"), (25, "xscissor")]
WHIP_WILD = ["#cobblemon:is_swamp", "#cobblemon:is_jungle", "#cobblemon:is_beach"]
SPECIES.update({
    "whippersnap": {
        "dex": 3070, "name": "Whippersnap", "line": "whip_crab", "types": ["bug"], **WHIP, "catch": 160,
        "stats": stats(45, 65, 55, 30, 40, 65), "ev": evs(speed=1), "exp": 62,
        "height": 4, "weight": 38, "shoulder": False, "walk": 0.3,
        "moves": WHIP_EARLY + [(29, "agility")],
        "tm": WHIP_TM, "egg": ["firstimpression", "pounce", "aquajet", "razorshell"],
        "evolve": ("karkuttle", 30, ["lunge"]),
        "drops": [("minecraft:string", "0-1", None), ("minecraft:cyan_dye", "0-1", None)],
        "entry": ("It looks half asleep, but its whip antennae never stop feeling around it. The moment one brushes "
                  "prey, its little claws snap shut faster than the eye can follow."),
        "spawns": [route_spawn("whippersnap-wild", "uncommon", "6-28", 4.0, WHIP_WILD)],
        "how": ["Wild: uncommon in swamps, jungles and on beaches.", "Evolves into Karkuttle at level 30."],
    },
    "karkuttle": {
        "dex": 3071, "name": "Karkuttle", "line": "whip_crab", "types": ["bug"], **WHIP, "catch": 60,
        "stats": stats(70, 115, 85, 45, 65, 105), "ev": evs(attack=1, speed=1), "exp": 168,
        "height": 15, "weight": 520, "shoulder": False, "walk": 0.38,
        "moves": WHIP_EARLY + [(1, "lunge"), (30, "lunge"), (36, "leechlife"), (42, "firstimpression"),
                               (48, "throatchop"), (54, "swordsdance"), (60, "megahorn")],
        "tm": WHIP_TM + WHIP_TM_ADULT, "egg": [], "evolve": None,
        "drops": [("minecraft:string", "1-2", None), ("minecraft:cyan_dye", "1-2", None),
                  ("minecraft:orange_dye", "0-1", None)],
        "entry": ("Its legs are so long it can step over a fallen log without slowing down. It waits with its eyes "
                  "half shut and its antennae spread wide, then lashes out with its claws from three body lengths "
                  "away."),
        "spawns": [route_spawn("karkuttle-wild", "rare", "30-45", 1.0, WHIP_WILD)],
        "how": ["Evolve Whippersnap at level 30. It learns Lunge when it evolves.",
                "Wild: rare in swamps, jungles and on beaches."],
    },
})
LINES["whip_crab"] = ["whippersnap", "karkuttle"]

# the A. Fakemon starter trio (grass wolves, fire bats, water fish): art of the A. Fakemon fanpage, names kept; their own
# page on the starter screen (FAKEMON_STARTERS)
TRIO = dict(male=0.875, catch=45, friendship=50, growth="medium_slow")
WOLF = dict(TRIO, egg_groups=["field", "grass"], abilities=["overgrow", "h:scrappy"],
            ability_names="Overgrow / Scrappy (hidden)")
BAT = dict(TRIO, egg_groups=["flying", "field"], abilities=["blaze", "h:infiltrator"],
           ability_names="Blaze / Infiltrator (hidden)")
FISH = dict(TRIO, egg_groups=["water_1", "water_2"], abilities=["torrent", "h:protean"],
            ability_names="Torrent / Protean (hidden)")
WOLF_TM = BASIC_TM + ["bulletseed", "seedbomb", "energyball", "gigadrain", "grassknot", "trailblaze", "solarbeam",
                      "sunnyday", "grassyterrain", "leafblade", "crunch", "firefang", "thunderfang", "icefang",
                      "bodyslam", "dig", "rockslide", "bulkup", "brickbreak", "roar", "howl", "uturn", "charm"]
WOLF_TM_ADULT = ["closecombat", "drainpunch", "superpower", "hammerarm", "poweruppunch", "focusblast", "leafstorm",
                 "woodhammer", "gigaimpact", "hyperbeam", "frenzyplant", "earthquake", "stoneedge"]
WOLF_EARLY = [(1, "tackle"), (1, "growl"), (4, "leafage"), (8, "bite"), (12, "razorleaf"), (15, "howl")]
BAT_TM = BASIC_TM + ["ember", "flamecharge", "flamethrower", "fireblast", "willowisp", "sunnyday", "heatwave",
                     "aerialace", "airslash", "acrobatics", "uturn", "fly", "roost", "defog", "tailwind", "leechlife",
                     "bite", "crunch", "nastyplot", "shadowball", "darkpulse", "confuseray", "screech"]
BAT_TM_ADULT = ["overheat", "hurricane", "bravebird", "gigaimpact", "hyperbeam", "blastburn", "mysticalfire",
                "hex", "nightshade"]
BAT_EARLY = [(1, "scratch"), (1, "leer"), (4, "ember"), (8, "gust"), (12, "bite"), (15, "flamecharge")]
FISH_TM = BASIC_TM + ["watergun", "waterpulse", "surf", "raindance", "chillingwater", "liquidation", "icefang",
                      "icebeam", "icywind", "crunch", "bite", "mudshot", "mudslap", "aquatail", "bulkup", "brickbreak",
                      "scaryface", "dive", "waterfall"]
FISH_TM_GROUND = ["bulldoze", "dig", "earthquake", "earthpower", "sandstorm", "stompingtantrum"]
FISH_TM_ADULT = ["hydropump", "wavecrash", "knockoff", "throatchop", "suckerpunch", "darkpulse", "nightslash",
                 "gigaimpact", "hyperbeam", "hydrocannon", "taunt", "foulplay"]
FISH_EARLY = [(1, "tackle"), (1, "leer"), (4, "watergun"), (8, "bite"), (12, "mudslap"), (15, "aquajet")]
STARTER_HOW = "One of the A. Fakemon starters: pick it at the starter screen (its own A. Fakemon page)."
SPECIES.update({
    "wigwoof": {
        "dex": 3072, "name": "Wigwoof", "line": "afakemon_wolf", "types": ["grass"], **WOLF,
        "stats": stats(50, 62, 45, 42, 45, 65), "ev": evs(speed=1), "exp": 62,
        "height": 5, "weight": 123, "shoulder": True, "walk": 0.32,
        "moves": WOLF_EARLY + [(17, "magicalleaf"), (20, "crunch"), (24, "leafblade"), (28, "bulkup")],
        "tm": WOLF_TM, "egg": ["playrough", "suckerpunch", "leechseed", "firefang"],
        "evolve": ("wolfevel", 16, ["doublekick"]),
        "drops": [("minecraft:wheat_seeds", "1-2", None), ("minecraft:yellow_dye", "0-1", None)],
        "entry": ("The blond tuft on its head is a clump of dry grass it never stops growing. It hides its eyes under "
                  "it when it is shy, and fluffs it up to look bigger when it wants to look tough."),
        "spawns": [route_spawn("wigwoof-wild", "ultra-rare", "5-15", 1.0, ["#cobblemon:is_forest", "#cobblemon:is_plains"])],
        "how": [STARTER_HOW, "Wild: very rare in forests and plains.", "Evolves into Wolfevel at level 16."],
    },
    "wolfevel": {
        "dex": 3073, "name": "Wolfevel", "line": "afakemon_wolf", "types": ["grass"], **WOLF,
        "stats": stats(65, 82, 60, 52, 58, 88), "ev": evs(speed=2), "exp": 142,
        "height": 13, "weight": 170, "shoulder": False, "walk": 0.36,
        "moves": WOLF_EARLY + [(1, "doublekick"), (16, "doublekick"), (20, "magicalleaf"), (24, "crunch"),
                               (28, "leafblade"), (32, "bulkup")],
        "tm": WOLF_TM, "egg": [], "evolve": ("lycanmoon", 36, ["drainpunch"]),
        "drops": [("minecraft:wheat_seeds", "1-3", None), ("minecraft:orange_dye", "0-1", None)],
        "entry": ("It has started walking on two legs and picks fights with anything bigger than itself, just to "
                  "prove it can. Its tail turns redder the angrier it gets."),
        "spawns": [],
        "how": ["Evolve Wigwoof at level 16. It learns Double Kick when it evolves.", "Evolves into Lycanmoon at level 36."],
    },
    "lycanmoon": {
        "dex": 3074, "name": "Lycanmoon", "line": "afakemon_wolf", "types": ["grass", "fighting"], **WOLF,
        "stats": stats(85, 125, 80, 65, 70, 105), "ev": evs(attack=3), "exp": 265,
        "height": 17, "weight": 1500, "shoulder": False, "walk": 0.38,
        "moves": WOLF_EARLY + [(1, "drainpunch"), (1, "powerwhip"), (16, "doublekick"), (20, "magicalleaf"),
                               (24, "crunch"), (28, "leafblade"), (32, "bulkup"), (36, "drainpunch"),
                               (42, "powerwhip"), (48, "closecombat"), (54, "woodhammer")],
        "tm": WOLF_TM + WOLF_TM_ADULT, "egg": [], "evolve": None,
        "drops": [("minecraft:vine", "1-3", None), ("minecraft:wheat_seeds", "1-3", None)],
        "entry": ("It ropes its opponents with a vine lasso and pulls them into the reach of its fists. Under a full "
                  "moon it howls so loudly that every Wigwoof for miles answers."),
        "spawns": [],
        "how": ["Evolve Wolfevel at level 36. It learns Drain Punch when it evolves."],
    },
    "sounflame": {
        "dex": 3075, "name": "Sounflame", "line": "afakemon_bat", "types": ["fire", "flying"], **BAT,
        "stats": stats(45, 50, 40, 60, 45, 69), "ev": evs(speed=1), "exp": 62,
        "height": 3, "weight": 75, "shoulder": True, "walk": 0.3, "fly": True,
        "moves": BAT_EARLY + [(17, "airslash"), (20, "leechlife"), (24, "flamethrower"), (28, "nastyplot")],
        "tm": BAT_TM, "egg": ["heatwave", "screech", "hypnosis", "nightshade"],
        "evolve": ("operbat", 16, ["confuseray"]),
        "drops": [("minecraft:blaze_powder", "0-1", None), ("minecraft:orange_dye", "0-1", None)],
        "entry": ("Its huge ears hear the crackle of a campfire from a mile away. It sneaks up to warm its wings by "
                  "the flames and steals the sparks to feed its own."),
        "spawns": [route_spawn("sounflame-wild", "ultra-rare", "5-15", 1.0,
                               ["#cobblemon:is_badlands", "#cobblemon:is_savanna", "#cobblemon:is_desert"])],
        "how": [STARTER_HOW, "Wild: very rare in badlands, savannas and deserts.", "Evolves into Operbat at level 16."],
    },
    "operbat": {
        "dex": 3076, "name": "Operbat", "line": "afakemon_bat", "types": ["fire", "flying"], **BAT,
        "stats": stats(60, 64, 55, 82, 60, 84), "ev": evs(special_attack=1, speed=1), "exp": 142,
        "height": 9, "weight": 100, "shoulder": False, "walk": 0.32, "fly": True,
        "moves": BAT_EARLY + [(1, "confuseray"), (16, "confuseray"), (20, "airslash"), (24, "leechlife"),
                              (28, "flamethrower"), (32, "nastyplot")],
        "tm": BAT_TM, "egg": [], "evolve": ("nosfiretu", 36, ["bitterblade"]),
        "drops": [("minecraft:blaze_powder", "0-2", None), ("minecraft:white_wool", "0-1", None)],
        "entry": ("It hides its face behind a golden mask and performs for anyone who will listen, singing in a "
                  "voice so high that windows crack. It never takes the mask off."),
        "spawns": [],
        "how": ["Evolve Sounflame at level 16. It learns Confuse Ray when it evolves.", "Evolves into Nosfiretu at level 36."],
    },
    "nosfiretu": {
        "dex": 3077, "name": "Nosfiretu", "line": "afakemon_bat", "types": ["fire", "flying"], **BAT,
        "stats": stats(78, 80, 70, 115, 82, 105), "ev": evs(special_attack=3), "exp": 265,
        "height": 18, "weight": 800, "shoulder": False, "walk": 0.34, "fly": True,
        "moves": BAT_EARLY + [(1, "bitterblade"), (16, "confuseray"), (20, "airslash"), (24, "leechlife"),
                              (28, "flamethrower"), (32, "nastyplot"), (36, "bitterblade"), (42, "hurricane"),
                              (48, "heatwave"), (54, "overheat")],
        "tm": BAT_TM + BAT_TM_ADULT, "egg": [], "evolve": None,
        "drops": [("minecraft:blaze_powder", "1-2", None), ("minecraft:gold_nugget", "1-3", None)],
        "entry": ("It wraps itself in its wings like a cape and stands perfectly still in the dark, until something "
                  "warm passes by. Then it drinks the heat from its prey, leaving it shivering."),
        "spawns": [],
        "how": ["Evolve Operbat at level 36. It learns Bitter Blade when it evolves."],
    },
    "fangfosh": {
        "dex": 3078, "name": "Fangfosh", "line": "afakemon_fish", "types": ["water"], **FISH,
        "stats": stats(50, 58, 50, 45, 46, 60), "ev": evs(attack=1), "exp": 62,
        "height": 2, "weight": 23, "shoulder": True, "walk": 0.24,
        "moves": FISH_EARLY + [(17, "chillingwater"), (20, "crunch"), (24, "aquatail"), (28, "scaryface")],
        "tm": FISH_TM, "egg": ["suckerpunch", "pursuit", "yawn", "aquaring"],
        "evolve": ("fishugly", 16, ["mudshot"]),
        "drops": [("minecraft:cod", "0-1", None), ("minecraft:bone_meal", "0-1", None)],
        "entry": ("It is always grinning like that, even when it is scared, which makes it very hard to tell what "
                  "it is feeling. It hops out of the water on its little legs to bite at ankles."),
        "spawns": [route_spawn("fangfosh-wild", "ultra-rare", "5-15", 1.0, ["#cobblemon:is_river", "#cobblemon:is_swamp"])],
        "how": [STARTER_HOW, "Wild: very rare by rivers and in swamps.", "Evolves into Fishugly at level 16."],
    },
    "fishugly": {
        "dex": 3079, "name": "Fishugly", "line": "afakemon_fish", "types": ["water", "ground"], **FISH,
        "stats": stats(68, 80, 72, 55, 60, 70), "ev": evs(attack=1, defence=1), "exp": 142,
        "height": 8, "weight": 60, "shoulder": False, "walk": 0.3,
        "moves": FISH_EARLY + [(1, "mudshot"), (16, "mudshot"), (20, "chillingwater"), (24, "crunch"),
                               (28, "bulldoze"), (32, "liquidation")],
        "tm": FISH_TM + FISH_TM_GROUND, "egg": [], "evolve": ("creepish", 36, ["throatchop"]),
        "drops": [("minecraft:cod", "0-2", None), ("minecraft:clay_ball", "0-2", None)],
        "entry": ("It wanders the riverbanks on its long fin-legs, staring at everything with its unblinking eyes. "
                  "It buries itself in the mud to sleep, with only its grin showing."),
        "spawns": [],
        "how": ["Evolve Fangfosh at level 16. It learns Mud Shot when it evolves.", "Evolves into Creepish at level 36."],
    },
    "creepish": {
        "dex": 3080, "name": "Creepish", "line": "afakemon_fish", "types": ["water", "dark"], **FISH,
        "stats": stats(88, 115, 85, 70, 75, 97), "ev": evs(attack=2, speed=1), "exp": 265,
        "height": 15, "weight": 900, "shoulder": False, "walk": 0.34,
        "moves": FISH_EARLY + [(1, "throatchop"), (16, "mudshot"), (20, "chillingwater"), (24, "crunch"),
                               (28, "liquidation"), (32, "scaryface"), (36, "throatchop"), (42, "knockoff"),
                               (48, "wavecrash"), (54, "suckerpunch")],
        "tm": FISH_TM + FISH_TM_ADULT, "egg": [], "evolve": None,
        "drops": [("minecraft:cod", "1-2", None), ("minecraft:ink_sac", "1-2", None)],
        "entry": ("It lurks in dark lagoons with only its frill above the water. When it spreads the frill and raises "
                  "its arms, even large Pokémon back away."),
        "spawns": [],
        "how": ["Evolve Fishugly at level 36. It learns Throat Chop when it evolves."],
    },
})
LINES["afakemon_wolf"] = ["wigwoof", "wolfevel", "lycanmoon"]
LINES["afakemon_bat"] = ["sounflame", "operbat", "nosfiretu"]
LINES["afakemon_fish"] = ["fangfosh", "fishugly", "creepish"]

# Phanturn: Lanturn's ghostly evolution (the user's art, artist and name not given; the name is ours)
SPECIES.update({
    "phanturn": {
        "dex": 3081, "name": "Phanturn", "line": "phantom_lure", "types": ["ghost", "electric"],
        "male": 0.5, "egg_groups": ["water_2"], "friendship": 50, "catch": 45, "growth": "slow",
        "abilities": ["voltabsorb", "cursedbody", "h:illuminate"],
        "ability_names": "Volt Absorb / Cursed Body / Illuminate (hidden)",
        "stats": stats(135, 60, 70, 115, 90, 70), "ev": evs(hp=2, special_attack=1), "exp": 250,
        "height": 16, "weight": 300, "shoulder": False, "walk": 0.3, "fly": True,
        "pre": "cobblemon:lanturn",
        # Lanturn evolves when a Reaper Cloth is used on it (Dusclops' ghostly evolution item)
        "evolves_from": ("cobblemon:lanturn", "lanturn_phanturn",
                         {"id": "lanturn_phanturn", "variant": "item_interact", "result": "cobbleeffort:phanturn",
                          "consumeHeldItem": False, "learnableMoves": ["hex"],
                          "requiredContext": "cobblemon:reaper_cloth"}),
        "moves": [(1, "astonish"), (1, "hex"), (1, "supersonic"), (1, "thunderwave"), (1, "spark"),
                  (1, "confuseray"), (6, "electroball"), (12, "bite"), (18, "nightshade"), (24, "charge"),
                  (30, "shadowball"), (36, "discharge"), (42, "crunch"), (48, "thunderbolt"), (54, "poltergeist"),
                  (60, "zapcannon")],
        "tm": BASIC_TM + ["thunderbolt", "thunder", "voltswitch", "electroball", "chargebeam", "discharge",
                          "wildcharge", "thunderfang", "electricterrain", "raindance", "shadowball", "hex",
                          "nightshade", "willowisp", "confuseray", "painsplit", "trick", "phantomforce",
                          "shadowclaw", "darkpulse", "crunch", "icebeam", "scald", "surf", "hydropump",
                          "dazzlinggleam", "gigaimpact", "hyperbeam"],
        "egg": [], "evolve": None,
        "drops": [("minecraft:glow_ink_sac", "1-2", None), ("minecraft:gold_nugget", "1-3", None),
                  ("cobblemon:spell_tag", None, 5.0)],
        "entry": ("It drifts up out of the deep at night, trailing glowing pearls. Lost sailors follow the light of "
                  "its little golden lure, thinking it is a lantern on the shore, and are never seen again."),
        "spawns": [],
        "how": ["Use a Reaper Cloth on a Lanturn. It learns Hex when it evolves."],
    },
})
LINES["phantom_lure"] = ["phanturn"]

# Boracle and Sunflare: evolutions for Grumpig and Sunflora (the user's art, artists and names not given; names ours)
SPECIES.update({
    "boracle": {
        "dex": 3082, "name": "Boracle", "line": "fortune_pig", "types": ["psychic"],
        "male": 0.5, "egg_groups": ["field"], "friendship": 50, "catch": 45, "growth": "fast",
        "abilities": ["forewarn", "thickfat", "h:owntempo"],
        "ability_names": "Forewarn / Thick Fat / Own Tempo (hidden)",
        "stats": stats(100, 50, 80, 125, 130, 65), "ev": evs(special_attack=1, special_defence=2), "exp": 250,
        "height": 15, "weight": 1450, "shoulder": False, "walk": 0.3,
        "pre": "cobblemon:grumpig",
        # Grumpig evolves at level 45 or more while holding a Twisted Spoon (used up; permanent, like Happiny's)
        "evolves_from": ("cobblemon:grumpig", "grumpig_boracle",
                         {"id": "grumpig_boracle", "variant": "level_up", "result": "cobbleeffort:boracle",
                          "consumeHeldItem": True, "permanent": True, "learnableMoves": ["futuresight"],
                          "requirements": [{"variant": "level", "minLevel": 45},
                                           {"variant": "held_item", "itemCondition": "cobblemon:twisted_spoon"}]}),
        "moves": [(1, "splash"), (1, "futuresight"), (1, "psybeam"), (1, "teeterdance"), (5, "confusion"),
                  (10, "rest"), (15, "snore"), (20, "zenheadbutt"), (25, "powergem"), (30, "psychic"), (35, "bounce"),
                  (40, "calmmind"), (45, "futuresight"), (50, "storedpower"), (55, "psyshock"), (60, "trickroom")],
        "tm": BASIC_TM + ["psychic", "psyshock", "calmmind", "trickroom", "shadowball", "powergem", "dazzlinggleam",
                          "energyball", "focusblast", "icywind", "taunt", "trick", "lightscreen", "reflect",
                          "magicroom", "wonderroom", "nastyplot", "storedpower", "bodyslam", "bounce",
                          "gigaimpact", "hyperbeam", "expandingforce", "psychicterrain"],
        "egg": [], "evolve": None,
        "drops": [("minecraft:amethyst_shard", "1-2", None), ("minecraft:porkchop", "0-1", None),
                  ("cobblemon:twisted_spoon", None, 2.5)],
        "entry": ("It gazes into its crystal ball and tells the fortunes of anyone who brings it food. Its "
                  "predictions are always right, though it is careful to say only the good ones out loud."),
        "spawns": [],
        "how": ["Level up a Grumpig at level 45 or higher while it holds a Twisted Spoon (the spoon is used up). "
                "It learns Future Sight when it evolves."],
    },
    "sunflare": {
        "dex": 3083, "name": "Sunflare", "line": "blaze_bloom", "types": ["grass", "fire"],
        "male": 0.5, "egg_groups": ["grass"], "friendship": 50, "catch": 60, "growth": "medium_slow",
        "abilities": ["solarpower", "chlorophyll", "h:drought"],
        "ability_names": "Solar Power / Chlorophyll / Drought (hidden)",
        "stats": stats(85, 80, 70, 130, 95, 65), "ev": evs(special_attack=3), "exp": 230,
        "height": 15, "weight": 220, "shoulder": False, "walk": 0.24,
        "pre": "cobblemon:sunflora",
        # Sunflora evolves when a Fire Stone is used on it
        "evolves_from": ("cobblemon:sunflora", "sunflora_sunflare",
                         {"id": "sunflora_sunflare", "variant": "item_interact", "result": "cobbleeffort:sunflare",
                          "consumeHeldItem": False, "learnableMoves": ["heatwave"],
                          "requiredContext": "cobblemon:fire_stone"}),
        "moves": [(1, "absorb"), (1, "growth"), (1, "heatwave"), (1, "ember"), (5, "megadrain"), (10, "flamecharge"),
                  (15, "razorleaf"), (20, "sunnyday"), (25, "gigadrain"), (30, "flamethrower"), (35, "petaldance"),
                  (40, "synthesis"), (45, "heatwave"), (50, "solarbeam"), (55, "leafstorm"), (60, "overheat")],
        "tm": BASIC_TM + ["solarbeam", "solarblade", "energyball", "gigadrain", "leafstorm", "grassknot", "sunnyday",
                          "flamethrower", "fireblast", "heatwave", "overheat", "willowisp", "earthpower",
                          "weatherball", "grassyterrain", "seedbomb", "bulletseed", "trailblaze", "flamecharge",
                          "dazzlinggleam", "gigaimpact", "hyperbeam"],
        "egg": [], "evolve": None,
        "drops": [("minecraft:sunflower", "1-2", None), ("minecraft:wheat_seeds", "1-3", None),
                  ("minecraft:blaze_powder", "0-1", None)],
        "entry": ("On the hottest days of summer its petals burst into flame. It turns its burning face to follow the "
                  "sun across the sky and stores so much heat that it glows all through the night."),
        "spawns": [],
        "how": ["Use a Fire Stone on a Sunflora. It learns Heat Wave when it evolves."],
    },
})
LINES["fortune_pig"] = ["boracle"]
LINES["blaze_bloom"] = ["sunflare"]

# the second A. Fakemon starter trio (water monkeys, grass songbirds, fire dogs): art of the A. Fakemon fanpage
# (@a.fakemon), names and types from its art; their own page on the starter screen (FAKEMON_STARTERS_2)
MONKEY = dict(TRIO, egg_groups=["field", "water_1"], abilities=["torrent", "h:ironfist"],
              ability_names="Torrent / Iron Fist (hidden)")
SONG = dict(TRIO, egg_groups=["flying", "grass"], abilities=["overgrow", "h:punkrock"],
            ability_names="Overgrow / Punk Rock (hidden)")
DOG = dict(TRIO, egg_groups=["field"], abilities=["blaze", "h:strongjaw"],
           ability_names="Blaze / Strong Jaw (hidden)")
MONKEY_TM = BASIC_TM + ["watergun", "waterpulse", "surf", "raindance", "chillingwater", "liquidation", "aquatail",
                        "brickbreak", "bulkup", "drainpunch", "icepunch", "thunderpunch", "firepunch", "uturn",
                        "acrobatics", "knockoff", "taunt", "yawn", "bodyslam", "dig"]
MONKEY_TM_ADULT = ["closecombat", "hydropump", "wavecrash", "hammerarm", "focusblast", "superpower", "gigaimpact",
                   "hyperbeam", "hydrocannon", "bodypress", "slackoff"]
MONKEY_EARLY = [(1, "scratch"), (1, "leer"), (4, "watergun"), (8, "furyswipes"), (12, "bubblebeam"), (15, "workup")]
SONG_TM = BASIC_TM + ["bulletseed", "seedbomb", "energyball", "gigadrain", "grassknot", "trailblaze", "sunnyday",
                      "grassyterrain", "hypervoice", "round", "echoedvoice", "aerialace", "airslash", "acrobatics",
                      "uturn", "roost", "tailwind", "psychic", "psyshock", "calmmind", "dazzlinggleam", "charm"]
SONG_TM_ADULT = ["leafstorm", "solarbeam", "boomburst", "expandingforce", "futuresight", "hurricane", "gigaimpact",
                 "hyperbeam", "frenzyplant", "psychicterrain", "nastyplot"]
SONG_EARLY = [(1, "peck"), (1, "growl"), (4, "leafage"), (8, "sing"), (12, "magicalleaf"), (15, "disarmingvoice")]
DOG_TM = BASIC_TM + ["ember", "flamecharge", "flamethrower", "fireblast", "firefang", "willowisp", "sunnyday",
                     "crunch", "bite", "thunderfang", "firepunch", "thunderpunch", "bulkup", "roar", "howl",
                     "bodyslam", "playrough", "wildcharge", "dig", "uturn"]
DOG_TM_ADULT = ["flareblitz", "overheat", "shadowball", "shadowclaw", "phantomforce", "poltergeist", "hex",
                "nightshade", "gigaimpact", "hyperbeam", "blastburn", "heatwave", "psychicfangs", "closecombat"]
DOG_EARLY = [(1, "tackle"), (1, "growl"), (4, "ember"), (8, "bite"), (12, "flamewheel"), (15, "roar")]
STARTER2_HOW = "One of the second A. Fakemon trio's starters: pick it at the starter screen (its A. Fakemon II page)."
SPECIES.update({
    "brenkey": {
        "dex": 3084, "name": "Brenkey", "line": "afakemon_monkey", "types": ["water"], **MONKEY,
        "stats": stats(48, 60, 45, 45, 45, 66), "ev": evs(speed=1), "exp": 62,
        "height": 5, "weight": 98, "shoulder": True, "walk": 0.3,
        "moves": MONKEY_EARLY + [(17, "aquajet"), (20, "brickbreak"), (24, "waterpulse"), (28, "yawn")],
        "tm": MONKEY_TM, "egg": ["fakeout", "yawn", "aquaring", "machpunch"],
        "evolve": ("splakey", 16, ["machpunch"]),
        "drops": [("minecraft:bamboo", "1-2", None), ("minecraft:kelp", "0-1", None)],
        "entry": ("It sips water up through its bamboo straw and squirts it at anyone who bothers it. It acts tough, "
                  "but it would much rather be napping."),
        "spawns": [route_spawn("brenkey-wild", "ultra-rare", "5-15", 1.0, ["#cobblemon:is_jungle", "#cobblemon:is_beach"])],
        "how": [STARTER2_HOW, "Wild: very rare in jungles and on beaches.", "Evolves into Splakey at level 16."],
    },
    "splakey": {
        "dex": 3085, "name": "Splakey", "line": "afakemon_monkey", "types": ["water"], **MONKEY,
        "stats": stats(64, 82, 58, 55, 58, 88), "ev": evs(attack=1, speed=1), "exp": 142,
        "height": 11, "weight": 290, "shoulder": False, "walk": 0.36,
        "moves": MONKEY_EARLY + [(1, "machpunch"), (16, "machpunch"), (20, "aquajet"), (24, "brickbreak"),
                                 (28, "waterpulse"), (32, "bulkup")],
        "tm": MONKEY_TM, "egg": [], "evolve": ("slackey", 36, ["slackoff"]),
        "drops": [("minecraft:bamboo", "1-3", None), ("minecraft:kelp", "1-2", None)],
        "entry": ("It strikes a pose after every splash, dripping and proud. It practises its moves in rivers and "
                  "waterfalls for hours, then sleeps for the rest of the day."),
        "spawns": [],
        "how": ["Evolve Brenkey at level 16. It learns Mach Punch when it evolves.", "Evolves into Slackey at level 36."],
    },
    "slackey": {
        "dex": 3086, "name": "Slackey", "line": "afakemon_monkey", "types": ["water", "fighting"], **MONKEY,
        "stats": stats(100, 125, 90, 60, 75, 80), "ev": evs(hp=1, attack=2), "exp": 265,
        "height": 17, "weight": 1600, "shoulder": False, "walk": 0.26,
        "moves": MONKEY_EARLY + [(1, "slackoff"), (16, "machpunch"), (20, "aquajet"), (24, "brickbreak"),
                                 (28, "waterpulse"), (32, "bulkup"), (36, "slackoff"), (42, "liquidation"),
                                 (48, "drainpunch"), (54, "wavecrash"), (60, "closecombat")],
        "tm": MONKEY_TM + MONKEY_TM_ADULT, "egg": [], "evolve": None,
        "drops": [("minecraft:kelp", "1-3", None), ("minecraft:sponge", None, 2.5)],
        "entry": ("It spends its days floating in its swim ring and only moves when something gets close enough to "
                  "punch. One lazy swipe of its arm sends a wave over the whole lake."),
        "spawns": [],
        "how": ["Evolve Splakey at level 36. It learns Slack Off when it evolves."],
    },
    "whissant": {
        "dex": 3087, "name": "Whissant", "line": "afakemon_songbird", "types": ["grass"], **SONG,
        "stats": stats(45, 45, 50, 64, 55, 50), "ev": evs(special_attack=1), "exp": 62,
        "height": 4, "weight": 30, "shoulder": True, "walk": 0.26,
        "moves": SONG_EARLY + [(17, "gigadrain"), (20, "hypervoice"), (24, "synthesis"), (28, "calmmind")],
        "tm": SONG_TM, "egg": ["perishsong", "teeterdance", "featherdance", "leechseed"],
        "evolve": ("arpsant", 16, ["confusion"]),
        "drops": [("minecraft:feather", "1-2", None), ("minecraft:wheat_seeds", "0-1", None)],
        "entry": ("It whistles through its leafy wing all day long. It never plays the same tune twice, and it gets "
                  "very smug when other Pokémon stop to listen."),
        "spawns": [route_spawn("whissant-wild", "ultra-rare", "5-15", 1.0, ["#cobblemon:is_forest", "#cobblemon:is_plains"])],
        "how": [STARTER2_HOW, "Wild: very rare in forests and plains.", "Evolves into Arpsant at level 16."],
    },
    "arpsant": {
        "dex": 3088, "name": "Arpsant", "line": "afakemon_songbird", "types": ["grass", "psychic"], **SONG,
        "stats": stats(60, 55, 60, 90, 75, 65), "ev": evs(special_attack=2), "exp": 142,
        "height": 10, "weight": 140, "shoulder": False, "walk": 0.3,
        "moves": SONG_EARLY + [(1, "confusion"), (16, "confusion"), (20, "psybeam"), (24, "gigadrain"),
                               (28, "hypervoice"), (32, "calmmind")],
        "tm": SONG_TM, "egg": [], "evolve": ("violinisant", 36, ["psychicnoise"]),
        "drops": [("minecraft:feather", "1-3", None), ("minecraft:stick", "0-2", None)],
        "entry": ("It strings a curved twig with leaves to make a harp. Its music calms angry Pokémon, and the "
                  "leaves it plays on glow faintly when it is in a good mood."),
        "spawns": [],
        "how": ["Evolve Whissant at level 16. It learns Confusion when it evolves.", "Evolves into Violinisant at level 36."],
    },
    "violinisant": {
        "dex": 3089, "name": "Violinisant", "line": "afakemon_songbird", "types": ["grass", "psychic"], **SONG,
        "stats": stats(76, 60, 75, 125, 94, 100), "ev": evs(special_attack=3), "exp": 265,
        "height": 16, "weight": 380, "shoulder": False, "walk": 0.34,
        "moves": SONG_EARLY + [(1, "psychicnoise"), (16, "confusion"), (20, "psybeam"), (24, "gigadrain"),
                               (28, "hypervoice"), (32, "calmmind"), (36, "psychicnoise"), (42, "leafstorm"),
                               (48, "psychic"), (54, "boomburst"), (60, "perishsong")],
        "tm": SONG_TM + SONG_TM_ADULT, "egg": [], "evolve": None,
        "drops": [("minecraft:feather", "2-3", None), ("minecraft:stick", "1-2", None),
                  ("minecraft:note_block", None, 2.0)],
        "entry": ("It plays its long beak like a violin, drawing a twig across it as a bow. Its performances move "
                  "listeners to tears, and those who heckle it find themselves unable to stop dancing."),
        "spawns": [],
        "how": ["Evolve Arpsant at level 36. It learns Psychic Noise when it evolves."],
    },
    "flachiko": {
        "dex": 3090, "name": "Flachiko", "line": "afakemon_hound", "types": ["fire"], **DOG,
        "stats": stats(50, 64, 50, 40, 45, 60), "ev": evs(attack=1), "exp": 62,
        "height": 4, "weight": 72, "shoulder": True, "walk": 0.3,
        "moves": DOG_EARLY + [(17, "firefang"), (20, "crunch"), (24, "firepunch"), (28, "bulkup")],
        "tm": DOG_TM, "egg": ["howl", "playrough", "suckerpunch", "thunderfang"],
        "evolve": ("blaxer", 16, ["firefang"]),
        "drops": [("minecraft:bone", "0-1", None), ("minecraft:blaze_powder", "0-1", None)],
        "entry": ("It scowls at everyone it meets, but its flame tail wags uncontrollably when it is happy. Its fur "
                  "is warm enough to sleep against on cold nights."),
        "spawns": [route_spawn("flachiko-wild", "ultra-rare", "5-15", 1.0, ["#cobblemon:is_plains", "#cobblemon:is_savanna"])],
        "how": [STARTER2_HOW, "Wild: very rare in plains and savannas.", "Evolves into Blaxer at level 16."],
    },
    "blaxer": {
        "dex": 3091, "name": "Blaxer", "line": "afakemon_hound", "types": ["fire"], **DOG,
        "stats": stats(64, 92, 62, 48, 55, 84), "ev": evs(attack=2), "exp": 142,
        "height": 10, "weight": 300, "shoulder": False, "walk": 0.4,
        "moves": DOG_EARLY + [(1, "firefang"), (16, "firefang"), (20, "crunch"), (24, "firepunch"),
                              (28, "thunderpunch"), (32, "bulkup")],
        "tm": DOG_TM, "egg": [], "evolve": ("cerbego", 36, ["infernalparade"]),
        "drops": [("minecraft:bone", "0-2", None), ("minecraft:blaze_powder", "0-2", None)],
        "entry": ("It bounds into battle and boxes with its front paws, faster than the eye can follow. The spiked "
                  "collar round its neck grows from its own fur."),
        "spawns": [],
        "how": ["Evolve Flachiko at level 16. It learns Fire Fang when it evolves.", "Evolves into Cerbego at level 36."],
    },
    "cerbego": {
        "dex": 3092, "name": "Cerbego", "line": "afakemon_hound", "types": ["fire", "ghost"], **DOG,
        "stats": stats(90, 120, 85, 85, 70, 80), "ev": evs(attack=3), "exp": 265,
        "height": 18, "weight": 1800, "shoulder": False, "walk": 0.38,
        "moves": DOG_EARLY + [(1, "infernalparade"), (16, "firefang"), (20, "crunch"), (24, "firepunch"),
                              (28, "thunderpunch"), (32, "bulkup"), (36, "infernalparade"), (42, "shadowclaw"),
                              (48, "flareblitz"), (54, "phantomforce"), (60, "overheat")],
        "tm": DOG_TM + DOG_TM_ADULT, "egg": [], "evolve": None,
        "drops": [("minecraft:bone", "1-3", None), ("minecraft:blaze_powder", "1-2", None),
                  ("cobblemon:spell_tag", None, 5.0)],
        "entry": ("It guards the way to the land of the dead. The souls it has turned back burn beside it as purple "
                  "ghost-fire, and in battle they flare up as two more heads."),
        "spawns": [],
        "how": ["Evolve Blaxer at level 36. It learns Infernal Parade when it evolves."],
    },
})
LINES["afakemon_monkey"] = ["brenkey", "splakey", "slackey"]
LINES["afakemon_songbird"] = ["whissant", "arpsant", "violinisant"]
LINES["afakemon_hound"] = ["flachiko", "blaxer", "cerbego"]

# Magnalien: the CobbleEffortian (UFO) Magneton's evolution, after the A. Fakemon fanpage's art (its name)
SPECIES.update({
    "magnalien": {
        "dex": 3093, "name": "Magnalien", "line": "mothership", "types": ["electric", "psychic"],
        "male": -1, "egg_groups": ["mineral"], "friendship": 50, "catch": 30, "growth": "medium_fast",
        "abilities": ["levitate", "analytic", "h:telepathy"],
        "ability_names": "Levitate / Analytic / Telepathy (hidden)",
        "stats": stats(75, 60, 105, 135, 100, 60), "ev": evs(special_attack=3), "exp": 268,
        "height": 22, "weight": 1900, "shoulder": False, "walk": 0.26, "fly": True,
        "pre": "magneton cobbleeffortian",
        "moves": [(1, "tackle"), (1, "thundershock"), (1, "confusion"), (1, "supersonic"), (1, "thunderwave"),
                  (1, "psychic"), (1, "electricterrain"), (12, "electroball"), (16, "psybeam"), (20, "spark"),
                  (24, "confuseray"), (28, "magnetrise"), (34, "psychic"), (40, "discharge"), (46, "futuresight"),
                  (52, "lightscreen"), (58, "lockon"), (64, "zapcannon"), (70, "expandingforce")],
        "tm": BASIC_TM + ["thunderbolt", "thunder", "voltswitch", "electroball", "chargebeam", "discharge",
                          "electricterrain", "raindance", "psychic", "psyshock", "calmmind", "futuresight",
                          "shadowball", "dazzlinggleam", "trickroom", "storedpower", "psychicterrain",
                          "expandingforce", "lightscreen", "reflect", "triattack", "gigaimpact", "hyperbeam",
                          "magnetrise", "eerieimpulse"],
        "egg": [], "evolve": None,
        "drops": [("minecraft:iron_ingot", "1-3", None), ("minecraft:redstone", "2-4", None),
                  ("minecraft:glowstone_dust", "1-3", None)],
        "entry": ("A mothership that carries the little saucers it was formed from docked round its rim. It hovers "
                  "silently over fields at night, and whatever its rainbow beam touches is never quite where it was "
                  "left in the morning."),
        "spawns": [],
        "how": ["Evolve a CobbleEffortian Magneton at level 45. It learns Psychic when it evolves."],
    },
})
LINES["mothership"] = ["magnalien"]

# the onion line (Tearion, Shallorn, Pungallium): after the A. Fakemon fanpage's art, names ours
ONION = dict(egg_groups=["grass"], male=0.5, friendship=50, growth="medium_slow",
             abilities=["stench", "harvest", "h:aftermath"], ability_names="Stench / Harvest / Aftermath (hidden)")
ONION_TM = BASIC_TM + ["bulletseed", "seedbomb", "energyball", "gigadrain", "grassknot", "trailblaze", "sunnyday",
                       "grassyterrain", "sludgebomb", "venoshock", "acidspray", "toxicspikes", "faketears",
                       "sleeppowder", "stunspore", "poisonpowder", "synthesis", "charm"]
ONION_TM_ADULT = ["sludgewave", "solarbeam", "leafstorm", "petalblizzard", "gunkshot", "toxic", "gigaimpact",
                  "hyperbeam", "dazzlinggleam"]
ONION_EARLY = [(1, "absorb"), (1, "growl"), (4, "faketears"), (8, "poisonpowder"), (12, "megadrain"),
               (16, "acid")]
ONION_WILD = ["#cobblemon:is_plains", "#cobblemon:is_grassland", "#cobblemon:is_forest"]
SPECIES.update({
    "tearion": {
        "dex": 3094, "name": "Tearion", "line": "onion", "types": ["grass"], **ONION, "catch": 190,
        "stats": stats(40, 35, 45, 45, 40, 30), "ev": evs(special_attack=1), "exp": 52,
        "height": 4, "weight": 25, "shoulder": True, "walk": 0.24,
        "moves": ONION_EARLY,
        "tm": ONION_TM, "egg": ["leechseed", "ingrain", "tearfullook", "strengthsap"],
        "evolve": ("shallorn", 18, ["sludge"]),
        "drops": [("minecraft:wheat_seeds", "1-2", None), ("minecraft:white_dye", "0-1", None)],
        "entry": ("It cries all the time, and so does everyone standing near it. It buries itself up to its leaves in "
                  "garden soil and sobs quietly when it is pulled up."),
        "spawns": [route_spawn("tearion-wild", "common", "3-18", 7.0, ONION_WILD)],
        "how": ["Wild: common in plains, grasslands and forests.", "Evolves into Shallorn at level 18."],
    },
    "shallorn": {
        "dex": 3095, "name": "Shallorn", "line": "onion", "types": ["grass", "poison"], **ONION, "catch": 120,
        "stats": stats(60, 50, 70, 70, 65, 40), "ev": evs(special_attack=1, special_defence=1), "exp": 138,
        "height": 9, "weight": 210, "shoulder": False, "walk": 0.2,
        "moves": ONION_EARLY + [(1, "sludge"), (18, "sludge"), (22, "stunspore"), (26, "gigadrain"),
                                (30, "venoshock"), (34, "synthesis")],
        "tm": ONION_TM, "egg": [], "evolve": ("pungallium", 34, ["petaldance"]),
        "drops": [("minecraft:wheat_seeds", "1-3", None), ("minecraft:brown_dye", "0-1", None)],
        "entry": ("It has stopped crying and grown gloomy instead, drooping its leaves over its face and sighing "
                  "into its moustache. The faint stink around it keeps everyone at a polite distance."),
        "spawns": [route_spawn("shallorn-wild", "uncommon", "18-34", 2.0, ONION_WILD + ["#cobblemon:is_swamp"])],
        "how": ["Evolve Tearion at level 18. It learns Sludge when it evolves.", "Wild: uncommon in plains, grasslands, "
                "forests and swamps.", "Evolves into Pungallium at level 34."],
    },
    "pungallium": {
        "dex": 3096, "name": "Pungallium", "line": "onion", "types": ["grass", "poison"], **ONION, "catch": 45,
        "stats": stats(85, 65, 90, 110, 95, 45), "ev": evs(special_attack=2, special_defence=1), "exp": 240,
        "height": 12, "weight": 480, "shoulder": False, "walk": 0.22,
        "moves": ONION_EARLY + [(1, "petaldance"), (18, "sludge"), (22, "stunspore"), (26, "gigadrain"),
                                (30, "venoshock"), (34, "petaldance"), (40, "sludgebomb"), (46, "petalblizzard"),
                                (52, "toxic"), (58, "sludgewave")],
        "tm": ONION_TM + ONION_TM_ADULT, "egg": [], "evolve": None,
        "drops": [("minecraft:purple_dye", "1-2", None), ("minecraft:wheat_seeds", "1-3", None),
                  ("minecraft:allium", "1-2", None)],
        "entry": ("Its great flower-head smells so strongly that its own eyes stream with tears and its tongue hangs "
                  "out in disgust. Bug Pokémon that come to feed on its nectar fall from the air in a faint."),
        "spawns": [route_spawn("pungallium-wild", "rare", "34-50", 0.6, ["#cobblemon:is_swamp", "#cobblemon:is_forest"])],
        "how": ["Evolve Shallorn at level 34. It learns Petal Dance when it evolves.", "Wild: rare in swamps and forests."],
    },
})
LINES["onion"] = ["tearion", "shallorn", "pungallium"]

# --- the Nicodex: 19 Pokémon of the Ashtray Wastes (CobbleEffort: Kanto), one per type; the user's designs, names,
# concepts and Pokédex entries; signature abilities/moves in nico_battle.py ---------------------------------------
ASHTRAY = ["#cobbleeffort_kanto:is_ashtray"]
NICO = dict(friendship=50, growth="medium_fast")
NICO_HOW = "Wild: {} in the Ashtray Wastes (an overworld biome added by CobbleEffort: Kanto)."


def nico_spawn(sid, bucket, level, weight):
    return route_spawn(sid, bucket, level, weight, ASHTRAY)


SPECIES.update({
    "nicotiny": {
        "dex": 3097, "name": "Nicotiny", "line": "nico_seedling", "types": ["grass"], **NICO, "catch": 190,
        "male": 0.5, "egg_groups": ["grass"],
        "abilities": ["pestdeterrent", "chlorophyll", "h:effectspore"],
        "ability_names": "Pest Deterrent / Chlorophyll / Effect Spore (hidden)",
        "stats": stats(50, 40, 55, 70, 75, 60), "ev": evs(special_defence=1), "exp": 64,
        "height": 3, "weight": 8, "shoulder": True, "walk": 0.24,
        "moves": [(1, "absorb"), (1, "growth"), (5, "poisonpowder"), (9, "megadrain"), (13, "stunspore"),
                  (17, "leechseed"), (21, "gigadrain"), (25, "toxic"), (29, "synthesis"), (33, "energyball"),
                  (37, "sleeppowder"), (41, "leafstorm")],
        "tm": BASIC_TM + ["energyball", "gigadrain", "grassknot", "solarbeam", "sunnyday", "grassyterrain",
                          "sludgebomb", "venoshock", "toxicspikes", "magicalleaf", "charm", "trailblaze"],
        "egg": ["ingrain", "strengthsap", "spikyshield"], "evolve": None,
        "drops": [("minecraft:wheat_seeds", "1-2", None), ("minecraft:fern", "0-1", None)],
        "entry": ("Farmers once planted Nicotiny around their gardens to keep Caterpie away, though touching its "
                  "leaves gives trainers a sudden dizzy spell."),
        "spawns": [nico_spawn("nicotiny-ashtray", "common", "4-24", 8.0)],
        "how": [NICO_HOW.format("common"), "Its ability Pest Deterrent lowers the Attack of Bug-type foes when it "
                "switches in."],
    },
    "emberbutt": {
        "dex": 3098, "name": "Emberbutt", "line": "nico_ember", "types": ["fire"], **NICO, "catch": 170,
        "male": 0.5, "egg_groups": ["field"],
        "abilities": ["flamebody", "flashfire", "h:whitesmoke"],
        "ability_names": "Flame Body / Flash Fire / White Smoke (hidden)",
        "stats": stats(45, 70, 50, 55, 45, 95), "ev": evs(speed=1), "exp": 66,
        "height": 3, "weight": 4, "shoulder": True, "walk": 0.3,
        "moves": [(1, "ember"), (1, "tackle"), (5, "smokescreen"), (9, "cherryflick"), (13, "flamecharge"),
                  (17, "firefang"), (21, "incinerate"), (25, "willowisp"), (29, "flamewheel"), (33, "lavaplume"),
                  (39, "flareblitz")],
        "tm": BASIC_TM + ["flamethrower", "fireblast", "overheat", "willowisp", "flamecharge", "sunnyday", "uturn",
                          "quickattack", "temperflare", "heatwave", "endeavor"],
        "egg": ["burnup", "extremespeed", "fireblast"], "evolve": None,
        "drops": [("minecraft:paper", "1-2", None), ("minecraft:blaze_powder", "0-1", None)],
        "entry": ("It feeds on dry paper and dry leaves to keep the tip of its snout glowing. If extinguished, it "
                  "falls into a deep, sluggish sleep."),
        "spawns": [nico_spawn("emberbutt-ashtray", "common", "4-24", 8.0)],
        "how": [NICO_HOW.format("common"), "It learns Cherry Flick at level 9."],
    },
    "bongwater": {
        "dex": 3099, "name": "Bongwater", "line": "nico_hookah", "types": ["water", "poison"], **NICO, "catch": 150,
        "male": 0.5, "egg_groups": ["water_1", "amorphous"],
        "abilities": ["waterveil", "liquidooze", "h:stench"],
        "ability_names": "Water Veil / Liquid Ooze / Stench (hidden)",
        "stats": stats(50, 35, 55, 60, 60, 40), "ev": evs(special_attack=1), "exp": 62,
        "height": 6, "weight": 40, "shoulder": False, "walk": 0.2,
        "moves": [(1, "watergun"), (1, "smog"), (5, "bubble"), (9, "acid"), (13, "bubblebeam"), (17, "clearsmog"),
                  (21, "haze"), (25, "bubblefilter"), (30, "sludge")],
        "tm": BASIC_TM + ["surf", "scald", "waterpulse", "raindance", "sludgebomb", "venoshock", "acidspray",
                          "haze", "clearsmog", "toxicspikes", "chillingwater"],
        "egg": ["aquaring", "mist", "acidarmor"], "evolve": ("hookahdra", 36, ["dragonpulse"]),
        "drops": [("minecraft:glass_bottle", "1-2", None)],
        "entry": ("Its belly gurgles with every breath it draws through its glass neck. The water inside slowly turns "
                  "brown, and it has to swim in clean rivers to rinse itself out."),
        "spawns": [nico_spawn("bongwater-ashtray", "common", "5-30", 6.0)],
        "how": [NICO_HOW.format("common"), "It learns Bubble Filter at level 25.", "Evolves into Hookahdra at "
                "level 36."],
    },
    "hookahdra": {
        "dex": 3100, "name": "Hookahdra", "line": "nico_hookah", "types": ["water", "poison"], **NICO, "catch": 45,
        "male": 0.5, "egg_groups": ["water_1", "amorphous"],
        "abilities": ["waterveil", "liquidooze", "h:stench"],
        "ability_names": "Water Veil / Liquid Ooze / Stench (hidden)",
        "stats": stats(95, 70, 95, 110, 95, 60), "ev": evs(special_attack=2, hp=1), "exp": 241,
        "height": 23, "weight": 1650, "shoulder": False, "walk": 0.22,
        "moves": [(1, "watergun"), (1, "smog"), (1, "dragonpulse"), (5, "bubble"), (9, "acid"), (13, "bubblebeam"),
                  (17, "clearsmog"), (21, "haze"), (25, "bubblefilter"), (30, "sludge"), (36, "dragonpulse"),
                  (42, "scald"), (48, "sludgebomb"), (54, "hydropump"), (60, "sludgewave")],
        "tm": BASIC_TM + ["surf", "scald", "waterpulse", "raindance", "sludgebomb", "venoshock", "acidspray",
                          "haze", "clearsmog", "toxicspikes", "chillingwater", "hydropump", "sludgewave",
                          "dragonpulse", "dracometeor", "icebeam", "gigaimpact", "hyperbeam", "calmmind"],
        "egg": [], "evolve": None,
        "drops": [("minecraft:glass_bottle", "1-3", None), ("minecraft:gold_nugget", "2-5", None)],
        "entry": ("By drawing air through its water-filled belly, Hookahdra cools down its internal furnace, releasing "
                  "sweet-smelling clouds from its many snouts."),
        "spawns": [nico_spawn("hookahdra-ashtray", "rare", "36-50", 0.5)],
        "how": ["Evolve Bongwater at level 36. It learns Dragon Pulse when it evolves.", NICO_HOW.format("rare")],
    },
    "vapulon": {
        "dex": 3101, "name": "Vapulon", "line": "nico_vapor", "types": ["electric", "flying"], **NICO, "catch": 120,
        "male": 0.5, "egg_groups": ["flying", "mineral"],
        "abilities": ["cloudchaser", "motordrive", "h:galewings"],
        "ability_names": "Cloud Chaser / Motor Drive / Gale Wings (hidden)",
        "stats": stats(60, 55, 60, 100, 70, 120), "ev": evs(speed=2), "exp": 166,
        "height": 4, "weight": 15, "shoulder": True, "walk": 0.35, "fly": True,
        "moves": [(1, "thundershock"), (1, "peck"), (5, "charge"), (9, "gust"), (13, "shockwave"), (17, "airslash"),
                  (21, "electroball"), (25, "mist"), (29, "discharge"), (33, "uturn"), (37, "hurricane"),
                  (41, "thunder")],
        "tm": BASIC_TM + ["thunderbolt", "thunder", "voltswitch", "electroball", "chargebeam", "electricterrain",
                          "raindance", "airslash", "hurricane", "uturn", "roost", "tailwind", "defog", "acrobatics",
                          "agility", "thunderwave"],
        "egg": ["mist", "featherdance"], "evolve": None,
        "drops": [("minecraft:redstone", "1-3", None), ("minecraft:feather", "0-1", None)],
        "entry": ("Popular among younger trainers in bustling cities, Vapulon charges itself at wall outlets and "
                  "exhales massive plumes that smell faintly of artificial berries."),
        "spawns": [nico_spawn("vapulon-ashtray", "uncommon", "18-40", 2.0)],
        "how": [NICO_HOW.format("uncommon"), "Its ability Cloud Chaser fills the field with fog for 5 turns: Electric "
                "moves get stronger and non-Electric Pokémon miss more."],
    },
    "mentholynx": {
        "dex": 3102, "name": "Mentholynx", "line": "nico_menthol", "types": ["ice", "dark"], **NICO, "catch": 75,
        "male": 0.5, "egg_groups": ["field"],
        "abilities": ["icebody", "infiltrator", "h:snowcloak"],
        "ability_names": "Ice Body / Infiltrator / Snow Cloak (hidden)",
        "stats": stats(70, 105, 65, 60, 70, 110), "ev": evs(attack=1, speed=1), "exp": 172,
        "height": 9, "weight": 310, "shoulder": False, "walk": 0.38,
        "moves": [(1, "scratch"), (1, "powdersnow"), (5, "leer"), (9, "icefang"), (13, "bite"), (17, "iceshard"),
                  (21, "frostbitedrag"), (25, "nightslash"), (29, "icywind"), (33, "crunch"), (37, "iciclecrash"),
                  (43, "tripleaxel")],
        "tm": BASIC_TM + ["icebeam", "blizzard", "iciclespear", "icefang", "crunch", "knockoff", "suckerpunch",
                          "throatchop", "uturn", "snowscape", "aurorabeam", "honeclaws", "swordsdance", "foulplay"],
        "egg": ["glare", "suckerpunch"], "evolve": None,
        "drops": [("minecraft:snowball", "1-3", None), ("minecraft:packed_ice", "0-1", None)],
        "entry": ("Its icy breath masks the harshness of winter air, lulling lost travelers into staying out in the "
                  "cold far longer than they should."),
        "spawns": [nico_spawn("mentholynx-ashtray", "uncommon", "18-40", 2.0)],
        "how": [NICO_HOW.format("uncommon"), "It learns Frostbite Drag at level 21."],
    },
    "chawchamp": {
        "dex": 3103, "name": "Chawchamp", "line": "nico_chaw", "types": ["fighting"], **NICO, "catch": 90,
        "male": 0.5, "egg_groups": ["water_1", "human_like"],
        "abilities": ["guts", "thickfat", "h:ironfist"],
        "ability_names": "Guts / Thick Fat / Iron Fist (hidden)",
        "stats": stats(95, 115, 85, 45, 70, 55), "ev": evs(attack=2), "exp": 170,
        "height": 8, "weight": 640, "shoulder": False, "walk": 0.28,
        "moves": [(1, "pound"), (1, "leer"), (5, "machpunch"), (9, "mudslap"), (13, "brickbreak"),
                  (17, "spittoonslug"), (21, "bulkup"), (25, "drainpunch"), (29, "bodyslam"), (33, "superpower"),
                  (37, "closecombat")],
        "tm": BASIC_TM + ["brickbreak", "drainpunch", "closecombat", "bulkup", "rocktomb", "earthquake", "knockoff",
                          "icepunch", "thunderpunch", "firepunch", "bodypress", "waterpulse", "gunkshot", "poisonjab"],
        "egg": ["fakeout", "stockpile", "spitup", "swallow"], "evolve": None,
        "drops": [("minecraft:slime_ball", "1-2", None), ("minecraft:dried_kelp", "1-2", None)],
        "entry": ("Chawchamp constantly chews on bitter herbs to stay focused during sparring matches. Its jaw strength "
                  "can crush a Geodude."),
        "spawns": [nico_spawn("chawchamp-ashtray", "uncommon", "18-40", 2.0)],
        "how": [NICO_HOW.format("uncommon"), "It learns Spittoon Slug at level 17."],
    },
    "tarragon": {
        "dex": 3104, "name": "Tarragon", "line": "nico_tar", "types": ["poison", "dragon"], **NICO, "catch": 45,
        "male": 0.5, "egg_groups": ["dragon", "amorphous"],
        "abilities": ["resincoat", "stickyhold", "h:liquidooze"],
        "ability_names": "Resin Coat / Sticky Hold / Liquid Ooze (hidden)",
        "stats": stats(100, 95, 110, 85, 85, 40), "ev": evs(defence=2), "exp": 186,
        "height": 15, "weight": 1800, "shoulder": False, "walk": 0.2,
        "moves": [(1, "acid"), (1, "dragonbreath"), (5, "smog"), (9, "mudslap"), (13, "dragontail"),
                  (17, "sludge"), (21, "toxicspikes"), (25, "dragonclaw"), (29, "poisonjab"), (33, "gunkshot"),
                  (39, "dragonrush"), (45, "outrage")],
        "tm": BASIC_TM + ["sludgebomb", "gunkshot", "poisonjab", "toxicspikes", "dragonclaw", "dragonpulse",
                          "outrage", "earthquake", "stealthrock", "stoneedge", "irontail", "bodypress", "dragontail"],
        "egg": ["acidarmor", "stickyweb"], "evolve": None,
        "drops": [("minecraft:coal", "1-3", None), ("minecraft:black_dye", "1-2", None)],
        "entry": ("Born from the accumulated grime of industrial chimneys, Tarragon's heavy, tar-soaked wings make flight "
                  "difficult, forcing it to crawl along cavern walls."),
        "spawns": [nico_spawn("tarragon-ashtray", "rare", "30-50", 0.6)],
        "how": [NICO_HOW.format("rare"), "Its ability Resin Coat halves damage from contact moves and slows the "
                "attacker."],
    },
    "ashtraylor": {
        "dex": 3105, "name": "Ashtraylor", "line": "nico_ashtray", "types": ["ground", "rock"], **NICO, "catch": 75,
        "male": 0.5, "egg_groups": ["monster", "mineral"],
        "abilities": ["sturdy", "flashfire", "h:shellarmor"],
        "ability_names": "Sturdy / Flash Fire / Shell Armor (hidden)",
        "stats": stats(100, 80, 130, 50, 90, 25), "ev": evs(defence=2), "exp": 168,
        "height": 10, "weight": 2600, "shoulder": False, "walk": 0.14,
        "moves": [(1, "tackle"), (1, "sandattack"), (5, "withdraw"), (9, "mudslap"), (13, "rocktomb"),
                  (17, "smother"), (21, "bulldoze"), (25, "rockslide"), (29, "irondefense"), (33, "earthquake"),
                  (39, "headsmash")],
        "tm": BASIC_TM + ["earthquake", "bulldoze", "dig", "stealthrock", "rockslide", "stoneedge", "rocktomb",
                          "sandstorm", "bodypress", "irondefense", "heavyslam", "willowisp", "sandtomb"],
        "egg": ["shellsmash", "yawn"], "evolve": None,
        "drops": [("minecraft:gray_dye", "1-3", None), ("minecraft:flint", "1-2", None)],
        "entry": ("Travelers use Ashtraylor's basin-like back to safely extinguish campfires. It absorbs the leftover "
                  "cinders to harden its stony shell."),
        "spawns": [nico_spawn("ashtraylor-ashtray", "common", "10-36", 5.0)],
        "how": [NICO_HOW.format("common"), "It learns Smother at level 17."],
    },
    "wispuff": {
        "dex": 3106, "name": "Wispuff", "line": "nico_smoke", "types": ["flying", "ghost"], **NICO, "catch": 120,
        "male": -1, "egg_groups": ["amorphous"],
        "abilities": ["lingeringscent", "levitate", "h:whitesmoke"],
        "ability_names": "Lingering Scent / Levitate / White Smoke (hidden)",
        "stats": stats(60, 45, 55, 95, 80, 95), "ev": evs(special_attack=1, speed=1), "exp": 150,
        "height": 6, "weight": 1, "shoulder": True, "walk": 0.28, "fly": True,
        "moves": [(1, "gust"), (1, "astonish"), (5, "smokescreen"), (9, "ominouswind"), (13, "hex"),
                  (17, "airslash"), (21, "haze"), (25, "shadowball"), (29, "defog"), (33, "hurricane"),
                  (37, "destinybond")],
        "tm": BASIC_TM + ["shadowball", "hex", "willowisp", "airslash", "hurricane", "tailwind", "defog", "uturn",
                          "painsplit", "trick", "nightshade", "confuseray"],
        "egg": ["memento", "curse"], "evolve": None,
        "drops": [("minecraft:gunpowder", "0-1", None), ("minecraft:light_gray_dye", "1-2", None)],
        "entry": ("It clings to curtains and clothing long after leaving a room. You can always tell when a Wispuff has "
                  "passed through by the stale chill in the air."),
        "spawns": [nico_spawn("wispuff-ashtray", "common", "8-32", 5.0)],
        "how": [NICO_HOW.format("common"), "Its ability Lingering Scent leaves a haze for 3 turns after it faints "
                "that hurts non-Ghost Pokémon."],
    },
    "hypnodose": {
        "dex": 3107, "name": "Hypnodose", "line": "nico_patch", "types": ["psychic"], **NICO, "catch": 120,
        "male": -1, "egg_groups": ["amorphous"],
        "abilities": ["steadyrelease", "healer", "h:innerfocus"],
        "ability_names": "Steady Release / Healer / Inner Focus (hidden)",
        "stats": stats(80, 40, 75, 85, 105, 65), "ev": evs(special_defence=2), "exp": 158,
        "height": 4, "weight": 2, "shoulder": True, "walk": 0.24, "fly": True,
        "moves": [(1, "confusion"), (1, "hypnosis"), (5, "disable"), (9, "psybeam"), (13, "calmmind"),
                  (17, "healpulse"), (21, "psyshock"), (25, "wish"), (29, "psychic"), (33, "healbell"),
                  (37, "storedpower")],
        "tm": BASIC_TM + ["psychic", "psyshock", "calmmind", "lightscreen", "reflect", "trickroom", "storedpower",
                          "healpulse", "dazzlinggleam", "shadowball", "thunderwave", "psychicterrain"],
        "egg": ["lifedew", "afteryou"], "evolve": None,
        "drops": [("minecraft:paper", "1-2", None), ("minecraft:purple_dye", "0-1", None)],
        "entry": ("Hypnodose latches onto stressed Pokémon, releasing a calm, rhythmic psychic pulse that eases "
                  "agitation—though removing it causes sudden irritability."),
        "spawns": [nico_spawn("hypnodose-ashtray", "uncommon", "16-38", 2.0)],
        "how": [NICO_HOW.format("uncommon"), "Its ability Steady Release cures confusion and restores PP on its side "
                "every turn."],
    },
    "hornworm": {
        "dex": 3108, "name": "Hornworm", "line": "nico_hornworm", "types": ["bug"], **NICO, "catch": 150,
        "male": 0.5, "egg_groups": ["bug"],
        "abilities": ["toxingourmet", "shielddust", "h:gluttony"],
        "ability_names": "Toxin Gourmet / Shield Dust / Gluttony (hidden)",
        "stats": stats(85, 80, 75, 40, 70, 50), "ev": evs(hp=1, attack=1), "exp": 140,
        "height": 5, "weight": 60, "shoulder": False, "walk": 0.18,
        "moves": [(1, "tackle"), (1, "stringshot"), (5, "bugbite"), (9, "poisonsting"), (13, "headbutt"),
                  (17, "strugglebug"), (21, "hornattack"), (25, "leechlife"), (29, "pinmissile"), (33, "megahorn"),
                  (38, "firstimpression")],
        "tm": BASIC_TM + ["xscissor", "uturn", "lunge", "bugbuzz", "pounce", "leechlife", "poisonjab", "bodyslam",
                          "stickyweb", "irondefense", "skittersmack"],
        "egg": ["stockpile", "slackoff"], "evolve": None,
        "drops": [("minecraft:slime_ball", "0-1", None), ("minecraft:lime_dye", "1-2", None)],
        "entry": ("While most Bug-types avoid Nicotiny, Hornworm devours entire fields of them, storing the bitter "
                  "alkaloids in its body to deter predators."),
        "spawns": [nico_spawn("hornworm-ashtray", "common", "6-28", 7.0)],
        "how": [NICO_HOW.format("common"), "Its ability Toxin Gourmet heals it instead of hurting it when it is hit "
                "by a Poison- or Grass-type move."],
    },
    "meerschaum": {
        "dex": 3109, "name": "Meerschaum", "line": "nico_pipe", "types": ["rock", "fairy"], **NICO, "catch": 60,
        "male": 0.5, "egg_groups": ["mineral", "fairy"],
        "abilities": ["patinapolish", "sturdy", "h:magicguard"],
        "ability_names": "Patina Polish / Sturdy / Magic Guard (hidden)",
        "stats": stats(80, 70, 110, 85, 110, 45), "ev": evs(defence=1, special_defence=1), "exp": 178,
        "height": 9, "weight": 950, "shoulder": False, "walk": 0.24,
        "moves": [(1, "tackle"), (1, "fairywind"), (5, "defensecurl"), (9, "rockthrow"), (13, "drainingkiss"),
                  (17, "ancientpower"), (21, "irondefense"), (25, "dazzlinggleam"), (29, "powergem"),
                  (33, "cosmicpower"), (37, "moonblast")],
        "tm": BASIC_TM + ["powergem", "rockslide", "stoneedge", "stealthrock", "moonblast", "dazzlinggleam",
                          "drainingkiss", "calmmind", "irondefense", "bodypress", "meteorbeam", "mistyterrain"],
        "egg": ["wish", "stealthrock"], "evolve": None,
        "drops": [("minecraft:quartz", "1-2", None), ("minecraft:calcite", "1-2", None)],
        "entry": ("Artisans carve Meerschaum into intricate shapes. The darker and richer its golden-brown coloration, "
                  "the older and more powerful the Pokémon is."),
        "spawns": [nico_spawn("meerschaum-ashtray", "rare", "26-46", 0.8)],
        "how": [NICO_HOW.format("rare"), "Its ability Patina Polish raises its Defense and Sp. Def whenever a Fire- or "
                "Poison-type move hits it."],
    },
    "cigarghast": {
        "dex": 3110, "name": "Cigarghast", "line": "nico_cigar", "types": ["ghost", "fire"], **NICO, "catch": 60,
        "male": 0.5, "egg_groups": ["amorphous"],
        "abilities": ["flashfire", "cursedbody", "h:infiltrator"],
        "ability_names": "Flash Fire / Cursed Body / Infiltrator (hidden)",
        "stats": stats(70, 60, 75, 110, 90, 85), "ev": evs(special_attack=2), "exp": 180,
        "height": 8, "weight": 30, "shoulder": False, "walk": 0.24, "fly": True,
        "moves": [(1, "ember"), (1, "astonish"), (5, "smokescreen"), (9, "hex"), (13, "willowisp"),
                  (17, "incinerate"), (21, "smokering"), (25, "shadowball"), (29, "flamethrower"), (33, "nastyplot"),
                  (37, "infernalparade"), (41, "overheat")],
        "tm": BASIC_TM + ["shadowball", "hex", "flamethrower", "fireblast", "overheat", "willowisp", "nastyplot",
                          "heatwave", "trick", "painsplit", "darkpulse", "sunnyday"],
        "egg": ["destinybond", "memento"], "evolve": None,
        "drops": [("minecraft:brown_dye", "1-2", None), ("minecraft:gold_nugget", "1-3", None)],
        "entry": ("Said to haunt old study rooms and velvet lounges, Cigarghast's glowing ember eye is often the only "
                  "thing visible in the dark."),
        "spawns": [route_spawn("cigarghast-ashtray", "rare", "26-46", 0.8, ASHTRAY, timeRange="night")],
        "how": [NICO_HOW.format("rare, at night"), "It learns Smoke Ring at level 21."],
    },
    "zynx": {
        "dex": 3111, "name": "Zynx", "line": "nico_pouch", "types": ["fairy", "ice"], **NICO, "catch": 150,
        "male": 0.5, "egg_groups": ["fairy"],
        "abilities": ["refrigerate", "pixilate", "h:cutecharm"],
        "ability_names": "Refrigerate / Pixilate / Cute Charm (hidden)",
        "stats": stats(55, 45, 60, 90, 70, 110), "ev": evs(speed=2), "exp": 152,
        "height": 2, "weight": 2, "shoulder": True, "walk": 0.3,
        "moves": [(1, "pound"), (1, "powdersnow"), (5, "fairywind"), (9, "icywind"), (13, "drainingkiss"),
                  (17, "liptingle"), (21, "aurorabeam"), (25, "dazzlinggleam"), (29, "icebeam"), (33, "moonblast"),
                  (37, "blizzard")],
        "tm": BASIC_TM + ["icebeam", "blizzard", "icywind", "dazzlinggleam", "moonblast", "drainingkiss",
                          "mistyterrain", "snowscape", "charm", "calmmind", "uturn", "playrough"],
        "egg": ["fakeout", "sweetkiss"], "evolve": None,
        "drops": [("minecraft:snowball", "1-2", None), ("minecraft:light_blue_dye", "0-1", None)],
        "entry": ("Compact and discreet, Zynx hides inside trainers' pockets. A single touch gives an instant jolt of "
                  "icy clarity and focus."),
        "spawns": [nico_spawn("zynx-ashtray", "uncommon", "16-38", 2.0)],
        "how": [NICO_HOW.format("uncommon"), "It learns Lip Tingle at level 17."],
    },
    "zippolt": {
        "dex": 3112, "name": "Zippolt", "line": "nico_lighter", "types": ["steel", "electric"], **NICO, "catch": 90,
        "male": -1, "egg_groups": ["mineral"],
        "abilities": ["flashfire", "static", "h:lightningrod"],
        "ability_names": "Flash Fire / Static / Lightning Rod (hidden)",
        "stats": stats(60, 95, 95, 70, 70, 90), "ev": evs(attack=1, speed=1), "exp": 170,
        "height": 4, "weight": 70, "shoulder": True, "walk": 0.3,
        "moves": [(1, "metalclaw"), (1, "thundershock"), (5, "spark"), (9, "mirrorshot"), (13, "shockwave"),
                  (17, "flintsnap"), (21, "irondefense"), (25, "thunderfang"), (29, "ironhead"), (33, "wildcharge"),
                  (39, "steelbeam")],
        "tm": BASIC_TM + ["flashcannon", "ironhead", "thunderbolt", "voltswitch", "wildcharge", "thunderwave",
                          "irondefense", "steelbeam", "electricterrain", "gyroball", "metalsound", "firefang"],
        "egg": ["shiftgear", "magnetrise"], "evolve": None,
        "drops": [("minecraft:iron_nugget", "2-5", None), ("minecraft:flint", "1-2", None)],
        "entry": ("Celebrated for its signature metallic clink, Zippolt can keep its tiny flame alive even in the "
                  "middle of a fierce gale."),
        "spawns": [nico_spawn("zippolt-ashtray", "uncommon", "16-38", 2.0)],
        "how": [NICO_HOW.format("uncommon"), "It learns Flint Snap at level 17."],
    },
    "snuffel": {
        "dex": 3113, "name": "Snuffel", "line": "nico_snuff", "types": ["normal"], **NICO, "catch": 190,
        "male": 0.5, "egg_groups": ["field"],
        "abilities": ["pickup", "runaway", "h:aromaveil"],
        "ability_names": "Pickup / Run Away / Aroma Veil (hidden)",
        "stats": stats(70, 60, 55, 60, 55, 80), "ev": evs(speed=1), "exp": 72,
        "height": 3, "weight": 25, "shoulder": True, "walk": 0.3,
        "moves": [(1, "scratch"), (1, "sandattack"), (5, "quickattack"), (9, "dig"), (13, "headbutt"),
                  (17, "sneezefit"), (21, "furyswipes"), (25, "yawn"), (29, "bodyslam"), (33, "hypervoice"),
                  (37, "doubleedge")],
        "tm": BASIC_TM + ["dig", "bodyslam", "hypervoice", "uturn", "thief", "swift", "yawn", "bulldoze",
                          "playrough", "facade", "workup"],
        "egg": ["followme", "covet"], "evolve": None,
        "drops": [("minecraft:brown_dye", "1-2", None), ("minecraft:sugar", "0-1", None)],
        "entry": ("Snuffel stores pulverized herbs in tiny pouches near its snout. A single pinch wakes it up instantly "
                  "from hibernation."),
        "spawns": [nico_spawn("snuffel-ashtray", "common", "4-26", 8.0)],
        "how": [NICO_HOW.format("common"), "It learns Sneeze Fit at level 17."],
    },
    "cartelord": {
        "dex": 3114, "name": "Cartelord", "line": "nico_baron", "types": ["dark", "grass"], **NICO, "catch": 45,
        "male": 0.5, "egg_groups": ["grass", "human_like"],
        "abilities": ["hooked", "intimidate", "h:prankster"],
        "ability_names": "Hooked / Intimidate / Prankster (hidden)",
        "stats": stats(85, 110, 80, 75, 80, 80), "ev": evs(attack=2), "exp": 190,
        "height": 18, "weight": 520, "shoulder": False, "walk": 0.28,
        "moves": [(1, "absorb"), (1, "pursuit"), (5, "leechseed"), (9, "bite"), (13, "razorleaf"),
                  (17, "feintattack"), (21, "seedbomb"), (25, "nastyplot"), (29, "nightslash"), (33, "leafblade"),
                  (37, "knockoff"), (43, "powerwhip")],
        "tm": BASIC_TM + ["knockoff", "suckerpunch", "darkpulse", "leafblade", "seedbomb", "energyball", "swordsdance",
                          "taunt", "torment", "foulplay", "trailblaze", "gigadrain", "throatchop"],
        "egg": ["spikyshield", "partingshot"], "evolve": None,
        "drops": [("minecraft:emerald", "0-1", None), ("minecraft:wheat", "1-3", None)],
        "entry": ("Cartelord controls vast swaths of farmland. Once a Pokémon gets a taste of the sweet nectar it "
                  "produces, it refuses to eat anything else."),
        "spawns": [nico_spawn("cartelord-ashtray", "rare", "30-50", 0.6)],
        "how": [NICO_HOW.format("rare"), "Its ability Hooked keeps any Pokémon that touches it from switching out on "
                "the next turn."],
    },
    "nicodrake": {
        "dex": 3115, "name": "Nicodrake", "line": "nico_dragon", "types": ["dragon", "poison"],
        "friendship": 0, "growth": "slow", "catch": 3, "male": -1, "egg_groups": ["undiscovered"],
        "labels": ["legendary"],
        "abilities": ["pressure", "h:aromaveil"], "ability_names": "Pressure / Aroma Veil (hidden)",
        "stats": stats(100, 100, 90, 130, 90, 90), "ev": evs(special_attack=3), "exp": 300,
        "height": 26, "weight": 900, "shoulder": False, "walk": 0.3, "fly": True,
        "moves": [(1, "dragonbreath"), (1, "smog"), (1, "safeguard"), (10, "twister"), (20, "venoshock"),
                  (30, "dragonpulse"), (40, "alkaloidroar"), (50, "sludgewave"), (60, "dragondance"),
                  (70, "dracometeor"), (80, "toxic")],
        "tm": BASIC_TM + ["dragonpulse", "dracometeor", "sludgebomb", "sludgewave", "flamethrower", "fireblast",
                          "calmmind", "roost", "hurricane", "outrage", "dragondance", "hyperbeam", "gigaimpact",
                          "toxicspikes", "venoshock"],
        "egg": [], "evolve": None,
        "drops": [("minecraft:gold_ingot", "2-4", None), ("minecraft:dragon_breath", "1-2", None)],
        "entry": ("Ancient murals depict shamans summoning Nicodrake through ceremonial braziers to commune with "
                  "spirits and sharpen their minds."),
        "spawns": [nico_spawn("nicodrake-ashtray", "ultra-rare", "60-70", 0.1)],
        "how": ["Wild: ultra-rare in the Ashtray Wastes (an overworld biome added by CobbleEffort: Kanto), level 60-70.",
                "It learns Alkaloid Roar at level 40."],
    },
})
for _sp in ("nicotiny", "emberbutt", "vapulon", "mentholynx", "chawchamp", "tarragon", "ashtraylor", "wispuff",
            "hypnodose", "hornworm", "meerschaum", "cigarghast", "zynx", "zippolt", "snuffel", "cartelord", "nicodrake"):
    LINES[SPECIES[_sp]["line"]] = [_sp]
LINES["nico_hookah"] = ["bongwater", "hookahdra"]

# --- the Liquor Meadows' 20 Pokémon (CobbleEffort: Kanto 0.8.0's biome), one per type: the user's designs, names,
# concepts and Pokédex entries; signature abilities/moves in liquor_battle.py -------------------------------------
LIQUOR = ["#cobbleeffort_kanto:is_liquor"]
LIQ = dict(friendship=70, growth="medium_fast")
LIQ_HOW = "Wild: {} in the Liquor Meadows (an overworld biome added by CobbleEffort: Kanto 0.8.0)."


def liq_spawn(sid, bucket, level, weight, **cond):
    return route_spawn(sid, bucket, level, weight, LIQUOR, **cond)


def liq_water(sid, bucket, level, weight):
    s = spawn(sid, bucket, level, weight, {"biomes": LIQUOR}, position="submerged")
    s["presets"] = ["water"]
    return s


SPECIES.update({
    "hopsprout": {
        "dex": 3116, "name": "Hopsprout", "line": "liq_hops", "types": ["grass"], **LIQ, "catch": 190,
        "male": 0.5, "egg_groups": ["grass", "fairy"],
        "abilities": ["aromaticharvest", "chlorophyll", "h:sweetveil"],
        "ability_names": "Aromatic Harvest / Chlorophyll / Sweet Veil (hidden)",
        "stats": stats(65, 55, 70, 85, 85, 70), "ev": evs(special_defence=1), "exp": 140,
        "height": 4, "weight": 9, "shoulder": True, "walk": 0.26,
        "moves": [(1, "absorb"), (1, "sweetscent"), (5, "growth"), (9, "megadrain"), (13, "sleeppowder"),
                  (17, "magicalleaf"), (21, "aromatherapy"), (25, "gigadrain"), (29, "sunnyday"), (33, "energyball"),
                  (37, "synthesis"), (41, "petalblizzard")],
        "tm": BASIC_TM + ["energyball", "gigadrain", "grassknot", "solarbeam", "sunnyday", "raindance",
                          "grassyterrain", "magicalleaf", "charm", "dazzlinggleam", "trailblaze", "seedbomb"],
        "egg": ["leechseed", "ingrain", "floralhealing"], "evolve": None,
        "drops": [("minecraft:wheat_seeds", "1-2", None), ("minecraft:lime_dye", "0-1", None)],
        "entry": ("Brewers prize Hopsprout for the bitter, floral oils on its petals. When frightened, it releases a "
                  "musky scent that puts predators to sleep."),
        "spawns": [liq_spawn("hopsprout-liquor", "common", "4-26", 8.0)],
        "how": [LIQ_HOW.format("common"), "Its ability Aromatic Harvest heals it and its allies a little every turn "
                "in sun or rain."],
    },
    "flambeer": {
        "dex": 3117, "name": "Flambéer", "line": "liq_spirit", "types": ["fire", "water"], **LIQ, "catch": 90,
        "male": -1, "egg_groups": ["amorphous"],
        "abilities": ["flashfire", "waterabsorb", "h:levitate"],
        "ability_names": "Flash Fire / Water Absorb / Levitate (hidden)",
        "stats": stats(70, 50, 70, 115, 90, 85), "ev": evs(special_attack=2), "exp": 172,
        "height": 6, "weight": 40, "shoulder": False, "walk": 0.24, "fly": True,
        "moves": [(1, "ember"), (1, "watergun"), (5, "willowisp"), (9, "bubblebeam"), (13, "flamecharge"),
                  (17, "scald"), (20, "blueignition"), (25, "lavaplume"), (29, "steameruption"), (33, "flamethrower"),
                  (39, "hydropump"), (45, "overheat")],
        "tm": BASIC_TM + ["flamethrower", "fireblast", "overheat", "willowisp", "heatwave", "scald", "surf",
                          "hydropump", "waterpulse", "raindance", "sunnyday", "calmmind", "chillingwater"],
        "egg": ["mist", "acidarmor"], "evolve": None,
        "drops": [("minecraft:blaze_powder", "1-2", None), ("minecraft:glass_bottle", "0-1", None)],
        "entry": ("Its liquid body is so pure and volatile that a single spark sets its surface ablaze with a cool, "
                  "ghost-blue flame."),
        "spawns": [liq_spawn("flambeer-liquor", "uncommon", "18-40", 2.0)],
        "how": [LIQ_HOW.format("uncommon"), "It learns Blue Ignition at level 20."],
    },
    "sakekoi": {
        "dex": 3118, "name": "Sakekoi", "line": "liq_koi", "types": ["water"], **LIQ, "catch": 90,
        "male": 0.5, "egg_groups": ["water_2"],
        "abilities": ["warminfusion", "swiftswim", "h:serenegrace"],
        "ability_names": "Warm Infusion / Swift Swim / Serene Grace (hidden)",
        "stats": stats(80, 60, 75, 95, 105, 75), "ev": evs(special_defence=2), "exp": 172,
        "height": 6, "weight": 110, "shoulder": False, "walk": 0.3, "aquatic": True,
        "moves": [(1, "watergun"), (1, "splash"), (5, "aquajet"), (9, "bubblebeam"), (13, "calmmind"),
                  (17, "waterpulse"), (21, "aquaring"), (25, "scald"), (29, "lifedew"), (33, "surf"), (39, "moonblast"),
                  (45, "hydropump")],
        "tm": BASIC_TM + ["surf", "scald", "waterpulse", "hydropump", "icebeam", "raindance", "calmmind",
                          "chillingwater", "dazzlinggleam", "psychic", "whirlpool"],
        "egg": ["flail", "soak", "lifedew"], "evolve": None,
        "drops": [("minecraft:cod", "1-2", None), ("minecraft:red_dye", "0-1", None)],
        "entry": ("Sakekoi thrives in steaming mountain springs. Locals believe a visit from one brings prosperity, "
                  "harmony, and a bountiful rice harvest."),
        "spawns": [liq_water("sakekoi-liquor", "uncommon", "16-40", 3.0)],
        "how": [LIQ_HOW.format("uncommon, swimming in its whisky-coloured ponds and lakes,"),
                "Its ability Warm Infusion raises its Sp. Atk when a Fire-type move hits it and thaws its frozen party."],
    },
    "joltini": {
        "dex": 3119, "name": "Joltini", "line": "liq_cocktail", "types": ["electric", "fairy"], **LIQ, "catch": 90,
        "male": 0.5, "egg_groups": ["fairy", "amorphous"],
        "abilities": ["motordrive", "static", "h:prankster"],
        "ability_names": "Motor Drive / Static / Prankster (hidden)",
        "stats": stats(60, 50, 60, 105, 80, 120), "ev": evs(speed=2), "exp": 168,
        "height": 6, "weight": 8, "shoulder": True, "walk": 0.3, "fly": True,
        "moves": [(1, "thundershock"), (1, "fairywind"), (5, "charge"), (9, "drainingkiss"), (13, "shockwave"),
                  (17, "zestshock"), (21, "dazzlinggleam"), (25, "discharge"), (29, "moonblast"), (33, "thunderbolt"),
                  (39, "thunder")],
        "tm": BASIC_TM + ["thunderbolt", "thunder", "voltswitch", "electroball", "thunderwave", "electricterrain",
                          "dazzlinggleam", "moonblast", "drainingkiss", "mistyterrain", "calmmind", "charm"],
        "egg": ["encore", "sweetkiss"], "evolve": None,
        "drops": [("minecraft:glowstone_dust", "1-2", None), ("minecraft:yellow_dye", "0-1", None)],
        "entry": ("Joltini vibrates at high frequencies, creating static sparks along its rim. One sip of its "
                  "electrified nectar can keep a trainer awake for three days."),
        "spawns": [liq_spawn("joltini-liquor", "uncommon", "18-40", 2.0)],
        "how": [LIQ_HOW.format("uncommon"), "It learns Zest Shock at level 17."],
    },
    "ontherox": {
        "dex": 3120, "name": "Ontherox", "line": "liq_ice", "types": ["ice", "rock"], **LIQ, "catch": 60,
        "male": -1, "egg_groups": ["mineral"],
        "abilities": ["slowmelt", "sturdy", "h:icebody"],
        "ability_names": "Slow Melt / Sturdy / Ice Body (hidden)",
        "stats": stats(95, 110, 130, 45, 80, 30), "ev": evs(defence=2), "exp": 178,
        "height": 13, "weight": 3200, "shoulder": False, "walk": 0.16,
        "moves": [(1, "tackle"), (1, "powdersnow"), (5, "harden"), (9, "iceshard"), (13, "rocktomb"),
                  (17, "iceball"), (21, "rockslide"), (25, "irondefense"), (29, "iciclecrash"), (33, "stoneedge"),
                  (39, "headsmash")],
        "tm": BASIC_TM + ["avalanche", "iciclespear", "icebeam", "blizzard", "rockslide", "stoneedge", "stealthrock",
                          "earthquake", "bodypress", "irondefense", "snowscape", "heavyslam", "icepunch"],
        "egg": ["mirrorcoat", "rapidspin"], "evolve": None,
        "drops": [("minecraft:ice", "1-3", None), ("minecraft:blue_ice", "0-1", None)],
        "entry": ("Unlike normal ice, Ontherox is forged under immense pressure, making it so dense that it clinks like "
                  "solid stone and takes weeks to thaw."),
        "spawns": [liq_spawn("ontherox-liquor", "rare", "26-46", 0.8)],
        "how": [LIQ_HOW.format("rare"), "Its ability Slow Melt halves super-effective Fire damage, and a Fire hit "
                "slicks the ground, lowering its foes' Speed."],
    },
    "brawlerry": {
        "dex": 3121, "name": "Brawlerry", "line": "liq_brawl", "types": ["fighting"], **LIQ, "catch": 90,
        "male": 0.5, "egg_groups": ["field", "human_like"],
        "abilities": ["guts", "tangledfeet", "h:ironfist"],
        "ability_names": "Guts / Tangled Feet / Iron Fist (hidden)",
        "stats": stats(100, 120, 85, 40, 70, 65), "ev": evs(attack=2), "exp": 172,
        "height": 14, "weight": 1350, "shoulder": False, "walk": 0.28,
        "moves": [(1, "tackle"), (1, "leer"), (5, "machpunch"), (9, "swagger"), (13, "brickbreak"),
                  (17, "barroomblitz"), (21, "bulkup"), (25, "drainpunch"), (29, "hammerarm"), (33, "dynamicpunch"),
                  (39, "closecombat")],
        "tm": BASIC_TM + ["brickbreak", "drainpunch", "closecombat", "bulkup", "icepunch", "firepunch",
                          "thunderpunch", "earthquake", "rockslide", "bodypress", "knockoff", "swagger", "bodyslam"],
        "egg": ["fakeout", "bellydrum"], "evolve": None,
        "drops": [("minecraft:wheat", "1-3", None), ("minecraft:leather", "0-1", None)],
        "entry": ("Brawlerry loves noisy taverns and friendly sparring. Though it stumbles unpredictably when dizzy, "
                  "its wild haymakers hit with devastating force."),
        "spawns": [liq_spawn("brawlerry-liquor", "uncommon", "18-40", 2.0)],
        "how": [LIQ_HOW.format("uncommon"), "It learns Barroom Blitz at level 17."],
    },
    "absinthia": {
        "dex": 3122, "name": "Absinthia", "line": "liq_fairy", "types": ["poison", "psychic"], **LIQ, "catch": 60,
        "male": 0.0, "egg_groups": ["fairy", "amorphous"],
        "abilities": ["corrosion", "synchronize", "h:magicbounce"],
        "ability_names": "Corrosion / Synchronize / Magic Bounce (hidden)",
        "stats": stats(70, 50, 65, 115, 95, 100), "ev": evs(special_attack=2), "exp": 178,
        "height": 8, "weight": 30, "shoulder": False, "walk": 0.26, "fly": True,
        "moves": [(1, "confusion"), (1, "poisonpowder"), (5, "sweetscent"), (9, "psybeam"), (13, "venoshock"),
                  (17, "greenmuse"), (21, "hypnosis"), (25, "sludgebomb"), (29, "psychic"), (33, "nastyplot"),
                  (39, "sludgewave")],
        "tm": BASIC_TM + ["psychic", "psyshock", "calmmind", "sludgebomb", "sludgewave", "venoshock", "toxicspikes",
                          "dazzlinggleam", "shadowball", "trick", "nastyplot", "psychicterrain", "energyball"],
        "egg": ["confuseray", "mistyterrain"], "evolve": None,
        "drops": [("minecraft:green_dye", "1-2", None), ("minecraft:sugar", "1-2", None)],
        "entry": ("Artists in ancient cities sought out Absinthia for inspiration, though staring too long into its "
                  "swirling emerald eyes causes vivid hallucinations."),
        "spawns": [liq_spawn("absinthia-liquor", "uncommon", "20-42", 1.6, timeRange="night")],
        "how": [LIQ_HOW.format("uncommon, at night,"), "It learns Green Muse at level 17."],
    },
    "agavolem": {
        "dex": 3123, "name": "Agavolem", "line": "liq_agave", "types": ["ground", "grass"], **LIQ, "catch": 60,
        "male": -1, "egg_groups": ["mineral", "grass"],
        "abilities": ["roughskin", "sandveil", "h:sapsipper"],
        "ability_names": "Rough Skin / Sand Veil / Sap Sipper (hidden)",
        "stats": stats(100, 115, 110, 55, 75, 40), "ev": evs(attack=1, defence=1), "exp": 182,
        "height": 18, "weight": 2900, "shoulder": False, "walk": 0.18,
        "moves": [(1, "tackle"), (1, "absorb"), (5, "sandattack"), (9, "razorleaf"), (13, "bulldoze"),
                  (17, "roastpress"), (21, "spikes"), (25, "seedbomb"), (29, "earthquake"), (33, "woodhammer"),
                  (39, "headlongrush")],
        "tm": BASIC_TM + ["earthquake", "bulldoze", "dig", "stealthrock", "spikes", "rockslide", "stoneedge",
                          "seedbomb", "woodhammer", "leafblade", "sandstorm", "sunnyday", "bodypress", "trailblaze"],
        "egg": ["spikyshield", "needlearm"], "evolve": None,
        "drops": [("minecraft:terracotta", "1-3", None), ("minecraft:cactus", "0-1", None)],
        "entry": ("Agavolem spends decades absorbing desert sunlight into its spiky core. When baked by volcanic heat, "
                  "its sap turns into a sweet, fiery nectar."),
        "spawns": [liq_spawn("agavolem-liquor", "uncommon", "22-44", 1.6)],
        "how": [LIQ_HOW.format("uncommon"), "It learns Roast & Press at level 17."],
    },
    "corkscrew": {
        "dex": 3124, "name": "Corkscrew", "line": "liq_cork", "types": ["flying", "steel"], **LIQ, "catch": 120,
        "male": -1, "egg_groups": ["mineral", "flying"],
        "abilities": ["superluck", "skilllink", "h:technician"],
        "ability_names": "Super Luck / Skill Link / Technician (hidden)",
        "stats": stats(60, 100, 80, 45, 60, 120), "ev": evs(speed=2), "exp": 166,
        "height": 5, "weight": 22, "shoulder": True, "walk": 0.34, "fly": True,
        "moves": [(1, "peck"), (1, "metalclaw"), (5, "focusenergy"), (9, "aerialace"), (13, "drillpeck"),
                  (17, "popoff"), (21, "steelwing"), (25, "drillrun"), (29, "bravebird"), (33, "ironhead"),
                  (39, "swordsdance")],
        "tm": BASIC_TM + ["aerialace", "acrobatics", "bravebird", "drillrun", "ironhead", "steelwing", "uturn",
                          "swordsdance", "agility", "tailwind", "roost", "flashcannon", "dualwingbeat"],
        "egg": ["rapidspin", "featherdance"], "evolve": None,
        "drops": [("minecraft:iron_nugget", "2-5", None), ("minecraft:feather", "0-1", None)],
        "entry": ("Corkscrew spins rapidly to bore through wooden casks and dense tree bark. The sound of it taking "
                  "flight echoes like a popping bottle."),
        "spawns": [liq_spawn("corkscrew-liquor", "uncommon", "18-40", 2.0)],
        "how": [LIQ_HOW.format("uncommon"), "It learns Pop Off at level 17."],
    },
    "sommelgeist": {
        "dex": 3125, "name": "Sommelgeist", "line": "liq_cellar", "types": ["psychic", "ghost"], **LIQ, "catch": 45,
        "male": 0.5, "egg_groups": ["amorphous"],
        "abilities": ["agedvintage", "cursedbody", "h:magicbounce"],
        "ability_names": "Aged Vintage / Cursed Body / Magic Bounce (hidden)",
        "stats": stats(65, 45, 65, 95, 95, 75), "ev": evs(special_defence=2), "exp": 174,
        "height": 14, "weight": 1, "shoulder": False, "walk": 0.24, "fly": True,
        "moves": [(1, "confusion"), (1, "astonish"), (5, "disable"), (9, "hex"), (13, "psybeam"), (17, "calmmind"),
                  (21, "shadowball"), (25, "psychic"), (29, "trickroom"), (33, "storedpower"), (39, "futuresight")],
        "tm": BASIC_TM + ["psychic", "psyshock", "shadowball", "hex", "calmmind", "trickroom", "storedpower",
                          "willowisp", "nastyplot", "trick", "painsplit", "dazzlinggleam", "darkpulse"],
        "egg": ["imprison", "destinybond"], "evolve": None,
        "drops": [("minecraft:sweet_berries", "1-3", None), ("minecraft:red_dye", "0-1", None)],
        "entry": ("Sommelgeist haunts centuries-old underground cellars, judging the quality of buried casks and "
                  "guarding rare vintages from thieves."),
        "spawns": [liq_spawn("sommelgeist-liquor", "rare", "28-48", 0.8, timeRange="night")],
        "how": [LIQ_HOW.format("rare, at night,"), "Its ability Aged Vintage raises a random stat at the end of every "
                "turn it stays in battle."],
    },
    "meadbee": {
        "dex": 3126, "name": "Meadbee", "line": "liq_mead", "types": ["bug", "fairy"], **LIQ, "catch": 150,
        "male": 0.5, "egg_groups": ["bug", "fairy"],
        "abilities": ["honeygather", "sweetveil", "h:friendguard"],
        "ability_names": "Honey Gather / Sweet Veil / Friend Guard (hidden)",
        "stats": stats(75, 80, 65, 60, 80, 90), "ev": evs(speed=1, hp=1), "exp": 156,
        "height": 4, "weight": 12, "shoulder": True, "walk": 0.3, "fly": True,
        "moves": [(1, "bugbite"), (1, "sweetscent"), (5, "fairywind"), (9, "strugglebug"), (13, "drainingkiss"),
                  (17, "pollenpuff"), (21, "nectartoast"), (25, "bugbuzz"), (29, "playrough"), (33, "uturn"),
                  (39, "quiverdance")],
        "tm": BASIC_TM + ["bugbuzz", "uturn", "pollenpuff", "playrough", "dazzlinggleam", "drainingkiss", "charm",
                          "acrobatics", "lunge", "pounce", "mistyterrain", "tailwind"],
        "egg": ["helpinghand", "attract"], "evolve": None,
        "drops": [("minecraft:honeycomb", "1-2", None), ("minecraft:honey_bottle", "0-1", None)],
        "entry": ("Ancient warriors celebrated victories alongside swarms of Meadbee, whose fermented honey was said to "
                  "grant courage and song."),
        "spawns": [liq_spawn("meadbee-liquor", "common", "6-30", 6.0, timeRange="day")],
        "how": [LIQ_HOW.format("common, by day,"), "It learns Nectar Toast at level 21."],
    },
    "peatling": {
        "dex": 3127, "name": "Peatling", "line": "liq_peat", "types": ["rock", "fire"], **LIQ, "catch": 150,
        "male": 0.5, "egg_groups": ["mineral", "field"],
        "abilities": ["smokycask", "flamebody", "h:whitesmoke"],
        "ability_names": "Smoky Cask / Flame Body / White Smoke (hidden)",
        "stats": stats(75, 85, 105, 80, 70, 40), "ev": evs(defence=2), "exp": 160,
        "height": 4, "weight": 260, "shoulder": False, "walk": 0.2,
        "moves": [(1, "ember"), (1, "rockthrow"), (5, "smokescreen"), (9, "smog"), (13, "rocktomb"),
                  (17, "lavaplume"), (21, "ancientpower"), (25, "willowisp"), (29, "rockslide"), (33, "flamethrower"),
                  (39, "eruption")],
        "tm": BASIC_TM + ["rockslide", "stoneedge", "stealthrock", "flamethrower", "fireblast", "willowisp",
                          "heatwave", "sludgebomb", "sunnyday", "sandstorm", "earthpower", "irondefense"],
        "egg": ["yawn", "curse"], "evolve": None,
        "drops": [("minecraft:charcoal", "1-3", None), ("minecraft:moss_block", "0-1", None)],
        "entry": ("Dug up from ancient coastal bogs, Peatling burns slowly for centuries, infusing nearby water springs "
                  "with its distinct smoky flavor."),
        "spawns": [liq_spawn("peatling-liquor", "common", "8-30", 5.0)],
        "how": [LIQ_HOW.format("common"), "Its ability Smoky Cask powers up its Fire and Poison moves and fills the "
                "field with smoke that stops stats being lowered."],
    },
    "spiritskull": {
        "dex": 3128, "name": "Spiritskull", "line": "liq_skull", "types": ["ghost", "poison"], **LIQ, "catch": 60,
        "male": -1, "egg_groups": ["amorphous"],
        "abilities": ["cursedbody", "levitate", "h:infiltrator"],
        "ability_names": "Cursed Body / Levitate / Infiltrator (hidden)",
        "stats": stats(65, 55, 75, 110, 95, 90), "ev": evs(special_attack=2), "exp": 176,
        "height": 4, "weight": 30, "shoulder": False, "walk": 0.26, "fly": True,
        "moves": [(1, "astonish"), (1, "acid"), (5, "smog"), (9, "hex"), (13, "venoshock"), (17, "confuseray"),
                  (21, "hangover"), (25, "sludgebomb"), (29, "shadowball"), (33, "nastyplot"), (39, "sludgewave")],
        "tm": BASIC_TM + ["shadowball", "hex", "sludgebomb", "sludgewave", "venoshock", "toxicspikes", "willowisp",
                          "nastyplot", "trick", "painsplit", "darkpulse", "psychic"],
        "egg": ["memento", "destinybond"], "evolve": None,
        "drops": [("minecraft:bone", "1-2", None), ("minecraft:amethyst_shard", "0-2", None)],
        "entry": ("Legend says Spiritskull forms inside abandoned bottles left on sunken ships. Those who drink from it "
                  "experience vivid memories that aren't their own."),
        "spawns": [liq_spawn("spiritskull-liquor", "rare", "26-46", 0.8, timeRange="night")],
        "how": [LIQ_HOW.format("rare, at night,"), "It learns Hangover at level 21."],
    },
    "caskade": {
        "dex": 3129, "name": "Caskade", "line": "liq_cask", "types": ["water", "grass"], **LIQ, "catch": 75,
        "male": 0.5, "egg_groups": ["monster", "grass"],
        "abilities": ["oakmaturation", "shellarmor", "h:harvest"],
        "ability_names": "Oak Maturation / Shell Armor / Harvest (hidden)",
        "stats": stats(105, 75, 120, 65, 95, 30), "ev": evs(defence=2), "exp": 180,
        "height": 10, "weight": 2400, "shoulder": False, "walk": 0.14,
        "moves": [(1, "tackle"), (1, "withdraw"), (5, "watergun"), (9, "absorb"), (13, "bubblebeam"),
                  (17, "leechseed"), (21, "aquaring"), (25, "gigadrain"), (29, "shellsmash"), (33, "woodhammer"),
                  (39, "hydropump")],
        "tm": BASIC_TM + ["surf", "scald", "waterpulse", "gigadrain", "energyball", "seedbomb", "woodhammer",
                          "bodypress", "irondefense", "raindance", "grassyterrain", "earthquake", "stealthrock"],
        "egg": ["recycle", "stockpile", "slackoff"], "evolve": None,
        "drops": [("minecraft:oak_planks", "1-3", None), ("minecraft:sweet_berries", "1-3", None)],
        "entry": ("Caskade wanders mountain trails for decades, allowing rainwater and wild berries to ferment inside "
                  "its oaken shell into a prized elixir."),
        "spawns": [liq_spawn("caskade-liquor", "common", "10-34", 4.0)],
        "how": [LIQ_HOW.format("common"), "Its ability Oak Maturation doubles the effect of the Berry it holds and "
                "grows a new one two turns after it eats it."],
    },
    "stillforge": {
        "dex": 3130, "name": "Stillforge", "line": "liq_still", "types": ["steel", "fire"], **LIQ, "catch": 45,
        "male": -1, "egg_groups": ["mineral"],
        "abilities": ["heatproof", "steamengine", "h:filter"],
        "ability_names": "Heatproof / Steam Engine / Filter (hidden)",
        "stats": stats(90, 75, 110, 110, 85, 40), "ev": evs(special_attack=2), "exp": 190,
        "height": 26, "weight": 5800, "shoulder": False, "walk": 0.18,
        "moves": [(1, "ember"), (1, "metalclaw"), (5, "irondefense"), (9, "flamecharge"), (13, "flashcannon"),
                  (17, "distill"), (21, "lavaplume"), (25, "steelbeam"), (29, "flamethrower"), (33, "shiftgear"),
                  (39, "overheat")],
        "tm": BASIC_TM + ["flashcannon", "steelbeam", "ironhead", "heavyslam", "flamethrower", "fireblast",
                          "overheat", "heatwave", "irondefense", "willowisp", "sunnyday", "bodypress", "scald"],
        "egg": [], "evolve": None,
        "drops": [("minecraft:copper_ingot", "2-4", None), ("minecraft:raw_copper", "1-2", None)],
        "entry": ("Engineered by master craftsmen, Stillforge boils impure water inside its copper belly and condenses "
                  "it into pure, elemental energy."),
        "spawns": [liq_spawn("stillforge-liquor", "rare", "30-50", 0.6)],
        "how": [LIQ_HOW.format("rare"), "It learns Distill at level 17."],
    },
    "stumblepup": {
        "dex": 3131, "name": "Stumblepup", "line": "liq_hound", "types": ["normal"], **LIQ, "catch": 190,
        "male": 0.5, "egg_groups": ["field"],
        "abilities": ["liquidcourage", "friendguard", "h:tangledfeet"],
        "ability_names": "Liquid Courage / Friend Guard / Tangled Feet (hidden)",
        "stats": stats(60, 65, 55, 35, 50, 45), "ev": evs(hp=1), "exp": 62,
        "height": 4, "weight": 70, "shoulder": True, "walk": 0.28,
        "moves": [(1, "tackle"), (1, "tailwhip"), (5, "lick"), (9, "bite"), (13, "headbutt"), (17, "helpinghand"),
                  (21, "takedown"), (25, "playrough"), (30, "doubleedge")],
        "tm": BASIC_TM + ["bodyslam", "playrough", "crunch", "icefang", "firefang", "dig", "helpinghand", "swagger",
                          "facade", "rest", "snowscape"],
        "egg": ["yawn", "covet", "wish"], "evolve": ("kegguard", 24, ["warmingdraught"]),
        "drops": [("minecraft:bone", "0-1", None), ("minecraft:white_wool", "0-1", None)],
        "entry": ("Trained to rescue lost hikers in snowy passes, Stumblepup carries a warming tonic in its neck "
                  "barrel—though it often spills half of it tripping over its own paws."),
        "spawns": [liq_spawn("stumblepup-liquor", "common", "4-26", 7.0)],
        "how": [LIQ_HOW.format("common"), "Evolves into Kegguard at level 24."],
    },
    "kegguard": {
        "dex": 3132, "name": "Kegguard", "line": "liq_hound", "types": ["normal", "ice"], **LIQ, "catch": 120,
        "male": 0.5, "egg_groups": ["field"],
        "abilities": ["liquidcourage", "thickfat", "h:tangledfeet"],
        "ability_names": "Liquid Courage / Thick Fat / Tangled Feet (hidden)",
        "stats": stats(80, 85, 75, 45, 65, 50), "ev": evs(hp=1, attack=1), "exp": 142,
        "height": 10, "weight": 640, "shoulder": False, "walk": 0.24,
        "moves": [(1, "warmingdraught"), (1, "tackle"), (1, "tailwhip"), (5, "lick"), (9, "bite"), (13, "headbutt"),
                  (17, "helpinghand"), (21, "takedown"), (24, "warmingdraught"), (28, "icefang"), (32, "playrough"),
                  (36, "bodyslam"), (40, "avalanche")],
        "tm": BASIC_TM + ["bodyslam", "playrough", "crunch", "icefang", "firefang", "dig", "helpinghand", "swagger",
                          "facade", "icebeam", "avalanche", "iciclespear", "snowscape", "bulkup", "icepunch"],
        "egg": [], "evolve": ("avalanchehound", 40, ["closecombat"], [{"variant": "biome",
                                                                       "biomeCondition": "#cobblemon:is_freezing"}]),
        "drops": [("minecraft:bone", "1-2", None), ("minecraft:white_wool", "1-2", None)],
        "entry": ("A sturdy, thick-furred mountain dog carrying a reinforced iron-banded cask under its chin. It braves "
                  "blizzards to locate stranded travelers, sharing warming sips of its herbal tonic to thaw frozen limbs."),
        "spawns": [liq_spawn("kegguard-liquor", "uncommon", "24-40", 1.6)],
        "how": ["Evolve Stumblepup at level 24. It learns Warming Draught when it evolves.", LIQ_HOW.format("uncommon"),
                "Evolves into Avalanche Hound at level 40 in a snowy area."],
    },
    "bootlegger": {
        "dex": 3133, "name": "Bootlegger", "line": "liq_bandit", "types": ["dark"], **LIQ, "catch": 190,
        "male": 0.5, "egg_groups": ["field"],
        "abilities": ["pickpocket", "quickfeet", "h:prankster"],
        "ability_names": "Pickpocket / Quick Feet / Prankster (hidden)",
        "stats": stats(50, 60, 45, 45, 45, 75), "ev": evs(speed=1), "exp": 62,
        "height": 4, "weight": 60, "shoulder": True, "walk": 0.32,
        "moves": [(1, "scratch"), (1, "leer"), (5, "thief"), (9, "bite"), (13, "faketears"), (17, "feintattack"),
                  (22, "contrabandswap"), (26, "nightslash"), (30, "suckerpunch")],
        "tm": BASIC_TM + ["thief", "knockoff", "suckerpunch", "crunch", "uturn", "taunt", "torment", "foulplay",
                          "darkpulse", "dig", "snarl"],
        "egg": ["covet", "switcheroo", "partingshot"],
        "evolve": ("moonshiner", 34, ["knockoff"], [{"variant": "time_range", "range": "night"}]),
        "drops": [("minecraft:glass_bottle", "0-1", None), ("minecraft:gray_dye", "0-1", None)],
        "entry": ("A little smuggler that hauls a stolen jug through the woods at dusk. If it is caught, it plays dead "
                  "until whoever caught it looks away, then bolts with whatever it can carry."),
        "spawns": [liq_spawn("bootlegger-liquor", "common", "4-26", 6.0, timeRange="night")],
        "how": [LIQ_HOW.format("common, at night,"), "It learns Contraband Swap at level 22.",
                "Evolves into Moonshiner at level 34 at night."],
    },
    "moonshiner": {
        "dex": 3134, "name": "Moonshiner", "line": "liq_bandit", "types": ["dark"], **LIQ, "catch": 60,
        "male": 0.5, "egg_groups": ["field"],
        "abilities": ["pickpocket", "quickfeet", "h:prankster"],
        "ability_names": "Pickpocket / Quick Feet / Prankster (hidden)",
        "stats": stats(75, 105, 70, 80, 70, 105), "ev": evs(attack=1, speed=2), "exp": 188,
        "height": 13, "weight": 380, "shoulder": False, "walk": 0.3,
        "moves": [(1, "knockoff"), (1, "scratch"), (1, "leer"), (5, "thief"), (9, "bite"), (13, "faketears"),
                  (17, "feintattack"), (22, "contrabandswap"), (26, "nightslash"), (30, "suckerpunch"), (34, "knockoff"),
                  (40, "nastyplot"), (46, "darkpulse"), (52, "partingshot")],
        "tm": BASIC_TM + ["thief", "knockoff", "suckerpunch", "crunch", "uturn", "taunt", "torment", "foulplay",
                          "darkpulse", "dig", "snarl", "nastyplot", "willowisp", "gunkshot", "throatchop"],
        "egg": [], "evolve": None,
        "drops": [("minecraft:glass_bottle", "1-2", None), ("minecraft:leather", "0-1", None)],
        "entry": ("Moonshiner builds hidden stills deep in mountain forests, using reflective mirrors to hide its "
                  "campfire smoke from patrolling Ranger Pokémon."),
        "spawns": [liq_spawn("moonshiner-liquor", "rare", "34-50", 0.6, timeRange="night")],
        "how": ["Evolve Bootlegger at level 34 at night. It learns Knock Off when it evolves.",
                LIQ_HOW.format("rare, at night,")],
    },
    "bacchudrake": {
        "dex": 3135, "name": "Bacchudrake", "line": "liq_dragon", "types": ["dragon", "fairy"],
        "friendship": 100, "growth": "slow", "catch": 3, "male": -1, "egg_groups": ["undiscovered"],
        "labels": ["legendary"],
        "abilities": ["serenegrace", "h:sweetveil"], "ability_names": "Serene Grace / Sweet Veil (hidden)",
        "stats": stats(100, 90, 90, 130, 100, 90), "ev": evs(special_attack=3), "exp": 300,
        "height": 28, "weight": 1100, "shoulder": False, "walk": 0.3, "fly": True,
        "moves": [(1, "dragonbreath"), (1, "fairywind"), (1, "safeguard"), (10, "twister"), (20, "drainingkiss"),
                  (30, "dragonpulse"), (40, "effervescentroar"), (50, "moonblast"), (60, "dragondance"),
                  (70, "dracometeor"), (80, "lifedew")],
        "tm": BASIC_TM + ["dragonpulse", "dracometeor", "moonblast", "dazzlinggleam", "calmmind", "roost", "hurricane",
                          "outrage", "dragondance", "hyperbeam", "gigaimpact", "mistyterrain", "surf"],
        "egg": [], "evolve": None,
        "drops": [("minecraft:glow_berries", "2-4", None), ("minecraft:gold_ingot", "2-4", None)],
        "entry": ("Said to appear only once a century during the grandest autumn harvest, Bacchudrake's joyous roar "
                  "turns ordinary river water into sparkling nectar."),
        "spawns": [liq_spawn("bacchudrake-liquor", "ultra-rare", "60-70", 0.1)],
        "how": ["Wild: ultra-rare in the Liquor Meadows (an overworld biome added by CobbleEffort: Kanto 0.8.0), level "
                "60-70.", "It learns Effervescent Roar at level 40."],
    },
})
for _sp in ("hopsprout", "flambeer", "sakekoi", "joltini", "ontherox", "brawlerry", "absinthia", "agavolem", "corkscrew",
            "sommelgeist", "meadbee", "peatling", "spiritskull", "caskade", "stillforge", "bacchudrake"):
    LINES[SPECIES[_sp]["line"]] = [_sp]
LINES["liq_hound"] = ["stumblepup", "kegguard", "avalanchehound"]
LINES["liq_bandit"] = ["bootlegger", "moonshiner"]

# --- the user's nicotine and alcohol evolution lines (0.80.0): Nicotiny -> Curedrake -> Cartelord, Emberbutt ->
# Smolderstump -> Cigarghast, Vapulon -> Modwing -> Subohmega (Nicodex); Hopsprout -> Maltwort -> Brawlerry,
# Stumblepup -> Kegguard -> Avalanche Hound, Copperpot -> Alembix -> Stillforge (Liquor Meadows). Names, types,
# methods, signature abilities/moves, final stats and concepts are the user's; abilities/moves in evo_battle.py.
# Earlier single-stage species become first stages (weaker) or final stages (the user's stats, new types).
SUN = [{"variant": "time_range", "range": "day"}, {"variant": "weather", "isRaining": False}]
SPECIES["nicotiny"].update(
    line="nico_leaf", stats=stats(45, 35, 45, 60, 60, 55), exp=58,
    evolve=("curedrake", 22, ["goldenleafstorm"], SUN),
    how=[NICO_HOW.format("common"), "Its ability Pest Deterrent lowers the Attack of Bug-type foes when it switches in.",
         "Evolves into Curedrake at level 22 in the sun (by day, while it isn't raining)."])
SPECIES["cartelord"].update(
    line="nico_leaf", types=["grass", "dark"], stats=stats(95, 115, 90, 85, 80, 65), exp=245,
    moves=SPECIES["cartelord"]["moves"] + [(1, "goldenleafstorm")],
    how=["Evolve Curedrake at level 38 while it holds a King's Rock or a Relic Coin (the item is used up).",
         NICO_HOW.format("rare"), "Its ability Hooked keeps any Pokémon that touches it from switching out on the next turn."])
SPECIES["emberbutt"].update(
    stats=stats(40, 55, 40, 50, 40, 75), exp=56, evolve=("smolderstump", 20, ["ashchoke"]),
    how=[NICO_HOW.format("common"), "It learns Cherry Flick at level 9.", "Evolves into Smolderstump at level 20."])
SPECIES["cigarghast"].update(
    line="nico_ember", types=["fire", "ghost"], stats=stats(70, 65, 75, 120, 105, 80), exp=240,
    abilities=["lingeringember", "flashfire", "h:infiltrator"],
    ability_names="Lingering Ember / Flash Fire / Infiltrator (hidden)",
    how=["Use a Dusk Stone on Smolderstump.", NICO_HOW.format("rare, at night,"), "It learns Smoke Ring at level 21."])
SPECIES["vapulon"].update(
    stats=stats(45, 40, 45, 75, 55, 90), exp=60, evolve=("modwing", 25, ["twincoilsurge"]),
    how=[NICO_HOW.format("common"), "Its ability Cloud Chaser fills the field with fog for 5 turns: Electric moves get "
         "stronger and non-Electric Pokémon miss more.", "Evolves into Modwing at level 25."])
SPECIES["vapulon"]["spawns"] = [nico_spawn("vapulon-ashtray", "common", "6-26", 5.0)]
SPECIES["hopsprout"].update(
    line="liq_brew", stats=stats(45, 40, 50, 60, 60, 50), exp=56, evolve=("maltwort", 18, ["yeastbubble"]),
    how=[LIQ_HOW.format("common"), "Its ability Aromatic Harvest heals it and its allies a little every turn in sun or "
         "rain.", "Evolves into Maltwort at level 18."])
SPECIES["brawlerry"].update(
    line="liq_brew", types=["grass", "fighting"], stats=stats(110, 120, 95, 65, 80, 65), exp=250,
    abilities=["frothyguard", "guts", "h:ironfist"], ability_names="Frothy Guard / Guts / Iron Fist (hidden)",
    moves=SPECIES["brawlerry"]["moves"] + [(1, "seedbomb"), (42, "woodhammer")],
    tm=SPECIES["brawlerry"]["tm"] + ["seedbomb", "woodhammer", "leafblade", "bulletseed", "trailblaze", "grassyterrain"],
    spawns=[liq_spawn("brawlerry-liquor", "rare", "36-50", 0.6)],
    how=["Evolve Maltwort at level 36 while it knows Barroom Blitz.", LIQ_HOW.format("rare"),
         "It learns Barroom Blitz at level 17."])
SPECIES["stillforge"].update(
    stats=stats(90, 75, 115, 130, 90, 40), exp=250,
    abilities=["highproof", "heatproof", "h:steamengine"], ability_names="High Proof / Heatproof / Steam Engine (hidden)",
    spawns=[liq_spawn("stillforge-liquor", "rare", "42-56", 0.4)],
    how=["Evolve Alembix at level 42 with a Fire-type Pokémon in the party.", LIQ_HOW.format("rare"),
         "It learns Distill at level 17."])

SPECIES.update({
    "curedrake": {
        "dex": 3136, "name": "Curedrake", "line": "nico_leaf", "types": ["grass", "poison"], **NICO, "catch": 120,
        "male": 0.5, "egg_groups": ["grass"],
        "abilities": ["alkaloidsap", "chlorophyll", "h:stench"],
        "ability_names": "Alkaloid Sap / Chlorophyll / Stench (hidden)",
        "stats": stats(65, 70, 65, 80, 70, 60), "ev": evs(special_attack=2), "exp": 142,
        "height": 9, "weight": 140, "shoulder": False, "walk": 0.24, "fly": True,
        "moves": [(1, "goldenleafstorm"), (1, "absorb"), (1, "growth"), (5, "poisonpowder"), (9, "megadrain"),
                  (13, "stunspore"), (17, "leechseed"), (22, "goldenleafstorm"), (26, "venoshock"), (30, "gigadrain"),
                  (34, "toxic"), (38, "leafstorm")],
        "tm": BASIC_TM + ["energyball", "gigadrain", "grassknot", "solarbeam", "sunnyday", "sludgebomb", "venoshock",
                          "toxicspikes", "magicalleaf", "knockoff", "acrobatics", "airslash", "toxic"],
        "egg": [], "evolve": ("cartelord", 38, ["knockoff"], [{"variant": "held_item",
                                                               "itemCondition": "cobblemon:kings_rock"}]),
        "evolve_alt": [("cartelord", 38, ["knockoff"], [{"variant": "held_item", "itemCondition": "cobblemon:relic_coin"}])],
        "consume": True,
        "drops": [("minecraft:wheat", "1-2", None), ("minecraft:yellow_dye", "0-1", None)],
        "entry": ("As its leaves mature, they turn a rich, golden-amber hue and curl inward like drying tobacco "
                  "bundles. It hangs upside down from sturdy branches, slowly fermenting its internal sap into a "
                  "potent, dizzying toxin."),
        "spawns": [route_spawn("curedrake-ashtray", "uncommon", "22-38", 2.0, ASHTRAY, timeRange="day")],
        "how": ["Evolve Nicotiny at level 22 in the sun (by day, while it isn't raining). It learns Golden Leaf Storm "
                "when it evolves.", NICO_HOW.format("uncommon, by day,"),
                "Evolves into Cartelord at level 38 while it holds a King's Rock or a Relic Coin (the item is used up)."],
    },
    "smolderstump": {
        "dex": 3137, "name": "Smolderstump", "line": "nico_ember", "types": ["fire", "poison"], **NICO, "catch": 120,
        "male": 0.5, "egg_groups": ["field"],
        "abilities": ["secondhandhaze", "whitesmoke", "h:stench"],
        "ability_names": "Secondhand Haze / White Smoke / Stench (hidden)",
        "stats": stats(65, 70, 70, 85, 80, 60), "ev": evs(special_attack=1, special_defence=1), "exp": 144,
        "height": 6, "weight": 120, "shoulder": False, "walk": 0.22,
        "moves": [(1, "ashchoke"), (1, "ember"), (1, "tackle"), (5, "smokescreen"), (9, "cherryflick"), (13, "smog"),
                  (17, "willowisp"), (20, "ashchoke"), (25, "incinerate"), (30, "sludgebomb"), (35, "lavaplume"),
                  (40, "overheat")],
        "tm": BASIC_TM + ["flamethrower", "fireblast", "overheat", "willowisp", "sludgebomb", "venoshock",
                          "clearsmog", "toxicspikes", "heatwave", "sunnyday", "painsplit"],
        "egg": [], "evolve": None, "evolve_stone": ("cigarghast", "cobblemon:dusk_stone", ["smokering"]),
        "drops": [("minecraft:gunpowder", "0-1", None), ("minecraft:gray_dye", "1-2", None)],
        "entry": ("Its papery armor has burned away almost entirely, leaving a jagged, ash-crusted torso and a thick "
                  "collar of acrid gray smoke. It becomes grumpy and sluggish when wet, coughing out choking clouds of "
                  "soot."),
        "spawns": [nico_spawn("smolderstump-ashtray", "uncommon", "20-40", 2.0)],
        "how": ["Evolve Emberbutt at level 20. It learns Ash Choke when it evolves.", NICO_HOW.format("uncommon"),
                "Evolves into Cigarghast when a Dusk Stone is used on it."],
    },
    "modwing": {
        "dex": 3138, "name": "Modwing", "line": "nico_vapor", "types": ["electric", "flying"], **NICO, "catch": 120,
        "male": 0.5, "egg_groups": ["flying", "mineral"],
        "abilities": ["cloudchaser", "motordrive", "h:galewings"],
        "ability_names": "Cloud Chaser / Motor Drive / Gale Wings (hidden)",
        "stats": stats(60, 50, 65, 90, 65, 100), "ev": evs(speed=2), "exp": 150,
        "height": 7, "weight": 45, "shoulder": False, "walk": 0.34, "fly": True,
        "moves": [(1, "twincoilsurge"), (1, "thundershock"), (1, "peck"), (5, "charge"), (9, "gust"), (13, "shockwave"),
                  (17, "airslash"), (21, "electroball"), (25, "twincoilsurge"), (30, "discharge"), (35, "uturn"),
                  (40, "hurricane"), (45, "thunder")],
        "tm": BASIC_TM + ["thunderbolt", "thunder", "voltswitch", "electroball", "chargebeam", "electricterrain",
                          "raindance", "airslash", "hurricane", "uturn", "roost", "tailwind", "defog", "acrobatics",
                          "agility", "thunderwave"],
        "egg": [], "evolve": None, "evolve_stone": ("subohmega", "cobblemon:thunder_stone", ["flashcannon"]),
        "drops": [("minecraft:redstone", "2-4", None), ("minecraft:iron_nugget", "1-2", None)],
        "entry": ("Bulkier and boxier than Vapulon, Modwing sports dual battery cells on its flanks and an adjustable "
                  "airflow ring around its neck that whistles when it dives."),
        "spawns": [nico_spawn("modwing-ashtray", "uncommon", "25-42", 2.0)],
        "how": ["Evolve Vapulon at level 25. It learns Twin-Coil Surge when it evolves.", NICO_HOW.format("uncommon"),
                "Evolves into Subohmega when a Thunder Stone is used on it."],
    },
    "subohmega": {
        "dex": 3139, "name": "Subohmega", "line": "nico_vapor", "types": ["electric", "steel"], **NICO, "catch": 45,
        "male": -1, "egg_groups": ["flying", "mineral"],
        "abilities": ["overclockedcoil", "lightningrod", "h:steelworker"],
        "ability_names": "Overclocked Coil / Lightning Rod / Steelworker (hidden)",
        "stats": stats(85, 70, 95, 125, 80, 70), "ev": evs(special_attack=3), "exp": 245,
        "height": 16, "weight": 1450, "shoulder": False, "walk": 0.3, "fly": True,
        "moves": [(1, "flashcannon"), (1, "twincoilsurge"), (1, "thundershock"), (1, "metalclaw"), (1, "charge"),
                  (1, "shockwave"), (1, "airslash"), (1, "discharge"), (50, "steelbeam"), (55, "zapcannon")],
        "tm": BASIC_TM + ["thunderbolt", "thunder", "voltswitch", "electroball", "chargebeam", "electricterrain",
                          "flashcannon", "steelbeam", "irondefense", "heavyslam", "ironhead", "steelwing", "airslash",
                          "hurricane", "roost", "gigaimpact", "hyperbeam", "thunderwave"],
        "egg": [], "evolve": None,
        "drops": [("minecraft:iron_ingot", "1-3", None), ("minecraft:redstone", "2-4", None)],
        "entry": ("A heavy, industrial-grade mechanical falcon constructed from brushed stainless steel and glowing "
                  "resistance coils. Its chest glows cherry-red before it unleashes colossal, storm-sized plumes of "
                  "electrified vapor."),
        "spawns": [nico_spawn("subohmega-ashtray", "rare", "40-56", 0.4)],
        "how": ["Use a Thunder Stone on Modwing. It learns Flash Cannon when it evolves.", NICO_HOW.format("rare")],
    },
    "maltwort": {
        "dex": 3140, "name": "Maltwort", "line": "liq_brew", "types": ["grass", "fairy"], **LIQ, "catch": 120,
        "male": 0.5, "egg_groups": ["grass", "fairy"],
        "abilities": ["fermentation", "sweetveil", "h:aromaveil"],
        "ability_names": "Fermentation / Sweet Veil / Aroma Veil (hidden)",
        "stats": stats(70, 65, 70, 75, 75, 50), "ev": evs(hp=1, special_attack=1), "exp": 144,
        "height": 8, "weight": 320, "shoulder": False, "walk": 0.2,
        "moves": [(1, "yeastbubble"), (1, "absorb"), (1, "sweetscent"), (5, "growth"), (9, "megadrain"),
                  (13, "drainingkiss"), (18, "yeastbubble"), (22, "gigadrain"), (26, "aromatherapy"),
                  (30, "barroomblitz"), (34, "dazzlinggleam"), (38, "energyball")],
        "tm": BASIC_TM + ["energyball", "gigadrain", "grassknot", "solarbeam", "sunnyday", "dazzlinggleam",
                          "drainingkiss", "mistyterrain", "grassyterrain", "charm", "bodyslam", "brickbreak"],
        "egg": [], "evolve": ("brawlerry", 36, [], [{"variant": "has_move", "move": "barroomblitz"}]),
        "drops": [("minecraft:wheat", "1-3", None), ("minecraft:copper_ingot", "0-1", None)],
        "entry": ("A bubbling, copper-kettle-shaped creature with sprouting barley ears for arms and a crown of frothy "
                  "white foam. It hums softly as it warms its internal sugars, attracting sweet-toothed Pokémon from "
                  "miles around."),
        "spawns": [liq_spawn("maltwort-liquor", "uncommon", "18-36", 2.0)],
        "how": ["Evolve Hopsprout at level 18. It learns Yeast Bubble when it evolves.", LIQ_HOW.format("uncommon"),
                "It learns Barroom Blitz at level 30, and evolves into Brawlerry at level 36 once it knows it."],
    },
    "avalanchehound": {
        "dex": 3141, "name": "Avalanche Hound", "line": "liq_hound", "types": ["normal", "fighting"], **LIQ,
        "catch": 45, "male": 0.5, "egg_groups": ["field"],
        "abilities": ["alpinespirit", "thickfat", "h:liquidcourage"],
        "ability_names": "Alpine Spirit / Thick Fat / Liquid Courage (hidden)",
        "stats": stats(105, 115, 90, 60, 80, 70), "ev": evs(attack=2, hp=1), "exp": 245,
        "height": 18, "weight": 1600, "shoulder": False, "walk": 0.28,
        "moves": [(1, "closecombat"), (1, "warmingdraught"), (1, "tackle"), (1, "bite"), (1, "headbutt"),
                  (1, "icefang"), (40, "closecombat"), (44, "bodyslam"), (48, "avalanche"), (52, "doubleedge"),
                  (58, "superpower")],
        "tm": BASIC_TM + ["closecombat", "bodyslam", "playrough", "crunch", "icefang", "firefang", "dig", "avalanche",
                          "icepunch", "bulkup", "earthquake", "snowscape", "gigaimpact", "hyperbeam", "helpinghand",
                          "bodypress", "superpower", "drainpunch"],
        "egg": [], "evolve": None,
        "drops": [("minecraft:bone", "1-3", None), ("minecraft:oak_planks", "1-2", None)],
        "entry": ("A massive, heroic canine wearing two heavy oak barrels strapped across its broad shoulders like "
                  "cannon pods. It charges through ten-foot snowdrifts effortlessly, launching pressurized blasts of "
                  "warming tonic to shatter ice walls."),
        "spawns": [liq_spawn("avalanchehound-liquor", "rare", "40-56", 0.4)],
        "how": ["Evolve Kegguard at level 40 in a snowy area. It learns Close Combat when it evolves.",
                LIQ_HOW.format("rare")],
    },
    "copperpot": {
        "dex": 3142, "name": "Copperpot", "line": "liq_still", "types": ["steel"], **LIQ, "catch": 190,
        "male": -1, "egg_groups": ["mineral"],
        "abilities": ["heatproof", "lightmetal", "h:waterabsorb"],
        "ability_names": "Heatproof / Light Metal / Water Absorb (hidden)",
        "stats": stats(55, 45, 70, 60, 50, 30), "ev": evs(defence=1), "exp": 58,
        "height": 4, "weight": 180, "shoulder": True, "walk": 0.2,
        "moves": [(1, "tackle"), (1, "watergun"), (5, "metalclaw"), (9, "irondefense"), (13, "bubble"),
                  (17, "mirrorshot"), (21, "waterpulse"), (26, "flashcannon")],
        "tm": BASIC_TM + ["flashcannon", "irondefense", "waterpulse", "raindance", "gyroball", "heavyslam",
                          "steelbeam", "scald", "snowscape"],
        "egg": ["acidarmor", "aquaring"], "evolve": ("alembix", 26, ["condense"]),
        "drops": [("minecraft:copper_ingot", "1-2", None), ("minecraft:water_bucket", None, 0.05)],
        "entry": ("A small, round, riveted copper kettle with stubby legs and a whistling lid. It collects morning dew "
                  "and rainwater inside its hollow body, keeping it remarkably pure."),
        "spawns": [liq_spawn("copperpot-liquor", "common", "6-26", 5.0)],
        "how": [LIQ_HOW.format("common"), "Evolves into Alembix at level 26."],
    },
    "alembix": {
        "dex": 3143, "name": "Alembix", "line": "liq_still", "types": ["steel", "water"], **LIQ, "catch": 90,
        "male": -1, "egg_groups": ["mineral"],
        "abilities": ["condenser", "heatproof", "h:waterabsorb"],
        "ability_names": "Condenser / Heatproof / Water Absorb (hidden)",
        "stats": stats(70, 55, 90, 90, 75, 35), "ev": evs(defence=1, special_attack=1), "exp": 148,
        "height": 10, "weight": 820, "shoulder": False, "walk": 0.18,
        "moves": [(1, "condense"), (1, "tackle"), (1, "watergun"), (1, "metalclaw"), (9, "irondefense"),
                  (13, "bubble"), (17, "mirrorshot"), (21, "waterpulse"), (26, "condense"), (30, "scald"),
                  (34, "flashcannon"), (38, "surf"), (42, "steelbeam")],
        "tm": BASIC_TM + ["flashcannon", "irondefense", "waterpulse", "raindance", "gyroball", "heavyslam",
                          "steelbeam", "scald", "surf", "hydropump", "icebeam", "calmmind", "snowscape"],
        "egg": [], "evolve": ("stillforge", 42, ["flamethrower"], [{"variant": "party_member", "target": "type=fire",
                                                                    "contains": True}]),
        "drops": [("minecraft:copper_ingot", "1-3", None), ("minecraft:glass_bottle", "0-1", None)],
        "entry": ("It grows a long, gracefully curved swan-neck pipe from its head that coils into a cooling tank on "
                  "its back. It constantly drips crystal-clear distilled water from its spout, purifying polluted "
                  "ponds wherever it walks."),
        "spawns": [liq_spawn("alembix-liquor", "uncommon", "26-42", 1.6)],
        "how": ["Evolve Copperpot at level 26. It learns Condense when it evolves.", LIQ_HOW.format("uncommon"),
                "Evolves into Stillforge at level 42 with a Fire-type Pokémon in the party."],
    },
})
for _old in ("nico_seedling", "nico_baron", "nico_cigar", "liq_hops", "liq_brawl"):
    LINES.pop(_old, None)
LINES["nico_leaf"] = ["nicotiny", "curedrake", "cartelord"]
LINES["nico_ember"] = ["emberbutt", "smolderstump", "cigarghast"]
LINES["nico_vapor"] = ["vapulon", "modwing", "subohmega"]
LINES["liq_brew"] = ["hopsprout", "maltwort", "brawlerry"]
LINES["liq_still"] = ["copperpot", "alembix", "stillforge"]

# --- Hopple -> Rabbrute (#3144-3145, Sundor Region art, names kept; the user's idea): a solo/horde Pokémon like
# Wishiwashi. With 3+ Hopples in the party, a Hopple that knows Call of the Den can use it from the interaction wheel
# (CobbleEffort: Kanto's DenCall): every Hopple in the party fuses into one Rabbrute, its permanent "family" form, a
# titanic rabbit monster almost 80 blocks tall. The evolution needs the den_called flag, which only that sets.
SPECIES.update({
    "hopple": {
        "dex": 3144, "name": "Hopple", "line": "den", "types": ["normal"], "friendship": 70, "growth": "medium_fast",
        "catch": 255, "male": 0.5, "egg_groups": ["field"],
        "abilities": ["runaway", "pickup", "h:friendguard"], "ability_names": "Run Away / Pickup / Friend Guard (hidden)",
        "stats": stats(45, 50, 40, 30, 40, 75), "ev": evs(speed=1), "exp": 52,
        "height": 4, "weight": 30, "shoulder": True, "walk": 0.34,
        "data_files": {
            "cobbleeffort/species_features/den_called.json":
                {"keys": ["den_called"], "type": "flag", "isAspect": False, "default": False},
            "cobbleeffort/species_feature_assignments/den_called.json":
                {"pokemon": ["cobbleeffort:hopple"], "features": ["den_called"]},
        },
        "moves": [(1, "calloftheden"), (1, "tackle"), (1, "tailwhip"), (4, "quickattack"), (8, "doublekick"),
                  (12, "bite"), (16, "helpinghand"), (20, "headbutt"), (24, "bounce"), (28, "playrough"),
                  (32, "superfang"), (36, "highjumpkick")],
        "tm": BASIC_TM + ["bodyslam", "doublekick", "uturn", "playrough", "dig", "bounce", "helpinghand", "charm",
                          "swift", "thief", "lowkick", "superfang"],
        "egg": ["followme", "covet", "endeavor"],
        "evolve": ("rabbrute", 1, ["closecombat"], [{"variant": "properties", "target": "den_called"}]),
        "drops": [("minecraft:rabbit_hide", "0-1", None), ("minecraft:rabbit_foot", None, 0.05)],
        "entry": ("A timid little rabbit that is never far from its den. When one is in danger it thumps the ground, and "
                  "its whole family comes running."),
        "spawns": [route_spawn("hopple-wild", "common", "3-25", 9.0,
                               ["#cobblemon:is_plains", "#cobblemon:is_grassland", "#cobblemon:is_forest"])],
        "how": ["Wild: common in plains, grasslands and forests.",
                "Family form: with three or more Hopples in your party, open the interaction wheel on a Hopple that "
                "knows Call of the Den and choose Call of the Den. Every Hopple in the party fuses into one Rabbrute "
                "(needs CobbleEffort: Kanto 0.10.0 or later)."],
    },
    "rabbrute": {
        "dex": 3145, "name": "Rabbrute", "line": "den", "types": ["normal", "fighting"], "friendship": 70,
        "growth": "medium_fast", "catch": 3, "male": 0.5, "egg_groups": ["field"],
        "abilities": ["guts", "ironfist", "h:scrappy"], "ability_names": "Guts / Iron Fist / Scrappy (hidden)",
        "stats": stats(125, 150, 110, 40, 85, 90), "ev": evs(attack=3), "exp": 270,
        "height": 800, "weight": 9999, "shoulder": False, "walk": 0.3,
        "moves": [(1, "closecombat"), (1, "calloftheden"), (1, "tackle"), (1, "doublekick"), (1, "bite"),
                  (1, "headbutt"), (1, "superfang"), (1, "highjumpkick"), (40, "hammerarm"), (46, "earthquake"),
                  (52, "gigaimpact"), (58, "bulkup")],
        "tm": BASIC_TM + ["bodyslam", "closecombat", "hammerarm", "earthquake", "rockslide", "stoneedge", "bulkup",
                          "brickbreak", "drainpunch", "icepunch", "firepunch", "thunderpunch", "gigaimpact",
                          "hyperbeam", "superpower", "bodypress", "knockoff"],
        "egg": [], "evolve": None,
        "drops": [("minecraft:rabbit_hide", "8-16", None), ("minecraft:rabbit_foot", "1-3", None)],
        "entry": ("The family form of Hopple. When a den is threatened, its Hopples pile into one another and fuse into "
                  "a titan as tall as a mountain; every white tuft on it is a little face, and every red speck an eye "
                  "watching over the family."),
        "spawns": [],
        "how": ["Hopple's family form: with three or more Hopples in your party, use Call of the Den from the "
                "interaction wheel of a Hopple that knows it (CobbleEffort: Kanto 0.10.0+). All the party's Hopples "
                "fuse into one Rabbrute, permanently.", "It isn't found in the wild."],
    },
})
LINES["den"] = ["hopple", "rabbrute"]

# --- Chawp -> Sawk / Throh / Kiq (#3146-3147, @magikdex's Cornera region art, names kept; the user's idea): a baby
# fighter that branches like Tyrogue (by Attack vs Defence at level 20) into Sawk, Throh or the new Kiq, the third of
# their trinity. Each of the three has a Gi form, unlocked by the Master's Gi (gi.py).
FIGHT_TM = BASIC_TM + ["brickbreak", "bulkup", "lowkick", "lowsweep", "rocksmash", "rocktomb", "rockslide", "bulldoze",
                       "focusblast", "poisonjab", "drainpunch", "icepunch", "firepunch", "thunderpunch", "aerialace",
                       "taunt", "swagger", "bodyslam", "endeavor", "reversal", "helpinghand", "coaching", "falseswipe",
                       "knockoff", "uturn", "vacuumwave", "detect", "counter", "seismictoss"]
CHAWP_EARLY = [(1, "tackle"), (1, "leer"), (1, "fakeout"), (5, "focusenergy"), (9, "karatechop"), (13, "lowkick"),
               (17, "seismictoss")]
SPECIES.update({
    "chawp": {
        "dex": 3146, "name": "Chawp", "line": "cornera_fighters", "types": ["fighting"], "friendship": 70,
        "growth": "medium_fast", "catch": 75, "male": 1.0, "egg_groups": ["undiscovered"],
        "abilities": ["innerfocus", "guts", "h:scrappy"], "ability_names": "Inner Focus / Guts / Scrappy (hidden)",
        "stats": stats(40, 50, 45, 25, 45, 45), "ev": evs(attack=1), "exp": 42,
        "height": 6, "weight": 180, "shoulder": False, "walk": 0.32,
        "moves": CHAWP_EARLY + [(20, "doublekick"), (24, "revenge"), (28, "brickbreak")],
        "tm": FIGHT_TM, "egg": ["machpunch", "vacuumwave", "quickguard", "feint", "bulletpunch"],
        "evolve": ("cobblemon:sawk", 20, ["karatechop"],
                   [{"variant": "stat_compare", "highStat": "attack", "lowStat": "defence"}]),
        "evolve_alt": [("cobblemon:throh", 20, ["seismictoss"],
                        [{"variant": "stat_compare", "highStat": "defence", "lowStat": "attack"}]),
                       ("kiq", 20, ["doublekick"], [{"variant": "stat_equal", "statOne": "attack", "statTwo": "defence"}])],
        "drops": [("minecraft:white_wool", "0-1", None), ("minecraft:string", "0-2", None)],
        "entry": ("It picks fights with anything bigger than itself just to prove how tough it is, and it never stays "
                  "down. Whether it trains its strikes, its throws or its kicks decides what it becomes."),
        "spawns": [route_spawn("chawp-hills", "uncommon", "5-20", 3.0,
                               ["#cobblemon:is_hills", "#cobblemon:is_mountain", "#cobblemon:is_plains"]),
                   spawn("chawp-dojo", "common", "8-22", 12.0, {"structures": ["cobbleeffort:dojo"]})],
        "how": ["Wild: uncommon in hills, mountains and plains; common around dojos.",
                "Evolves at level 20: into Sawk if its Attack is higher than its Defence, into Throh if its Defence is "
                "higher, and into Kiq if they're equal (like Tyrogue)."],
    },
    "kiq": {
        "dex": 3147, "name": "Kiq", "line": "cornera_fighters", "types": ["fighting"], "friendship": 70,
        "growth": "medium_fast", "catch": 45, "male": 1.0, "egg_groups": ["human_like"],
        "abilities": ["limber", "innerfocus", "h:moldbreaker"], "ability_names": "Limber / Inner Focus / Mold Breaker (hidden)",
        "stats": stats(75, 115, 75, 30, 75, 95), "ev": evs(speed=2), "exp": 163,
        "height": 14, "weight": 520, "shoulder": False, "walk": 0.42,
        "moves": [(1, "doublekick")] + CHAWP_EARLY + [(20, "rollingkick"), (24, "revenge"),
                                                      (28, "lowsweep"), (32, "triplekick"), (36, "bulkup"),
                                                      (40, "blazekick"), (44, "tropkick"), (48, "highjumpkick"),
                                                      (52, "closecombat"), (56, "megakick")],
        "tm": FIGHT_TM + ["closecombat", "highjumpkick", "megakick", "tripleaxel", "blazekick", "tropkick",
                          "gigaimpact", "superpower", "bodypress", "agility", "throatchop", "stompingtantrum",
                          "earthquake", "zenheadbutt", "trailblaze"],
        "egg": ["machpunch", "vacuumwave", "quickguard", "feint", "bulletpunch"],
        "evolve": None,
        "drops": [("minecraft:white_wool", "0-2", None), ("cobblemon:black_belt", None, 2.0)],
        "entry": ("The kickboxer of the trinity it forms with Sawk and Throh. It keeps its guard up at all times and "
                  "fights only with its legs; one of its kicks can snap a tree trunk clean through."),
        "spawns": [route_spawn("kiq-mountains", "rare", "25-40", 1.0, ["#cobblemon:is_hills", "#cobblemon:is_mountain"]),
                   spawn("kiq-dojo", "uncommon", "25-40", 2.0, {"structures": ["cobbleeffort:dojo"]})],
        "how": ["Evolve Chawp at level 20 when its Attack and Defence are equal.",
                "Wild: rare in hills and mountains, uncommon around dojos.",
                "Gi form (Fighting/Ice): use a Master's Gi on it."],
    },
})
LINES["cornera_fighters"] = ["chawp", "kiq"]

# --- Tardigrub -> Aristograd (#3148-3149, @victorious_trainer's Pokémon Victory art, names kept; the user's idea): a
# tardigrade and the great water bear that carries its young in four pods in its back and launches them at its foes
# like Dragapault's darts (Grub Volley). Ability Cryptobiosis: tardigrades survive almost anything.
TARDI = dict(male=0.5, egg_groups=["water_1", "bug"], friendship=50, growth="medium_slow",
             abilities=["cryptobiosis", "waterveil", "h:shellarmor"],
             ability_names="Cryptobiosis (its own: once per battle, a hit that would knock it out leaves it at 1 HP) / "
                           "Water Veil / Shell Armor (hidden)")
TARDI_EARLY = [(1, "tackle"), (1, "watergun"), (4, "defensecurl"), (8, "bugbite"), (12, "bubblebeam"), (16, "rollout"),
               (20, "aquaring"), (24, "lunge"), (28, "irondefense"), (32, "liquidation")]
TARDI_TM = BASIC_TM + ["surf", "waterpulse", "raindance", "chillingwater", "liquidation", "scald", "bugbuzz", "xscissor",
                       "lunge", "pounce", "bugbite", "strugglebug", "uturn", "irondefense", "bodyslam", "rollout",
                       "icywind", "icebeam", "dig", "bulldoze", "endure", "takedown", "skittersmack"]
SPECIES.update({
    "tardigrub": {
        "dex": 3148, "name": "Tardigrub", "line": "tardigrade", "types": ["water", "bug"], **TARDI,
        "stats": stats(60, 45, 70, 30, 50, 25), "ev": evs(defence=1), "catch": 190, "exp": 58,
        "height": 4, "weight": 120, "shoulder": True, "walk": 0.18, "swims": True,
        "moves": TARDI_EARLY,
        "tm": TARDI_TM, "egg": ["curse", "stockpile", "recover", "acidarmor", "mudshot"],
        "evolve": ("aristograd", 35, ["grubvolley"]),
        "drops": [("minecraft:moss_block", "0-1", None), ("minecraft:slime_ball", None, 10.0)],
        "entry": ("It lives in damp moss and puddles. When the water dries up it curls into a husk and waits, for years "
                  "if it must; a single drop of rain brings it back to life."),
        "spawns": [route_spawn("tardigrub-wetlands", "common", "3-30", 6.0,
                               ["#cobblemon:is_swamp", "#cobblemon:is_river", "#cobblemon:is_freshwater"]),
                   spawn("tardigrub-lush", "common", "3-30", 6.0, {"canSeeSky": False, "biomes": ["minecraft:lush_caves"]})],
        "how": ["Wild: common in swamps, rivers and lakes, and in lush caves.",
                "Evolves into Aristograd at level 35, learning Grub Volley."],
    },
    "aristograd": {
        "dex": 3149, "name": "Aristograd", "line": "tardigrade", "types": ["water", "bug"], **TARDI,
        "stats": stats(105, 95, 115, 55, 95, 50), "ev": evs(defence=2), "catch": 60, "exp": 182,
        "height": 16, "weight": 2650, "shoulder": False, "walk": 0.16, "swims": True,
        "moves": [(1, "grubvolley")] + TARDI_EARLY + [(35, "grubvolley"), (40, "bodypress"), (46, "wavecrash"),
                                                      (52, "firstimpression"), (58, "shellsmash")],
        "tm": TARDI_TM + ["bodypress", "heavyslam", "wavecrash", "hydropump", "gigaimpact", "hyperbeam", "earthquake",
                          "megahorn"],
        "egg": ["curse", "stockpile", "recover", "acidarmor", "mudshot"],
        "evolve": None,
        "drops": [("minecraft:moss_block", "1-2", None), ("minecraft:slime_ball", "0-2", None)],
        "entry": ("It carries its young in four pods in its back. In battle it fires them at its foes two at a time; "
                  "the little ones bounce off, scurry back and climb in again, thrilled."),
        "spawns": [route_spawn("aristograd-wetlands", "rare", "35-50", 1.0, ["#cobblemon:is_swamp", "#cobblemon:is_river"])],
        "how": ["Evolve Tardigrub at level 35. It learns Grub Volley when it evolves.",
                "Wild: rare in swamps and rivers."],
    },
})
LINES["tardigrade"] = ["tardigrub", "aristograd"]

# --- Sparkling (#3150, the user's design and art, artist not named; our name): a solo/swarm Pokémon like Wishiwashi.
# A tiny Electric/Flying starling; its ability Murmuration (Schooling for birds) turns it, from level 20 and while above
# a quarter of its HP, into its battle-only Swarm Form: thousands of Sparklings as one ~20-block-tall bird.
SPECIES.update({
    "sparkling": {
        "dex": 3150, "name": "Sparkling", "line": "starling", "types": ["electric", "flying"], "friendship": 70,
        "growth": "fast", "catch": 120, "male": 0.5, "egg_groups": ["flying"],
        "abilities": ["murmuration", "h:murmuration"],
        "ability_names": "Murmuration (its own: from level 20, while above a quarter of its HP, it calls its flock "
                         "and fights in its Swarm Form)",
        "stats": stats(45, 25, 20, 30, 25, 45), "ev": evs(speed=1), "exp": 61,
        "height": 3, "weight": 30, "shoulder": True, "walk": 0.3, "fly": True,
        "forms": [{"name": "Swarm", "aspects": ["swarm-form"], "battleOnly": True, "evolutions": [],
                   "baseStats": stats(45, 120, 100, 145, 100, 110), "baseExperienceYield": 220,
                   "height": 200, "weight": 9999, "labels": ["cobbleeffort", "custom"]}],
        "form_models": [("swarm-form", "sparkling_swarm")],
        "moves": [(1, "peck"), (1, "thundershock"), (1, "growl"), (5, "quickattack"), (9, "charge"), (13, "spark"),
                  (17, "wingattack"), (21, "uproar"), (25, "airslash"), (29, "discharge"), (33, "acrobatics"),
                  (37, "thunderbolt"), (41, "hurricane"), (45, "thunder"), (49, "bravebird")],
        "tm": BASIC_TM + ["thunderbolt", "thunder", "voltswitch", "thunderwave", "electroball", "risingvoltage",
                          "charge", "airslash", "aerialace", "acrobatics", "uturn", "fly", "roost", "tailwind",
                          "hurricane", "bravebird", "dualwingbeat", "raindance", "uproar", "hypervoice", "swift",
                          "electricterrain", "wildcharge", "hyperbeam", "gigaimpact"],
        "egg": ["mirrormove", "featherdance", "pursuit", "roost", "zingzap"],
        "evolve": None,
        "drops": [("minecraft:feather", "0-2", None), ("minecraft:glowstone_dust", None, 10.0)],
        "entry": ("Alone it is a timid little bird that sparks when startled. When danger comes it calls, and thousands "
                  "of Sparklings pour out of the sky and fly as one giant bird, crackling with their combined charge."),
        "spawns": [route_spawn("sparkling-fields", "common", "3-30", 8.0,
                               ["#cobblemon:is_plains", "#cobblemon:is_grassland", "#cobblemon:is_forest"]),
                   route_spawn("sparkling-storm", "common", "10-40", 14.0, ["#cobblemon:is_overworld"], isThundering=True)],
        "how": ["Wild: common in plains, grasslands and forests, and everywhere during thunderstorms.",
                "Swarm Form: in battle, from level 20, while its HP is above a quarter, its ability Murmuration calls "
                "its flock and it becomes a ~20-block-tall bird made of thousands of Sparklings (like Wishiwashi)."],
    },
})
LINES["starling"] = ["sparkling"]

# --- Ufly (#3159, after @maumesdex's art, name kept): another solo/swarm Pokémon, Bug/Psychic. A plump little neon bug;
# its ability Neon Swarm (Schooling, like Murmuration) turns it, from level 20 and while above a quarter of its HP, into
# its battle-only Swarm Form: thousands of Uflys as one ~10-block flying saucer on a stalk planted in an arch.
SPECIES.update({
    "ufly": {
        "dex": 3159, "name": "Ufly", "line": "ufly", "types": ["bug", "psychic"], "friendship": 70,
        "growth": "fast", "catch": 120, "male": 0.5, "egg_groups": ["bug"],
        "abilities": ["neonswarm", "h:neonswarm"],
        "ability_names": "Neon Swarm (its own: from level 20, while above a quarter of its HP, it calls its swarm and "
                         "fights in its Swarm Form)",
        "stats": stats(40, 25, 35, 45, 35, 50), "ev": evs(special_attack=1), "exp": 61,
        "height": 4, "weight": 20, "shoulder": True, "walk": 0.3, "fly": True,
        "forms": [{"name": "Swarm", "aspects": ["swarm-form"], "battleOnly": True, "evolutions": [],
                   "baseStats": stats(40, 80, 115, 140, 125, 75), "baseExperienceYield": 220,
                   "height": 100, "weight": 9999, "labels": ["cobbleeffort", "custom"]}],
        "form_models": [("swarm-form", "ufly_swarm")],
        "moves": [(1, "tackle"), (1, "confusion"), (1, "stringshot"), (5, "supersonic"), (9, "strugglebug"),
                  (13, "psybeam"), (17, "confuseray"), (21, "lightscreen"), (25, "psyshock"), (29, "tailglow"),
                  (33, "bugbuzz"), (37, "psychic"), (41, "quiverdance"), (45, "futuresight"), (49, "expandingforce")],
        "tm": BASIC_TM + ["psychic", "psyshock", "bugbuzz", "uturn", "lightscreen", "reflect", "calmmind",
                          "dazzlinggleam", "energyball", "thunderwave", "trickroom", "swift", "strugglebug", "pounce",
                          "lunge", "skittersmack", "futuresight", "expandingforce", "psychicterrain", "hyperbeam",
                          "gigaimpact", "solarbeam", "shadowball", "allyswitch", "imprison"],
        "egg": ["tailglow", "pollenpuff", "trick", "moonlight"],
        "evolve": None,
        "drops": [("minecraft:glowstone_dust", "0-2", None), ("minecraft:glow_berries", None, 10.0)],
        "entry": ("On moonless nights strange lights hover over the fields and vanish: a single Ufly's glow is faint, "
                  "but when it calls, its swarm gathers into a great humming saucer of neon light."),
        "spawns": [route_spawn("ufly-fields", "common", "3-30", 8.0,
                               ["#cobblemon:is_plains", "#cobblemon:is_grassland", "#cobblemon:is_swamp",
                                "#cobblemon:is_forest"], timeRange="night"),
                   route_spawn("ufly-new-moon", "common", "10-40", 14.0, ["#cobblemon:is_overworld"],
                               timeRange="night", moonPhase=4)],
        "how": ["Wild: common at night in plains, grasslands, swamps and forests, and everywhere on new-moon nights.",
                "Swarm Form: in battle, from level 20, while its HP is above a quarter, its ability Neon Swarm calls its "
                "swarm and it becomes a ~10-block flying saucer made of thousands of Uflys (like Wishiwashi)."],
    },
})
LINES["ufly"] = ["ufly"]

# --- The cairn line (#3160-3162, the user's art, artist not named, names kept): Stackid -> Stackoulder (20) ->
# Piloulder (40), pure Rock: a cairn of little faced stones, a boulder balancing stones, an inukshuk golem.
CAIRN = dict(male=0.5, egg_groups=["mineral"], friendship=50, growth="medium_slow",
             abilities=["sturdy", "rockhead", "h:stamina"], ability_names="Sturdy / Rock Head / Stamina (hidden)")
CAIRN_EARLY = [(1, "tackle"), (1, "defensecurl"), (4, "rockthrow"), (8, "harden"), (12, "smackdown"),
               (16, "rollout"), (20, "rocktomb")]
CAIRN_TM = BASIC_TM + ["rockslide", "stoneedge", "rocktomb", "rockblast", "stealthrock", "sandstorm", "smackdown",
                       "rockpolish", "irondefense", "bodypress", "bulldoze", "earthquake", "stompingtantrum",
                       "highhorsepower", "heavyslam", "ironhead", "brickbreak", "rockslide", "meteorbeam", "powergem",
                       "earthpower", "selfdestruct", "explosion", "gyroball", "trick", "rollout"]
SPECIES.update({
    "stackid": {
        "dex": 3160, "name": "Stackid", "line": "cairn", "types": ["rock"], **CAIRN,
        "stats": stats(50, 55, 85, 25, 40, 20), "ev": evs(defence=1), "catch": 190, "exp": 60,
        "height": 6, "weight": 400, "shoulder": False, "walk": 0.2,
        "moves": CAIRN_EARLY, "tm": CAIRN_TM, "egg": ["headsmash", "wideguard", "curse", "block", "accelerock"],
        "evolve": ("stackoulder", 20, ["rockpolish"]),
        "drops": [("minecraft:cobblestone", "1-3", None), ("minecraft:flint", "0-1", None)],
        "entry": ("Every stone in its stack has a face and a mood of its own, and they squabble constantly. Travellers "
                  "who find one standing by a mountain path add a pebble to the top for luck; it pretends not to notice."),
        "spawns": [route_spawn("stackid-slopes", "common", "3-22", 6.0,
                               ["#cobblemon:is_mountain", "#cobblemon:is_hills", "#cobblemon:is_highlands",
                                "minecraft:stony_shore"])],
        "how": ["Wild: common on mountains, hills, highlands and stony shores.", "Evolves into Stackoulder at level 20."],
    },
    "stackoulder": {
        "dex": 3161, "name": "Stackoulder", "line": "cairn", "types": ["rock"], **CAIRN,
        "stats": stats(70, 80, 110, 35, 60, 30), "ev": evs(defence=2), "catch": 90, "exp": 137,
        "height": 11, "weight": 1450, "shoulder": False, "walk": 0.22,
        "moves": [(1, "rockpolish")] + CAIRN_EARLY + [(20, "rockpolish"), (25, "headbutt"), (30, "rockslide"),
                                                      (35, "irondefense")],
        "tm": CAIRN_TM, "egg": ["headsmash", "wideguard", "curse", "block", "accelerock"],
        "evolve": ("piloulder", 40, ["stoneedge"]),
        "drops": [("minecraft:cobblestone", "2-4", None), ("minecraft:flint", "0-2", None)],
        "entry": ("It never drops the stones it balances, not even in battle. Its sense of balance is so fine that it "
                  "can feel an earthquake coming a whole day before it strikes."),
        "spawns": [route_spawn("stackoulder-slopes", "uncommon", "20-40", 2.0,
                               ["#cobblemon:is_mountain", "#cobblemon:is_hills", "#cobblemon:is_highlands"])],
        "how": ["Evolve Stackid at level 20.", "Wild: uncommon on mountains, hills and highlands.",
                "Evolves into Piloulder at level 40."],
    },
    "piloulder": {
        "dex": 3162, "name": "Piloulder", "line": "cairn", "types": ["rock"], **CAIRN,
        "stats": stats(95, 125, 140, 45, 80, 30), "ev": evs(defence=3), "catch": 45, "exp": 241,
        "height": 25, "weight": 4100, "shoulder": False, "walk": 0.25,
        "moves": [(1, "stoneedge"), (1, "rockpolish")] + CAIRN_EARLY + [(20, "rockpolish"), (25, "headbutt"),
                                                                       (30, "rockslide"), (35, "irondefense"),
                                                                       (40, "stoneedge"), (46, "bodypress"),
                                                                       (52, "wideguard"), (58, "headsmash")],
        "tm": CAIRN_TM + ["gigaimpact", "hyperbeam", "hammerarm", "superpower", "stoneaxe"],
        "egg": ["headsmash", "wideguard", "curse", "block", "accelerock"],
        "evolve": None,
        "drops": [("minecraft:cobblestone", "2-5", None), ("minecraft:moss_block", "0-1", None),
                  ("cobblemon:hard_stone", None, 5.0)],
        "entry": ("It stands for years on high ridges, so still that it is mistaken for a stone marker. Lost travellers "
                  "who follow the way its arms point always find their path home."),
        "spawns": [route_spawn("piloulder-ridges", "rare", "40-55", 1.0, ["#cobblemon:is_mountain", "#cobblemon:is_highlands"])],
        "how": ["Evolve Stackoulder at level 40.", "Wild: rare on mountains and highlands."],
    },
})
LINES["cairn"] = ["stackid", "stackoulder", "piloulder"]

# --- Snowy Routes (#3163-3168, the user's art, artist not named, names kept): Fridgimp -> Freelzebub (Ice/Dark, level
# 45 while it snows), Awkwaddle -> Waddical (Ice/Water, 33), Fluffear -> Coateary (Normal -> Normal/Psychic, 20).
SNOWING = [{"variant": "weather", "isRaining": True}, {"variant": "biome", "biomeCondition": "#cobblemon:is_freezing"}]
SNOWY = ["#cobblemon:is_snowy", "#cobblemon:is_snowy_forest", "#cobblemon:is_snowy_taiga", "#cobblemon:is_tundra",
         "#cobblemon:is_glacial"]
IMP = dict(male=0.5, egg_groups=["human_like"], friendship=35, growth="medium_slow",
           abilities=["prankster", "snowcloak", "h:slushrush"], ability_names="Prankster / Snow Cloak / Slush Rush (hidden)")
IMP_EARLY = [(1, "leer"), (1, "powdersnow"), (5, "bite"), (9, "icywind"), (13, "feintattack"), (17, "iceshard"),
             (21, "snarl"), (25, "frostbreath"), (29, "taunt"), (33, "icefang"), (37, "nightslash"), (41, "nastyplot")]
IMP_TM = BASIC_TM + ["icebeam", "blizzard", "icywind", "iciclespear", "avalanche", "icepunch", "icefang", "snowscape",
                     "darkpulse", "crunch", "nightslash", "foulplay", "knockoff", "suckerpunch", "taunt", "thief",
                     "nastyplot", "snarl", "throatchop", "lashout", "fakeout", "willowisp", "uturn", "shadowclaw"]
PENGUIN = dict(male=0.5, egg_groups=["water_1", "field"], friendship=70, growth="medium_fast",
               abilities=["swiftswim", "slushrush", "h:waterveil"], ability_names="Swift Swim / Slush Rush / Water Veil (hidden)")
PEN_EARLY = [(1, "pound"), (1, "watergun"), (5, "powdersnow"), (9, "aquajet"), (13, "icywind"), (17, "waterpulse"),
             (21, "iceshard"), (25, "brine"), (29, "bellydrum")]
PEN_TM = BASIC_TM + ["surf", "waterfall", "liquidation", "icebeam", "blizzard", "icywind", "iciclespear", "avalanche",
                     "raindance", "snowscape", "aquatail", "chillingwater", "drillpeck", "brine", "whirlpool",
                     "flipturn", "swordsdance", "bodyslam"]
FLUFF = dict(male=0.5, egg_groups=["field", "fairy"], friendship=70, growth="fast",
             abilities=["fluffy", "cutecharm", "h:furcoat"], ability_names="Fluffy / Cute Charm / Fur Coat (hidden)")
FLUFF_EARLY = [(1, "tackle"), (1, "growl"), (4, "quickattack"), (8, "babydolleyes"), (12, "doublekick"),
               (16, "confusion"), (20, "cottonguard")]
FLUFF_TM = BASIC_TM + ["bodyslam", "doubleedge", "hypervoice", "psychic", "psyshock", "calmmind", "lightscreen",
                       "reflect", "icywind", "icebeam", "dazzlinggleam", "playrough", "helpinghand", "charm",
                       "swagger", "tailslap", "uturn", "trick", "futuresight", "snowscape"]
SPECIES.update({
    "fridgimp": {
        "dex": 3163, "name": "Fridgimp", "line": "snow_imp", "types": ["ice", "dark"], **IMP,
        "stats": stats(50, 65, 45, 55, 45, 75), "ev": evs(speed=1), "catch": 120, "exp": 66,
        "height": 6, "weight": 90, "shoulder": True, "walk": 0.32,
        "moves": IMP_EARLY, "tm": IMP_TM, "egg": ["fakeout", "partingshot", "icepunch", "beatup", "lashout"],
        "evolve": ("freelzebub", 45, ["iciclecrash"], SNOWING),
        "drops": [("minecraft:snowball", "1-3", None), ("minecraft:ice", "0-1", None)],
        "entry": ("Its nose is red from frostbite, and it is very proud of it. It creeps into houses on snowy nights to "
                  "put out the fires and pinch the warm socks drying by the hearth."),
        "spawns": [route_spawn("fridgimp-snow", "uncommon", "5-30", 3.0, SNOWY, timeRange="night"),
                   route_spawn("fridgimp-peaks", "uncommon", "10-35", 2.0, ["#cobblemon:is_peak"])],
        "how": ["Wild: uncommon in snowy biomes at night, and on mountain peaks.",
                "Evolves into Freelzebub at level 45 while it's snowing (rain in a freezing biome)."],
    },
    "freelzebub": {
        "dex": 3164, "name": "Freelzebub", "line": "snow_imp", "types": ["ice", "dark"], **IMP,
        "stats": stats(80, 115, 75, 95, 75, 105), "ev": evs(attack=2, speed=1), "catch": 45, "exp": 225,
        "height": 24, "weight": 780, "shoulder": False, "walk": 0.38,
        "moves": [(1, "iciclecrash"), (1, "leer")] + IMP_EARLY + [(45, "iciclecrash"), (50, "foulplay"),
                                                               (55, "tripleaxel"), (60, "blizzard")],
        "tm": IMP_TM + ["gigaimpact", "hyperbeam", "iciclecrash", "tripleaxel", "darkestlariat"],
        "egg": ["fakeout", "partingshot", "icepunch", "beatup", "lashout"],
        "evolve": None,
        "drops": [("minecraft:packed_ice", "1-2", None), ("minecraft:blue_ice", "0-1", None)],
        "entry": ("A frost devil said to ride the first blizzard of winter down from the mountains. Its grin is the last "
                  "warmth a lost traveller sees; where it walks, ponds freeze solid in a single night."),
        "spawns": [route_spawn("freelzebub-peaks", "rare", "45-60", 0.8, ["#cobblemon:is_peak", "#cobblemon:is_glacial"],
                               timeRange="night")],
        "how": ["Evolve Fridgimp at level 45 while it's snowing.", "Wild: rare on peaks and glaciers at night."],
    },
    "awkwaddle": {
        "dex": 3165, "name": "Awkwaddle", "line": "snow_penguin", "types": ["ice", "water"], **PENGUIN,
        "stats": stats(55, 45, 50, 50, 50, 35), "ev": evs(hp=1), "catch": 190, "exp": 62,
        "height": 5, "weight": 120, "shoulder": True, "walk": 0.2, "swims": True,
        "moves": PEN_EARLY, "tm": PEN_TM, "egg": ["slackoff", "mist", "drillpeck", "yawn", "haze"],
        "evolve": ("waddical", 33, ["wavecrash"]),
        "drops": [("minecraft:feather", "0-2", None), ("minecraft:cod", "0-1", None)],
        "entry": ("It can't swim yet, so it never takes off its swim ring and goggles. It slips over on the ice all the "
                  "time, and sweats with nerves even in a blizzard."),
        "spawns": [route_spawn("awkwaddle-shores", "common", "3-25", 5.0,
                               ["minecraft:snowy_beach", "#cobblemon:is_frozen_ocean", "minecraft:frozen_river",
                                "#cobblemon:is_snowy"])],
        "how": ["Wild: common on snowy beaches, frozen rivers and oceans, and in snowy biomes.",
                "Evolves into Waddical at level 33, learning Wave Crash."],
    },
    "waddical": {
        "dex": 3166, "name": "Waddical", "line": "snow_penguin", "types": ["ice", "water"], **PENGUIN,
        "stats": stats(85, 95, 70, 80, 70, 100), "ev": evs(speed=2), "catch": 45, "exp": 175,
        "height": 18, "weight": 520, "shoulder": False, "walk": 0.34, "swims": True,
        "moves": [(1, "wavecrash")] + PEN_EARLY + [(33, "wavecrash"), (38, "icebeam"), (43, "liquidation"),
                                                   (48, "tripleaxel"), (53, "hydropump")],
        "tm": PEN_TM + ["gigaimpact", "hyperbeam", "hydropump", "wavecrash", "tripleaxel"],
        "egg": ["slackoff", "mist", "drillpeck", "yawn", "haze"],
        "evolve": None,
        "drops": [("minecraft:feather", "1-2", None), ("minecraft:cod", "1-2", None), ("minecraft:prismarine_shard", None, 5.0)],
        "entry": ("It rides the freezing waves on a board of clear ice it carves itself, faster than any boat. The more "
                  "dangerous the swell, the louder it whoops."),
        "spawns": [route_spawn("waddical-shores", "rare", "33-50", 1.0,
                               ["minecraft:snowy_beach", "#cobblemon:is_frozen_ocean"])],
        "how": ["Evolve Awkwaddle at level 33.", "Wild: rare on snowy beaches and frozen oceans."],
    },
    "fluffear": {
        "dex": 3167, "name": "Fluffear", "line": "snow_fluff", "types": ["normal"], **FLUFF,
        "stats": stats(60, 40, 50, 50, 60, 40), "ev": evs(special_defence=1), "catch": 190, "exp": 58,
        "height": 6, "weight": 40, "shoulder": True, "walk": 0.3,
        "moves": FLUFF_EARLY, "tm": FLUFF_TM, "egg": ["wish", "charm", "healbell", "covet", "endeavor"],
        "evolve": ("coateary", 20, ["psybeam"]),
        "drops": [("minecraft:white_wool", "0-2", None), ("minecraft:rabbit_hide", "0-1", None)],
        "entry": ("The fluffy puffs on its ears keep out the cold and the noise alike. It burrows into snowdrifts to nap, "
                  "and only its ear puffs poke out."),
        "spawns": [route_spawn("fluffear-snow", "common", "3-20", 6.0, SNOWY)],
        "how": ["Wild: common in snowy biomes.", "Evolves into Coateary at level 20, learning Psybeam."],
    },
    "coateary": {
        "dex": 3168, "name": "Coateary", "line": "snow_fluff", "types": ["normal", "psychic"], **FLUFF,
        "stats": stats(95, 55, 90, 80, 100, 50), "ev": evs(hp=1, special_defence=1), "catch": 75, "exp": 168,
        "height": 20, "weight": 300, "shoulder": False, "walk": 0.28,
        "moves": [(1, "psybeam")] + FLUFF_EARLY + [(20, "psybeam"), (24, "bodyslam"), (28, "calmmind"),
                                                   (32, "psychic"), (36, "hypervoice"), (40, "futuresight")],
        "tm": FLUFF_TM + ["gigaimpact", "hyperbeam", "psychicterrain", "expandingforce"],
        "egg": ["wish", "charm", "healbell", "covet", "endeavor"],
        "evolve": None,
        "drops": [("minecraft:white_wool", "1-3", None), ("minecraft:light_blue_wool", "0-1", None)],
        "entry": ("Its fur grows so long that it wraps it round itself like a great coat. It reads the thoughts of those "
                  "lost in the cold and leads them home, wrapping the smallest in a loop of its fur."),
        "spawns": [route_spawn("coateary-snow", "uncommon", "20-40", 1.5, SNOWY)],
        "how": ["Evolve Fluffear at level 20.", "Wild: uncommon in snowy biomes."],
    },
})
LINES["snow_imp"] = ["fridgimp", "freelzebub"]
LINES["snow_penguin"] = ["awkwaddle", "waddical"]
LINES["snow_fluff"] = ["fluffear", "coateary"]

# --- The velvet worm line (#3169-3171, after the art of the user's friend on r/fakemon, signed "sno", shared with
# permission; our names; the user wanted it Bug-type): Squirmlet -> Nozzlurm (Bug/Water, 18) -> Onychydra (Bug/Dragon,
# 40; Hydrostatic = its Water moves get the same-type bonus). They spray water and glue from their snouts.
VELVET_WET = ["#cobblemon:is_jungle", "#cobblemon:is_swamp", "#cobblemon:is_bamboo"]
VELVET = dict(male=0.5, egg_groups=["bug", "water_1"], friendship=50, growth="medium_slow",
              abilities=["swarm", "hydration", "h:stickyhold"], ability_names="Swarm / Hydration / Sticky Hold (hidden)")
VEL_EARLY = [(1, "stringshot"), (1, "watergun"), (5, "bugbite"), (9, "strugglebug"), (13, "bubblebeam"),
             (17, "lunge")]
VEL_TM = BASIC_TM + ["bugbuzz", "uturn", "lunge", "strugglebug", "stringshot", "bugbite", "stickyweb", "pounce",
                     "skittersmack", "infestation", "waterpulse", "surf", "liquidation", "chillingwater", "raindance",
                     "muddywater", "mudshot", "mudslap", "scald", "brine", "whirlpool", "bodyslam", "irontail"]
SPECIES.update({
    "squirmlet": {
        "dex": 3169, "name": "Squirmlet", "line": "velvet_worm", "types": ["bug"], **VELVET,
        "stats": stats(45, 40, 45, 45, 40, 35), "ev": evs(special_attack=1), "catch": 190, "exp": 56,
        "height": 3, "weight": 25, "shoulder": True, "walk": 0.22,
        "moves": VEL_EARLY, "tm": VEL_TM, "egg": ["stickyweb", "aquaring", "acupressure", "mudsport", "bind"],
        "evolve": ("nozzlurm", 18, ["waterpulse"]),
        "drops": [("minecraft:slime_ball", "0-2", None), ("minecraft:string", "0-1", None)],
        "entry": ("It hides in damp leaf litter and only comes out after the rain. When it is startled, it squirts a "
                  "thread of sticky goo from its little hose of a snout, then scurries away while its attacker struggles."),
        "spawns": [route_spawn("squirmlet-wet", "common", "3-22", 5.0, VELVET_WET),
                   route_spawn("squirmlet-rain", "common", "3-22", 4.0, ["#cobblemon:is_forest"], isRaining=True)],
        "how": ["Wild: common in jungles, swamps and bamboo forests, and in forests while it rains.",
                "Evolves into Nozzlurm at level 18, learning Water Pulse."],
    },
    "nozzlurm": {
        "dex": 3170, "name": "Nozzlurm", "line": "velvet_worm", "types": ["bug", "water"], **VELVET,
        "stats": stats(65, 60, 65, 80, 60, 55), "ev": evs(special_attack=2), "catch": 90, "exp": 142,
        "height": 9, "weight": 210, "shoulder": False, "walk": 0.3,
        "moves": [(1, "waterpulse")] + VEL_EARLY + [(18, "waterpulse"), (23, "snipeshot"), (28, "stickyweb"),
                                                    (33, "bugbuzz"), (38, "hydropump")],
        "tm": VEL_TM + ["hydropump", "snipeshot"],
        "egg": ["stickyweb", "aquaring", "acupressure", "mudsport", "bind"],
        "evolve": ("onychydra", 40, ["dragonpulse"]),
        "drops": [("minecraft:slime_ball", "1-2", None), ("minecraft:string", "0-2", None)],
        "entry": ("It aims its long nozzle like a hose and sprays jets of water or glue with pinpoint accuracy. A whole "
                  "swarm can glue a tree's worth of Bug Pokémon in place before they know they have been seen."),
        "spawns": [route_spawn("nozzlurm-wet", "uncommon", "18-40", 2.0, VELVET_WET)],
        "how": ["Evolve Squirmlet at level 18.", "Wild: uncommon in jungles, swamps and bamboo forests.",
                "Evolves into Onychydra at level 40, learning Dragon Pulse."],
    },
    "onychydra": {
        "dex": 3171, "name": "Onychydra", "line": "velvet_worm", "types": ["bug", "dragon"], **VELVET,
        "abilities": ["hydrostatic", "stickyhold", "h:swarm"],
        "ability_names": "Hydrostatic (its own: its Water-type moves get the same-type bonus too) / Sticky Hold / "
                         "Swarm (hidden)",
        "stats": stats(95, 80, 95, 115, 85, 65), "ev": evs(special_attack=3), "catch": 45, "exp": 250,
        "height": 24, "weight": 1650, "shoulder": False, "walk": 0.26,
        "moves": [(1, "dragonpulse"), (1, "dragonbreath")] + VEL_EARLY +
                 [(18, "waterpulse"), (23, "snipeshot"), (28, "stickyweb"), (33, "bugbuzz"), (40, "dragonpulse"),
                  (45, "hydropump"), (50, "dracometeor"), (56, "muddywater")],
        "tm": VEL_TM + ["hydropump", "snipeshot", "dragonpulse", "dracometeor", "dragontail", "outrage", "dragonclaw",
                        "breakingswipe", "scaleshot", "gigaimpact", "hyperbeam", "earthquake", "dragondance"],
        "egg": ["stickyweb", "aquaring", "acupressure", "mudsport", "bind"],
        "evolve": None,
        "drops": [("minecraft:slime_ball", "2-4", None), ("minecraft:prismarine_crystals", "0-2", None),
                  ("cobblemon:dragon_fang", None, 2.5)],
        "entry": ("Its body has no bones: the great water sacs along its neck and legs hold it up, and it fills them at "
                  "rivers before a fight. One blast from its beak can knock a boulder off a cliff, or glue a flock of "
                  "Flying Pokémon to the sky."),
        "spawns": [route_spawn("onychydra-wet", "rare", "40-60", 0.6, ["#cobblemon:is_jungle", "#cobblemon:is_swamp"],
                               isRaining=True)],
        "how": ["Evolve Nozzlurm at level 40, learning Dragon Pulse.",
                "Wild: rare in jungles and swamps while it rains."],
    },
})
LINES["velvet_worm"] = ["squirmlet", "nozzlurm", "onychydra"]

# --- The paradox Regis (#3179-3184, the user's request): Iron Freeze, Iron Sentry, Iron Tower and Iron Duality after
# @Alex_LR04's art (names kept), Iron Titan after pixel art the user shared (artist not named; the art also calls it
# "Regificial"), and Iron Dynamo after an unnamed paradox Regieleki the user shared (artist not named, our name).
# Future paradoxes: Quark Drive only, legendary + paradox labels, genderless, catch rate 3; very rare spawns, each in a
# place that suits it (frozen peaks, badlands, trial chambers, thunderstorms, dripstone caves, ancient cities).
REGI = dict(male=-1, egg_groups=["undiscovered"], friendship=35, catch=3, labels=["legendary", "paradox"],
            abilities=["quarkdrive"], ability_names="Quark Drive", exp=290, growth="slow", shoulder=False, walk=0.3,
            egg=[], evolve=None)
REGI_ELECTRIC_TM = ["thunder", "thunderbolt", "thunderwave", "thunderpunch", "voltswitch", "wildcharge", "discharge",
                    "electricterrain", "risingvoltage", "eerieimpulse", "electroball", "charge", "chargebeam",
                    "magnetrise", "shockwave", "supercellslam", "zapcannon"]
REGI_TM = ["protect", "rest", "substitute", "facade", "sleeptalk", "endure", "terablast", "gigaimpact", "hyperbeam",
           "explosion", "selfdestruct", "bodypress", "bodyslam", "takedown", "curse", "block", "headbutt", "rollout"]
REGICE_TM = ["amnesia", "auroraveil", "avalanche", "blizzard", "brickbreak", "bulldoze", "earthquake", "flashcannon",
             "fling", "focusblast", "focuspunch", "frostbreath", "gravity", "heavyslam", "icebeam", "icepunch",
             "icespinner", "iciclespear", "icywind", "ironhead", "megakick", "megapunch", "poweruppunch", "raindance",
             "rockpolish", "rockslide", "rocksmash", "rocktomb", "safeguard", "snowscape", "stompingtantrum",
             "strength", "superpower", "freezedry"]
REGIROCK_TM = ["brickbreak", "bulldoze", "dig", "doubleedge", "drainpunch", "earthpower", "earthquake", "firepunch",
               "flashcannon", "fling", "focusblast", "focuspunch", "gravity", "hardpress", "heavyslam", "icepunch",
               "irondefense", "ironhead", "megakick", "megapunch", "meteorbeam", "powergem", "poweruppunch",
               "rockblast", "rockpolish", "rockslide", "rocksmash", "rocktomb", "safeguard", "sandstorm", "sandtomb",
               "smackdown", "stealthrock", "stompingtantrum", "stoneedge", "strength", "sunnyday", "superpower"]
REGISTEEL_TM = ["amnesia", "brickbreak", "bulldoze", "doubleedge", "earthquake", "flashcannon", "fling", "focusblast",
                "focuspunch", "gravity", "hardpress", "heavyslam", "honeclaws", "icepunch", "irondefense", "ironhead",
                "megakick", "megapunch", "metalclaw", "metalsound", "meteorbeam", "poweruppunch", "raindance",
                "rockpolish", "rockslide", "rocksmash", "rocktomb", "safeguard", "sandstorm", "shadowclaw",
                "stealthrock", "steelbeam", "steelroller", "stompingtantrum", "strength", "sunnyday", "superpower",
                "gyroball"]
REGIELEKI_TM = ["acrobatics", "agility", "assurance", "bounce", "electroweb", "lightscreen", "raindance", "reflect",
                "screech", "swift"]
REGIDRAGO_TM = ["breakingswipe", "crunch", "dracometeor", "dragoncheer", "dragonclaw", "dragondance", "dragonpulse",
                "earthpower", "earthquake", "firefang", "focusenergy", "icefang", "laserfocus", "lightscreen", "outrage",
                "reflect", "reversal", "scaleshot", "swift", "thunderfang"]
REGIGIGAS_TM = ["avalanche", "brickbreak", "bulldoze", "darkestlariat", "doubleedge", "drainpunch", "earthpower",
                "earthquake", "firepunch", "fling", "focusblast", "focuspunch", "gravity", "hardpress", "heatcrash",
                "heavyslam", "highhorsepower", "icepunch", "icywind", "ironhead", "knockoff", "megakick", "megapunch",
                "naturepower", "payback", "poweruppunch", "raindance", "retaliate", "revenge", "rockpolish",
                "rockslide", "rocksmash", "rocktomb", "safeguard", "smackdown", "stompingtantrum", "stoneedge",
                "strength", "sunnyday", "superpower", "terrainpulse", "zenheadbutt", "closecombat", "bulkup",
                "aurasphere", "coaching", "thunderpunch", "thunderbolt", "thunder", "thunderwave", "shockwave"]
REGI_GROUND_TM = ["earthquake", "earthpower", "dig", "bulldoze", "highhorsepower", "stealthrock", "sandstorm",
                  "drillrun", "mudshot", "stompingtantrum", "spikes", "rockslide", "rocktomb"]


def regi_tm(*lists):
    out = []
    for lst in lists:
        out += [m for m in lst if m not in out]
    return out


def regi_spawn(sid, level, weight, condition):
    return spawn(sid, "ultra-rare", level, weight, condition)


SPECIES.update({
    "ironfreeze": {**REGI,
        "dex": 3179, "name": "Iron Freeze", "line": "paradox_regis", "types": ["ice", "electric"],
        "stats": stats(80, 60, 95, 125, 160, 70), "ev": evs(special_defence=3),
        "height": 18, "weight": 1990, "fly": True,
        "moves": [(1, "chargebeam"), (1, "icywind"), (1, "thundershock"), (6, "bulldoze"), (12, "shockwave"),
                  (18, "iceshard"), (24, "icebeam"), (30, "discharge"), (36, "amnesia"), (42, "thunderbolt"),
                  (48, "blizzard"), (54, "freezedry"), (60, "lockon"), (66, "zapcannon"), (72, "hyperbeam"),
                  (78, "explosion")],
        "tm": regi_tm(REGI_TM, REGICE_TM, REGI_ELECTRIC_TM),
        "drops": [("minecraft:packed_ice", "2-5", None), ("minecraft:blue_ice", "0-2", None),
                  ("cobblemon:never_melt_ice", None, 12.0), ("cobblemon:magnet", None, 8.0)],
        "entry": ("A Pokémon resembling Regice, sketched in an expedition report about a glacier that hummed with "
                  "current. Its crystal body is chilled close to absolute zero by the power racing through it, and the "
                  "lights on its visor flash in a code no one has deciphered."),
        "spawns": [regi_spawn("ironfreeze-frozen", "60-70", 0.6,
                              {"canSeeSky": True, "biomes": ["#cobblemon:is_freezing", "#cobblemon:is_glacial"]})],
        "how": ["Wild: very rare in frozen biomes (ice spikes, frozen peaks, snowy slopes)."],
    },
    "ironsentry": {**REGI,
        "dex": 3180, "name": "Iron Sentry", "line": "paradox_regis", "types": ["steel", "electric"],
        "stats": stats(80, 95, 135, 95, 135, 50), "ev": evs(defence=2, special_defence=1),
        "height": 19, "weight": 2410,
        "moves": [(1, "chargebeam"), (1, "metalclaw"), (1, "thundershock"), (6, "bulldoze"), (12, "shockwave"),
                  (18, "stomp"), (24, "flashcannon"), (24, "ironhead"), (30, "discharge"), (36, "irondefense"),
                  (36, "amnesia"), (42, "thunderpunch"), (48, "heavyslam"), (54, "gyroball"), (60, "lockon"),
                  (66, "zapcannon"), (72, "steelbeam"), (78, "explosion")],
        "tm": regi_tm(REGI_TM, REGISTEEL_TM, REGI_ELECTRIC_TM),
        "drops": [("minecraft:iron_ingot", "2-6", None), ("minecraft:copper_ingot", "1-4", None),
                  ("cobblemon:metal_coat", None, 12.0), ("cobblemon:magnet", None, 8.0)],
        "entry": ("A Pokémon resembling Registeel, said to be the guardian described in a report on a sealed vault. "
                  "Its long red fingers can reach through steel walls, and it patrols the same corridors without rest, "
                  "as if still following orders given by someone long gone."),
        "spawns": [regi_spawn("ironsentry-trial", "60-70", 2.0, {"structures": ["minecraft:trial_chambers"]})],
        "how": ["Wild: very rare inside trial chambers."],
    },
    "irontower": {**REGI,
        "dex": 3181, "name": "Iron Tower", "line": "paradox_regis", "types": ["rock", "electric"],
        "stats": stats(80, 135, 160, 55, 90, 70), "ev": evs(defence=3),
        "height": 17, "weight": 2650,
        "moves": [(1, "chargebeam"), (1, "rockthrow"), (1, "thundershock"), (6, "bulldoze"), (12, "shockwave"),
                  (18, "stomp"), (24, "rockslide"), (30, "thunderpunch"), (36, "irondefense"), (42, "hammerarm"),
                  (48, "stoneedge"), (54, "wildcharge"), (60, "lockon"), (66, "zapcannon"), (72, "headsmash"),
                  (78, "explosion")],
        "tm": regi_tm(REGI_TM, REGIROCK_TM, REGI_ELECTRIC_TM),
        "drops": [("minecraft:cobblestone", "4-10", None), ("minecraft:redstone", "2-6", None),
                  ("cobblemon:hard_stone", None, 12.0), ("cobblemon:magnet", None, 8.0)],
        "entry": ("A Pokémon resembling Regirock, recorded in an old journal about a canyon that crackled with "
                  "lightning. The pillars on its back store the charge for its huge fists, and one blow is said to "
                  "shatter a boulder into glowing sand."),
        "spawns": [regi_spawn("irontower-badlands", "60-70", 0.6,
                              {"canSeeSky": True, "biomes": ["#cobblemon:is_badlands", "#cobblemon:is_peak"]})],
        "how": ["Wild: very rare in badlands and on mountain peaks."],
    },
    "ironduality": {**REGI,
        "dex": 3182, "name": "Iron Duality", "line": "paradox_regis", "types": ["dragon", "electric"],
        "stats": stats(110, 100, 70, 120, 70, 120), "ev": evs(special_attack=2, speed=1),
        "height": 21, "weight": 2240, "fly": True,
        "moves": [(1, "thundershock"), (1, "twister"), (1, "rapidspin"), (6, "bite"), (12, "electroweb"),
                  (18, "dragonbreath"), (24, "thunderwave"), (30, "crunch"), (36, "thundercage"), (42, "dragonclaw"),
                  (48, "dragondance"), (54, "extremespeed"), (60, "thunderbolt"), (66, "dragonenergy"),
                  (72, "hyperbeam"), (78, "explosion")],
        "tm": regi_tm(REGI_TM, REGIELEKI_TM, REGIDRAGO_TM, REGI_ELECTRIC_TM),
        "drops": [("minecraft:copper_ingot", "2-5", None), ("cobblemon:dragon_scale", None, 10.0),
                  ("cobblemon:dragon_fang", None, 10.0), ("cobblemon:magnet", None, 8.0)],
        "entry": ("A Pokémon that seems to be Regieleki and Regidrago fused into one, described in a strange article "
                  "about storm clouds that roared like dragons. The core does the thinking; the two heads at its sides "
                  "do the biting, and they never stop crackling."),
        "spawns": [regi_spawn("ironduality-storm", "60-70", 0.5,
                              {"canSeeSky": True, "isThundering": True, "biomes": ["#cobblemon:is_overworld"]})],
        "how": ["Wild: very rare anywhere outdoors during a thunderstorm."],
    },
    "irontitan": {**REGI,
        "dex": 3183, "name": "Iron Titan", "line": "paradox_regis", "types": ["normal", "fighting"],
        "friendship": 0, "exp": 335,
        "stats": stats(110, 150, 110, 70, 100, 110), "ev": evs(attack=3),
        "height": 37, "weight": 4800,
        "moves": [(1, "pound"), (1, "foresight"), (1, "dizzypunch"), (1, "confuseray"), (6, "machpunch"),
                  (12, "facade"), (18, "stomp"), (24, "protect"), (30, "knockoff"), (36, "megapunch"),
                  (42, "bodypress"), (48, "drainpunch"), (54, "zenheadbutt"), (60, "heavyslam"), (66, "hammerarm"),
                  (72, "gigaimpact"), (78, "crushgrip"), (84, "closecombat")],
        "tm": regi_tm(REGI_TM, REGIGIGAS_TM),
        "drops": [("minecraft:iron_ingot", "4-8", None), ("minecraft:gold_ingot", "1-4", None),
                  ("minecraft:emerald", "0-2", None), ("cobblemon:black_belt", None, 10.0),
                  ("cobblemon:expert_belt", None, 6.0)],
        "entry": ("A Pokémon resembling Regigigas, described in a report about a titan that woke in a city deep under "
                  "the earth. It needs no warming up: the orb in its hand charges in an instant, and the rings on its "
                  "chest light up one by one before it throws a punch."),
        "spawns": [regi_spawn("irontitan-ancient", "70-75", 2.0,
                              {"canSeeSky": False, "structures": ["minecraft:ancient_city"]})],
        "how": ["Wild: very rare in ancient cities, deep underground."],
    },
    "irondynamo": {**REGI,
        "dex": 3184, "name": "Iron Dynamo", "line": "paradox_regis", "types": ["electric", "ground"],
        "stats": stats(70, 115, 75, 115, 65, 150), "ev": evs(speed=3),
        "height": 16, "weight": 1720, "fly": True,
        "moves": [(1, "rapidspin"), (1, "thundershock"), (1, "mudslap"), (6, "electroweb"), (12, "bulldoze"),
                  (18, "shockwave"), (24, "thunderwave"), (30, "extremespeed"), (36, "thundercage"),
                  (42, "thunderbolt"), (48, "drillrun"), (54, "earthpower"), (60, "lockon"), (66, "zapcannon"),
                  (72, "hyperbeam"), (78, "explosion")],
        "tm": regi_tm(REGI_TM, REGIELEKI_TM, REGI_GROUND_TM, REGI_ELECTRIC_TM),
        "drops": [("minecraft:copper_ingot", "2-5", None), ("minecraft:pointed_dripstone", "1-3", None),
                  ("cobblemon:soft_sand", None, 10.0), ("cobblemon:magnet", None, 10.0)],
        "entry": ("A Pokémon resembling Regieleki, pictured in a dubious magazine story about a machine that drilled "
                  "for lightning. Its drills bore through rock as it charges, and its hands and its little drone fly "
                  "off on their own to fetch what it digs up."),
        "spawns": [regi_spawn("irondynamo-dripstone", "60-70", 1.0,
                              {"canSeeSky": False, "biomes": ["minecraft:dripstone_caves"]})],
        "how": ["Wild: very rare in dripstone caves."],
    },
})
LINES["paradox_regis"] = ["ironfreeze", "ironsentry", "irontower", "ironduality", "irontitan", "irondynamo"]

# --- Gen 1 paradox legends (#3185-3194, the user's request): ancient and future paradoxes of Articuno, Zapdos,
# Moltres, Mew and Mewtwo. Frigid Crest, Shock Spine and Molten Frill keep their art's names (artist not named); the
# robot birds (artist not named) and the furred Mewtwo (artist not named) have our names; Iron Sequencer after
# @professorkauri's art, Genesis One after @amalryart's (Brasto region), Iron Blast after Elesteva076's (names kept).
# Ancient: Protosynthesis; future: Quark Drive. Legendary + paradox labels, genderless, catch rate 3, very rare spawns
# in places that suit each one.
G1P_ANCIENT = {**REGI, "abilities": ["protosynthesis"], "ability_names": "Protosynthesis"}
G1P_FUTURE = dict(REGI)
G1P_BIRD_TM = ["aerialace", "airslash", "bravebird", "fly", "hurricane", "roost", "skyattack", "steelwing", "tailwind",
               "uturn", "agility", "doubleteam", "swift", "protect", "rest", "substitute", "facade", "sleeptalk",
               "endure", "terablast", "gigaimpact", "hyperbeam", "sunnyday", "raindance", "defog", "dualwingbeat",
               "pounce", "takedown", "scaryface", "helpinghand"]
G1P_RAPTOR_TM = ["agility", "doubleteam", "swift", "protect", "rest", "substitute", "facade", "sleeptalk", "endure",
                 "terablast", "gigaimpact", "hyperbeam", "takedown", "bodyslam", "crunch", "bite", "scaryface",
                 "stompingtantrum", "bulldoze", "irontail", "dragontail", "rockslide", "rocktomb", "outrage",
                 "dragonclaw", "swordsdance", "doubleedge", "roar", "lowkick", "lowsweep"]
G1P_ICE_TM = ["icebeam", "blizzard", "icywind", "iceshard", "iciclespear", "avalanche", "frostbreath", "snowscape",
              "auroraveil", "freezedry", "icefang", "tripleaxel", "haze", "mist"]
G1P_FAIRY_TM = ["dazzlinggleam", "drainingkiss", "playrough", "moonblast", "charm", "mistyterrain", "alluringvoice"]
G1P_ELECTRIC_TM = ["thunder", "thunderbolt", "thunderwave", "voltswitch", "wildcharge", "discharge", "electricterrain",
                   "risingvoltage", "eerieimpulse", "electroball", "charge", "chargebeam", "shockwave", "zapcannon",
                   "thunderfang"]
G1P_FIGHT_TM = ["brickbreak", "bulkup", "closecombat", "drainpunch", "focusblast", "lowkick", "reversal",
                "superpower", "rocksmash", "coaching", "bodypress", "aurasphere"]
G1P_FIRE_TM = ["flamethrower", "fireblast", "heatwave", "willowisp", "overheat", "flamecharge", "firespin",
               "firefang", "incinerate", "temperflare", "burningjealousy", "scorchingsands"]
G1P_DARK_TM = ["darkpulse", "crunch", "foulplay", "knockoff", "nastyplot", "snarl", "suckerpunch", "taunt", "thief",
               "throatchop", "torment", "payback", "lashout", "faketears"]
G1P_PSY_TM = ["psychic", "psyshock", "calmmind", "futuresight", "lightscreen", "reflect", "trick", "zenheadbutt",
              "psychicterrain", "storedpower", "expandingforce", "allyswitch", "imprison", "skillswap", "magicroom",
              "trickroom", "wonderroom", "psychicnoise", "gravity", "agility"]
G1P_STEEL_TM = ["flashcannon", "ironhead", "irondefense", "steelbeam", "heavyslam", "metalsound", "gyroball",
                "magnetrise", "steelwing"]
G1P_ROCK_TM = ["rockslide", "stoneedge", "rocktomb", "rockblast", "powergem", "meteorbeam", "stealthrock",
               "sandstorm", "smackdown", "rockpolish", "ancientpower", "earthquake", "earthpower", "bulldoze",
               "highhorsepower"]
G1P_MEW_TM = ["protect", "rest", "substitute", "facade", "sleeptalk", "endure", "terablast", "gigaimpact",
              "hyperbeam", "aurasphere", "focusblast", "shadowball", "energyball", "thunderbolt", "icebeam",
              "flamethrower", "surf", "fly", "dazzlinggleam", "nastyplot", "swordsdance", "bulkup", "dragonpulse",
              "darkpulse", "sludgebomb", "earthpower", "irontail", "uturn", "voltswitch", "willowisp", "thunderwave",
              "encore", "taunt", "toxic", "metronome", "swift", "bodyslam", "doubleedge", "takedown", "helpinghand",
              "solarbeam", "hydropump", "fireblast", "blizzard", "thunder", "hurricane", "dracometeor", "earthquake",
              "gunkshot", "leafstorm", "poisonjab", "drainpunch", "closecombat", "lowkick", "zenheadbutt"]


def g1p_tm(*lists):
    out = []
    for lst in lists:
        out += [m for m in lst if m not in out]
    return out


SPECIES.update({
    "frigidcrest": {**G1P_ANCIENT,
        "dex": 3185, "name": "Frigid Crest", "line": "paradox_gen1", "types": ["ice", "fairy"],
        "stats": stats(85, 120, 85, 95, 100, 105), "ev": evs(attack=2, speed=1),
        "height": 20, "weight": 540,
        "moves": [(1, "peck"), (1, "powdersnow"), (1, "fairywind"), (6, "quickattack"), (12, "iceshard"),
                  (18, "drainingkiss"), (24, "agility"), (30, "iciclecrash"), (36, "playrough"), (42, "tripleaxel"),
                  (48, "spiritbreak"), (54, "icehammer"), (60, "moonblast"), (66, "mist"), (72, "sheercold")],
        "tm": g1p_tm(G1P_RAPTOR_TM, G1P_ICE_TM, G1P_FAIRY_TM, ["bravebird", "roost", "uturn", "acrobatics"]),
        "drops": [("minecraft:feather", "2-5", None), ("minecraft:packed_ice", "1-3", None),
                  ("cobblemon:never_melt_ice", None, 10.0), ("cobblemon:shiny_stone", None, 4.0)],
        "entry": ("A Pokémon resembling Articuno, described in an old field journal about a frozen valley where a "
                  "feathered beast stalked the snowdrifts. It fans its great plume to frighten rivals, and the air "
                  "round its crest glitters with frost."),
        "spawns": [regi_spawn("frigidcrest-snowyforest", "60-70", 0.8,
                              {"canSeeSky": True, "biomes": ["#cobblemon:is_snowy_forest", "#cobblemon:is_snowy_taiga"]})],
        "how": ["Wild: very rare in snowy forests and snowy taigas."],
    },
    "shockspine": {**G1P_ANCIENT,
        "dex": 3186, "name": "Shock Spine", "line": "paradox_gen1", "types": ["electric", "fighting"],
        "stats": stats(95, 125, 90, 85, 80, 115), "ev": evs(attack=2, speed=1),
        "height": 26, "weight": 2300, "walk": 0.32,
        "moves": [(1, "thundershock"), (1, "leer"), (1, "rocksmash"), (6, "bite"), (12, "chargebeam"),
                  (18, "thunderfang"), (24, "brickbreak"), (30, "wildcharge"), (36, "crunch"), (42, "bulkup"),
                  (48, "closecombat"), (54, "boltbeak"), (60, "superpower"), (66, "thunder"), (72, "gigaimpact")],
        "tm": g1p_tm(G1P_RAPTOR_TM, G1P_ELECTRIC_TM, G1P_FIGHT_TM),
        "drops": [("minecraft:copper_ingot", "1-4", None), ("minecraft:bone", "1-3", None),
                  ("cobblemon:magnet", None, 10.0), ("cobblemon:black_belt", None, 8.0)],
        "entry": ("A Pokémon resembling Zapdos, said to be the beast in a tale of lightning that walked on four legs. "
                  "When it bristles, its fur and sail crackle with static, and its jaws snap shut with a thunderclap."),
        "spawns": [regi_spawn("shockspine-savanna", "60-70", 0.8,
                              {"canSeeSky": True, "isRaining": True,
                               "biomes": ["#cobblemon:is_savanna", "#cobblemon:is_badlands"]})],
        "how": ["Wild: very rare in savannas and badlands while it rains."],
    },
    "moltenfrill": {**G1P_ANCIENT,
        "dex": 3187, "name": "Molten Frill", "line": "paradox_gen1", "types": ["fire", "dark"],
        "stats": stats(95, 85, 85, 125, 105, 95), "ev": evs(special_attack=2, special_defence=1),
        "height": 22, "weight": 620,
        "moves": [(1, "ember"), (1, "leer"), (1, "snarl"), (6, "bite"), (12, "incinerate"), (18, "scaryface"),
                  (24, "flamethrower"), (30, "darkpulse"), (36, "nastyplot"), (42, "lavaplume"), (48, "fierywrath"),
                  (54, "heatwave"), (60, "overheat"), (66, "burningjealousy"), (72, "fireblast")],
        "tm": g1p_tm(G1P_RAPTOR_TM, G1P_FIRE_TM, G1P_DARK_TM),
        "drops": [("minecraft:blaze_powder", "1-3", None), ("minecraft:magma_cream", "0-2", None),
                  ("cobblemon:charcoal_stick", None, 10.0), ("cobblemon:black_glasses", None, 6.0)],
        "entry": ("A Pokémon resembling Moltres, pictured in an occult magazine's story of a lizard that hunted on "
                  "the slopes of a volcano. It flares its frill to blaze like a bonfire, dazzling prey before it "
                  "strikes."),
        "spawns": [regi_spawn("moltenfrill-volcanic", "60-70", 0.8,
                              {"canSeeSky": True, "biomes": ["#cobblemon:is_volcanic", "#cobblemon:is_badlands"]}),
                   regi_spawn("moltenfrill-deltas", "60-70", 0.6,
                              {"dimensions": ["minecraft:the_nether"], "biomes": ["minecraft:basalt_deltas"]})],
        "how": ["Wild: very rare in volcanic biomes and badlands, and in the Nether's basalt deltas."],
    },
    "ironaurora": {**G1P_FUTURE,
        "dex": 3188, "name": "Iron Aurora", "line": "paradox_gen1", "types": ["ice", "psychic"],
        "stats": stats(90, 80, 95, 130, 110, 85), "ev": evs(special_attack=2, special_defence=1),
        "height": 17, "weight": 640, "fly": True,
        "moves": [(1, "gust"), (1, "powdersnow"), (1, "confusion"), (6, "mist"), (12, "icywind"), (18, "psybeam"),
                  (24, "reflect"), (30, "icebeam"), (36, "psychic"), (42, "freezedry"), (48, "calmmind"),
                  (54, "storedpower"), (60, "blizzard"), (66, "futuresight"), (72, "sheercold")],
        "tm": g1p_tm(G1P_BIRD_TM, G1P_ICE_TM, G1P_PSY_TM),
        "drops": [("minecraft:packed_ice", "1-3", None), ("minecraft:amethyst_shard", "1-3", None),
                  ("cobblemon:never_melt_ice", None, 10.0), ("cobblemon:twisted_spoon", None, 6.0)],
        "entry": ("A Pokémon resembling Articuno, sketched in a report about lights that danced over a frozen sea on a "
                  "starless night. A galaxy swirls behind the glass of its belly, and its wings scatter frost that "
                  "glows like an aurora."),
        "spawns": [regi_spawn("ironaurora-night", "60-70", 0.8,
                              {"canSeeSky": True, "timeRange": "night",
                               "biomes": ["#cobblemon:is_freezing", "#cobblemon:is_glacial", "#cobblemon:is_peak"]})],
        "how": ["Wild: very rare at night on frozen peaks and glaciers."],
    },
    "irontempest": {**G1P_FUTURE,
        "dex": 3189, "name": "Iron Tempest", "line": "paradox_gen1", "types": ["electric", "steel"],
        "stats": stats(85, 100, 90, 120, 85, 110), "ev": evs(special_attack=2, speed=1),
        "height": 24, "weight": 820, "fly": True,
        "moves": [(1, "peck"), (1, "thundershock"), (1, "metalclaw"), (6, "chargebeam"), (12, "drillpeck"),
                  (18, "flashcannon"), (24, "discharge"), (30, "ironhead"), (36, "thunderbolt"), (42, "agility"),
                  (48, "steelbeam"), (54, "zapcannon"), (60, "thunder"), (66, "magnetrise"), (72, "electroshot")],
        "tm": g1p_tm(G1P_BIRD_TM, G1P_ELECTRIC_TM, G1P_STEEL_TM),
        "drops": [("minecraft:copper_ingot", "2-5", None), ("minecraft:iron_ingot", "1-3", None),
                  ("cobblemon:magnet", None, 10.0), ("cobblemon:metal_coat", None, 6.0)],
        "entry": ("A Pokémon resembling Zapdos, described in an expedition log about a storm that came down to fight. "
                  "It folds its blazing wings round its prey like a cage, and its spear of a beak can pierce a "
                  "steel plate."),
        "spawns": [regi_spawn("irontempest-storm", "60-70", 0.6,
                              {"canSeeSky": True, "isThundering": True,
                               "biomes": ["#cobblemon:is_mountain", "#cobblemon:is_peak", "#cobblemon:is_hills"]})],
        "how": ["Wild: very rare on mountains and hills during thunderstorms."],
    },
    "ironpyre": {**G1P_FUTURE,
        "dex": 3190, "name": "Iron Pyre", "line": "paradox_gen1", "types": ["fire", "electric"],
        "stats": stats(90, 120, 90, 100, 85, 105), "ev": evs(attack=2, speed=1),
        "height": 28, "weight": 760, "fly": True,
        "moves": [(1, "ember"), (1, "thundershock"), (1, "wingattack"), (6, "firespin"), (12, "chargebeam"),
                  (18, "flamecharge"), (24, "discharge"), (30, "flamethrower"), (36, "wildcharge"), (42, "heatwave"),
                  (48, "flareblitz"), (54, "thunderbolt"), (60, "burnup"), (66, "overheat"), (72, "electroshot")],
        "tm": g1p_tm(G1P_BIRD_TM, G1P_FIRE_TM, G1P_ELECTRIC_TM),
        "drops": [("minecraft:blaze_rod", "0-2", None), ("minecraft:copper_ingot", "1-4", None),
                  ("cobblemon:charcoal_stick", None, 10.0), ("cobblemon:magnet", None, 6.0)],
        "entry": ("A Pokémon resembling Moltres, pictured in a dubious science magazine beside a story of a furnace "
                  "that learned to fly. Its wings are hung with sheets of living flame, and its visor glows red as "
                  "it hunts by heat."),
        "spawns": [regi_spawn("ironpyre-nether", "60-70", 0.6,
                              {"dimensions": ["minecraft:the_nether"], "biomes": ["#minecraft:is_nether"]})],
        "how": ["Wild: very rare in the Nether."],
    },
    "ironsequencer": {**G1P_FUTURE,
        "dex": 3191, "name": "Iron Sequencer", "line": "paradox_gen1", "types": ["steel", "psychic"],
        "stats": stats(100, 90, 110, 120, 100, 80), "ev": evs(special_attack=2, defence=1),
        "height": 9, "weight": 820, "fly": True, "labels": ["mythical", "paradox"],
        "moves": [(1, "pound"), (1, "metalclaw"), (1, "confusion"), (6, "transform"), (12, "psybeam"),
                  (18, "flashcannon"), (24, "irondefense"), (30, "psychic"), (36, "lightscreen"),
                  (42, "storedpower"), (48, "steelbeam"), (54, "calmmind"), (60, "lusterpurge"), (66, "futuresight"),
                  (72, "doomdesire")],
        "tm": g1p_tm(G1P_MEW_TM, G1P_STEEL_TM, G1P_PSY_TM),
        "drops": [("minecraft:iron_ingot", "1-4", None), ("minecraft:glass_bottle", "1-2", None),
                  ("cobblemon:metal_coat", None, 8.0), ("cobblemon:twisted_spoon", None, 8.0)],
        "entry": ("A Pokémon resembling Mew, described in a lab notebook about a machine that read the genes of "
                  "every Pokémon it met. It keeps samples in its chest and fires its sequencer to copy any move it "
                  "has seen."),
        "spawns": [regi_spawn("ironsequencer-stronghold", "65-70", 1.0,
                              {"canSeeSky": False, "structures": ["minecraft:stronghold"]})],
        "how": ["Wild: very rare inside strongholds."],
    },
    "genesisone": {**G1P_ANCIENT,
        "dex": 3192, "name": "Genesis One", "line": "paradox_gen1", "types": ["psychic", "normal"],
        "stats": stats(110, 100, 100, 100, 100, 90), "ev": evs(hp=3), "labels": ["mythical", "paradox"],
        "height": 6, "weight": 60, "fly": True,
        "moves": [(1, "pound"), (1, "reflecttype"), (1, "transform"), (6, "confusion"), (12, "helpinghand"),
                  (18, "psybeam"), (24, "lifedew"), (30, "psychic"), (36, "metronome"), (42, "amnesia"),
                  (48, "storedpower"), (54, "recover"), (60, "boomburst"), (66, "psychoboost"), (72, "hyperbeam")],
        "tm": g1p_tm(G1P_MEW_TM, G1P_PSY_TM, ["hypervoice", "boomburst", "doubleedge", "bodyslam"]),
        "drops": [("minecraft:glow_berries", "1-3", None), ("minecraft:moss_block", "0-2", None),
                  ("cobblemon:miracle_seed", None, 8.0), ("cobblemon:silk_scarf", None, 8.0)],
        "entry": ("A Pokémon resembling Mew, described in an expedition report about a cave where life itself was "
                  "said to begin. The strands that spiral from its ring are said to hold the code of every Pokémon "
                  "that has ever lived."),
        "spawns": [regi_spawn("genesisone-lush", "65-70", 1.0,
                              {"canSeeSky": False, "biomes": ["minecraft:lush_caves"]})],
        "how": ["Wild: very rare in lush caves."],
    },
    "ironblast": {**G1P_FUTURE,
        "dex": 3193, "name": "Iron Blast", "line": "paradox_gen1", "types": ["psychic", "dark"],
        "stats": stats(96, 110, 90, 150, 100, 134), "ev": evs(special_attack=3), "exp": 340,
        "height": 17, "weight": 1080,
        "moves": [(1, "confusion"), (1, "disable"), (1, "snarl"), (8, "psybeam"), (16, "nightslash"),
                  (24, "darkpulse"), (32, "psychocut"), (40, "nastyplot"), (48, "psychic"), (56, "suckerpunch"),
                  (64, "psystrike"), (72, "ruination")],
        "tm": g1p_tm(G1P_MEW_TM, G1P_PSY_TM, G1P_DARK_TM),
        "drops": [("minecraft:obsidian", "1-3", None), ("minecraft:ender_pearl", "1-2", None),
                  ("cobblemon:twisted_spoon", None, 8.0), ("cobblemon:black_glasses", None, 8.0)],
        "entry": ("A Pokémon resembling Mewtwo, recorded in a classified report about a weapon built to surpass it. "
                  "The plasma that drips from its armour is pure psychic power, and the orb on its fist can level a "
                  "mountain."),
        "spawns": [regi_spawn("ironblast-endcity", "70-75", 1.0,
                              {"dimensions": ["minecraft:the_end"], "structures": ["minecraft:end_city"]})],
        "how": ["Wild: very rare in End cities."],
    },
    "feralmind": {**G1P_ANCIENT,
        "dex": 3194, "name": "Feral Mind", "line": "paradox_gen1", "types": ["psychic", "rock"],
        "stats": stats(116, 140, 100, 110, 94, 120), "ev": evs(attack=3), "exp": 340,
        "height": 22, "weight": 1360,
        "moves": [(1, "confusion"), (1, "rocksmash"), (1, "scratch"), (8, "rockthrow"), (16, "psychocut"),
                  (24, "rockslide"), (32, "zenheadbutt"), (40, "bulkup"), (48, "stoneedge"), (56, "psychicfangs"),
                  (64, "diamondstorm"), (72, "psystrike")],
        "tm": g1p_tm(G1P_MEW_TM, G1P_PSY_TM, G1P_ROCK_TM),
        "drops": [("minecraft:amethyst_shard", "2-5", None), ("minecraft:emerald", "0-2", None),
                  ("cobblemon:hard_stone", None, 8.0), ("cobblemon:twisted_spoon", None, 8.0)],
        "entry": ("A Pokémon resembling Mewtwo, described in an old journal about a wild beast that ruled a crystal "
                  "cavern long before people came. Crystals grow from its fists wherever its power gathers, and its "
                  "mane bristles when it is angry."),
        "spawns": [regi_spawn("feralmind-deep", "70-75", 1.0,
                              {"canSeeSky": False, "maxY": -10, "biomes": ["#minecraft:is_overworld"]})],
        "how": ["Wild: very rare deep underground (below y -10)."],
    },
})
LINES["paradox_gen1"] = ["frigidcrest", "shockspine", "moltenfrill", "ironaurora", "irontempest", "ironpyre",
                         "ironsequencer", "genesisone", "ironblast", "feralmind"]

# --- Gen 2 paradox legends (#3195-3202, the user's request). Raikou, Entei and Suicune already have Cobblemon's
# ancient paradoxes (Raging Bolt, Gouging Fire, Walking Wake), so their three are future ones: Iron Thunder, Iron
# Caldera and Iron Current (robot art the user shared, artist not named; our names). Proto Lugia after
# @indigo_region's art, Iron Storm after @CaligoMilites' (its art's type icons: Electric/Psychic), Shimmer Wing,
# Iron Radiance and Tangled Time after @goldmills_'s (names kept).
G2P_BEAST_TM = ["protect", "rest", "substitute", "facade", "sleeptalk", "endure", "terablast", "gigaimpact",
                "hyperbeam", "takedown", "bodyslam", "crunch", "bite", "roar", "scaryface", "stompingtantrum",
                "bulldoze", "irontail", "calmmind", "reflect", "lightscreen", "agility", "swift", "snarl",
                "doubleedge", "extrasensory", "shadowball", "weatherball", "helpinghand"]
G2P_WATER_TM = ["surf", "hydropump", "waterpulse", "scald", "liquidation", "aquatail", "raindance", "whirlpool",
                "chillingwater", "muddywater", "dive", "waterfall", "icebeam", "blizzard", "icywind", "bubblebeam"]
G2P_DRAGON_TM = ["dragonpulse", "dragonclaw", "dracometeor", "outrage", "dragondance", "dragontail", "breakingswipe",
                 "scaleshot", "dragoncheer", "twister"]
G2P_GRASS_TM = ["energyball", "gigadrain", "leafstorm", "solarbeam", "solarblade", "grassknot", "seedbomb",
                "bulletseed", "magicalleaf", "grassyterrain", "trailblaze", "leafblade", "synthesis"]
G2P_GROUND_TM = ["earthquake", "earthpower", "highhorsepower", "dig", "bulldoze", "mudshot", "sandstorm",
                 "stealthrock", "scorchingsands", "rockslide", "stoneedge"]
G2P_LEGEND_TM = G1P_MEW_TM


SPECIES.update({
    "ironthunder": {**G1P_FUTURE,
        "dex": 3195, "name": "Iron Thunder", "line": "paradox_gen2", "types": ["electric", "steel"],
        "stats": stats(90, 105, 85, 125, 80, 105), "ev": evs(special_attack=2, speed=1),
        "height": 22, "weight": 2400, "walk": 0.34,
        "moves": [(1, "thundershock"), (1, "leer"), (1, "metalclaw"), (6, "quickattack"), (12, "spark"), (18, "bite"),
                  (24, "thunderfang"), (30, "ironhead"), (36, "discharge"), (42, "calmmind"), (48, "flashcannon"),
                  (54, "thunderbolt"), (60, "steelbeam"), (66, "thunder"), (72, "electroshot")],
        "tm": g1p_tm(G2P_BEAST_TM, G1P_ELECTRIC_TM, G1P_STEEL_TM),
        "drops": [("minecraft:copper_ingot", "2-5", None), ("minecraft:iron_ingot", "1-3", None),
                  ("cobblemon:magnet", None, 10.0), ("cobblemon:metal_coat", None, 6.0)],
        "entry": ("A Pokémon resembling Raikou, recorded in a report about a storm that marched across the plains on "
                  "four legs. The pods on its back fire bolts of lightning that it steers with a twitch of its "
                  "shoulders."),
        "spawns": [regi_spawn("ironthunder-storm", "60-70", 0.8,
                              {"canSeeSky": True, "isThundering": True,
                               "biomes": ["#cobblemon:is_plains", "#cobblemon:is_savanna", "#cobblemon:is_grassland"]})],
        "how": ["Wild: very rare on plains and savannas during thunderstorms."],
    },
    "ironcaldera": {**G1P_FUTURE,
        "dex": 3196, "name": "Iron Caldera", "line": "paradox_gen2", "types": ["fire", "ground"],
        "stats": stats(115, 125, 95, 90, 70, 95), "ev": evs(attack=2, hp=1),
        "height": 26, "weight": 2900, "walk": 0.3,
        "moves": [(1, "ember"), (1, "leer"), (1, "mudslap"), (6, "bite"), (12, "flamecharge"), (18, "stomp"),
                  (24, "lavaplume"), (30, "bulldoze"), (36, "crunch"), (42, "heatcrash"), (48, "highhorsepower"),
                  (54, "flareblitz"), (60, "earthquake"), (66, "eruption"), (72, "headlongrush")],
        "tm": g1p_tm(G2P_BEAST_TM, G1P_FIRE_TM, G2P_GROUND_TM),
        "drops": [("minecraft:magma_block", "1-3", None), ("minecraft:coal", "2-5", None),
                  ("cobblemon:charcoal_stick", None, 10.0), ("cobblemon:soft_sand", None, 6.0)],
        "entry": ("A Pokémon resembling Entei, described in an expedition log about a volcano that walked away from "
                  "its crater. Lava pools wherever it stands, and the beams that lance from its mane can melt rock."),
        "spawns": [regi_spawn("ironcaldera-night", "60-70", 0.8,
                              {"canSeeSky": True, "timeRange": "night",
                               "biomes": ["#cobblemon:is_volcanic", "#cobblemon:is_desert", "#cobblemon:is_badlands"]})],
        "how": ["Wild: very rare at night in volcanic biomes, deserts and badlands."],
    },
    "ironcurrent": {**G1P_FUTURE,
        "dex": 3197, "name": "Iron Current", "line": "paradox_gen2", "types": ["water", "fairy"],
        "stats": stats(100, 75, 120, 100, 115, 80), "ev": evs(defence=1, special_defence=2),
        "height": 22, "weight": 2100, "walk": 0.34,
        "moves": [(1, "watergun"), (1, "leer"), (1, "fairywind"), (6, "mist"), (12, "bubblebeam"),
                  (18, "drainingkiss"), (24, "aurorabeam"), (30, "surf"), (36, "dazzlinggleam"), (42, "calmmind"),
                  (48, "mirrorcoat"), (54, "moonblast"), (60, "hydropump"), (66, "mistyterrain"),
                  (72, "hydrosteam")],
        "tm": g1p_tm(G2P_BEAST_TM, G2P_WATER_TM, G1P_FAIRY_TM),
        "drops": [("minecraft:prismarine_crystals", "1-4", None), ("minecraft:amethyst_shard", "1-3", None),
                  ("cobblemon:mystic_water", None, 10.0), ("cobblemon:shiny_stone", None, 4.0)],
        "entry": ("A Pokémon resembling Suicune, sketched in a report about a light that ran along a river at night "
                  "and left the water crystal clear. Its tendrils of light purify anything they touch."),
        "spawns": [regi_spawn("ironcurrent-river", "60-70", 0.8,
                              {"canSeeSky": True, "timeRange": "night",
                               "biomes": ["#cobblemon:is_river", "#cobblemon:is_freshwater", "#cobblemon:is_beach"]})],
        "how": ["Wild: very rare at night by rivers, lakes and beaches."],
    },
    "protolugia": {**G1P_ANCIENT,
        "dex": 3198, "name": "Proto Lugia", "line": "paradox_gen2", "types": ["water", "dragon"],
        "stats": stats(106, 130, 110, 110, 104, 120), "ev": evs(attack=2, speed=1), "exp": 340,
        "height": 44, "weight": 2200, "fly": True,
        "moves": [(1, "gust"), (1, "dragonbreath"), (1, "watergun"), (8, "ancientpower"), (16, "dragonclaw"),
                  (24, "aquatail"), (32, "extrasensory"), (40, "dragondance"), (48, "waterfall"), (56, "outrage"),
                  (64, "aeroblast"), (72, "dracometeor")],
        "tm": g1p_tm(G2P_LEGEND_TM, G1P_BIRD_TM, G2P_WATER_TM, G2P_DRAGON_TM),
        "drops": [("minecraft:bone", "2-5", None), ("minecraft:prismarine_shard", "1-4", None),
                  ("cobblemon:dragon_fang", None, 10.0), ("cobblemon:mystic_water", None, 8.0)],
        "entry": ("A Pokémon resembling Lugia, described in an old sailor's log about a spined dragon that rose from "
                  "the deep before a storm. Its claws are said to be able to tear a ship's hull in two."),
        "spawns": [spawn("protolugia-deepocean", "ultra-rare", "70-75", 1.0,
                         {"canSeeSky": True, "timeRange": "night", "biomes": ["#cobblemon:is_deep_ocean"]},
                         position="surface")],
        "how": ["Wild: very rare at night over deep oceans."],
    },
    "ironstorm": {**G1P_FUTURE,
        "dex": 3199, "name": "Iron Storm", "line": "paradox_gen2", "types": ["electric", "psychic"],
        "stats": stats(96, 110, 120, 130, 110, 114), "ev": evs(special_attack=2, defence=1), "exp": 340,
        "height": 44, "weight": 3300,
        "moves": [(1, "gust"), (1, "thundershock"), (1, "confusion"), (8, "chargebeam"), (16, "extrasensory"),
                  (24, "discharge"), (32, "psychic"), (40, "calmmind"), (48, "thunderbolt"), (56, "aeroblast"),
                  (64, "futuresight"), (72, "electroshot")],
        "tm": g1p_tm(G2P_LEGEND_TM, G1P_ELECTRIC_TM, G1P_PSY_TM, G1P_STEEL_TM),
        "drops": [("minecraft:iron_ingot", "2-5", None), ("minecraft:copper_ingot", "2-5", None),
                  ("cobblemon:magnet", None, 10.0), ("cobblemon:twisted_spoon", None, 8.0)],
        "entry": ("A Pokémon resembling Lugia, recorded in a report about a lighthouse that went dark when a "
                  "machine flew out of a storm. The glowing panels on its armour store lightning for its wings."),
        "spawns": [spawn("ironstorm-ocean", "ultra-rare", "70-75", 1.0,
                         {"canSeeSky": True, "isThundering": True, "biomes": ["#cobblemon:is_ocean"]},
                         position="surface")],
        "how": ["Wild: very rare over oceans during thunderstorms."],
    },
    "shimmerwing": {**G1P_ANCIENT,
        "dex": 3200, "name": "Shimmer Wing", "line": "paradox_gen2", "types": ["fire", "fairy"],
        "stats": stats(116, 140, 90, 100, 124, 110), "ev": evs(attack=2, special_defence=1), "exp": 340,
        "height": 32, "weight": 1900,
        "moves": [(1, "peck"), (1, "ember"), (1, "fairywind"), (8, "ancientpower"), (16, "flamecharge"),
                  (24, "playrough"), (32, "bravebird"), (40, "swordsdance"), (48, "flareblitz"), (56, "spiritbreak"),
                  (64, "sacredfire"), (72, "moonblast")],
        "tm": g1p_tm(G2P_LEGEND_TM, G1P_RAPTOR_TM, G1P_FIRE_TM, G1P_FAIRY_TM),
        "drops": [("minecraft:feather", "3-6", None), ("minecraft:gold_nugget", "2-6", None),
                  ("cobblemon:charcoal_stick", None, 8.0), ("cobblemon:shiny_stone", None, 4.0)],
        "entry": ("A Pokémon resembling Ho-Oh, described in an old book of legends about a rainbow-feathered beast "
                  "that strutted through blossoming groves. Its plumage shimmers in seven colours in the sun."),
        "spawns": [regi_spawn("shimmerwing-blossom", "70-75", 1.0,
                              {"canSeeSky": True, "timeRange": "day",
                               "biomes": ["minecraft:cherry_grove", "minecraft:flower_forest",
                                          "minecraft:sunflower_plains"]})],
        "how": ["Wild: very rare by day in cherry groves, flower forests and sunflower plains."],
    },
    "ironradiance": {**G1P_FUTURE,
        "dex": 3201, "name": "Iron Radiance", "line": "paradox_gen2", "types": ["fire", "psychic"],
        "stats": stats(96, 110, 90, 150, 110, 124), "ev": evs(special_attack=2, speed=1), "exp": 340,
        "height": 34, "weight": 2200, "fly": True,
        "moves": [(1, "gust"), (1, "ember"), (1, "confusion"), (8, "flamecharge"), (16, "extrasensory"),
                  (24, "flamethrower"), (32, "psychic"), (40, "calmmind"), (48, "mysticalfire"), (56, "sacredfire"),
                  (64, "futuresight"), (72, "overheat")],
        "tm": g1p_tm(G2P_LEGEND_TM, G1P_BIRD_TM, G1P_FIRE_TM, G1P_PSY_TM),
        "drops": [("minecraft:gold_ingot", "1-3", None), ("minecraft:glowstone_dust", "2-5", None),
                  ("cobblemon:charcoal_stick", None, 8.0), ("cobblemon:twisted_spoon", None, 8.0)],
        "entry": ("A Pokémon resembling Ho-Oh, pictured in a dubious magazine story about a satellite that came "
                  "down to roost on a mountain. The light from its wings is said to be bright enough to see from "
                  "space."),
        "spawns": [regi_spawn("ironradiance-peak", "70-75", 1.0,
                              {"canSeeSky": True, "timeRange": "day",
                               "biomes": ["#cobblemon:is_peak", "#cobblemon:is_highlands"]})],
        "how": ["Wild: very rare by day on mountain peaks and highlands."],
    },
    "tangledtime": {**G1P_ANCIENT,
        "dex": 3202, "name": "Tangled Time", "line": "paradox_gen2", "types": ["grass", "dragon"],
        "stats": stats(110, 110, 90, 110, 90, 90), "ev": evs(hp=3), "labels": ["mythical", "paradox"],
        "height": 10, "weight": 60, "fly": True,
        "moves": [(1, "leafage"), (1, "dragonbreath"), (1, "confusion"), (6, "magicalleaf"), (12, "ancientpower"),
                  (18, "dragonclaw"), (24, "gigadrain"), (30, "dragonpulse"), (36, "healbell"), (42, "perishsong"),
                  (48, "futuresight"), (54, "recover"), (60, "leafstorm"), (66, "dracometeor"), (72, "naturesmadness")],
        "tm": g1p_tm(G1P_MEW_TM, G2P_GRASS_TM, G2P_DRAGON_TM, G1P_PSY_TM),
        "drops": [("minecraft:vine", "2-5", None), ("minecraft:mangrove_propagule", "1-2", None),
                  ("cobblemon:miracle_seed", None, 10.0), ("cobblemon:dragon_fang", None, 6.0)],
        "entry": ("A Pokémon resembling Celebi, described in an expedition journal about a forest where the trees "
                  "grew in every direction at once. Lost in time, its eyes see two different ages of the world."),
        "spawns": [regi_spawn("tangledtime-tangle", "65-70", 1.0,
                              {"canSeeSky": True, "biomes": ["minecraft:mangrove_swamp", "minecraft:dark_forest"]})],
        "how": ["Wild: very rare in mangrove swamps and dark forests."],
    },
})
LINES["paradox_gen2"] = ["ironthunder", "ironcaldera", "ironcurrent", "protolugia", "ironstorm", "shimmerwing",
                         "ironradiance", "tangledtime"]

# --- Gen 3 paradox legends (#3203-3210, the user's request; the Regis already have theirs, #3179-3184): Iron Eon and
# Eternal Wings after Glowing_Shark's art (the Eon duo, names kept), Pristine Aqua and Ancient Rogue after
# sub_arashii's (@MadZygardeCore, names kept), Iron Magma after Cupnoodlez's (name kept), Iron Ascent after
# @pokefeast's (name kept); Iron Deluge (a signed future Kyogre, artist not named) and Smoldering Crust (an unsigned
# ancient Groudon) have our names.
G3P_SEA_TM = G2P_WATER_TM + ["thunder", "thunderbolt", "icebeam", "blizzard", "calmmind", "earthquake"]
G3P_FIGHT_TM = G1P_FIGHT_TM


SPECIES.update({
    "ironeon": {**G1P_FUTURE,
        "dex": 3203, "name": "Iron Eon", "line": "paradox_gen3", "types": ["steel", "psychic"],
        "stats": stats(80, 90, 95, 130, 90, 125), "ev": evs(special_attack=2, speed=1),
        "height": 20, "weight": 900, "fly": True,
        "moves": [(1, "confusion"), (1, "metalclaw"), (1, "dragonbreath"), (6, "psybeam"), (12, "aerialace"),
                  (18, "flashcannon"), (24, "extrasensory"), (30, "dragonpulse"), (36, "agility"), (42, "psychic"),
                  (48, "steelbeam"), (54, "calmmind"), (60, "lusterpurge"), (66, "meteormash"), (72, "doomdesire")],
        "tm": g1p_tm(G1P_MEW_TM, G1P_BIRD_TM, G1P_STEEL_TM, G1P_PSY_TM, G2P_DRAGON_TM),
        "drops": [("minecraft:iron_ingot", "2-4", None), ("minecraft:feather", "1-3", None),
                  ("cobblemon:metal_coat", None, 8.0), ("cobblemon:twisted_spoon", None, 8.0)],
        "entry": ("It flies at speeds almost too fast for the eye to follow, and the sonic boom of its passing clears "
                  "the clouds from the sky. A report about it says its body makes all the energy it needs."),
        "spawns": [regi_spawn("ironeon-sky", "65-70", 0.8,
                              {"canSeeSky": True, "timeRange": "day",
                               "biomes": ["#cobblemon:is_peak", "#cobblemon:is_mountain"]})],
        "how": ["Wild: very rare by day on mountains and peaks."],
    },
    "eternalwings": {**G1P_ANCIENT,
        "dex": 3204, "name": "Eternal Wings", "line": "paradox_gen3", "types": ["fairy", "psychic"],
        "stats": stats(90, 70, 95, 120, 130, 105), "ev": evs(special_defence=2, special_attack=1),
        "height": 26, "weight": 520, "fly": True,
        "moves": [(1, "confusion"), (1, "fairywind"), (1, "gust"), (6, "wish"), (12, "psybeam"),
                  (18, "drainingkiss"), (24, "airslash"), (30, "mistball"), (36, "dazzlinggleam"), (42, "psychic"),
                  (48, "calmmind"), (54, "moonblast"), (60, "healingwish"), (66, "hurricane"), (72, "fleurcannon")],
        "tm": g1p_tm(G1P_MEW_TM, G1P_BIRD_TM, G1P_FAIRY_TM, G1P_PSY_TM),
        "drops": [("minecraft:feather", "3-6", None), ("minecraft:amethyst_shard", "1-3", None),
                  ("cobblemon:shiny_stone", None, 4.0), ("cobblemon:twisted_spoon", None, 8.0)],
        "entry": ("It flies through the sky surrounded by a powerful aura. Its presence is said to draw out good "
                  "feelings in everyone nearby, and to make people believe whatever they wish to."),
        "spawns": [regi_spawn("eternalwings-island", "65-70", 0.8,
                              {"canSeeSky": True, "timeRange": "night",
                               "biomes": ["#cobblemon:is_tropical_island", "minecraft:meadow"]})],
        "how": ["Wild: very rare at night on tropical islands and in meadows."],
    },
    "pristineaqua": {**G1P_ANCIENT,
        "dex": 3205, "name": "Pristine Aqua", "line": "paradox_gen3", "types": ["water", "rock"],
        "stats": stats(110, 140, 110, 120, 100, 100), "ev": evs(attack=2, special_attack=1), "exp": 340,
        "height": 40, "weight": 3800, "aquatic": True,
        "moves": [(1, "watergun"), (1, "ancientpower"), (1, "scratch"), (8, "rockthrow"), (16, "aquajet"),
                  (24, "rockslide"), (32, "crunch"), (40, "waterfall"), (48, "stoneedge"), (56, "liquidation"),
                  (64, "headsmash"), (72, "wavecrash")],
        "tm": g1p_tm(G1P_MEW_TM, G3P_SEA_TM, G1P_ROCK_TM),
        "drops": [("minecraft:prismarine_shard", "2-5", None), ("minecraft:nautilus_shell", "0-1", None),
                  ("cobblemon:mystic_water", None, 10.0), ("cobblemon:hard_stone", None, 8.0)],
        "entry": ("A Pokémon resembling Kyogre, described in a sailor's tale of a clawed beast that churned the "
                  "primeval seas. Its claws can rake the seabed into new trenches."),
        "spawns": [spawn("pristineaqua-rain", "ultra-rare", "70-75", 1.0,
                         {"canSeeSky": True, "isRaining": True, "biomes": ["#cobblemon:is_deep_ocean"]},
                         position="surface")],
        "how": ["Wild: very rare in deep oceans while it rains."],
    },
    "irondeluge": {**G1P_FUTURE,
        "dex": 3206, "name": "Iron Deluge", "line": "paradox_gen3", "types": ["water", "electric"],
        "stats": stats(100, 100, 100, 150, 120, 110), "ev": evs(special_attack=3), "exp": 340,
        "height": 40, "weight": 4200, "aquatic": True,
        "moves": [(1, "watergun"), (1, "thundershock"), (1, "chargebeam"), (8, "bubblebeam"), (16, "shockwave"),
                  (24, "surf"), (32, "discharge"), (40, "thunderbolt"), (48, "calmmind"), (56, "hydropump"),
                  (64, "originpulse"), (72, "electroshot")],
        "tm": g1p_tm(G1P_MEW_TM, G3P_SEA_TM, G1P_ELECTRIC_TM),
        "drops": [("minecraft:copper_ingot", "2-5", None), ("minecraft:prismarine_crystals", "2-4", None),
                  ("cobblemon:mystic_water", None, 10.0), ("cobblemon:magnet", None, 8.0)],
        "entry": ("A Pokémon resembling Kyogre, recorded in a report about a machine that surfaced in a warm sea and "
                  "raised a thunderstorm out of a clear sky. Its glowing circuits draw power from the ocean itself."),
        "spawns": [spawn("irondeluge-warm", "ultra-rare", "70-75", 1.0,
                         {"canSeeSky": True, "timeRange": "night",
                          "biomes": ["minecraft:warm_ocean", "minecraft:lukewarm_ocean", "minecraft:deep_lukewarm_ocean"]},
                         position="surface")],
        "how": ["Wild: very rare at night in warm and lukewarm oceans."],
    },
    "smolderingcrust": {**G1P_ANCIENT,
        "dex": 3207, "name": "Smoldering Crust", "line": "paradox_gen3", "types": ["ground", "dragon"],
        "stats": stats(110, 150, 140, 90, 90, 100), "ev": evs(attack=2, defence=1), "exp": 340,
        "height": 30, "weight": 9500, "walk": 0.28,
        "moves": [(1, "mudslap"), (1, "dragonbreath"), (1, "scratch"), (8, "ancientpower"), (16, "bulldoze"),
                  (24, "dragonclaw"), (32, "slash"), (40, "earthquake"), (48, "dragonrush"),
                  (56, "precipiceblades"), (64, "outrage"), (72, "headlongrush")],
        "tm": g1p_tm(G2P_BEAST_TM, G2P_GROUND_TM, G2P_DRAGON_TM, G1P_FIRE_TM),
        "drops": [("minecraft:magma_block", "1-3", None), ("minecraft:bone", "2-5", None),
                  ("cobblemon:soft_sand", None, 10.0), ("cobblemon:dragon_fang", None, 8.0)],
        "entry": ("A Pokémon resembling Groudon, described in an old explorer's journal about a crawling beast that "
                  "left scorched furrows across the land. Heat pours from its back in shimmering waves."),
        "spawns": [regi_spawn("smolderingcrust-sun", "70-75", 1.0,
                              {"canSeeSky": True, "timeRange": "day", "isRaining": False,
                               "biomes": ["#cobblemon:is_badlands", "#cobblemon:is_desert"]})],
        "how": ["Wild: very rare by day in badlands and deserts when it isn't raining."],
    },
    "ironmagma": {**G1P_FUTURE,
        "dex": 3208, "name": "Iron Magma", "line": "paradox_gen3", "types": ["steel", "fire"],
        "stats": stats(100, 140, 130, 120, 90, 100), "ev": evs(attack=2, defence=1), "exp": 340,
        "height": 34, "weight": 9900,
        "moves": [(1, "ember"), (1, "metalclaw"), (1, "mudslap"), (8, "flamecharge"), (16, "ironhead"),
                  (24, "lavaplume"), (32, "heavyslam"), (40, "flamethrower"), (48, "heatcrash"), (56, "steelroller"),
                  (64, "eruption"), (72, "steelbeam")],
        "tm": g1p_tm(G1P_MEW_TM, G1P_FIRE_TM, G1P_STEEL_TM, G2P_GROUND_TM),
        "drops": [("minecraft:iron_ingot", "2-5", None), ("minecraft:magma_cream", "1-3", None),
                  ("cobblemon:charcoal_stick", None, 10.0), ("cobblemon:metal_coat", None, 8.0)],
        "entry": ("A Pokémon resembling Groudon, recorded in a report about a furnace that walked out of the Nether. "
                  "Magma flows through the seams of its armour, and its crystal claws never melt."),
        "spawns": [regi_spawn("ironmagma-nether", "70-75", 1.0,
                              {"dimensions": ["minecraft:the_nether"],
                               "biomes": ["minecraft:crimson_forest", "minecraft:nether_wastes"]})],
        "how": ["Wild: very rare in the Nether's crimson forests and wastes."],
    },
    "ancientrogue": {**G1P_ANCIENT,
        "dex": 3209, "name": "Ancient Rogue", "line": "paradox_gen3", "types": ["fire", "dragon"],
        "stats": stats(105, 150, 90, 150, 90, 105), "ev": evs(attack=1, special_attack=1, speed=1), "exp": 345,
        "height": 50, "weight": 2000, "fly": True,
        "moves": [(1, "ember"), (1, "dragonbreath"), (1, "twister"), (8, "ancientpower"), (16, "firefang"),
                  (24, "dragonclaw"), (32, "flamethrower"), (40, "dragondance"), (48, "flareblitz"),
                  (56, "dragonascent"), (64, "outrage"), (72, "vcreate")],
        "tm": g1p_tm(G1P_MEW_TM, G1P_BIRD_TM, G1P_FIRE_TM, G2P_DRAGON_TM),
        "drops": [("minecraft:blaze_powder", "2-4", None), ("minecraft:emerald", "0-2", None),
                  ("cobblemon:dragon_scale", None, 10.0), ("cobblemon:charcoal_stick", None, 8.0)],
        "entry": ("A Pokémon resembling Rayquaza, described in an old book of legends about a serpent of fire that "
                  "ruled the sky before the ozone. Its fiery plumes leave trails of embers across the clouds."),
        "spawns": [regi_spawn("ancientrogue-heights", "75-80", 1.0,
                              {"canSeeSky": True, "minY": 140, "biomes": ["#cobblemon:is_peak", "#cobblemon:is_mountain"]})],
        "how": ["Wild: very rare high on mountain peaks (above y 140)."],
    },
    "ironascent": {**G1P_FUTURE,
        "dex": 3210, "name": "Iron Ascent", "line": "paradox_gen3", "types": ["dragon", "steel"],
        "stats": stats(105, 140, 110, 140, 90, 105), "ev": evs(attack=1, special_attack=1, defence=1), "exp": 345,
        "height": 48, "weight": 3100, "fly": True,
        "moves": [(1, "dragonbreath"), (1, "metalclaw"), (1, "twister"), (8, "chargebeam"), (16, "dragonclaw"),
                  (24, "ironhead"), (32, "dragonpulse"), (40, "dragondance"), (48, "flashcannon"),
                  (56, "dragonascent"), (64, "steelbeam"), (72, "dracometeor")],
        "tm": g1p_tm(G1P_MEW_TM, G1P_BIRD_TM, G2P_DRAGON_TM, G1P_STEEL_TM),
        "drops": [("minecraft:iron_ingot", "2-5", None), ("minecraft:ender_pearl", "1-2", None),
                  ("cobblemon:dragon_scale", None, 10.0), ("cobblemon:metal_coat", None, 8.0)],
        "entry": ("A Pokémon resembling Rayquaza, recorded in a report about a satellite that coiled itself into a "
                  "ring above the world's edge. Its glass fins drink starlight to power its endless flight."),
        "spawns": [regi_spawn("ironascent-end", "75-80", 1.0,
                              {"dimensions": ["minecraft:the_end"],
                               "biomes": ["minecraft:end_highlands", "minecraft:end_midlands"]})],
        "how": ["Wild: very rare on the End's outer islands."],
    },
})
LINES["paradox_gen3"] = ["ironeon", "eternalwings", "pristineaqua", "irondeluge", "smolderingcrust", "ironmagma",
                         "ancientrogue", "ironascent"]

# --- Gen 4 paradox legends (#3211-3231, the user's request): Scaled Acuity, Sparkling Verity, Sunken Valor and
# Crescent Dream after @Alex_LR04's art, Burning Verdure and Bristle Horn after sub_arashii's (@MadZygardeCore), Iron
# Abyss after @pokefeast's, Iron Grace after elite.4's, Exiled Shade and Gnashing Night after @ArtWithAlfred's,
# Proto-Dialga and Proto-Palkia after unsigned art (their names kept); the others are unsigned art with our names.
# Mythicals (Manaphy, Darkrai, Shaymin, Arceus) are labelled mythical. Bristle Horn's Sky Forme: Pink Petals in its
# cosmetic slot (aspect sky-forme) give it the form "Sky" with its own model.
G4P_MYTH = {"labels": ["mythical", "paradox"]}
G4P_LAKE_TM = G1P_MEW_TM + G1P_PSY_TM + ["healbell", "uturn", "knockoff", "magiccoat", "recycle", "safeguard"]
G4P_GHOST_TM = ["shadowball", "shadowclaw", "hex", "poltergeist", "phantomforce", "willowisp", "nightshade",
                "spite", "confuseray", "curse", "destinybond", "painsplit", "ominouswind"]
G4P_GRASS_TM = G2P_GRASS_TM + ["synthesis", "leechseed", "worryseed", "grassyterrain"]


SPECIES.update({
    "scaledacuity": {**G1P_ANCIENT,
        "dex": 3211, "name": "Scaled Acuity", "line": "paradox_gen4", "types": ["dragon", "psychic"],
        "stats": stats(85, 85, 120, 105, 120, 75), "ev": evs(defence=2, special_defence=1),
        "height": 7, "weight": 80, "fly": True,
        "moves": [(1, "confusion"), (1, "dragonbreath"), (1, "rest"), (6, "yawn"), (12, "psybeam"),
                  (18, "dragonpulse"), (24, "amnesia"), (30, "extrasensory"), (36, "calmmind"), (42, "psychic"),
                  (48, "flamethrower"), (54, "futuresight"), (60, "memento"), (66, "dracometeor"),
                  (72, "mysticalpower")],
        "tm": g1p_tm(G4P_LAKE_TM, G2P_DRAGON_TM),
        "drops": [("minecraft:gold_nugget", "2-5", None), ("minecraft:amethyst_shard", "1-3", None),
                  ("cobblemon:dragon_scale", None, 8.0), ("cobblemon:twisted_spoon", None, 8.0)],
        "entry": ("A Pokémon resembling Uxie, described in a scholar's notes about a being of coiled scales that slept "
                  "beneath a frozen lake. Its eyes never open, yet it knows everything that happens around it."),
        "spawns": [regi_spawn("scaledacuity-frost", "65-70", 0.8,
                              {"canSeeSky": True, "timeRange": "night",
                               "biomes": ["minecraft:frozen_river", "minecraft:ice_spikes", "minecraft:frozen_peaks"]})],
        "how": ["Wild: very rare at night by frozen rivers, among ice spikes and on frozen peaks."],
    },
    "sparklingverity": {**G1P_ANCIENT,
        "dex": 3212, "name": "Sparkling Verity", "line": "paradox_gen4", "types": ["fairy", "psychic"],
        "stats": stats(85, 95, 95, 115, 95, 105), "ev": evs(special_attack=1, speed=1, attack=1),
        "height": 7, "weight": 70, "fly": True,
        "moves": [(1, "confusion"), (1, "fairywind"), (1, "rest"), (6, "imprison"), (12, "psybeam"),
                  (18, "drainingkiss"), (24, "charm"), (30, "extrasensory"), (36, "dazzlinggleam"), (42, "psychic"),
                  (48, "calmmind"), (54, "moonblast"), (60, "futuresight"), (66, "mysticalpower"),
                  (72, "springtidestorm")],
        "tm": g1p_tm(G4P_LAKE_TM, G1P_FAIRY_TM),
        "drops": [("minecraft:pink_petals", "2-5", None), ("minecraft:amethyst_shard", "1-3", None),
                  ("cobblemon:shiny_stone", None, 4.0), ("cobblemon:twisted_spoon", None, 8.0)],
        "entry": ("A Pokémon resembling Mesprit, described in a traveller's diary about a grinning spirit that danced "
                  "over a lake at dawn. Those it touched could not stop laughing, or weeping, for a whole day."),
        "spawns": [regi_spawn("sparklingverity-river", "65-70", 0.8,
                              {"canSeeSky": True, "timeRange": "day", "biomes": ["#cobblemon:is_river"]})],
        "how": ["Wild: very rare by day along rivers."],
    },
    "sunkenvalor": {**G1P_ANCIENT,
        "dex": 3213, "name": "Sunken Valor", "line": "paradox_gen4", "types": ["ghost", "psychic"],
        "stats": stats(75, 125, 75, 125, 75, 115), "ev": evs(attack=1, special_attack=1, speed=1),
        "height": 10, "weight": 60, "fly": True,
        "moves": [(1, "confusion"), (1, "astonish"), (1, "rest"), (6, "detect"), (12, "psybeam"),
                  (18, "shadowsneak"), (24, "nastyplot"), (30, "extrasensory"), (36, "shadowball"), (42, "psychic"),
                  (48, "poltergeist"), (54, "zenheadbutt"), (60, "futuresight"), (66, "explosion"),
                  (72, "astralbarrage")],
        "tm": g1p_tm(G4P_LAKE_TM, G4P_GHOST_TM),
        "drops": [("minecraft:phantom_membrane", "1-3", None), ("minecraft:amethyst_shard", "1-3", None),
                  ("cobblemon:spell_tag", None, 8.0), ("cobblemon:twisted_spoon", None, 8.0)],
        "entry": ("A Pokémon resembling Azelf, described in a fisher's tale of a drowned spirit that rose from a still "
                  "swamp. It is said to lend its courage to the lost, and to drag the cowardly down."),
        "spawns": [regi_spawn("sunkenvalor-swamp", "65-70", 0.8,
                              {"canSeeSky": True, "timeRange": "night", "biomes": ["#cobblemon:is_swamp"]})],
        "how": ["Wild: very rare at night in swamps."],
    },
    "protodialga": {**G1P_ANCIENT,
        "dex": 3214, "name": "Proto-Dialga", "line": "paradox_gen4", "types": ["rock", "dragon"],
        "stats": stats(100, 120, 130, 140, 110, 90), "ev": evs(special_attack=3), "exp": 340,
        "height": 60, "weight": 7500,
        "moves": [(1, "dragonbreath"), (1, "ancientpower"), (1, "scaryface"), (8, "rockslide"), (16, "metalclaw"),
                  (24, "dragonclaw"), (32, "powergem"), (40, "earthpower"), (48, "stoneedge"), (56, "roaroftime"),
                  (64, "meteorbeam"), (72, "dracometeor")],
        "tm": g1p_tm(G1P_MEW_TM, G2P_DRAGON_TM, G1P_ROCK_TM, G1P_STEEL_TM),
        "drops": [("minecraft:diamond", "0-1", None), ("minecraft:amethyst_shard", "2-5", None),
                  ("cobblemon:hard_stone", None, 10.0), ("cobblemon:dragon_fang", None, 8.0)],
        "entry": ("A Pokémon resembling Dialga, described in an ancient star chart as a dragon of living crystal that "
                  "walked the mountaintops when time was young. The night sky moves within its body."),
        "spawns": [regi_spawn("protodialga-dawn", "70-75", 1.0,
                              {"canSeeSky": True, "timeRange": "dawn", "biomes": ["#cobblemon:is_peak"]})],
        "how": ["Wild: very rare at dawn on mountain peaks."],
    },
    "ironepoch": {**G1P_FUTURE,
        "dex": 3215, "name": "Iron Epoch", "line": "paradox_gen4", "types": ["steel", "electric"],
        "stats": stats(100, 110, 120, 150, 110, 100), "ev": evs(special_attack=3), "exp": 340,
        "height": 58, "weight": 8800,
        "moves": [(1, "metalclaw"), (1, "thundershock"), (1, "chargebeam"), (8, "shockwave"), (16, "flashcannon"),
                  (24, "discharge"), (32, "dragonpulse"), (40, "thunderbolt"), (48, "steelbeam"), (56, "roaroftime"),
                  (64, "electroshot"), (72, "zapcannon")],
        "tm": g1p_tm(G1P_MEW_TM, G2P_DRAGON_TM, G1P_STEEL_TM, G1P_ELECTRIC_TM),
        "drops": [("minecraft:iron_ingot", "2-5", None), ("minecraft:amethyst_shard", "1-3", None),
                  ("cobblemon:metal_coat", None, 10.0), ("cobblemon:magnet", None, 8.0)],
        "entry": ("A Pokémon resembling Dialga, recorded in a report about a machine that ticked like a clock at the "
                  "end of the world. Lightning flies from its dial each time it counts another moment."),
        "spawns": [regi_spawn("ironepoch-end", "70-75", 1.0,
                              {"dimensions": ["minecraft:the_end"], "biomes": ["minecraft:end_barrens"]})],
        "how": ["Wild: very rare in the End's barrens."],
    },
    "protopalkia": {**G1P_ANCIENT,
        "dex": 3216, "name": "Proto-Palkia", "line": "paradox_gen4", "types": ["water", "psychic"],
        "stats": stats(90, 120, 100, 150, 120, 110), "ev": evs(special_attack=3), "exp": 340,
        "height": 48, "weight": 3800,
        "moves": [(1, "watergun"), (1, "ancientpower"), (1, "dragonbreath"), (8, "aquaring"), (16, "psybeam"),
                  (24, "surf"), (32, "extrasensory"), (40, "psychic"), (48, "hydropump"), (56, "spacialrend"),
                  (64, "expandingforce"), (72, "originpulse")],
        "tm": g1p_tm(G1P_MEW_TM, G2P_WATER_TM, G1P_PSY_TM, G2P_DRAGON_TM),
        "drops": [("minecraft:prismarine_crystals", "2-5", None),
                  ("minecraft:amethyst_shard", "1-3", None),
                  ("cobblemon:mystic_water", None, 10.0), ("cobblemon:twisted_spoon", None, 8.0)],
        "entry": ("A Pokémon resembling Palkia, described in an ancient star chart as a giant of rose crystal whose "
                  "wings tore the sky open. Shards of other places drift around it wherever it stands."),
        "spawns": [regi_spawn("protopalkia-dusk", "70-75", 1.0,
                              {"canSeeSky": True, "timeRange": "dusk", "biomes": ["#cobblemon:is_peak"]})],
        "how": ["Wild: very rare at dusk on mountain peaks."],
    },
    "ironexpanse": {**G1P_FUTURE,
        "dex": 3217, "name": "Iron Expanse", "line": "paradox_gen4", "types": ["water", "steel"],
        "stats": stats(90, 130, 110, 140, 100, 120), "ev": evs(attack=1, special_attack=2), "exp": 340,
        "height": 46, "weight": 3600,
        "moves": [(1, "watergun"), (1, "metalclaw"), (1, "dragonbreath"), (8, "aquajet"), (16, "flashcannon"),
                  (24, "aquatail"), (32, "ironhead"), (40, "liquidation"), (48, "dragonclaw"), (56, "spacialrend"),
                  (64, "steelbeam"), (72, "wavecrash")],
        "tm": g1p_tm(G1P_MEW_TM, G2P_WATER_TM, G1P_STEEL_TM, G2P_DRAGON_TM),
        "drops": [("minecraft:iron_ingot", "2-5", None), ("minecraft:ender_pearl", "1-2", None),
                  ("cobblemon:mystic_water", None, 10.0), ("cobblemon:metal_coat", None, 8.0)],
        "entry": ("A Pokémon resembling Palkia, recorded in a report about a machine that folded space around itself. "
                  "The halo above it is a window onto a sky no one has ever seen."),
        "spawns": [regi_spawn("ironexpanse-end", "70-75", 1.0,
                              {"dimensions": ["minecraft:the_end"], "biomes": ["minecraft:small_end_islands"]})],
        "how": ["Wild: very rare on the End's small islands."],
    },
    "exiledshade": {**G1P_ANCIENT,
        "dex": 3218, "name": "Exiled Shade", "line": "paradox_gen4", "types": ["ghost", "rock"],
        "stats": stats(150, 110, 130, 90, 120, 90), "ev": evs(hp=3), "exp": 340,
        "height": 50, "weight": 9000, "walk": 0.25,
        "moves": [(1, "shadowsneak"), (1, "ancientpower"), (1, "scaryface"), (8, "rocktomb"), (16, "hex"),
                  (24, "rockslide"), (32, "shadowclaw"), (40, "stealthrock"), (48, "shadowforce"), (56, "stoneedge"),
                  (64, "headsmash"), (72, "poltergeist")],
        "tm": g1p_tm(G2P_BEAST_TM, G4P_GHOST_TM, G1P_ROCK_TM),
        "drops": [("minecraft:sculk", "2-5", None), ("minecraft:gold_nugget", "2-5", None),
                  ("cobblemon:spell_tag", None, 10.0), ("cobblemon:hard_stone", None, 8.0)],
        "entry": ("A Pokémon resembling Giratina, described in an explorer's journal about a beast that crawled in the "
                  "deepest caves under a mound of living shadow. Light dies wherever it passes."),
        "spawns": [regi_spawn("exiledshade-dark", "70-75", 1.0, {"biomes": ["#cobblemon:is_deep_dark"]})],
        "how": ["Wild: very rare in the deep dark."],
    },
    "ironrenegade": {**G1P_FUTURE,
        "dex": 3219, "name": "Iron Renegade", "line": "paradox_gen4", "types": ["ghost", "steel"],
        "stats": stats(140, 120, 120, 120, 100, 90), "ev": evs(hp=3), "exp": 340,
        "height": 52, "weight": 8200, "walk": 0.25,
        "moves": [(1, "shadowsneak"), (1, "metalclaw"), (1, "scaryface"), (8, "hex"), (16, "ironhead"),
                  (24, "shadowclaw"), (32, "flashcannon"), (40, "shadowball"), (48, "shadowforce"), (56, "heavyslam"),
                  (64, "steelbeam"), (72, "steelroller")],
        "tm": g1p_tm(G1P_MEW_TM, G4P_GHOST_TM, G1P_STEEL_TM, G2P_DRAGON_TM),
        "drops": [("minecraft:iron_ingot", "2-5", None), ("minecraft:glowstone_dust", "2-4", None),
                  ("cobblemon:spell_tag", None, 10.0), ("cobblemon:metal_coat", None, 8.0)],
        "entry": ("A Pokémon resembling Giratina, recorded in a report about a machine that broke out of a dimension "
                  "where it had been sealed away. Wild energy bursts from its back when it is angered."),
        "spawns": [regi_spawn("ironrenegade-nether", "70-75", 1.0,
                              {"dimensions": ["minecraft:the_nether"], "biomes": ["minecraft:warped_forest"]})],
        "how": ["Wild: very rare in the Nether's warped forests."],
    },
    "burningverdure": {**G1P_ANCIENT,
        "dex": 3220, "name": "Burning Verdure", "line": "paradox_gen4", "types": ["fire", "grass"],
        "stats": stats(100, 100, 110, 130, 110, 60), "ev": evs(special_attack=3), "exp": 300,
        "height": 20, "weight": 4800, "walk": 0.25,
        "moves": [(1, "ember"), (1, "leafage"), (1, "ancientpower"), (8, "flamecharge"), (16, "razorleaf"),
                  (24, "lavaplume"), (32, "gigadrain"), (40, "flamethrower"), (48, "woodhammer"), (56, "magmastorm"),
                  (64, "solarbeam"), (72, "eruption")],
        "tm": g1p_tm(G2P_BEAST_TM, G1P_FIRE_TM, G4P_GRASS_TM, G2P_GROUND_TM),
        "drops": [("minecraft:charcoal", "2-5", None), ("minecraft:moss_block", "1-3", None),
                  ("cobblemon:charcoal_stick", None, 10.0), ("cobblemon:miracle_seed", None, 8.0)],
        "entry": ("A Pokémon resembling Heatran, described in an old forester's book about a burning beast whose legs "
                  "were the stumps of a forest it had set alight. Moss and saplings regrow on its back."),
        "spawns": [regi_spawn("burningverdure-scrub", "65-70", 1.0,
                              {"canSeeSky": True, "biomes": ["minecraft:wooded_badlands", "minecraft:windswept_savanna"]})],
        "how": ["Wild: very rare in wooded badlands and windswept savannas."],
    },
    "ironforge": {**G1P_FUTURE,
        "dex": 3221, "name": "Iron Forge", "line": "paradox_gen4", "types": ["fire", "dark"],
        "stats": stats(90, 130, 110, 120, 90, 70), "ev": evs(attack=2, special_attack=1), "exp": 300,
        "height": 20, "weight": 5600, "walk": 0.25,
        "moves": [(1, "ember"), (1, "bite"), (1, "metalclaw"), (8, "flamecharge"), (16, "crunch"), (24, "firefang"),
                  (32, "ironhead"), (40, "flamethrower"), (48, "darkpulse"), (56, "magmastorm"), (64, "heatcrash"),
                  (72, "eruption")],
        "tm": g1p_tm(G2P_BEAST_TM, G1P_FIRE_TM, G1P_DARK_TM, G1P_STEEL_TM),
        "drops": [("minecraft:iron_ingot", "2-5", None), ("minecraft:magma_cream", "1-3", None),
                  ("cobblemon:charcoal_stick", None, 10.0), ("cobblemon:black_glasses", None, 8.0)],
        "entry": ("A Pokémon resembling Heatran, recorded in a report about a furnace that walked out of a valley of "
                  "souls. Its magma never cools, and its visor glows brighter the longer it fights."),
        "spawns": [regi_spawn("ironforge-souls", "65-70", 1.0,
                              {"dimensions": ["minecraft:the_nether"], "biomes": ["minecraft:soul_sand_valley"]})],
        "how": ["Wild: very rare in the Nether's soul sand valleys."],
    },
    "crescentdream": {**G1P_ANCIENT,
        "dex": 3222, "name": "Crescent Dream", "line": "paradox_gen4", "types": ["psychic", "fairy"],
        "stats": stats(100, 80, 110, 100, 120, 80), "ev": evs(special_defence=3), "exp": 300,
        "height": 28, "weight": 900, "fly": True,
        "moves": [(1, "confusion"), (1, "fairywind"), (1, "gust"), (6, "moonlight"), (12, "psybeam"),
                  (18, "airslash"), (24, "drainingkiss"), (30, "aurorabeam"), (36, "psychocut"), (42, "moonblast"),
                  (48, "psychic"), (54, "lunarblessing"), (60, "hurricane"), (66, "lunardance"), (72, "lightofruin")],
        "tm": g1p_tm(G1P_MEW_TM, G1P_BIRD_TM, G1P_FAIRY_TM, G1P_PSY_TM),
        "drops": [("minecraft:feather", "2-5", None), ("minecraft:glowstone_dust", "1-3", None),
                  ("cobblemon:moon_stone", None, 4.0), ("cobblemon:sharp_beak", None, 8.0)],
        "entry": ("A Pokémon resembling Cresselia, described in a cave painting of a great winged reptile that soared "
                  "under the crescent moon. Sleepers it flew over were said to dream of flight."),
        "spawns": [regi_spawn("crescentdream-night", "65-70", 1.0,
                              {"canSeeSky": True, "timeRange": "night",
                               "biomes": ["minecraft:cherry_grove", "minecraft:grove"]})],
        "how": ["Wild: very rare at night in cherry groves and groves."],
    },
    "ironcrescent": {**G1P_FUTURE,
        "dex": 3223, "name": "Iron Crescent", "line": "paradox_gen4", "types": ["psychic", "steel"],
        "stats": stats(110, 70, 130, 90, 130, 60), "ev": evs(defence=1, special_defence=2), "exp": 300,
        "height": 26, "weight": 1000, "fly": True,
        "moves": [(1, "confusion"), (1, "metalsound"), (1, "mirrorshot"), (6, "moonlight"), (12, "psybeam"),
                  (18, "flashcannon"), (24, "psychoshift"), (30, "aurorabeam"), (36, "irondefense"), (42, "psychic"),
                  (48, "steelbeam"), (54, "lunarblessing"), (60, "futuresight"), (66, "lunardance"),
                  (72, "psychoboost")],
        "tm": g1p_tm(G1P_MEW_TM, G1P_PSY_TM, G1P_STEEL_TM, G1P_FAIRY_TM),
        "drops": [("minecraft:iron_ingot", "2-5", None), ("minecraft:amethyst_shard", "1-3", None),
                  ("cobblemon:moon_stone", None, 4.0), ("cobblemon:metal_coat", None, 8.0)],
        "entry": ("A Pokémon resembling Cresselia, recorded in a report about a satellite that circled a snowy summit "
                  "at midnight. Its orbiting rings hum a tune that brings peaceful sleep."),
        "spawns": [regi_spawn("ironcrescent-midnight", "65-70", 1.0,
                              {"canSeeSky": True, "timeRange": "midnight",
                               "biomes": ["minecraft:snowy_slopes", "minecraft:jagged_peaks"]})],
        "how": ["Wild: very rare at midnight on snowy slopes and jagged peaks."],
    },
    "gleamingtide": {**G1P_ANCIENT, **G4P_MYTH,
        "dex": 3224, "name": "Gleaming Tide", "line": "paradox_gen4", "types": ["water", "rock"],
        "stats": stats(100, 100, 110, 100, 100, 100), "ev": evs(hp=3), "exp": 300,
        "height": 6, "weight": 40, "aquatic": True,
        "moves": [(1, "watergun"), (1, "tailglow"), (1, "ancientpower"), (9, "bubblebeam"), (16, "acidarmor"),
                  (24, "waterpulse"), (32, "rockslide"), (40, "heartswap"), (48, "powergem"), (56, "surf"),
                  (64, "stoneedge"), (72, "meteorbeam")],
        "tm": g1p_tm(G1P_MEW_TM, G2P_WATER_TM, G1P_ROCK_TM),
        "drops": [("minecraft:prismarine_shard", "2-5", None), ("minecraft:nautilus_shell", "0-1", None),
                  ("cobblemon:mystic_water", None, 10.0), ("cobblemon:hard_stone", None, 8.0)],
        "entry": ("A Pokémon resembling Manaphy, described in a mariner's legend of a sea spirit with fins of coloured "
                  "glass that guided ships home through the reefs. Its antennae glow with a warm pink light."),
        "spawns": [spawn("gleamingtide-reef", "ultra-rare", "60-65", 1.0,
                         {"canSeeSky": True, "timeRange": "day", "biomes": ["minecraft:warm_ocean"]},
                         position="surface")],
        "how": ["Wild: very rare by day in warm oceans."],
    },
    "ironabyss": {**G1P_FUTURE, **G4P_MYTH,
        "dex": 3225, "name": "Iron Abyss", "line": "paradox_gen4", "types": ["fairy", "water"],
        "stats": stats(100, 80, 100, 120, 110, 100), "ev": evs(special_attack=3), "exp": 300,
        "height": 6, "weight": 30, "aquatic": True,
        "moves": [(1, "watergun"), (1, "tailglow"), (1, "charm"), (9, "bubblebeam"), (16, "drainingkiss"),
                  (24, "waterpulse"), (32, "heartswap"), (40, "dazzlinggleam"), (48, "moonblast"), (56, "surf"),
                  (64, "hydropump"), (72, "springtidestorm")],
        "tm": g1p_tm(G1P_MEW_TM, G2P_WATER_TM, G1P_FAIRY_TM),
        "drops": [("minecraft:prismarine_crystals", "2-5", None), ("minecraft:slime_ball", "1-3", None),
                  ("cobblemon:mystic_water", None, 10.0), ("cobblemon:shiny_stone", None, 4.0)],
        "entry": ("A Pokémon resembling Manaphy, recorded in a report about a jelly-like probe that drifted up from the "
                  "deepest trench. Anyone it meets feels as though they have known it all their life."),
        "spawns": [spawn("ironabyss-deep", "ultra-rare", "60-65", 1.0,
                         {"canSeeSky": True, "timeRange": "day", "biomes": ["#cobblemon:is_deep_ocean"]},
                         position="surface")],
        "how": ["Wild: very rare by day in deep oceans."],
    },
    "gnashingnight": {**G1P_ANCIENT, **G4P_MYTH,
        "dex": 3226, "name": "Gnashing Night", "line": "paradox_gen4", "types": ["dark", "dragon"],
        "stats": stats(80, 135, 90, 120, 80, 105), "ev": evs(attack=2, speed=1), "exp": 300,
        "height": 28, "weight": 1200,
        "moves": [(1, "bite"), (1, "dragonbreath"), (1, "scaryface"), (8, "nightshade"), (16, "crunch"),
                  (24, "dragonclaw"), (32, "darkvoid"), (40, "darkpulse"), (48, "dragonrush"), (56, "nightdaze"),
                  (64, "outrage"), (72, "wickedblow")],
        "tm": g1p_tm(G2P_BEAST_TM, G1P_DARK_TM, G2P_DRAGON_TM, G4P_GHOST_TM),
        "drops": [("minecraft:ink_sac", "2-5", None), ("minecraft:bone", "2-4", None),
                  ("cobblemon:black_glasses", None, 10.0), ("cobblemon:dragon_fang", None, 8.0)],
        "entry": ("A Pokémon resembling Darkrai, described in a village elder's warning about a beast of shadow that "
                  "prowled the forest on moonless nights. Its jaws were said to swallow dreams whole."),
        "spawns": [regi_spawn("gnashingnight-forest", "60-65", 1.0,
                              {"canSeeSky": True, "timeRange": "night", "biomes": ["minecraft:dark_forest"]})],
        "how": ["Wild: very rare at night in dark forests."],
    },
    "ironnightmare": {**G1P_FUTURE, **G4P_MYTH,
        "dex": 3227, "name": "Iron Nightmare", "line": "paradox_gen4", "types": ["dark", "electric"],
        "stats": stats(70, 100, 90, 140, 90, 120), "ev": evs(special_attack=2, speed=1), "exp": 300,
        "height": 25, "weight": 1100, "fly": True,
        "moves": [(1, "thundershock"), (1, "quickattack"), (1, "disable"), (8, "shockwave"), (16, "suckerpunch"),
                  (24, "discharge"), (32, "darkvoid"), (40, "darkpulse"), (48, "thunderbolt"), (56, "nastyplot"),
                  (64, "thunder"), (72, "risingvoltage")],
        "tm": g1p_tm(G1P_MEW_TM, G1P_DARK_TM, G1P_ELECTRIC_TM),
        "drops": [("minecraft:redstone", "2-5", None), ("minecraft:ink_sac", "1-3", None),
                  ("cobblemon:black_glasses", None, 10.0), ("cobblemon:magnet", None, 8.0)],
        "entry": ("A Pokémon resembling Darkrai, recorded in a report about a machine that appeared in a thunderstorm "
                  "and left every sleeper nearby dreaming of static. Lightning arcs between its claws."),
        "spawns": [regi_spawn("ironnightmare-storm", "60-65", 1.0,
                              {"canSeeSky": True, "isThundering": True,
                               "biomes": ["minecraft:dark_forest", "minecraft:old_growth_pine_taiga"]})],
        "how": ["Wild: very rare in dark forests and old-growth pine taigas during thunderstorms."],
    },
    "bristlehorn": {**G1P_ANCIENT, **G4P_MYTH,
        "dex": 3228, "name": "Bristle Horn", "line": "paradox_gen4", "types": ["rock"],
        "stats": stats(100, 110, 120, 80, 100, 100), "ev": evs(defence=3), "exp": 300,
        "height": 4, "weight": 80,
        "forms": [{"name": "Sky", "aspects": ["sky-forme"], "primaryType": "rock", "secondaryType": "flying",
                   "battleOnly": False, "evolutions": [], "baseStats": stats(100, 120, 80, 100, 80, 130),
                   "height": 6, "weight": 60, "labels": ["cobbleeffort", "custom", "mythical", "paradox"]}],
        "form_models": [("sky-forme", "bristlehorn_sky")],
        "data_files": {"cobbleeffort/cosmetic_items/bristlehorn.json":
                       {"pokemon": ["cobbleeffort:bristlehorn"],
                        "cosmeticItems": [{"consumedItem": "minecraft:pink_petals", "aspects": ["sky-forme"]}]}},
        "moves": [(1, "tackle"), (1, "growth"), (1, "ancientpower"), (10, "rockthrow"), (19, "magicalleaf"),
                  (28, "rockslide"), (37, "synthesis"), (46, "headsmash"), (55, "stoneedge"), (64, "rockwrecker"),
                  (72, "seedflare")],
        "tm": g1p_tm(G2P_BEAST_TM, G1P_ROCK_TM, G4P_GRASS_TM, G1P_BIRD_TM),
        "drops": [("minecraft:flint", "2-5", None), ("minecraft:pink_petals", "1-3", None),
                  ("cobblemon:hard_stone", None, 10.0), ("cobblemon:miracle_seed", None, 8.0)],
        "entry": ("A Pokémon resembling Shaymin, described in a herbalist's notes about a little horned creature whose "
                  "bristles turned flowers to stone. Given a sprig of petals, it rose into the sky."),
        "spawns": [regi_spawn("bristlehorn-hills", "60-65", 1.0,
                              {"canSeeSky": True, "timeRange": "day",
                               "biomes": ["#cobblemon:is_hills", "minecraft:meadow"]})],
        "how": ["Wild: very rare by day in hills and meadows.",
                "Sky Forme: put Pink Petals in its cosmetic slot (Rock/Flying, faster; take them out to return)."],
    },
    "irongrace": {**G1P_FUTURE, **G4P_MYTH,
        "dex": 3229, "name": "Iron Grace", "line": "paradox_gen4", "types": ["grass", "fairy"],
        "stats": stats(100, 80, 110, 120, 110, 90), "ev": evs(special_attack=3), "exp": 300,
        "height": 5, "weight": 120,
        "moves": [(1, "growth"), (1, "leafage"), (1, "charm"), (10, "magicalleaf"), (19, "drainingkiss"),
                  (28, "synthesis"), (37, "energyball"), (46, "dazzlinggleam"), (55, "aromatherapy"),
                  (64, "seedflare"), (72, "leafstorm")],
        "tm": g1p_tm(G1P_MEW_TM, G4P_GRASS_TM, G1P_FAIRY_TM),
        "drops": [("minecraft:moss_block", "1-3", None), ("minecraft:glass", "1-3", None),
                  ("cobblemon:miracle_seed", None, 10.0), ("cobblemon:shiny_stone", None, 4.0)],
        "entry": ("A Pokémon resembling Shaymin, recorded in a report about a sealed garden that walked out of a "
                  "flower field at night. Inside its dome, the air is always that of a spring morning."),
        "spawns": [regi_spawn("irongrace-flowers", "60-65", 1.0,
                              {"canSeeSky": True, "timeRange": "night", "biomes": ["minecraft:flower_forest"]})],
        "how": ["Wild: very rare at night in flower forests."],
    },
    "hallowedwings": {**G1P_ANCIENT, **G4P_MYTH,
        "dex": 3230, "name": "Hallowed Wings", "line": "paradox_gen4", "types": ["normal", "flying"],
        "stats": stats(120, 125, 110, 115, 110, 140), "ev": evs(hp=3), "exp": 360,
        "height": 36, "weight": 3800, "fly": True,
        "moves": [(1, "gust"), (1, "seismictoss"), (1, "cosmicpower"), (10, "aerialace"), (20, "extremespeed"),
                  (30, "airslash"), (40, "recover"), (50, "judgment"), (60, "bravebird"), (70, "hurricane"),
                  (72, "skyattack")],
        "tm": g1p_tm(G1P_MEW_TM, G1P_BIRD_TM, G2P_BEAST_TM),
        "drops": [("minecraft:feather", "3-6", None), ("minecraft:gold_ingot", "1-2", None),
                  ("cobblemon:sharp_beak", None, 10.0), ("cobblemon:silk_scarf", None, 8.0)],
        "entry": ("A Pokémon resembling Arceus, described in the oldest of myths as the first being to take wing over "
                  "the newborn world. Its golden wheel shines like the sun at noon."),
        "spawns": [regi_spawn("hallowedwings-noon", "75-80", 1.0,
                              {"canSeeSky": True, "timeRange": "noon", "minY": 140, "biomes": ["#cobblemon:is_peak"]})],
        "how": ["Wild: very rare at noon high on mountain peaks (above y 140)."],
    },
    "irondeity": {**G1P_FUTURE, **G4P_MYTH,
        "dex": 3231, "name": "Iron Deity", "line": "paradox_gen4", "types": ["normal", "steel"],
        "stats": stats(120, 120, 130, 120, 130, 100), "ev": evs(hp=3), "exp": 360,
        "height": 46, "weight": 4200,
        "moves": [(1, "metalclaw"), (1, "seismictoss"), (1, "cosmicpower"), (10, "ironhead"), (20, "extremespeed"),
                  (30, "flashcannon"), (40, "recover"), (50, "judgment"), (60, "steelbeam"), (70, "hyperbeam"),
                  (72, "gigatonhammer")],
        "tm": g1p_tm(G1P_MEW_TM, G1P_STEEL_TM, G2P_DRAGON_TM, G1P_PSY_TM),
        "drops": [("minecraft:iron_ingot", "3-6", None), ("minecraft:gold_ingot", "1-2", None),
                  ("cobblemon:metal_coat", None, 10.0), ("cobblemon:silk_scarf", None, 8.0)],
        "entry": ("A Pokémon resembling Arceus, recorded in a report about a machine that stood at the heart of the End "
                  "and claimed to have built the world. Its halo turns slowly, keeping the cosmos in order."),
        "spawns": [regi_spawn("irondeity-end", "75-80", 1.0,
                              {"dimensions": ["minecraft:the_end"], "biomes": ["minecraft:the_end"]})],
        "how": ["Wild: very rare on the End's main island."],
    },
})
LINES["paradox_gen4"] = ["scaledacuity", "sparklingverity", "sunkenvalor", "protodialga", "ironepoch", "protopalkia",
                         "ironexpanse", "exiledshade", "ironrenegade", "burningverdure", "ironforge", "crescentdream",
                         "ironcrescent", "gleamingtide", "ironabyss", "gnashingnight", "ironnightmare", "bristlehorn",
                         "irongrace", "hallowedwings", "irondeity"]

# --- Gen 5 paradox legends (#3232-3248, the user's request): Typhortra after @artworks218_'s art, Unstoppable Storm
# and Eternal Overheating after @amalryart's (Brasto region), Iron Engine after @Je_Fakemon_San's, False Deity and
# Iron Utopia after @goldmills_'s commissions, Iron Idol after Void Arkana's, Iron Pilot after @gooompy's, Iron Boom
# after the "Unovan paradoxes" art, Whole Kyurem and Lagging Luck (names kept); the red Victini after
# @poketrainervb's art, and the others after unsigned art, have our names. Whole Kyurem has its art's own ability,
# Sheer Frost. Hewing Horn is revived from the Axe Fossil (fossils.py, spire stumps). Iron Pilot's Drives are its
# cosmetic slot: a Blaze Rod, Prismarine Shard or Blue Ice give it a Steel/Fire, Steel/Water or Steel/Ice form.
G5P_KYUREM_TM = G2P_DRAGON_TM + G1P_ICE_TM + ["earthpower", "rockslide", "roar", "scaryface", "irontail"]


SPECIES.update({
    "laggingluck": {**G1P_ANCIENT, **G4P_MYTH,
        "dex": 3232, "name": "Lagging Luck", "line": "paradox_gen5", "types": ["psychic", "poison"],
        "stats": stats(100, 90, 100, 120, 100, 90), "ev": evs(special_attack=3), "exp": 300,
        "height": 6, "weight": 50,
        "moves": [(1, "confusion"), (1, "poisonsting"), (1, "taunt"), (7, "swagger"), (14, "psybeam"),
                  (21, "venoshock"), (28, "zenheadbutt"), (35, "toxic"), (42, "psychic"), (49, "sludgebomb"),
                  (56, "nastyplot"), (63, "gunkshot"), (70, "lastresort")],
        "tm": g1p_tm(G1P_MEW_TM, G1P_PSY_TM, G1P_DARK_TM),
        "drops": [("minecraft:spider_eye", "1-3", None), ("minecraft:fermented_spider_eye", "0-1", None),
                  ("cobblemon:twisted_spoon", None, 8.0), ("cobblemon:black_glasses", None, 6.0)],
        "entry": ("A Pokémon resembling Victini, described in an old book of superstitions as a sulking imp that brought "
                  "losing streaks to anyone who annoyed it. It can't be bothered to grant anyone victory."),
        "spawns": [regi_spawn("laggingluck-mangrove", "55-60", 1.0,
                              {"canSeeSky": True, "timeRange": "night", "biomes": ["minecraft:mangrove_swamp"]})],
        "how": ["Wild: very rare at night in mangrove swamps."],
    },
    "irontriumph": {**G1P_FUTURE, **G4P_MYTH,
        "dex": 3233, "name": "Iron Triumph", "line": "paradox_gen5", "types": ["fire", "steel"],
        "stats": stats(90, 120, 100, 100, 90, 100), "ev": evs(attack=3), "exp": 300,
        "height": 9, "weight": 120, "fly": True,
        "moves": [(1, "ember"), (1, "metalclaw"), (1, "quickattack"), (7, "flamecharge"), (14, "ironhead"),
                  (21, "flamewheel"), (28, "firepunch"), (35, "sacredsword"), (42, "heatcrash"), (49, "flareblitz"),
                  (56, "uturn"), (63, "meteormash"), (70, "vcreate")],
        "tm": g1p_tm(G1P_MEW_TM, G1P_FIRE_TM, G1P_STEEL_TM),
        "drops": [("minecraft:iron_ingot", "1-3", None), ("minecraft:blaze_powder", "1-3", None),
                  ("cobblemon:charcoal_stick", None, 8.0), ("cobblemon:metal_coat", None, 6.0)],
        "entry": ("A Pokémon resembling Victini, recorded in a report about a machine that streaked across the Nether "
                  "on legs of flame. Whoever it fights beside is said never to lose."),
        "spawns": [regi_spawn("irontriumph-deltas", "55-60", 1.0,
                              {"dimensions": ["minecraft:the_nether"], "biomes": ["minecraft:basalt_deltas"]})],
        "how": ["Wild: very rare in the Nether's basalt deltas."],
    },
    "gallopinggale": {**G1P_ANCIENT,
        "dex": 3234, "name": "Galloping Gale", "line": "paradox_gen5", "types": ["flying", "ghost"],
        "stats": stats(80, 100, 80, 125, 90, 105), "ev": evs(special_attack=3), "exp": 290,
        "height": 22, "weight": 900, "fly": True,
        "moves": [(1, "gust"), (1, "astonish"), (1, "leer"), (10, "hex"), (20, "airslash"), (30, "shadowball"),
                  (40, "hurricane"), (50, "tailwind"), (60, "bleakwindstorm"), (70, "phantomforce")],
        "tm": g1p_tm(G1P_BIRD_TM, G2P_BEAST_TM, G4P_GHOST_TM),
        "drops": [("minecraft:feather", "2-4", None), ("minecraft:phantom_membrane", "1-2", None),
                  ("cobblemon:sharp_beak", None, 8.0), ("cobblemon:spell_tag", None, 6.0)],
        "entry": ("A Pokémon resembling Tornadus, described in herders' tales as a ghostly horse of storm cloud that "
                  "galloped across the hills ahead of every gale."),
        "spawns": [regi_spawn("gallopinggale-rain", "65-70", 1.0,
                              {"canSeeSky": True, "isRaining": True,
                               "biomes": ["minecraft:windswept_hills", "minecraft:windswept_gravelly_hills"]})],
        "how": ["Wild: very rare in windswept hills while it rains."],
    },
    "typhortra": {**G1P_ANCIENT,
        "dex": 3235, "name": "Typhortra", "line": "paradox_gen5", "types": ["dragon", "poison"],
        "stats": stats(85, 120, 80, 115, 80, 100), "ev": evs(attack=2, special_attack=1), "exp": 290,
        "height": 30, "weight": 1600,
        "moves": [(1, "dragonbreath"), (1, "poisonfang"), (1, "thundershock"), (10, "venoshock"), (20, "dragonclaw"),
                  (30, "sludgebomb"), (40, "dragonpulse"), (50, "thunder"), (60, "wildboltstorm"),
                  (70, "dracometeor")],
        "tm": g1p_tm(G2P_BEAST_TM, G2P_DRAGON_TM, G1P_ELECTRIC_TM, ["sludgebomb", "sludgewave", "toxic", "poisonjab",
                                                                     "gunkshot", "venoshock", "acidspray"]),
        "drops": [("minecraft:spider_eye", "1-3", None), ("minecraft:amethyst_shard", "1-3", None),
                  ("cobblemon:dragon_fang", None, 8.0), ("cobblemon:magnet", None, 6.0)],
        "entry": ("A Pokémon resembling Thundurus, described in an ancient chronicle as a dragon that crawled under a "
                  "poisonous thundercloud. Its storms left whole valleys withered."),
        "spawns": [regi_spawn("typhortra-storm", "65-70", 1.0,
                              {"canSeeSky": True, "isThundering": True, "biomes": ["#cobblemon:is_savanna"]})],
        "how": ["Wild: very rare in savannas during thunderstorms."],
    },
    "eternaloverheating": {**G1P_ANCIENT,
        "dex": 3236, "name": "Eternal Overheating", "line": "paradox_gen5", "types": ["fire", "flying"],
        "stats": stats(100, 120, 100, 150, 120, 90), "ev": evs(special_attack=3), "exp": 340,
        "height": 34, "weight": 3300, "fly": True,
        "moves": [(1, "ember"), (1, "dragonbreath"), (1, "gust"), (8, "flamecharge"), (16, "airslash"),
                  (24, "flamethrower"), (32, "hurricane"), (40, "heatwave"), (48, "blueflare"), (56, "fusionflare"),
                  (64, "overheat"), (72, "skyattack")],
        "tm": g1p_tm(G1P_MEW_TM, G1P_BIRD_TM, G1P_FIRE_TM, G2P_DRAGON_TM),
        "drops": [("minecraft:feather", "3-6", None), ("minecraft:blaze_powder", "1-3", None),
                  ("cobblemon:charcoal_stick", None, 10.0), ("cobblemon:sharp_beak", None, 8.0)],
        "entry": ("A Pokémon resembling Reshiram, described in a desert people's legend as a feathered dragon whose "
                  "wings burned for ever without being consumed."),
        "spawns": [regi_spawn("eternaloverheating-noon", "70-75", 1.0,
                              {"canSeeSky": True, "timeRange": "noon", "biomes": ["#cobblemon:is_desert"]})],
        "how": ["Wild: very rare at noon in deserts."],
    },
    "ironengine": {**G1P_FUTURE,
        "dex": 3237, "name": "Iron Engine", "line": "paradox_gen5", "types": ["fire", "fairy"],
        "stats": stats(100, 110, 100, 150, 110, 110), "ev": evs(special_attack=3), "exp": 340,
        "height": 32, "weight": 3600, "fly": True,
        "moves": [(1, "ember"), (1, "fairywind"), (1, "metalclaw"), (8, "flamecharge"), (16, "dazzlinggleam"),
                  (24, "flamethrower"), (32, "moonblast"), (40, "fusionflare"), (48, "blueflare"), (56, "overheat"),
                  (64, "fleurcannon"), (72, "burnup")],
        "tm": g1p_tm(G1P_MEW_TM, G1P_FIRE_TM, G1P_FAIRY_TM, G2P_DRAGON_TM),
        "drops": [("minecraft:iron_ingot", "2-5", None), ("minecraft:blaze_powder", "1-3", None),
                  ("cobblemon:charcoal_stick", None, 10.0), ("cobblemon:shiny_stone", None, 4.0)],
        "entry": ("A Pokémon resembling Reshiram, recorded in a report about a machine whose turbine tail roared "
                  "over a volcano. The fire it breathes is said to purify whatever it touches."),
        "spawns": [regi_spawn("ironengine-volcano", "70-75", 1.0, {"biomes": ["#cobblemon:is_volcanic"]})],
        "how": ["Wild: very rare in volcanic biomes."],
    },
    "unstoppablestorm": {**G1P_ANCIENT,
        "dex": 3238, "name": "Unstoppable Storm", "line": "paradox_gen5", "types": ["electric", "flying"],
        "stats": stats(100, 150, 120, 100, 100, 110), "ev": evs(attack=3), "exp": 340,
        "height": 32, "weight": 3500, "fly": True,
        "moves": [(1, "thundershock"), (1, "dragonbreath"), (1, "gust"), (8, "spark"), (16, "airslash"),
                  (24, "wildcharge"), (32, "dragonclaw"), (40, "fusionbolt"), (48, "boltstrike"), (56, "bravebird"),
                  (64, "thunder"), (72, "hurricane")],
        "tm": g1p_tm(G1P_MEW_TM, G1P_BIRD_TM, G1P_ELECTRIC_TM, G2P_DRAGON_TM),
        "drops": [("minecraft:feather", "2-4", None), ("minecraft:copper_ingot", "2-4", None),
                  ("cobblemon:magnet", None, 10.0), ("cobblemon:sharp_beak", None, 8.0)],
        "entry": ("A Pokémon resembling Zekrom, described in a mountain shrine's records as a dragon of thunderclouds "
                  "that no wall, army or wind could ever stop."),
        "spawns": [regi_spawn("unstoppablestorm-peaks", "70-75", 1.0,
                              {"canSeeSky": True, "isThundering": True, "biomes": ["#cobblemon:is_mountain"]})],
        "how": ["Wild: very rare on mountains during thunderstorms."],
    },
    "ironboom": {**G1P_FUTURE,
        "dex": 3239, "name": "Iron Boom", "line": "paradox_gen5", "types": ["electric", "dark"],
        "stats": stats(110, 150, 120, 100, 100, 100), "ev": evs(attack=3), "exp": 340,
        "height": 30, "weight": 4100,
        "moves": [(1, "thundershock"), (1, "bite"), (1, "metalclaw"), (8, "spark"), (16, "crunch"),
                  (24, "wildcharge"), (32, "nightslash"), (40, "fusionbolt"), (48, "boltstrike"), (56, "knockoff"),
                  (64, "thunder"), (72, "wickedblow")],
        "tm": g1p_tm(G1P_MEW_TM, G1P_ELECTRIC_TM, G1P_DARK_TM, G2P_DRAGON_TM),
        "drops": [("minecraft:copper_ingot", "2-5", None), ("minecraft:redstone", "2-4", None),
                  ("cobblemon:magnet", None, 10.0), ("cobblemon:black_glasses", None, 8.0)],
        "entry": ("A Pokémon resembling Zekrom, recorded in a report about a machine whose drum turbines spun up a "
                  "storm over the badlands. Each step it takes thunders like a cannon."),
        "spawns": [regi_spawn("ironboom-storm", "70-75", 1.0,
                              {"canSeeSky": True, "isThundering": True, "biomes": ["#cobblemon:is_badlands"]})],
        "how": ["Wild: very rare in badlands during thunderstorms."],
    },
    "soaringbounty": {**G1P_ANCIENT,
        "dex": 3240, "name": "Soaring Bounty", "line": "paradox_gen5", "types": ["flying", "dragon"],
        "stats": stats(89, 125, 90, 115, 80, 101), "ev": evs(attack=3), "exp": 300,
        "height": 22, "weight": 900, "fly": True,
        "moves": [(1, "gust"), (1, "mudshot"), (1, "dragonbreath"), (10, "aerialace"), (20, "dragonclaw"),
                  (30, "airslash"), (40, "earthpower"), (50, "dragonrush"), (60, "sandsearstorm"),
                  (70, "bravebird")],
        "tm": g1p_tm(G1P_BIRD_TM, G2P_DRAGON_TM, G2P_GROUND_TM, G1P_FIGHT_TM),
        "drops": [("minecraft:feather", "2-4", None), ("minecraft:wheat", "2-5", None),
                  ("cobblemon:sharp_beak", None, 8.0), ("cobblemon:dragon_fang", None, 6.0)],
        "entry": ("A Pokémon resembling Landorus, described in farmers' songs as a winged giant that soared over the "
                  "peaks and scattered rich harvests wherever its shadow fell."),
        "spawns": [regi_spawn("soaringbounty-peaks", "65-70", 1.0,
                              {"canSeeSky": True, "timeRange": "day", "biomes": ["minecraft:stony_peaks"]})],
        "how": ["Wild: very rare by day on stony peaks."],
    },
    "wholekyurem": {**G1P_ANCIENT,
        "dex": 3241, "name": "Whole Kyurem", "line": "paradox_gen5", "types": ["ice", "dragon"],
        "abilities": ["sheerfrost"],
        "ability_names": "Sheer Frost (its own: its moves ignore the target's ability, and making contact either way "
                         "has a 30% chance to freeze the other Pokémon)",
        "stats": stats(120, 150, 90, 150, 100, 90), "ev": evs(attack=1, special_attack=2), "exp": 345,
        "height": 36, "weight": 3250,
        "moves": [(1, "icywind"), (1, "dragonbreath"), (1, "scaryface"), (8, "iceshard"), (16, "dragonclaw"),
                  (24, "icefang"), (32, "icebeam"), (40, "dragonpulse"), (48, "glaciate"), (56, "fusionbolt"),
                  (64, "blizzard"), (72, "freezeshock")],
        "tm": g1p_tm(G1P_MEW_TM, G5P_KYUREM_TM),
        "drops": [("minecraft:blue_ice", "1-3", None), ("minecraft:packed_ice", "2-4", None),
                  ("cobblemon:never_melt_ice", None, 10.0), ("cobblemon:dragon_fang", None, 8.0)],
        "entry": ("The original dragon Pokémon, described in the oldest Unovan legend as a single great dragon of ice "
                  "before it was ever split in three. Its frost freezes even the power of other Pokémon."),
        "spawns": [regi_spawn("wholekyurem-glacier", "75-80", 1.0,
                              {"canSeeSky": True, "timeRange": "night", "biomes": ["#cobblemon:is_glacial"]})],
        "how": ["Wild: very rare at night in glacial biomes."],
    },
    "falsedeity": {**G1P_ANCIENT,
        "dex": 3242, "name": "False Deity", "line": "paradox_gen5", "types": ["ice", "dark"],
        "stats": stats(125, 130, 90, 130, 90, 95), "ev": evs(hp=1, attack=1, special_attack=1), "exp": 340,
        "height": 34, "weight": 3000,
        "moves": [(1, "icywind"), (1, "bite"), (1, "scaryface"), (8, "iceshard"), (16, "crunch"), (24, "icefang"),
                  (32, "nightslash"), (40, "iciclecrash"), (48, "darkpulse"), (56, "glaciate"), (64, "throatchop"),
                  (72, "glaciallance")],
        "tm": g1p_tm(G1P_MEW_TM, G5P_KYUREM_TM, G1P_DARK_TM),
        "drops": [("minecraft:packed_ice", "2-4", None), ("minecraft:white_wool", "1-3", None),
                  ("cobblemon:never_melt_ice", None, 10.0), ("cobblemon:black_glasses", None, 8.0)],
        "entry": ("A Pokémon resembling Kyurem, described in a frozen village's warnings as a shaggy beast that "
                  "demanded worship as a god and froze those who refused."),
        "spawns": [regi_spawn("falsedeity-taiga", "75-80", 1.0,
                              {"canSeeSky": True, "timeRange": "night", "biomes": ["#cobblemon:is_snowy_taiga"]})],
        "how": ["Wild: very rare at night in snowy taigas."],
    },
    "ironutopia": {**G1P_FUTURE,
        "dex": 3243, "name": "Iron Utopia", "line": "paradox_gen5", "types": ["ice", "psychic"],
        "stats": stats(110, 100, 110, 140, 110, 90), "ev": evs(special_attack=3), "exp": 340,
        "height": 30, "weight": 3200,
        "moves": [(1, "icywind"), (1, "confusion"), (1, "metalsound"), (8, "iceshard"), (16, "psybeam"),
                  (24, "aurorabeam"), (32, "psychic"), (40, "icebeam"), (48, "glaciate"), (56, "expandingforce"),
                  (64, "blizzard"), (72, "iceburn")],
        "tm": g1p_tm(G1P_MEW_TM, G5P_KYUREM_TM, G1P_PSY_TM),
        "drops": [("minecraft:iron_ingot", "2-4", None), ("minecraft:amethyst_shard", "1-3", None),
                  ("cobblemon:never_melt_ice", None, 10.0), ("cobblemon:twisted_spoon", None, 8.0)],
        "entry": ("A Pokémon resembling Kyurem, recorded in a report about a machine that walked out of a blizzard "
                  "promising a perfect, frozen world. Pink crystals drift around it wherever it goes."),
        "spawns": [regi_spawn("ironutopia-tundra", "75-80", 1.0,
                              {"canSeeSky": True, "timeRange": "day", "biomes": ["#cobblemon:is_tundra"]})],
        "how": ["Wild: very rare by day in tundras."],
    },
    "ironresolve": {**G1P_FUTURE, **G4P_MYTH,
        "dex": 3244, "name": "Iron Resolve", "line": "paradox_gen5", "types": ["water", "steel"],
        "stats": stats(90, 110, 100, 110, 80, 90), "ev": evs(attack=1, special_attack=2), "exp": 290,
        "height": 14, "weight": 600,
        "moves": [(1, "aquajet"), (1, "metalclaw"), (1, "leer"), (7, "bubblebeam"), (14, "ironhead"),
                  (21, "aquatail"), (28, "smartstrike"), (35, "sacredsword"), (42, "hydropump"), (49, "secretsword"),
                  (56, "swordsdance"), (63, "flashcannon"), (70, "aquastep")],
        "tm": g1p_tm(G2P_BEAST_TM, G2P_WATER_TM, G1P_STEEL_TM, G1P_FIGHT_TM),
        "drops": [("minecraft:iron_ingot", "1-3", None), ("minecraft:prismarine_shard", "1-3", None),
                  ("cobblemon:mystic_water", None, 8.0), ("cobblemon:metal_coat", None, 6.0)],
        "entry": ("A Pokémon resembling Keldeo, recorded in a report about a small machine that patrolled a river at "
                  "night, sword raised. Nothing could make it break its oath to protect the weak."),
        "spawns": [regi_spawn("ironresolve-river", "55-60", 1.0,
                              {"canSeeSky": True, "timeRange": "night", "biomes": ["#cobblemon:is_river"]})],
        "how": ["Wild: very rare at night along rivers."],
    },
    "stonerefrain": {**G1P_ANCIENT, **G4P_MYTH,
        "dex": 3245, "name": "Stone Refrain", "line": "paradox_gen5", "types": ["rock", "fighting"],
        "stats": stats(100, 128, 90, 77, 77, 128), "ev": evs(attack=1, speed=2), "exp": 300,
        "height": 6, "weight": 70, "fly": True,
        "moves": [(1, "rockthrow"), (1, "sing"), (1, "round"), (6, "lowkick"), (12, "rocktomb"), (18, "echoedvoice"),
                  (24, "brickbreak"), (30, "rockslide"), (36, "relicsong"), (42, "closecombat"), (48, "stoneedge"),
                  (54, "hypervoice"), (60, "headsmash"), (66, "perishsong")],
        "tm": g1p_tm(G1P_MEW_TM, G1P_ROCK_TM, G1P_FIGHT_TM),
        "drops": [("minecraft:bone", "1-3", None), ("minecraft:flint", "1-3", None),
                  ("cobblemon:hard_stone", None, 8.0), ("cobblemon:silk_scarf", None, 6.0)],
        "entry": ("A Pokémon resembling Meloetta, painted on cave walls dancing with a spear among hunters. Its "
                  "booming chants were said to make the whole cave ring for days."),
        "spawns": [regi_spawn("stonerefrain-caves", "55-60", 1.0, {"biomes": ["minecraft:lush_caves"]})],
        "how": ["Wild: very rare in lush caves."],
    },
    "ironidol": {**G1P_FUTURE, **G4P_MYTH,
        "dex": 3246, "name": "Iron Idol", "line": "paradox_gen5", "types": ["steel", "fairy"],
        "stats": stats(100, 77, 77, 128, 128, 90), "ev": evs(special_attack=2, special_defence=1), "exp": 300,
        "height": 6, "weight": 80, "fly": True,
        "moves": [(1, "metalsound"), (1, "sing"), (1, "round"), (6, "disarmingvoice"), (12, "flashcannon"),
                  (18, "echoedvoice"), (24, "dazzlinggleam"), (30, "psychic"), (36, "relicsong"), (42, "hypervoice"),
                  (48, "moonblast"), (54, "steelbeam"), (60, "boomburst"), (66, "perishsong")],
        "tm": g1p_tm(G1P_MEW_TM, G1P_STEEL_TM, G1P_FAIRY_TM),
        "drops": [("minecraft:iron_ingot", "1-3", None), ("minecraft:note_block", "0-1", None),
                  ("cobblemon:metal_coat", None, 8.0), ("cobblemon:shiny_stone", None, 4.0)],
        "entry": ("A Pokémon resembling Meloetta, recorded in a report about a machine that sang to crowds in a "
                  "blossoming grove. Its songs are made of sounds no voice could ever reach."),
        "spawns": [regi_spawn("ironidol-grove", "55-60", 1.0,
                              {"canSeeSky": True, "timeRange": "day", "biomes": ["minecraft:cherry_grove"]})],
        "how": ["Wild: very rare by day in cherry groves."],
    },
    "hewinghorn": {**G1P_ANCIENT, **G4P_MYTH,
        "dex": 3247, "name": "Hewing Horn", "line": "paradox_gen5", "types": ["bug", "rock"],
        "stats": stats(75, 130, 110, 85, 90, 110), "ev": evs(attack=2, speed=1), "exp": 300,
        "height": 15, "weight": 820,
        "moves": [(1, "furycutter"), (1, "rockthrow"), (1, "quickattack"), (7, "bugbite"), (14, "rocktomb"),
                  (21, "slash"), (28, "xscissor"), (35, "rockslide"), (42, "swordsdance"), (49, "megahorn"),
                  (56, "stoneedge"), (63, "firstimpression"), (70, "headsmash")],
        "tm": g1p_tm(G2P_BEAST_TM, G1P_ROCK_TM, ["xscissor", "uturn", "bugbuzz", "leechlife", "lunge", "pounce",
                                                  "skittersmack", "megahorn", "furycutter"]),
        "drops": [("minecraft:bone", "2-4", None), ("minecraft:flint", "1-3", None),
                  ("cobblemon:hard_stone", None, 10.0), ("cobblemon:silver_powder", None, 6.0)],
        "entry": ("A Pokémon resembling Genesect, revived from a fossil found in a petrified stump. Long before anyone "
                  "rebuilt it, it was a living beetle that hewed down trees with its horn."),
        "spawns": [],
        "how": ["Revive it from an Axe Fossil (found, rarely, by brushing the suspicious gravel round petrified "
                "spire stumps in forests and swamps) at a Restoration Tank."],
    },
    "ironpilot": {**G1P_FUTURE, **G4P_MYTH,
        "dex": 3248, "name": "Iron Pilot", "line": "paradox_gen5", "types": ["steel", "electric"],
        "stats": stats(80, 110, 90, 130, 90, 100), "ev": evs(special_attack=2, speed=1), "exp": 300,
        "height": 18, "weight": 700, "fly": True,
        "forms": [{"name": n, "aspects": [f"{n.lower()}-drive"], "primaryType": "steel", "secondaryType": t,
                   "battleOnly": False, "evolutions": [], "labels": ["cobbleeffort", "custom", "mythical", "paradox"]}
                  for n, t in (("Burn", "fire"), ("Douse", "water"), ("Chill", "ice"))],
        "data_files": {"cobbleeffort/cosmetic_items/ironpilot.json":
                       {"pokemon": ["cobbleeffort:ironpilot"],
                        "cosmeticItems": [{"consumedItem": "minecraft:blaze_rod", "aspects": ["burn-drive"]},
                                          {"consumedItem": "minecraft:prismarine_shard", "aspects": ["douse-drive"]},
                                          {"consumedItem": "minecraft:blue_ice", "aspects": ["chill-drive"]}]}},
        "moves": [(1, "thundershock"), (1, "metalclaw"), (1, "quickattack"), (7, "chargebeam"), (14, "flashcannon"),
                  (21, "uturn"), (28, "discharge"), (35, "zapcannon"), (42, "thunderbolt"), (49, "technoblast"),
                  (56, "steelbeam"), (63, "lockon"), (70, "electroshot")],
        "tm": g1p_tm(G1P_MEW_TM, G1P_STEEL_TM, G1P_ELECTRIC_TM, G1P_BIRD_TM),
        "drops": [("minecraft:iron_ingot", "2-4", None), ("minecraft:redstone", "1-3", None),
                  ("cobblemon:magnet", None, 8.0), ("cobblemon:metal_coat", None, 6.0)],
        "entry": ("A Pokémon resembling Genesect, recorded in a report about a little robot that glided over the "
                  "peaks under a great wing. Fitted with a different drive, its engines burn a different colour."),
        "spawns": [regi_spawn("ironpilot-peaks", "55-60", 1.0,
                              {"canSeeSky": True, "timeRange": "day", "biomes": ["minecraft:jagged_peaks"]})],
        "how": ["Wild: very rare by day on jagged peaks.",
                "Drives (its cosmetic slot): a Blaze Rod makes it Steel/Fire, a Prismarine Shard Steel/Water and Blue "
                "Ice Steel/Ice, each with its own engine glow."],
    },
})
LINES["paradox_gen5"] = ["laggingluck", "irontriumph", "gallopinggale", "typhortra", "eternaloverheating",
                         "ironengine", "unstoppablestorm", "ironboom", "soaringbounty", "wholekyurem", "falsedeity",
                         "ironutopia", "ironresolve", "stonerefrain", "ironidol", "hewinghorn", "ironpilot"]

# --- Digimon crossover (#3172-3178, CobbleEffort: Digital, the user's request): the Agumon line, built after the official
# Digimon art the user shared. Label "digimon" (the Digiball's 3x); genderless. Greymon and later are huge (the user's
# call: Greymon at least 15 blocks, +10 blocks per stage). Alter-B (level 70) is legendary-tier.
DIGI = dict(male=-1, egg_groups=["monster", "dragon"], friendship=70, growth="slow", labels=["digimon"])
DIGI_TM = BASIC_TM + ["flamethrower", "fireblast", "firefang", "flamecharge", "willowisp", "heatwave", "dragonclaw",
                      "dragonpulse", "dragontail", "crunch", "slash", "bodyslam", "irontail", "rockslide",
                      "earthquake", "sunnyday", "roar", "bulkup", "swordsdance", "outrage"]
DIGI_STEEL_TM = ["ironhead", "flashcannon", "steelbeam", "heavyslam", "metalclaw", "irondefense", "gyroball",
                 "gigaimpact", "hyperbeam", "flareblitz", "overheat"]
AGU_EARLY = [(1, "scratch"), (1, "growl"), (1, "pepperbreath"), (5, "ember"), (9, "bite"), (13, "firefang"),
             (17, "dragonbreath")]
GREY_MID = [(20, "megaflame"), (24, "crunch"), (28, "dragonclaw"), (32, "flamethrower")]
METAL_MID = [(35, "gigadestroyer"), (38, "ironhead"), (42, "flashcannon")]
BLITZ_MID = [(45, "steelbeam"), (50, "flareblitz")]
OMEGA_MID = [(55, "greysword"), (60, "garurucannon"), (65, "swordsdance")]
SPECIES.update({
    "koromon": {
        "dex": 3172, "name": "Koromon", "line": "digi_agumon", "types": ["normal"], **DIGI,
        "abilities": ["runaway", "hustle", "h:pickup"], "ability_names": "Run Away / Hustle / Pickup (hidden)",
        "stats": stats(45, 35, 35, 40, 35, 50), "ev": evs(speed=1), "catch": 190, "exp": 50,
        "height": 3, "weight": 20, "shoulder": True, "walk": 0.3,
        "moves": [(1, "tackle"), (1, "growl"), (4, "bubble"), (7, "bite")],
        "tm": BASIC_TM + ["bodyslam", "bite", "headbutt"], "egg": [],
        "evolve": ("agumon", 10, ["pepperbreath"]),
        "drops": [("minecraft:pink_dye", "0-1", None), ("minecraft:slime_ball", "0-1", None)],
        "entry": ("A baby Digimon that hatched from a Digitama not long ago. It bounces about on its round body, blowing "
                  "bubbles at anything it doesn't like the look of."),
        "spawns": [route_spawn("koromon-plains", "common", "2-12", 4.0, ["#cobblemon:is_plains", "#cobblemon:is_forest"])],
        "how": ["Hatch one from a Digitama (CobbleEffort: Digital), or find it: common in plains and forests.",
                "Evolves into Agumon at level 10, learning Pepper Breath."],
    },
    "agumon": {
        "dex": 3173, "name": "Agumon", "line": "digi_agumon", "types": ["fire"], **DIGI,
        "abilities": ["blaze", "hustle", "h:toughclaws"], "ability_names": "Blaze / Hustle / Tough Claws (hidden)",
        "stats": stats(55, 62, 50, 58, 50, 60), "ev": evs(attack=1), "catch": 120, "exp": 80,
        "height": 10, "weight": 300, "shoulder": False, "walk": 0.3,
        "moves": AGU_EARLY, "tm": DIGI_TM, "egg": [],
        "evolve": ("greymon", 20, ["megaflame"]),
        "drops": [("minecraft:blaze_powder", "0-1", None), ("minecraft:bone", "0-1", None)],
        "entry": ("A brave little dinosaur Digimon with sharp claws. It spits its Pepper Breath at anything that "
                  "threatens its friends, and it is always, always hungry."),
        "spawns": [route_spawn("agumon-wild", "uncommon", "10-25", 2.0,
                               ["#cobblemon:is_plains", "#cobblemon:is_forest", "#cobblemon:is_savanna"])],
        "how": ["Evolve Koromon at level 10.", "Wild: uncommon in plains, forests and savannas.",
                "Evolves into Greymon at level 20, learning Mega Flame."],
    },
    "greymon": {
        "dex": 3174, "name": "Greymon", "line": "digi_agumon", "types": ["fire", "dragon"], **DIGI,
        "abilities": ["blaze", "intimidate", "h:toughclaws"], "ability_names": "Blaze / Intimidate / Tough Claws (hidden)",
        "stats": stats(80, 95, 75, 80, 70, 75), "ev": evs(attack=2), "catch": 45, "exp": 170,
        "height": 150, "weight": 9000, "shoulder": False, "walk": 0.32,
        "moves": [(1, "megaflame")] + AGU_EARLY + GREY_MID, "tm": DIGI_TM + ["gigaimpact", "hyperbeam", "flareblitz"],
        "egg": [], "evolve": ("metalgreymon", 35, ["gigadestroyer"]),
        "drops": [("minecraft:bone", "2-5", None), ("minecraft:blaze_rod", "0-2", None)],
        "entry": ("A giant dinosaur Digimon whose skull is armoured with a helmet of hardened bone. Its Mega Flame melts "
                  "rock; even a herd of the strongest beasts scatters when it roars."),
        "spawns": [route_spawn("greymon-wild", "rare", "20-40", 0.6,
                               ["#cobblemon:is_badlands", "#cobblemon:is_savanna", "#cobblemon:is_hills"])],
        "how": ["Evolve Agumon at level 20.", "Wild: rare in badlands, savannas and hills.",
                "Evolves into MetalGreymon at level 35, learning Giga Destroyer."],
    },
    "metalgreymon": {
        "dex": 3175, "name": "MetalGreymon", "line": "digi_agumon", "types": ["steel", "dragon"], **DIGI,
        "abilities": ["steelworker", "intimidate", "h:toughclaws"],
        "ability_names": "Steelworker / Intimidate / Tough Claws (hidden)",
        "stats": stats(90, 115, 95, 95, 80, 80), "ev": evs(attack=3), "catch": 25, "exp": 230,
        "height": 250, "weight": 9999, "shoulder": False, "walk": 0.3, "fly": True,
        "moves": [(1, "gigadestroyer")] + AGU_EARLY + GREY_MID + METAL_MID,
        "tm": DIGI_TM + DIGI_STEEL_TM, "egg": [], "evolve": ("blitzgreymon", 45, ["steelbeam"]),
        "drops": [("minecraft:iron_ingot", "2-5", None), ("minecraft:bone", "2-4", None)],
        "entry": ("Half its body has been rebuilt in metal. The hatch on its chest opens to fire Giga Destroyer, two "
                  "organic missiles that can level a mountain, and its Trident Arm tears through steel."),
        "spawns": [route_spawn("metalgreymon-wild", "ultra-rare", "35-50", 0.3,
                               ["#cobblemon:is_mountain", "#cobblemon:is_peak", "#cobblemon:is_badlands"])],
        "how": ["Evolve Greymon at level 35.", "Wild: ultra-rare on mountains, peaks and badlands.",
                "Evolves into BlitzGreymon at level 45, learning Steel Beam."],
    },
    "blitzgreymon": {
        "dex": 3176, "name": "BlitzGreymon", "line": "digi_agumon", "types": ["steel", "fire"], **DIGI,
        "abilities": ["megalauncher", "steelworker", "h:skilllink"],
        "ability_names": "Mega Launcher / Steelworker / Skill Link (hidden)",
        "stats": stats(95, 125, 105, 115, 85, 90), "ev": evs(attack=2, special_attack=1), "catch": 15, "exp": 270,
        "height": 350, "weight": 9999, "shoulder": False, "walk": 0.28,
        "moves": [(1, "steelbeam")] + AGU_EARLY + GREY_MID + METAL_MID + BLITZ_MID,
        "tm": DIGI_TM + DIGI_STEEL_TM, "egg": [], "evolve": ("omegamonalters", 55, ["greysword"]),
        "drops": [("minecraft:iron_ingot", "4-8", None), ("minecraft:redstone", "4-8", None),
                  ("minecraft:gunpowder", "2-5", None)],
        "entry": ("A war-machine Digimon armoured in crimson. Its shoulder cannons and Gatling arms fire without pause "
                  "until nothing in front of it is left standing."),
        "spawns": [],
        "how": ["Evolve MetalGreymon at level 45.", "Evolves into Omegamon Alter-S at level 55, learning Grey Sword."],
    },
    "omegamonalters": {
        "dex": 3177, "name": "Omegamon Alter-S", "line": "digi_agumon", "types": ["steel", "fighting"], **DIGI,
        "abilities": ["sharpness", "justified", "h:noguard"], "ability_names": "Sharpness / Justified / No Guard (hidden)",
        "stats": stats(100, 135, 110, 120, 100, 105), "ev": evs(attack=3), "catch": 10, "exp": 300,
        "height": 450, "weight": 9999, "shoulder": False, "walk": 0.3,
        "moves": [(1, "greysword")] + AGU_EARLY + GREY_MID + METAL_MID + BLITZ_MID + OMEGA_MID,
        "tm": DIGI_TM + DIGI_STEEL_TM + ["sacredsword", "closecombat", "aurasphere", "icebeam", "blizzard"], "egg": [],
        "evolve": ("omegamonalterb", 70, ["garurucannon"]),
        "drops": [("minecraft:gold_ingot", "3-6", None), ("minecraft:diamond", "0-2", None)],
        "entry": ("A holy knight Digimon in white armour. With the sword on one arm it cuts through anything; with the "
                  "cannon in the lion's jaws on the other, it fires blasts of absolute cold."),
        "spawns": [],
        "how": ["Evolve BlitzGreymon at level 55.", "Evolves into Omegamon Alter-B at level 70, learning Garuru Cannon."],
    },
    "omegamonalterb": {
        "dex": 3178, "name": "Omegamon Alter-B", "line": "digi_agumon", "types": ["dark", "steel"], **DIGI,
        "labels": ["digimon", "legendary"], "friendship": 0, "growth": "slow",
        "abilities": ["pressure", "sharpness", "h:noguard"], "ability_names": "Pressure / Sharpness / No Guard (hidden)",
        "stats": stats(110, 145, 115, 135, 105, 110), "ev": evs(attack=2, special_attack=1), "catch": 3, "exp": 340,
        "height": 550, "weight": 9999, "shoulder": False, "walk": 0.3,
        "moves": [(1, "greysword"), (1, "garurucannon")] + AGU_EARLY + GREY_MID + METAL_MID + BLITZ_MID + OMEGA_MID +
                 [(70, "garurucannon"), (75, "darkpulse"), (80, "nightslash"), (85, "kowtowcleave")],
        "tm": DIGI_TM + DIGI_STEEL_TM + ["sacredsword", "closecombat", "icebeam", "blizzard", "darkpulse", "nightslash",
                                         "foulplay", "nastyplot", "kowtowcleave"], "egg": [],
        "evolve": None,
        "drops": [("minecraft:netherite_scrap", "1-2", None), ("minecraft:nether_star", None, 10.0)],
        "entry": ("Omegamon Alter-S consumed by its own power: its armour has turned black, and red light leaks from "
                  "every seam. Its Grey Sword and Garuru Cannon are said to be able to erase a whole world."),
        "spawns": [],
        "how": ["Evolve Omegamon Alter-S at level 70. It can't be found in the wild."],
    },
})
LINES["digi_agumon"] = ["koromon", "agumon", "greymon", "metalgreymon", "blitzgreymon", "omegamonalters",
                        "omegamonalterb"]

# --- Digimon from the roster (tools/digimon/roster.py), alphabetical as wikimon.net lists them; stats, moves, spawns,
# sizes and evolutions by rule from tools/digimon/data/wikimon.json (digimon_gen.py), which also links the hand-built
# Agumon line above to them.
import digimon_gen  # noqa: E402
digimon_gen.generate(SPECIES, LINES)
# lore sizes (tools/digimon/sizes.py, the user's call in Digital 0.18.0): every Digimon, the hand-built Agumon line too,
# stands its lore height in blocks (= metres); build_model rescales the model to it
DIGI_SIZES = {sp: v["m"] for sp, v in json.loads((ROOT / "tools" / "digimon" / "data" / "sizes.json").read_text()).items()}
for _sp, _c in SPECIES.items():
    if "digimon" in _c.get("labels", []) and _sp in DIGI_SIZES:
        _m = DIGI_SIZES[_sp]
        _c.update(height=max(1, round(_m * 10)), weight=min(9999, max(10, round(_m ** 2 * 40))), shoulder=_m <= 0.5)

# --- Kidlope -> Shadelope -> Ghillope (#3151-3153, the user's art, artist not named; our names): black goat-rabbits of
# the deep woods with leafy ruffs; the last wears a ghillie cloak of leaves and vines. Grass/Dark at 16/36; Ghillope's
# Bramble Ambush is a Grass Sucker Punch.
LOPE = dict(male=0.875, egg_groups=["field", "grass"], friendship=50, growth="medium_slow",
            abilities=["overgrow", "h:pickpocket"], ability_names="Overgrow / Pickpocket (hidden)")
LOPE_EARLY = [(1, "tackle"), (1, "leer"), (4, "leafage"), (7, "bite"), (10, "doublekick"), (13, "razorleaf"),
              (16, "assurance")]
LOPE_TM = BASIC_TM + ["energyball", "gigadrain", "bulletseed", "seedbomb", "grassknot", "trailblaze", "solarblade",
                      "leafblade", "darkpulse", "crunch", "thief", "knockoff", "suckerpunch", "snarl", "taunt", "payback",
                      "foulplay", "lowkick", "lowsweep", "bulkup", "uturn", "bounce", "playrough", "swordsdance",
                      "sunnyday", "grassyterrain", "throatchop"]
SPECIES.update({
    "kidlope": {
        "dex": 3151, "name": "Kidlope", "line": "goatrabbit", "types": ["grass", "dark"], **LOPE,
        "stats": stats(52, 60, 45, 40, 48, 64), "ev": evs(speed=1), "catch": 45, "exp": 62,
        "height": 5, "weight": 85, "shoulder": True, "walk": 0.34,
        "moves": LOPE_EARLY, "tm": LOPE_TM, "egg": ["headbutt", "jumpkick", "nastyplot", "leechseed", "partingshot"],
        "evolve": ("shadelope", 16, ["snarl"]),
        "drops": [("minecraft:oak_leaves", "0-2", None), ("minecraft:black_wool", "0-1", None)],
        "entry": ("A playful kid of the deep woods. It nibbles leaves until they grow into a ruff round its neck, and "
                  "loves to steal shiny things from travellers, then bound away laughing."),
        "spawns": [route_spawn("kidlope-woods", "uncommon", "3-20", 3.0, ["minecraft:dark_forest", "#cobblemon:is_forest"],
                               timeRange="night")],
        "how": ["Wild: uncommon in forests at night (dark forests especially).",
                "Evolves into Shadelope at level 16."],
    },
    "shadelope": {
        "dex": 3152, "name": "Shadelope", "line": "goatrabbit", "types": ["grass", "dark"], **LOPE,
        "stats": stats(67, 80, 60, 52, 60, 86), "ev": evs(speed=2), "catch": 45, "exp": 142,
        "height": 11, "weight": 240, "shoulder": False, "walk": 0.38,
        "moves": [(1, "snarl")] + LOPE_EARLY + [(16, "snarl"), (20, "leafblade"), (24, "feintattack"),
                                                (28, "knockoff"), (32, "nastyplot")],
        "tm": LOPE_TM, "egg": ["headbutt", "jumpkick", "nastyplot", "leechseed", "partingshot"],
        "evolve": ("ghillope", 36, ["brambleambush"]),
        "drops": [("minecraft:oak_leaves", "1-2", None), ("minecraft:vine", "0-2", None)],
        "entry": ("It hides its face behind its fur and keeps to the shadows, sulking. It only shows its single "
                  "glaring eye when it springs out of the undergrowth to catch someone off guard."),
        "spawns": [route_spawn("shadelope-woods", "rare", "16-36", 1.0, ["minecraft:dark_forest", "#cobblemon:is_forest"],
                               timeRange="night")],
        "how": ["Evolve Kidlope at level 16.", "Wild: rare in forests at night.",
                "Evolves into Ghillope at level 36, learning Bramble Ambush."],
    },
    "ghillope": {
        "dex": 3153, "name": "Ghillope", "line": "goatrabbit", "types": ["grass", "dark"], **LOPE,
        "stats": stats(86, 118, 82, 66, 78, 100), "ev": evs(attack=3), "catch": 45, "exp": 239,
        "height": 18, "weight": 920, "shoulder": False, "walk": 0.4,
        "moves": [(1, "brambleambush"), (1, "snarl")] + LOPE_EARLY + [(16, "snarl"), (20, "leafblade"),
                                                                      (24, "feintattack"), (28, "knockoff"),
                                                                      (32, "nastyplot"), (36, "brambleambush"),
                                                                      (42, "hornleech"), (48, "nightslash"),
                                                                      (54, "woodhammer")],
        "tm": LOPE_TM + ["gigaimpact", "hyperbeam", "closecombat", "leafstorm", "powerwhip", "frenzyplant"],
        "egg": ["headbutt", "jumpkick", "nastyplot", "leechseed", "partingshot"],
        "evolve": None,
        "drops": [("minecraft:oak_leaves", "1-3", None), ("minecraft:vine", "1-2", None),
                  ("cobblemon:black_glasses", None, 2.0)],
        "entry": ("It wraps itself in a cloak of leaves bound with vines and waits, perfectly still, in the deepest "
                  "part of the woods. Poachers who enter its forest find their traps sprung and their packs empty."),
        "spawns": [],
        "how": ["Evolve Shadelope at level 36. It learns Bramble Ambush when it evolves."],
    },
})
LINES["goatrabbit"] = ["kidlope", "shadelope", "ghillope"]

# --- Petroil (#3154, @Kai_FakemonsR's art, name kept; the user's idea): CobbleEffortian Slugma (regional.py, Poison/Fire)
# evolves into it when a Garbage Bag (garbage.py: a rare Garbodor drop) is used on it. A tar slug hauling a barrel, never
# without its Trubbish entourage (in its model, and in the wild: herd spawns led by Petroil, written by regional.py).
SPECIES.update({
    "petroil": {
        "dex": 3154, "name": "Petroil", "line": "petroil", "types": ["poison", "fire"], "friendship": 50,
        "growth": "medium_fast", "catch": 75, "male": 0.5, "egg_groups": ["amorphous"],
        "abilities": ["stench", "flamebody", "h:liquidooze"], "ability_names": "Stench / Flame Body / Liquid Ooze (hidden)",
        "stats": stats(85, 60, 110, 105, 95, 30), "ev": evs(defence=1, special_attack=1), "exp": 172,
        "height": 12, "weight": 1800, "shoulder": False, "walk": 0.14, "pre": "slugma cobbleeffortian",
        "moves": [(1, "sludgebomb"), (1, "smog"), (1, "ember"), (1, "acidspray"), (1, "harden"), (13, "incinerate"),
                  (19, "clearsmog"), (24, "sludge"), (29, "lavaplume"), (36, "sludgebomb"), (42, "shellsmash"),
                  (48, "gunkshot"), (54, "flamethrower"), (60, "belch")],
        "tm": BASIC_TM + ["sludgebomb", "sludgewave", "venoshock", "toxicspikes", "acidspray", "gunkshot", "flamethrower",
                          "fireblast", "heatwave", "overheat", "willowisp", "earthpower", "stealthrock", "rockslide",
                          "irondefense", "bodypress", "corrosivegas", "hyperbeam", "gigaimpact", "sunnyday", "clearsmog"],
        "egg": ["acidarmor", "memento", "stockpile", "curse"],
        "evolve": None,
        "drops": [("minecraft:black_dye", "0-2", None), ("cobblemon:black_sludge", None, 5.0),
                  ("minecraft:magma_cream", "0-1", None)],
        "entry": ("It hauls an old barrel on its back like a shell, and a band of Trubbish rides along with it wherever "
                  "it goes. The oil it leaks catches fire at the slightest spark."),
        "spawns": [],
        "how": ["Use a Garbage Bag (a rare drop from Garbodor) on a CobbleEffortian Slugma.",
                "Wild: rarely, leading a band of Trubbish, at tar pits (CobbleEffort: Kanto) and near lava in badlands."],
    },
})
LINES["petroil"] = ["petroil"]

# --- The pure Galar fossils (#3155-3158, the art the user shared, names kept, artist not named): what the Fossilized
# Drake, Bird, Dino and Fish really were. Found only by purifying a mixed fossil (Dracozolt, Arctozolt, Dracovish,
# Arctovish) in CobbleEffort: Distortion's DNA machine with a DNA Analyzer and a DNA Purifier beside it; you pick which
# of its two halves it becomes.
PURE = dict(male=0.875, friendship=50, growth="slow", catch=45, exp=177, spawns=[], evolve=None)
PURE_HOW = ("Put a {mix} in a CobbleEffort: Distortion DNA machine with a DNA Analyzer and a DNA Purifier beside it, pick "
            "{name} at the Purifier and purify it (it keeps its level, nature and moves).")
SPECIES.update({
    "dracomizer": {
        "dex": 3155, "name": "Dracomizer", "line": "pure_fossils", "types": ["dragon"], **PURE,
        "egg_groups": ["monster", "dragon"],
        "abilities": ["hustle", "roughskin", "h:sandrush"], "ability_names": "Hustle / Rough Skin / Sand Rush (hidden)",
        "stats": stats(90, 105, 105, 70, 65, 70), "ev": evs(attack=2), "height": 18, "weight": 1900,
        "shoulder": False, "walk": 0.24,
        "moves": [(1, "tackle"), (1, "leer"), (1, "dragonbreath"), (7, "bite"), (14, "ancientpower"), (21, "stomp"),
                  (28, "dragontail"), (35, "crunch"), (42, "dragonclaw"), (49, "bodyslam"), (56, "dragonrush"),
                  (63, "outrage"), (70, "headsmash")],
        "tm": BASIC_TM + ["dragonclaw", "outrage", "dragonpulse", "dracometeor", "earthquake", "stoneedge", "rockslide",
                          "bulldoze", "irontail", "crunch", "bodyslam", "bodypress", "superpower", "firefang",
                          "thunderfang", "highhorsepower", "scaleshot", "dragondance", "gigaimpact", "hyperbeam"],
        "egg": ["dragondance", "dragonhammer"],
        "drops": [("minecraft:bone", "1-3", None), ("cobblemon:dragon_fang", None, 5.0)],
        "entry": ("The Fossilized Drake's true owner. Its back is armoured with rows of plates, and it could knock "
                  "over trees with its tail. Scientists stitched its lower half to other fossils for years."),
        "how": [PURE_HOW.format(mix="Dracozolt or Dracovish", name="Dracomizer")],
    },
    "velozolt": {
        "dex": 3156, "name": "Velozolt", "line": "pure_fossils", "types": ["electric"], **PURE,
        "egg_groups": ["flying", "dragon"],
        "abilities": ["voltabsorb", "static", "h:motordrive"], "ability_names": "Volt Absorb / Static / Motor Drive (hidden)",
        "stats": stats(70, 100, 60, 90, 65, 120), "ev": evs(speed=2), "height": 16, "weight": 310,
        "shoulder": False, "walk": 0.5,
        "moves": [(1, "peck"), (1, "thundershock"), (1, "quickattack"), (7, "charge"), (14, "pluck"),
                  (21, "electroball"), (28, "ancientpower"), (35, "drillpeck"), (42, "discharge"), (49, "boltbeak"),
                  (56, "thunder"), (63, "bravebird")],
        "tm": BASIC_TM + ["thunderbolt", "thunder", "voltswitch", "wildcharge", "thunderfang", "electroball",
                          "aerialace", "acrobatics", "uturn", "agility", "risingvoltage", "electricterrain",
                          "bravebird", "dualwingbeat", "gigaimpact", "hyperbeam", "stoneedge"],
        "egg": ["boltbeak", "featherdance"],
        "drops": [("minecraft:feather", "1-3", None), ("minecraft:bone", "0-2", None)],
        "entry": ("The Fossilized Bird's true owner: a swift raptor whose feathers stored static electricity. It ran "
                  "down its prey across open plains, its crest crackling like a thundercloud."),
        "how": [PURE_HOW.format(mix="Dracozolt or Arctozolt", name="Velozolt")],
    },
    "arctosaur": {
        "dex": 3157, "name": "Arctosaur", "line": "pure_fossils", "types": ["ice", "water"], **PURE,
        "egg_groups": ["water_1", "monster"], "aquatic": True,
        "abilities": ["waterabsorb", "icebody", "h:slushrush"], "ability_names": "Water Absorb / Ice Body / Slush Rush (hidden)",
        "stats": stats(90, 100, 95, 80, 70, 70), "ev": evs(hp=2), "height": 22, "weight": 2100,
        "shoulder": False, "walk": 0.2,
        "moves": [(1, "watergun"), (1, "powdersnow"), (1, "bite"), (7, "aquajet"), (14, "icefang"), (21, "ancientpower"),
                  (28, "aquatail"), (35, "crunch"), (42, "freezedry"), (49, "iciclecrash"), (56, "blizzard"),
                  (63, "hydropump")],
        "tm": BASIC_TM + ["icebeam", "blizzard", "surf", "waterfall", "liquidation", "icefang", "crunch", "aquatail",
                          "avalanche", "iciclecrash", "chillingwater", "raindance", "snowscape", "hydropump",
                          "bodyslam", "gigaimpact", "hyperbeam", "freezedry"],
        "egg": ["fishiousrend", "aquajet"],
        "drops": [("minecraft:bone", "1-3", None), ("minecraft:packed_ice", "0-2", None)],
        "entry": ("The Fossilized Dino's true owner: a long-necked sea reptile with a shark's head. It hunted beneath "
                  "the ice of ancient seas and could freeze the water round its prey solid."),
        "how": [PURE_HOW.format(mix="Arctozolt or Arctovish", name="Arctosaur")],
    },
    "dunclovish": {
        "dex": 3158, "name": "Dunclovish", "line": "pure_fossils", "types": ["water", "steel"], **PURE,
        "egg_groups": ["water_2"], "aquatic": True,
        "abilities": ["strongjaw", "waterabsorb", "h:swiftswim"], "ability_names": "Strong Jaw / Water Absorb / Swift Swim (hidden)",
        "stats": stats(90, 110, 115, 60, 70, 60), "ev": evs(defence=2), "height": 20, "weight": 2600,
        "shoulder": False, "walk": 0.2,
        "moves": [(1, "watergun"), (1, "metalclaw"), (1, "bite"), (7, "aquajet"), (14, "irondefense"),
                  (21, "ancientpower"), (28, "ironhead"), (35, "crunch"), (42, "liquidation"), (49, "fishiousrend"),
                  (56, "heavyslam"), (63, "wavecrash")],
        "tm": BASIC_TM + ["surf", "waterfall", "liquidation", "ironhead", "heavyslam", "flashcannon", "crunch",
                          "psychicfangs", "icefang", "bodypress", "irondefense", "raindance", "hydropump",
                          "steelbeam", "gigaimpact", "hyperbeam", "chillingwater"],
        "egg": ["fishiousrend", "jawlock"],
        "drops": [("minecraft:bone", "1-3", None), ("minecraft:iron_nugget", "1-4", None)],
        "entry": ("The Fossilized Fish's true owner: an armoured fish whose head is one great plate of steel. Its bite "
                  "could shear through the shells of anything that lived in the ancient seas."),
        "how": [PURE_HOW.format(mix="Dracovish or Arctovish", name="Dunclovish")],
    },
})
LINES["pure_fossils"] = ["dracomizer", "velozolt", "arctosaur", "dunclovish"]

# abilities of our own: Cobblemon datapack abilities (data/cobbleeffort/abilities/<id>.js, a Showdown ability object)
CUSTOM_ABILITIES = {
    "blindsight": {
        "name": "Blindsight",
        "js": """{
onSourceInvulnerabilityPriority: 1,
onSourceInvulnerability(target, source, move) {
  if (move && source === this.effectState.target) return 0;
},
onSourceAccuracyPriority: -100,
onSourceAccuracy(accuracy, target, source, move) {
  if (move && source === this.effectState.target) return true;
  return accuracy;
},
flags: {},
name: "Blindsight",
rating: 3.5,
num: -3002
}
""",
        "lang": "The Pokémon is blind, yet it senses everything around it: every move it uses hits, whatever its "
                "accuracy, and even targets that are flying, underground or underwater.",
    },
    "hivemind": {
        "name": "Hive Mind",
        "js": """{
onTryHitPriority: 1,
onTryHit(target, source, move) {
  if (!source || source === target || source.side === target.side || !source.hasType('Bug')) return;
  this.add('-activate', target, 'ability: Hive Mind');
  if (move.category !== 'Status') {
    const own = source.side.active.filter(p => p && !p.fainted && p.hp > 0);
    const victim = own.length ? this.sample(own) : source;
    const damage = this.actions.getDamage(source, victim, move);
    if (typeof damage === 'number' && damage > 0) this.damage(damage, victim, target, this.effect);
  }
  return null;
},
flags: {breakable: 1},
name: "Hive Mind",
rating: 3.5,
num: -3007
}
""",
        "lang": "Thousands of fallen Bug Pokémon live on in it, bound by a fungus: a Bug-type foe's moves can never "
                "harm it. The hive seizes them, and the attack strikes the foe's own side instead.",
        "battle": {
            "cobblemon.battle.activate.hivemind": "%1$s's hive mind seized the attack!",
            "cobblemon.battle.damage.hivemind": "%1$s was struck by its own side's attack!",
        },
    },
    "insectivore": {
        "name": "Insectivore",
        "js": """{
onModifyMovePriority: -3,
onModifyMove(move) {
  if (move.category === 'Status') return;
  const before = move.onEffectiveness;
  move.onEffectiveness = function (typeMod, target, type, m) {
    if (target && target.hasType('Bug')) return type === 'Bug' ? 2 : 0;
    return before ? before.call(this, typeMod, target, type, m) : typeMod;
  };
},
onAnyNegateImmunity(pokemon, type) {
  if (pokemon && pokemon.hasType('Bug') && this.activePokemon === this.effectState.target && this.activeMove &&
      this.activeMove.category !== 'Status') return false;
},
flags: {},
name: "Insectivore",
rating: 3,
num: -3006
}
""",
        "lang": "The Pokémon was made to hunt Bug Pokémon: all of its attacks are extremely super effective (4x) on "
                "Bug types, whatever their type, and nothing about them makes a Bug type immune.",
    },
    "systemerror": {
        "name": "System Error",
        "js": """{
onEffectiveness(typeMod, target, type, move) {
  if (!move || target !== this.effectState.target) return typeMod;
  return move.type === 'Normal' ? 1 : 0;
},
onNegateImmunity(pokemon, type) {
  if (type === 'Ghost') return false;
},
onModifyMovePriority: -2,
onModifyMove(move) {
  if (move.type !== 'Normal' || move.category === 'Status') return;
  move.ignoreImmunity = Object.assign({}, typeof move.ignoreImmunity === 'object' ? move.ignoreImmunity : {}, {Normal: true});
  move.onEffectiveness = function (typeMod, target, type) {
    return type === 'Normal' ? 1 : 0;
  };
},
flags: {failroleplay: 1, noreceiver: 1, noentrain: 1, notrace: 1, failskillswap: 1, cantsuppress: 1},
name: "System Error",
rating: 4,
num: -3005
}
""",
        "lang": "The Pokémon's type is Error: every move hits it for neutral damage except Normal-type moves, which "
                "are super effective. Its own Normal-type moves hit everything for neutral damage, ghosts included, "
                "and are super effective on Normal types.",
    },
    "paleomycelium": {
        "name": "Paleomycelium",
        "js": """{
onModifyMovePriority: -1,
onModifyMove(move) {
  if (move.type === 'Grass') move.forceSTAB = true;
},
onTryHitPriority: 1,
onTryHit(target, source, move) {
  if (target !== source && (move.flags['powder'] || move.id === 'leechseed')) {
    this.add('-immune', target, '[from] ability: Paleomycelium');
    return null;
  }
},
flags: {breakable: 1},
name: "Paleomycelium",
rating: 3,
num: -3004
}
""",
        "lang": "An ancient fungus long mistaken for a plant: its Grass-type moves get the same-type bonus, and it is "
                "immune to Leech Seed and to powder and spore moves.",
    },
    "primalmimicry": {
        "name": "Primal Mimicry",
        "js": """{
onModifyMovePriority: -1,
onModifyMove(move) {
  if (move.type === 'Water') move.forceSTAB = true;
},
flags: {},
name: "Primal Mimicry",
rating: 3,
num: -3011
}
""",
        "lang": "One claw imitates the titan of the land, the other the titan of the sea: its Water-type moves get the "
                "same-type bonus as well.",
    },
    "murmuration": {
        "name": "Murmuration",
        "js": """{
onStart(pokemon) {
  if (pokemon.baseSpecies.baseSpecies !== 'cobbleeffort:Sparkling' || pokemon.level < 20 || pokemon.transformed) return;
  if (pokemon.hp > pokemon.maxhp / 4) {
    if (pokemon.species.id === 'cobbleeffortsparkling') pokemon.formeChange('cobbleeffort:Sparkling-Swarm');
  } else if (pokemon.species.id === 'cobbleeffortsparklingswarm') {
    pokemon.formeChange('cobbleeffort:Sparkling');
  }
},
onResidualOrder: 29,
onResidual(pokemon) {
  if (pokemon.baseSpecies.baseSpecies !== 'cobbleeffort:Sparkling' || pokemon.level < 20 || pokemon.transformed || !pokemon.hp) return;
  if (pokemon.hp > pokemon.maxhp / 4) {
    if (pokemon.species.id === 'cobbleeffortsparkling') pokemon.formeChange('cobbleeffort:Sparkling-Swarm');
  } else if (pokemon.species.id === 'cobbleeffortsparklingswarm') {
    pokemon.formeChange('cobbleeffort:Sparkling');
  }
},
flags: {failroleplay: 1, noreceiver: 1, noentrain: 1, notrace: 1, failskillswap: 1, cantsuppress: 1, notransform: 1},
name: "Murmuration",
rating: 3,
num: -3021
}
""",
        "lang": "When it has a lot of HP, the Pokémon calls its flock and fights as one giant swarm. It turns back into "
                "a single bird when its HP becomes low. Only works from level 20.",
    },
    "slumberingaura": {
        "name": "Slumbering Aura",
        "js": """{
onStart(pokemon) {
  pokemon.abilityState.slumberPending = true;
  this.add('-ability', pokemon, 'Slumbering Aura');
},
onResidualOrder: 28,
onResidualSubOrder: 3,
onResidual(pokemon) {
  if (!pokemon.abilityState.slumberPending) return;
  pokemon.abilityState.slumberPending = false;
  for (const target of this.getAllActive()) {
    if (target === pokemon || target.fainted || target.status) continue;
    target.trySetStatus('slp', pokemon);
  }
},
flags: {},
name: "Slumbering Aura",
rating: 4,
num: -3072
}
""",
        "lang": "After it is sent out, its drifting spores put every other Pokémon on the field to sleep at the end "
                "of the turn.",
    },
    "cryptobiosis": {
        "name": "Cryptobiosis",
        "js": """{
onDamagePriority: -30,
onDamage(damage, target, source, effect) {
  if (!effect || effect.effectType !== 'Move' || damage < target.hp || target.hp <= 1 || target.m.cryptobiosis) return damage;
  target.m.cryptobiosis = true;
  this.add('-ability', target, 'Cryptobiosis');
  return target.hp - 1;
},
flags: {breakable: 1},
name: "Cryptobiosis",
rating: 3,
num: -3020
}
""",
        "lang": "Once per battle, when a hit would knock the Pokémon out, it curls up into a dried husk and survives "
                "with 1 HP, like a tardigrade.",
    },
    "pharaohscurse": {
        "name": "Pharaoh's Curse",
        "js": """{
onDamagePriority: -30,
onDamage(damage, target, source, effect) {
  if (!effect || effect.effectType !== 'Move' || damage < target.hp || target.m.pharaohsCurse) return damage;
  target.m.pharaohsCurse = true;
  this.add('-ability', target, "Pharaoh's Curse");
  const half = Math.max(1, Math.floor(target.maxhp / 2));
  this.boost({atk: 2, spa: 2}, target, target);
  if (target.hp > half) return target.hp - half;
  if (target.hp < half) this.heal(half - target.hp, target, target);
  return 0;
},
flags: {breakable: 1},
name: "Pharaoh's Curse",
rating: 4,
num: -3003
}
""",
        "lang": "Once per battle, a hit that would knock the Pokémon out doesn't: it rises again at half its HP and "
                "its Attack and Sp. Atk sharply rise.",
    },
}

# moves of our own: Cobblemon datapack moves (data/cobbleeffort/moves/<id>.js, read into Showdown at startup)
CUSTOM_MOVES = {
    "devoniandrift": {
        "name": "Devonian Drift",
        "js": """{
num: -3004,
accuracy: true,
basePower: 0,
category: "Status",
name: "Devonian Drift",
pp: 15,
priority: 0,
flags: {reflectable: 1, metronome: 1},
sideCondition: "devoniandrift",
condition: {
  duration: 5,
  onSideStart(side) {
    this.add('-sidestart', side, 'move: Devonian Drift');
  },
  onResidualOrder: 5,
  onResidualSubOrder: 1,
  onResidual(target) {
    if (target.hasType('Poison') || target.hasType('Steel') || !target.isGrounded()) return;
    this.damage(target.baseMaxhp / 8, target, null, this.dex.conditions.get('devoniandrift'));
    this.boost({spe: -1}, target, null, null, true);
  },
  onSideResidualOrder: 26,
  onSideResidualSubOrder: 12,
  onSideEnd(side) {
    this.add('-sideend', side, 'move: Devonian Drift');
  }
},
secondary: null,
target: "foeSide",
type: "Poison",
desc: "For 5 turns, heavy ancient spores cover the opposing side: at the end of each turn, every grounded opponent that is not Poison or Steel type loses 1/8 of its maximum HP and its Speed falls by 1 stage.",
shortDesc: "5 turns: grounded non-Poison/Steel foes lose 1/8 HP and -1 Spe each turn.",
contestType: "Clever"
}
""",
        "lang": "Scatters heavy, ancient spores over the opposing side for five turns. At the end of each turn they "
                "hurt every grounded opponent that isn't Poison or Steel type and weigh it down, lowering its Speed.",
        "battle": {
            "cobblemon.battle.sidestart.ally.devoniandrift": "Ancient spores drifted down around your team!",
            "cobblemon.battle.sidestart.opponent.devoniandrift": "Ancient spores drifted down around the opposing team!",
            "cobblemon.battle.sideend.ally.devoniandrift": "The ancient spores around your team settled!",
            "cobblemon.battle.sideend.opponent.devoniandrift": "The ancient spores around the opposing team settled!",
            "cobblemon.battle.damage.devoniandrift": "%1$s is weighed down by the ancient spores!",
        },
    },
    "brambleambush": {
        "base": "suckerpunch", "num": -3044, "name": "Bramble Ambush", "type": "Grass", "category": "Physical",
        "basePower": 80, "accuracy": 100, "pp": 5, "priority": 1,
        "flags": {"contact": 1, "protect": 1, "mirror": 1, "metronome": 1}, "contestType": "Clever",
        "desc": "Fails if the target did not select a physical attack, special attack, or Me First for use this turn, "
                "or if the target moves before the user.",
        "shortDesc": "Usually goes first. Fails if target is not attacking.",
        "lang": "The user springs out of the undergrowth and lashes the target with brambles before it can strike. "
                "This move fails if the target is not readying an attack.",
    },
    "grubvolley": {
        "base": "dragondarts", "num": -3043, "name": "Grub Volley", "type": "Bug", "category": "Physical",
        "basePower": 50, "accuracy": 100, "pp": 10, "multihit": 2, "smartTarget": True,
        "flags": {"protect": 1, "mirror": 1, "metronome": 1, "noparentalbond": 1}, "contestType": "Cute",
        "desc": "Hits twice. If the first hit breaks the target's substitute, it will take damage for the second hit. In "
                "Double Battles, this move is used once against each opponent if possible.",
        "shortDesc": "Hits 2 times. In Doubles, hits each foe once.",
        "lang": "The user launches two of its young from the pods in its back at the target. In a Double Battle it "
                "fires one at each foe.",
    },
    "pepperbreath": {
        "digital": True, "base": "ember", "num": -3045, "name": "Pepper Breath", "type": "Fire", "category": "Special",
        "basePower": 50, "accuracy": 100, "pp": 25,
        "desc": "Has a 10% chance to burn the target.", "shortDesc": "10% chance to burn the target.",
        "lang": "The user spits a ball of fire at the target. It may leave the target with a burn.",
    },
    "megaflame": {
        "digital": True, "base": "flamethrower", "num": -3046, "name": "Mega Flame", "type": "Fire", "category": "Special",
        "basePower": 100, "accuracy": 100, "pp": 10,
        "desc": "Has a 10% chance to burn the target.", "shortDesc": "10% chance to burn the target.",
        "lang": "The user breathes a huge, blazing fireball at the target. It may leave the target with a burn.",
    },
    "gigadestroyer": {
        "digital": True, "base": "flashcannon", "num": -3047, "name": "Giga Destroyer", "type": "Steel", "category": "Special",
        "basePower": 110, "accuracy": 90, "pp": 5, "secondary": None,
        "flags": {"protect": 1, "mirror": 1, "metronome": 1, "bullet": 1},
        "desc": "No additional effect.", "shortDesc": "No additional effect.",
        "lang": "The hatch on the user's chest opens and fires two great missiles at the target.",
    },
    "greysword": {
        "digital": True, "base": "ironhead", "num": -3048, "name": "Grey Sword", "type": "Steel", "category": "Physical",
        "basePower": 120, "accuracy": 100, "pp": 5, "critRatio": 2, "secondary": None,
        "flags": {"contact": 1, "protect": 1, "mirror": 1, "metronome": 1, "slicing": 1},
        "desc": "Has a higher chance for a critical hit.", "shortDesc": "High critical hit ratio.",
        "lang": "The user cuts the target with a sword that splits anything. Critical hits land more easily.",
    },
    "garurucannon": {
        "digital": True, "base": "blizzard", "num": -3049, "name": "Garuru Cannon", "type": "Ice", "category": "Special",
        "basePower": 120, "accuracy": 90, "pp": 5, "target": "normal",
        "desc": "Has a 10% chance to freeze the target.", "shortDesc": "10% chance to freeze the target.",
        "lang": "The user fires a blast of absolute cold from the cannon in its lion's jaws. It may freeze the target.",
    },
    "joeyslingshot": {
        "base": "populationbomb", "num": -3010, "name": "Joey Slingshot", "type": "Normal", "category": "Physical",
        "basePower": 15, "accuracy": 100, "pp": 10, "multihit": 6, "multiaccuracy": False,
        "flags": {"protect": 1, "mirror": 1, "metronome": 1}, "contestType": "Cute",
        "desc": "The user slings its six babies at the target one after another with its tail. Hits six times.",
        "shortDesc": "Hits 6 times.",
        "lang": "The user plucks its babies off its back and slingshots them at the target with its tail, one after "
                "another: six hits in a row.",
    },
    "machinegunstinger": {
        "base": "pinmissile", "num": -3001, "name": "Machine Gun Stinger", "type": "Bug", "category": "Physical",
        "basePower": 25, "accuracy": 95, "pp": 15, "multihit": [2, 5],
        "flags": {"protect": 1, "mirror": 1, "metronome": 1, "bullet": 1},
        "secondary": {"chance": 20, "status": "brn"}, "contestType": "Cool",
        "desc": "Hits two to five times. Each hit has a 20% chance to burn the target.",
        "shortDesc": "Hits 2-5 times. Each hit: 20% chance to burn.",
        "lang": "Spins up its Gatling arms and sprays the target with red-hot stingers two to five times in a row. "
                "Each stinger may leave the target with a burn.",
    },
}
# the starter screen: Cobblemon shows only data-pack categories once any exist (unless use_config_starters is on),
# so its built-in regions are shipped too, as in its default config, and ours comes after them
STARTER_CATEGORIES = [
    ("Kanto", -110, "kanto", ["Bulbasaur", "Charmander", "Squirtle"]),
    ("Johto", -109, "johto", ["Chikorita", "Cyndaquil", "Totodile"]),
    ("Hoenn", -108, "hoenn", ["Treecko", "Torchic", "Mudkip"]),
    ("Sinnoh", -107, "sinnoh", ["Turtwig", "Chimchar", "Piplup"]),
    ("Unova", -106, "unova", ["Snivy", "Tepig", "Oshawott"]),
    ("Kalos", -105, "kalos", ["Chespin", "Fennekin", "Froakie"]),
    ("Alola", -104, "alola", ["Rowlet", "Litten", "Popplio"]),
    ("Galar", -103, "galar", ["Grookey", "Scorbunny", "Sobble"]),
    ("Paldea", -101, "paldea", ["Sprigatito", "Fuecoco", "Quaxly"]),
    ("Special", -100, "special", ["Pikachu"]),
]
OUR_STARTERS = ("CobbleEffort", -99, ["cobbleeffort:coalarva", "cobbleeffort:mumpillar"])
# the A. Fakemon trio's own page after ours (the fanpage's grass, fire and water starters)
FAKEMON_STARTERS = ("A. Fakemon", -98, ["cobbleeffort:wigwoof", "cobbleeffort:sounflame", "cobbleeffort:fangfosh"])
FAKEMON_STARTERS_2 = ("A. Fakemon II", -97, ["cobbleeffort:whissant", "cobbleeffort:flachiko", "cobbleeffort:brenkey"])



from nico_battle import NICO_ABILITIES, NICO_MOVES                  # the Nicodex's own abilities and moves  # noqa: E402
CUSTOM_ABILITIES.update(NICO_ABILITIES)
CUSTOM_MOVES.update(NICO_MOVES)
from liquor_battle import LIQ_ABILITIES, LIQ_MOVES                # the Liquor Meadows' own abilities and moves  # noqa: E402
CUSTOM_ABILITIES.update(LIQ_ABILITIES)
CUSTOM_ABILITIES.update({
    # Whole Kyurem's own ability, from its art: Mold Breaker's ignoreAbility, plus a 30% chance to freeze the other
    # Pokémon whenever contact is made, whichever way (its contact moves and contact moves that hit it)
    "sheerfrost": {
        "name": "Sheer Frost",
        "js": """{
onModifyMove(move) {
  move.ignoreAbility = true;
},
onDamagingHit(damage, target, source, move) {
  if (this.checkMoveMakesContact(move, source, target) && this.randomChance(3, 10)) {
    source.trySetStatus('frz', target);
  }
},
onSourceDamagingHit(damage, target, source, move) {
  if (target !== source && this.checkMoveMakesContact(move, source, target) && this.randomChance(3, 10)) {
    target.trySetStatus('frz', source);
  }
},
flags: {},
name: "Sheer Frost",
rating: 3.5,
num: -3064
}
""",
        "lang": "Its moves ignore the target's ability, and whenever contact is made, whether it touches or is "
                "touched, there is a 30% chance the other Pokémon is frozen.",
    },
})
CUSTOM_MOVES.update(LIQ_MOVES)
from evo_battle import EVO_ABILITIES, EVO_MOVES                  # the 0.80.0 evolution lines' abilities and moves  # noqa: E402
import gi                                                        # Gi forms, the Master's Gi, the dojo  # noqa: E402
CUSTOM_ABILITIES.update(EVO_ABILITIES)
CUSTOM_MOVES.update(EVO_MOVES)
CUSTOM_MOVES.update(gi.GI_MOVES)
# Neon Swarm (Ufly): Murmuration's Schooling script on Ufly's own Showdown names
CUSTOM_ABILITIES["hydrostatic"] = {
    "name": "Hydrostatic",
    "js": CUSTOM_ABILITIES["primalmimicry"]["js"].replace("Primal Mimicry", "Hydrostatic").replace("num: -3011",
                                                                                                    "num: -3071"),
    "lang": "Its boneless body is held up by water pressure, and it sprays that water in battle: its Water-type moves "
            "get the same-type bonus as well.",
}
CUSTOM_ABILITIES["neonswarm"] = {
    "name": "Neon Swarm",
    "js": CUSTOM_ABILITIES["murmuration"]["js"].replace("cobbleeffort:Sparkling", "cobbleeffort:Ufly")
          .replace("cobbleeffortsparkling", "cobbleeffortufly").replace("Murmuration", "Neon Swarm")
          .replace("num: -3021", "num: -3070"),
    "lang": "When it has a lot of HP, the Pokémon calls its swarm and fights as one great saucer of neon light. It turns "
            "back into a single Ufly when its HP becomes low. Only works from level 20.",
}

# --- CobbleEffort: Encore (#3249-3270, the user's request): Melodroid, a plain grey singing robot tied to Meloetta and
# the paradox Pokémon, evolves into a Music + <type> singer for every type (all 18 + Distortion's Shadow and Crystal)
# when it is out of its ball within 20 blocks of a jukebox playing that singer's song (Distortion's EncoreJukebox gives
# it the forced aspect encore_<voice>_<song>; each evolution requires its aspect), plus a secret one. Each singer is
# inspired by a singing-synthesizer voice and knows a signature move named after that voice's song. Roster, songs and
# signature moves: tools/encore/encore_roster.py; discs and audio: tools/encore/make_encore.py. Label "encore": written
# into the Encore add-on's tree (encore/src/main/resources), like the Digimon into Digital's.
sys.path.insert(0, str(TOOLS / "encore"))
import encore_roster as _enc  # noqa: E402

ENCORE_RES = ROOT / "encore" / "common" / "src" / "main" / "resources"   # (Architectury since Encore 0.2.0)
ENCORE_NS = _enc.NS
# moves of CobbleEffort: Distortion (a required dependency of Encore): not in Cobblemon's Showdown, nor ours
EXTERNAL_MOVES = {"shadowblitz", "shadowwave", "shadowrave", "shadowhold", "shadowstorm", "shardvolley", "prismbeam",
                  "glassguard", "refraction", "crystalcrash"}
ENC = dict(male=-1, egg_groups=["undiscovered"], friendship=70, catch=45, growth="medium_fast", shoulder=False,
           walk=0.3, egg=[], evolve=None, labels=["encore", "paradox"])
ENC_TM = BASIC_TM + ["hypervoice", "sing", "perishsong", "snarl", "uproar", "echoedvoice", "disarmingvoice",
                     "helpinghand", "encore", "metronome", "boomburst", "gigaimpact", "hyperbeam", "calmmind",
                     "charm", "taunt", "psychup", "batonpass", "lightscreen", "reflect"]
ENC_TYPE = {   # level moves (5, rising power), TMs, a held-item drop
    "water": (["bubblebeam", "waterpulse", "aquaring", "surf", "hydropump"],
              ["surf", "scald", "raindance", "icywind", "muddywater"], "cobblemon:mystic_water"),
    "fire": (["ember", "incinerate", "flamethrower", "heatwave", "fireblast"],
             ["flamethrower", "fireblast", "willowisp", "sunnyday", "overheat"], "cobblemon:charcoal_stick"),
    "electric": (["thundershock", "chargebeam", "thunderbolt", "discharge", "thunder"],
                 ["thunderbolt", "thunder", "voltswitch", "thunderwave", "electricterrain"], "cobblemon:magnet"),
    "ice": (["icywind", "aurorabeam", "icebeam", "freezedry", "blizzard"],
            ["icebeam", "blizzard", "snowscape", "frostbreath", "auroraveil"], "cobblemon:never_melt_ice"),
    "steel": (["metalclaw", "mirrorshot", "flashcannon", "irondefense", "steelbeam"],
              ["flashcannon", "ironhead", "irondefense", "steelbeam", "gyroball"], "cobblemon:metal_coat"),
    "bug": (["strugglebug", "bugbite", "lunge", "bugbuzz", "quiverdance"],
            ["bugbuzz", "uturn", "xscissor", "leechlife", "pounce"], "cobblemon:silver_powder"),
    "fighting": (["machpunch", "forcepalm", "brickbreak", "drainpunch", "closecombat"],
                 ["brickbreak", "closecombat", "bulkup", "focusblast", "drainpunch"], "cobblemon:black_belt"),
    "poison": (["acid", "poisonfang", "sludgebomb", "toxicspikes", "gunkshot"],
               ["sludgebomb", "gunkshot", "venoshock", "toxicspikes", "poisonjab"], "cobblemon:poison_barb"),
    "grass": (["magicalleaf", "gigadrain", "energyball", "petaldance", "leafstorm"],
              ["energyball", "gigadrain", "solarbeam", "grassknot", "grassyterrain"], "cobblemon:miracle_seed"),
    "ground": (["mudslap", "bulldoze", "earthpower", "drillrun", "earthquake"],
               ["earthquake", "earthpower", "bulldoze", "stealthrock", "sandstorm"], "cobblemon:soft_sand"),
    "flying": (["gust", "aircutter", "airslash", "tailwind", "hurricane"],
               ["airslash", "hurricane", "tailwind", "uturn", "fly"], "cobblemon:sharp_beak"),
    "psychic": (["confusion", "psybeam", "psychic", "calmmind", "futuresight"],
                ["psychic", "psyshock", "futuresight", "trickroom", "expandingforce"], "cobblemon:twisted_spoon"),
    "ghost": (["astonish", "hex", "nightshade", "shadowball", "phantomforce"],
              ["shadowball", "hex", "willowisp", "poltergeist", "nightshade"], "cobblemon:spell_tag"),
    "dragon": (["dragonbreath", "dragontail", "dragonclaw", "dragondance", "outrage"],
               ["dragonclaw", "dragonpulse", "outrage", "dragondance", "breakingswipe"], "cobblemon:dragon_fang"),
    "dark": (["bite", "snarl", "suckerpunch", "nastyplot", "darkpulse"],
             ["darkpulse", "crunch", "nastyplot", "knockoff", "foulplay"], "cobblemon:black_glasses"),
    "normal": (["quickattack", "swift", "bodyslam", "uproar", "boomburst"],
               ["bodyslam", "swift", "hypervoice", "doubleedge", "workup"], "cobblemon:silk_scarf"),
    "rock": (["rockthrow", "rocktomb", "rockslide", "stoneedge", "headsmash"],
             ["rockslide", "stoneedge", "stealthrock", "sandstorm", "powergem"], "cobblemon:hard_stone"),
    "fairy": (["fairywind", "drainingkiss", "dazzlinggleam", "moonblast", "mistyterrain"],
              ["dazzlinggleam", "moonblast", "drainingkiss", "mistyterrain", "playrough"], "cobblemon:fairy_feather"),
    "shadow": (["shadowblitz", "shadowwave", "shadowrave", "shadowhold", "shadowstorm"],
               ["darkpulse", "shadowball", "nastyplot", "foulplay", "hex"], "cobblemon:black_glasses"),
    "crystal": (["shardvolley", "prismbeam", "glassguard", "refraction", "crystalcrash"],
                ["powergem", "stealthrock", "flashcannon", "lightscreen", "reflect"], "minecraft:amethyst_shard"),
}
MUSIC_MOVES = {   # Music-type moves (CobbleEffort: Distortion's Music type), shipped with Encore
    "hum": {"encore": True, "base": "disarmingvoice", "num": -5001, "name": "Hum", "type": "Music", "category": "Special",
            "basePower": 40, "accuracy": True, "pp": 30,
            "desc": "This move does not check accuracy. Hits foes. Sound move.", "shortDesc": "Never misses.",
            "lang": "The user hums a little tune that rings in the foes' ears. This attack never misses."},
    "vocalburst": {"encore": True, "base": "hypervoice", "num": -5002, "name": "Vocal Burst", "type": "Music",
                   "category": "Special", "basePower": 90, "accuracy": 100, "pp": 10, "target": "normal",
                   "desc": "No additional effect. Sound move.", "shortDesc": "No additional effect.",
                   "lang": "The user sings out with all its voice, a blast of pure sound."},
    "crescendo": {"encore": True, "base": "overheat", "num": -5003, "name": "Crescendo", "type": "Music",
                  "category": "Special", "basePower": 130, "accuracy": 90, "pp": 5,
                  "flags": {"protect": 1, "mirror": 1, "metronome": 1, "sound": 1, "bypasssub": 1},
                  "desc": "Lowers the user's Special Attack by 2. Sound move.", "shortDesc": "Lowers the user's Sp. Atk by 2.",
                  "lang": "The user's song swells louder and louder until it crashes over the target. Its voice is "
                          "worn out afterward, harshly lowering its Sp. Atk stat."},
    "beatdrop": {"encore": True, "base": "zenheadbutt", "num": -5004, "name": "Beat Drop", "type": "Music",
                 "category": "Physical", "basePower": 85, "accuracy": 100, "pp": 15,
                 "flags": {"contact": 1, "protect": 1, "mirror": 1, "metronome": 1},
                 "desc": "Has a 20% chance to make the target flinch.", "shortDesc": "20% chance to make the target flinch.",
                 "lang": "The user waits for the beat to drop, then slams into the target with it. It may make the "
                         "target flinch."},
    "harmonize": {"encore": True, "base": "calmmind", "num": -5005, "name": "Harmonize", "type": "Music",
                  "category": "Status", "pp": 20,
                  "desc": "Raises the user's Special Attack and Special Defense by 1.",
                  "shortDesc": "Raises the user's Sp. Atk and Sp. Def by 1.",
                  "lang": "The user tunes its whole body into harmony. This raises its Sp. Atk and Sp. Def stats."},
    "autotune": {"encore": True, "base": "workup", "num": -5006, "name": "Autotune", "type": "Music",
                 "category": "Status", "pp": 20, "boosts": {"spa": 1, "accuracy": 1},
                 "desc": "Raises the user's Special Attack and accuracy by 1.",
                 "shortDesc": "Raises the user's Sp. Atk and accuracy by 1.",
                 "lang": "The user corrects every note it sings. This raises its Sp. Atk stat and accuracy."},
}
CUSTOM_MOVES.update(MUSIC_MOVES)
for _n, _v in enumerate(_enc.ALL):                   # the signature moves, named after the evolution songs
    _sig = dict(_v["sig"])
    _id = _sig.pop("id")
    _desc = _sig.pop("desc")
    if "js" in _sig:                                  # a whole move of its own (Inner Peace)
        CUSTOM_MOVES[_id] = {"encore": True, "name": _v["songs"][0][1], "js": _sig["js"], "lang": _sig["lang"]}
        continue
    CUSTOM_MOVES[_id] = {"encore": True, "num": -5011 - _n, "name": _v["songs"][0][1],
                         "type": _sig.pop("type", _v["type"].title()), **_sig,
                         "desc": _desc, "shortDesc": _desc}
CUSTOM_ABILITIES["vocalsynth"] = {
    "encore": True, "name": "Vocal Synth",
    "lang": "The Pokémon's synthesized voice takes on its other type: its sound-based moves become that type.",
    "js": ("{\n  onModifyTypePriority: -1,\n  onModifyType(move, pokemon) {\n"
           "    if (!move.flags['sound'] || move.id === 'struggle' || pokemon.volatiles['dynamax']) return;\n"
           "    const types = pokemon.getTypes();\n"
           "    const t = types.find(x => x !== 'Music') || types[0];\n"
           "    if (t === 'Shadow') return;\n"
           "    move.type = t;\n  },\n"
           "  flags: {}, name: \"Vocal Synth\", rating: 3, num: -5101,\n}\n"),
}
_ABIL = {"swiftswim": "Swift Swim", "flashfire": "Flash Fire", "motordrive": "Motor Drive", "icebody": "Ice Body",
         "steelworker": "Steelworker", "swarm": "Swarm", "ironfist": "Iron Fist", "poisontouch": "Poison Touch",
         "leafguard": "Leaf Guard", "sandforce": "Sand Force", "bigpecks": "Big Pecks", "synchronize": "Synchronize",
         "cursedbody": "Cursed Body", "roughskin": "Rough Skin", "moxie": "Moxie", "scrappy": "Scrappy",
         "solidrock": "Solid Rock", "cutecharm": "Cute Charm", "pressure": "Pressure", "prismarmor": "Prism Armor",
         "serenegrace": "Serene Grace"}


def _disc_drop(v, slug, pct):
    import make_encore
    n = next(i for i, s in enumerate(_enc.songs(), 1) if s[0] is v and s[2] == slug)
    st = make_encore.disc_stack(v, next(i for i, s in enumerate(v["songs"]) if s[0] == slug), slug, n)
    return ({"item": st["id"], "components": st["components"]}, None, pct)


ENC_EARLY = [(1, "hum"), (1, "growl"), (1, "sing"), (5, "round"), (9, "disarmingvoice"), (13, "echoedvoice"),
             (17, "vocalburst"), (21, "supersonic"), (25, "harmonize"), (29, "hypervoice"), (33, "autotune"),
             (37, "beatdrop"), (41, "perishsong"), (45, "crescendo")]
_evos = [(v["species"], 1, [v["sig"]["id"]], [{"variant": "properties", "target": f"aspect={_enc.aspect(v, v['songs'][0][0])}"}])
         for v in _enc.ALL]
SPECIES["melodroid"] = {**ENC, "labels": ["encore", "encore_singer", "paradox"],   # encore_singer: the jukebox listens
    "dex": _enc.BASE["dex"], "name": _enc.BASE["name"], "line": "encore", "types": ["music"],
    "stats": stats(55, 50, 55, 65, 60, 55), "ev": evs(special_attack=1), "exp": 66, "height": 9, "weight": 300,
    "abilities": ["punkrock", "soundproof", "h:quarkdrive"], "ability_names": "Punk Rock / Soundproof / Quark Drive",
    "moves": ENC_EARLY, "tm": ENC_TM,
    "drops": [("minecraft:note_block", "0-1", None), ("minecraft:iron_nugget", "1-3", None),
              ("cobblemon:metal_coat", None, 3.0), _disc_drop(_enc.SECRET, "inner_peace", 1.5)],
    "evolve": _evos[0], "evolve_alt": _evos[1:],
    "entry": ("Born when Meloetta's song echoed through a paradox rift into a scrapped robot. It copies any voice it "
              "hears, and the right song on a jukebox changes it for good."),
    "spawns": [spawn("melodroid-meadows", "rare", "8-24", 1.0,
                     {"canSeeSky": True, "timeRange": "day",
                      "biomes": ["minecraft:meadow", "minecraft:cherry_grove", "minecraft:flower_forest",
                                 "minecraft:sunflower_plains", "minecraft:plains"]}),
               spawn("melodroid-ancient-city", "uncommon", "20-40", 1.0, {"structures": ["minecraft:ancient_city"]})],
    "how": ["Wild: rare by day in meadows, cherry groves, flower forests and plains; uncommon in ancient cities.",
            "Evolves into a singer of every type: send it out within 20 blocks of a jukebox playing that singer's "
            "Encore disc (needs CobbleEffort: Distortion)."],
}
for _v in _enc.ALL:
    _t = _v["type"]
    _lv, _tm, _held = ENC_TYPE["psychic" if _v["key"] == "secret" else _t]
    _sig_id = _v["sig"]["id"]
    _secret = _v["key"] == "secret"
    SPECIES[_v["species"]] = {**ENC,
        "dex": _v["dex"], "name": _v["name"], "line": "encore", "types": ["music", _t],
        "stats": stats(*_v["stats"]), "ev": evs(special_attack=2 if _v["stats"][3] >= _v["stats"][1] else 0,
                                                 attack=2 if _v["stats"][1] > _v["stats"][3] else 0, hp=1 if _secret else 0),
        "exp": 260 if _secret else 175, "height": 15, "weight": 450,
        "catch": 3 if _secret else 45, "fly": False,
        "abilities": (["vocalsynth", "serenegrace", "h:innerfocus"] if _secret else
                      ["vocalsynth", _v["ability"], "h:punkrock"]),
        "ability_names": ("Vocal Synth / Serene Grace / Inner Focus" if _secret else
                          f"Vocal Synth / {_ABIL[_v['ability']]} / Punk Rock"),
        "moves": [(1, _sig_id), (1, "hum"), (1, "sing"), (1, "round"), (1, "growl"), (8, "disarmingvoice"),
                  (14, "echoedvoice"), (20, _lv[0]), (26, "vocalburst"), (32, _lv[1]), (38, "harmonize"),
                  (44, _lv[2]), (50, "hypervoice"), (56, _lv[3]), (62, "crescendo"), (68, _lv[4])],
        "tm": ENC_TM + [m for m in _tm if m not in ENC_TM],
        "drops": [("minecraft:note_block", "0-1", None), (_held, None, 6.0)]
                 + [_disc_drop(_v, s[0], 1.5 if _secret else 3.0) for s in _v["songs"]],
        "entry": (("A singer no one has ever heard of. It sits in stillness, chanting so calmly that everyone who "
                   "listens feels at peace, and it never raises its voice in anger.") if _secret else
                  (f"A Melodroid that heard \"{_v['songs'][0][1]}\" and took on the voice it was sung in. Its "
                   f"{_t.title()}-type core glows brighter the louder it sings.")),
        "spawns": [],
        "how": ([f"Evolve Melodroid: send it out within 20 blocks of a jukebox playing the secret disc (??? - "
                 f"{_v['songs'][0][1]}), which Melodroid drops, very rarely."] if _secret else
                [f"Evolve Melodroid: send it out within 20 blocks of a jukebox playing the Encore disc "
                 f"\"{_v['voice']} - {_v['songs'][0][1]}\" (any music disc becomes it in a stonecutter)."]),
    }
SPECIES["spectria"]["fly"] = SPECIES["omnitone"]["fly"] = True
LINES["encore"] = ["melodroid"] + [v["species"] for v in _enc.ALL]


def ascii_name(name):
    """The species json's name, in plain ASCII like Cobblemon's own ("Flabebe"): Cobblemon builds the lang key and the
    Showdown id from it and drops other letters, so "Flambéer" would look for cobbleeffort.species.flamber.name. The
    accented spelling goes in the lang file."""
    import re
    import unicodedata
    plain = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode()
    return re.sub(r"\s+", " ", re.sub(r"[^A-Za-z0-9 '.\-]", "", plain)).strip()   # Digimon: "Aegiochusmon: Blue"


def folder(sp):
    return f"{SPECIES[sp]['dex']:04d}_{sp}"


def group_of(sp):
    return f"cobbleeffort_{sp}"


def model_module(sp):
    spec = importlib.util.spec_from_file_location(f"newmon_{sp}", HERE / "models" / f"{sp}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    lore = globals().get("DIGI_SIZES", {}).get(sp)
    if lore and "digimon" in SPECIES.get(sp, {}).get("labels", []) and getattr(mod, "SCALE", None) and getattr(mod, "HITBOX", None):
        tall = mod.SCALE * mod.HITBOX[1]                    # the height the module was sized to, in blocks
        if tall > 0:
            mod.SCALE = round(mod.SCALE * lore / tall, 4)   # Digimon: the lore height (hitbox follows: it's in model units)
    return mod


def write_model_assets(sp, hand, fold):
    """Build a box-model module: its textures (+ glow/shell layers, FORM_VARIANTS), geo, animations and poser, all
    named `sp` under folder `fold`. Returns what a resolver needs. Also used by regional.py for forms with a model of
    their own."""
    m = hand.build()
    tw, th = m.layout()
    k = getattr(hand, "K", 1)
    # borrowed heads (BORROW: tools/newmons/borrowed/<src>.json from borrow_heads.py): their footprints go below our
    # own texture area, their bones are mounted on one of ours (moved to `at`, turned by `rotation`)
    borrowed, extra_bones, y_off = [], [], th
    for bi, bw in enumerate(getattr(hand, "BORROW", [])):
        src = json.loads((HERE / "borrowed" / f"{bw['src']}.json").read_text())
        W, H = src["texture"]
        borrowed.append((bw, src, y_off))
        pre = bw.get("prefix", f"b{bi}_")
        delta = [t - a for t, a in zip(bw["at"], src["anchor"])]
        mv = lambda p: [round(v + d, 4) for v, d in zip(p, delta)]
        extra_bones.append({"name": f"{pre}mount", "parent": bw["parent"], "pivot": [float(v) for v in bw["at"]],
                            "rotation": [float(v) for v in bw.get("rotation", (0, 0, 0))]})
        for b in src["bones"]:
            nb = {"name": pre + b["name"], "parent": pre + (b["parent"] or "mount"), "pivot": mv(b["pivot"])}
            if b.get("rotation"):
                nb["rotation"] = b["rotation"]
            cubes = []
            for c in b["cubes"]:
                nc = dict(c, origin=mv(c["origin"]), uv=[c["uv"][0], c["uv"][1] + y_off])
                if "pivot" in c:
                    nc["pivot"] = mv(c["pivot"])
                cubes.append(nc)
            if cubes:
                nb["cubes"] = cubes
            extra_bones.append(nb)
        y_off += H
    tw_full, th_full = (max(tw, 256), y_off) if borrowed else (tw, th)

    def with_borrowed(img, key):
        """Our painted texture on the full-size canvas, with the borrowed footprints (variant `key`) pasted below."""
        if not borrowed:
            return img
        out = Image.new("RGBA", (tw_full * k, th_full * k))
        out.paste(img, (0, 0))
        for bw, src, yo in borrowed:
            f = HERE / "borrowed" / f"{bw['src']}{key}.png"
            if f.exists():
                part = Image.open(f).convert("RGBA")
                out.paste(part.resize((part.size[0] * k, part.size[1] * k), Image.NEAREST), (0, yo * k))
        return out
    tex_dir = RES / "assets" / MOD / "textures" / "pokemon" / fold
    tex_dir.mkdir(parents=True, exist_ok=True)
    tex = lambda n: f"{MOD}:textures/pokemon/{fold}/{n}.png"
    layers = {"": [], "_shiny": []}                         # resolver layers per variant (glow, translucent shell)
    for variant, sfx in ((None, ""), ("shiny", "_shiny")):
        img, glow = m.paint(tw, th, variant, k=k)
        img = with_borrowed(img, sfx)
        glow = with_borrowed(glow, "_emissive" + sfx) if borrowed else glow
        a = np.array(img)
        shell = (a[..., 3] > 0) & (a[..., 3] < 255)        # texels painted part-transparent: the translucent layer
        g = np.array(glow)
        if g[..., 3].any():
            for f, mul in enumerate((1.0, 0.86, 0.94)):        # the glow flickers a little
                gf = g.astype(float)
                gf[..., :3] *= mul
                Image.fromarray(gf.astype(np.uint8), "RGBA").save(tex_dir / f"{sp}{sfx}_glow_{f}.png", optimize=True)
            layers[sfx].append({"name": "cobbleeffort_glow", "emissive": True, "translucent": True,
                                "texture": {"frames": [tex(f"{sp}{sfx}_glow_{f}") for f in range(3)], "fps": 6, "loop": True}})
        if shell.any():
            s = np.zeros_like(a)
            s[shell] = a[shell]
            a[shell, 3] = 0
            Image.fromarray(s, "RGBA").save(tex_dir / f"{sp}{sfx}_shell.png", optimize=True)
            layers[sfx].append({"name": "cobbleeffort_shell", "translucent": True, "texture": tex(f"{sp}{sfx}_shell")})
        Image.fromarray(a, "RGBA").save(tex_dir / f"{sp}{sfx}.png", optimize=True)
    # forms that only change the texture (e.g. a type form): FORM_VARIANTS = [(aspect, variant key), ...]; each is
    # painted with variant=<key> and <key>_shiny, with its own glow layer when it glows
    form_vars = []
    for aspect, key in getattr(hand, "FORM_VARIANTS", []):
        for vkey, shiny in ((key, False), (f"{key}_shiny", True)):
            img, glow = m.paint(tw, th, vkey, k=k)
            Image.fromarray(np.array(img), "RGBA").save(tex_dir / f"{sp}_{vkey}.png", optimize=True)
            lay = []
            g = np.array(glow)
            if g[..., 3].any():
                Image.fromarray(g, "RGBA").save(tex_dir / f"{sp}_{vkey}_glow.png", optimize=True)
                lay.append({"name": "cobbleeffort_glow", "emissive": True, "translucent": True, "texture": tex(f"{sp}_{vkey}_glow")})
            form_vars.append({"aspects": [aspect] + (["shiny"] if shiny else []), "texture": tex(f"{sp}_{vkey}"),
                              "layers": lay})
    names = [b["name"] for b in m.bones if b["parent"] is not None]
    piv = {b["name"]: b["pivot"] for b in m.bones}
    legs = [n for n in names if n.startswith("leg")]
    top = getattr(hand, "HEIGHT", None) or max(b.lo[1] + b.size[1] for b in m.boxes)
    # Cobblemon multiplies the hitbox by baseScale: HITBOX is in model units, like the model itself
    model_h, box_h = top * hand.SCALE / 16, hand.HITBOX[1] * hand.SCALE
    if not 0.5 * model_h <= box_h <= max(1.5 * model_h, 0.3):             # (tiny ones may be a bit bigger)
        raise SystemExit(f"{sp}: hitbox {box_h:.2f} blocks tall in game but the model is {model_h:.2f} "
                         f"(HITBOX is scaled by SCALE)")
    root = m.bones[0]["name"]
    extra = [{"name": "locator_root", "parent": root, "pivot": [0, 0, 0]},
             {"name": "locator_top", "parent": root, "pivot": [0, float(top), 0]}]
    # LOCATORS = {name: (parent bone, pivot)}: e.g. "seat_1" where another mod's riding data seats the rider
    extra += [{"name": n, "parent": par, "pivot": [float(v) for v in pv]} for n, (par, pv) in getattr(hand, "LOCATORS", {}).items()]
    bedrock = RES / "assets" / MOD / "bedrock" / "pokemon"
    write_json(bedrock / "models" / fold / f"{sp}.geo.json", m.geo(tw_full, th_full, f"geometry.{sp}", extra + extra_bones))
    write_json(bedrock / "animations" / fold / f"{group_of(sp)}.animation.json",
               animations(group_of(sp), getattr(hand, "KIND", "quadruped"), getattr(hand, "ANIM", {}), names, legs, piv))
    write_json(bedrock / "posers" / fold / f"{sp}.json", poser(group_of(sp), sp, top, hand.SCALE, names))
    print(f"{sp}: {len(m.boxes)} cubes, texture {tw}x{th} (x{k}), {top} units tall, bones {names}")
    return {"tex": tex, "layers": layers, "form_vars": form_vars, "top": top, "names": names}


DATA_ONLY = False      # --data-only: keep the models, textures and resolvers already written; rebuild the data


def reuse_model(sp, cfg):
    """--data-only: take the layers from the resolvers the last full build wrote (models and textures stay)."""
    rdir = RES / "assets" / MOD / "bedrock" / "pokemon" / "resolvers" / folder(sp)
    v = json.loads((rdir / f"0_{sp}_base.json").read_text())["variations"]
    shiny = lambda vs: next((x.get("layers", []) for x in vs if x.get("aspects") == ["shiny"] or x.get("aspects", [])[-1:] == ["shiny"]), [])
    cfg["layers"] = {"": v[0].get("layers", []), "_shiny": shiny(v)}
    cfg["form_layers"] = {}
    for n, (aspect, mod_name) in enumerate(cfg.get("form_models", []), 1):
        fhand = model_module(mod_name)
        for f in cfg.get("forms", []):
            if aspect in f.get("aspects", []):
                f["baseScale"] = fhand.SCALE
                f["hitbox"] = {"width": fhand.HITBOX[0], "height": fhand.HITBOX[1], "fixed": False}
        fv = json.loads((rdir / f"{n}_{mod_name}.json").read_text())["variations"]
        cfg["form_layers"][mod_name] = {"": fv[0].get("layers", []), "_shiny": shiny(fv)}


def build_model(sp):
    cfg = SPECIES[sp]
    hand = model_module(sp)
    cfg.update(scale=hand.SCALE, hitbox=hand.HITBOX, look=hand.LOOK)
    base_res = RES / "assets" / MOD / "bedrock" / "pokemon" / "resolvers" / folder(sp) / f"0_{sp}_base.json"
    if DATA_ONLY and base_res.exists():                    # (a new species has no model yet: it is built below)
        reuse_model(sp, cfg)
        pf = RES / "assets" / MOD / "bedrock" / "pokemon" / "posers" / folder(sp) / f"{sp}.json"
        if sp in DIGI_SIZES and "digimon" in cfg.get("labels", []) and pf.exists():   # Digimon: rescaled to lore size
            pz = json.loads(pf.read_text())
            fresh = poser("x", sp, hand.HITBOX[1] * 16, hand.SCALE, [])
            keys = ("portraitScale", "portraitTranslation", "profileScale", "profileTranslation")
            if any(pz.get(k) != fresh[k] for k in keys):
                pz.update({k: fresh[k] for k in keys})
                write_json(pf, pz)
        return
    r = write_model_assets(sp, hand, folder(sp))
    tex, layers = r["tex"], r["layers"]
    cfg["layers"] = layers
    cfg["model_height"] = r["top"]
    write_json(RES / "assets" / MOD / "bedrock" / "pokemon" / "resolvers" / folder(sp) / f"0_{sp}_base.json", {
        "species": f"{MOD}:{sp}", "order": 0,
        "variations": [
            {"aspects": [], "poser": f"{MOD}:{sp}", "model": f"{MOD}:{sp}.geo", "texture": tex(sp), "layers": layers[""]},
            {"aspects": ["shiny"], "texture": tex(f"{sp}_shiny"), **({"layers": layers["_shiny"]} if layers["_shiny"] else {})},
        ] + r["form_vars"]})
    # forms with a model of their own (e.g. a battle-only form like Wishiwashi's School): [(aspect, module)], each
    # written next to the species' own model, its resolver one order up; the form takes the module's size and hitbox
    cfg["form_layers"] = {}
    for n, (aspect, mod_name) in enumerate(cfg.get("form_models", []), 1):
        fhand = model_module(mod_name)
        fr = write_model_assets(mod_name, fhand, folder(sp))
        cfg["form_layers"][mod_name] = fr["layers"]
        for f in cfg.get("forms", []):
            if aspect in f.get("aspects", []):
                f["baseScale"] = fhand.SCALE
                f["hitbox"] = {"width": fhand.HITBOX[0], "height": fhand.HITBOX[1], "fixed": False}
        write_json(RES / "assets" / MOD / "bedrock" / "pokemon" / "resolvers" / folder(sp) / f"{n}_{mod_name}.json", {
            "species": f"{MOD}:{sp}", "order": n,
            "variations": [
                {"aspects": [aspect], "poser": f"{MOD}:{mod_name}", "model": f"{MOD}:{mod_name}.geo",
                 "texture": fr["tex"](mod_name), "layers": fr["layers"][""]},
                {"aspects": [aspect, "shiny"], "texture": fr["tex"](f"{mod_name}_shiny"), "layers": fr["layers"]["_shiny"]}]})


def species_json(sp):
    c = SPECIES[sp]
    d = {
        "implemented": True, "nationalPokedexNumber": c["dex"], "name": ascii_name(c["name"]), "primaryType": c["types"][0],
    }
    if len(c["types"]) > 1:
        d["secondaryType"] = c["types"][1]
    d.update({
        "maleRatio": c.get("male", 0.5), "height": c["height"], "weight": c["weight"], "pokedex": [f"{MOD}.species.{sp}.desc"],
        "labels": ["cobbleeffort", "custom"] + c.get("labels", []), "aspects": [], "abilities": c["abilities"], "eggGroups": c["egg_groups"],
        "baseStats": c["stats"], "evYield": c["ev"], "baseExperienceYield": c["exp"],
        "experienceGroup": c.get("growth", "medium_slow"),
        "catchRate": c["catch"], "eggCycles": 20, "baseFriendship": c["friendship"],
        "shoulderMountable": c["shoulder"], "baseScale": c["scale"],
        "hitbox": {"width": c["hitbox"][0], "height": c["hitbox"][1], "fixed": False},
        "behaviour": {
            "resting": {"canSleep": True, "willSleepOnBed": True, "times": ["day"], "drowsyChance": 0.0014,
                        "rouseChance": 0.0042},
            "moving": {"walk": {"walkSpeed": c["walk"]},
                       "swim": ({"avoidsWater": False, "canSwimInWater": True, "swimSpeed": 0.4,
                                 "canBreatheUnderwater": True} if c.get("aquatic") else
                                {"avoidsWater": False, "canSwimInWater": True, "swimSpeed": 0.3} if c.get("swims")
                                else {"avoidsWater": True, "canSwimInWater": False}),
                       **({"fly": {"canFly": True, "flySpeedHorizontal": "0.4"}} if c.get("fly") else {})},
            "combat": {"willDefendOwner": True, "willDefendSelf": sp != "cavitot"},
        },
        "drops": {"amount": 2, "entries": [
            {**(item if isinstance(item, dict) else {"item": item}), **({"quantityRange": q} if q else {}),
             **({"percentage": p} if p else {})}
            for item, q, p in c["drops"]]},
        "moves": [f"{lv}:{mv}" for lv, mv in c["moves"]] + [f"egg:{m}" for m in c["egg"]] + [f"tm:{m}" for m in c["tm"]],
    })
    if c.get("forms"):                                      # forms picked by aspects (e.g. a type form from a cosmetic)
        d["forms"] = c["forms"]
    if c.get("evolve_stone"):                               # evolves when an item is used on it (e.g. a Thunder Stone)
        to, item, learn, *more = c["evolve_stone"]
        d["evolutions"] = [{"id": f"{sp}_{to}", "variant": "item_interact", "result": f"{MOD}:{to}",
                            "consumeHeldItem": False, "learnableMoves": learn, "requiredContext": item,
                            **({"requirements": more[0]} if more else {})}]
    elif c["evolve"]:
        to, lv, learn, *more = c["evolve"]
        rid = lambda t: t if ":" in t else f"{MOD}:{t}"       # another mod's species keeps its namespace
        d["evolutions"] = [{"id": f"{sp}_{to.split(':')[-1]}", "variant": "level_up", "result": rid(to), "consumeHeldItem": bool(c.get("consume")),
                            "learnableMoves": learn,
                            "requirements": [{"variant": "level", "minLevel": lv}] + (more[0] if more else [])}]
        for n, (to2, lv2, learn2, *more2) in enumerate(c.get("evolve_alt", []), 2):   # other routes (e.g. another item)
            d["evolutions"].append({"id": f"{sp}_{to2.split(':')[-1]}_{n}", "variant": "level_up", "result": rid(to2),
                                    "consumeHeldItem": bool(c.get("consume")), "learnableMoves": learn2,
                                    "requirements": [{"variant": "level", "minLevel": lv2}] + (more2[0] if more2 else [])})
        for n, (to3, item3, learn3, *more3) in enumerate(c.get("evolve_items", []), 50):   # used items (Digi-Eggs)
            d["evolutions"].append({"id": f"{sp}_{to3.split(':')[-1]}_{n}", "variant": "item_interact", "result": rid(to3),
                                    "consumeHeldItem": False, "learnableMoves": learn3, "requiredContext": item3,
                                    **({"requirements": more3[0]} if more3 else {})})
        if c.get("consume"):
            # Cobblemon takes the held item as soon as it OFFERS the evolution (the Evolve button), then drops offers
            # whose requirements stop passing unless they're permanent: like its own Happiny/Oval Stone evolution
            for e in d["evolutions"]:
                e["permanent"] = True
    pre = [s for s, o in SPECIES.items() if (o["evolve"] and o["evolve"][0] == sp)
           or (o.get("evolve_stone") and o["evolve_stone"][0] == sp)
           or any(e[0] == sp for e in o.get("evolve_alt", []))]
    if c.get("pre"):                                        # evolves from another mod's form (e.g. a regional one)
        d["preEvolution"] = c["pre"]
    elif pre:
        d["preEvolution"] = f"{MOD}:{pre[0]}"
    return d


EGG_GROUPS = {"monster", "water_1", "bug", "flying", "field", "fairy", "grass", "human_like", "water_3", "mineral",
              "amorphous", "water_2", "ditto", "dragon", "undiscovered"}


def check(showdown):
    """Every move and ability must exist in Cobblemon's Showdown (data/moves.js, data/abilities.js)."""
    import re
    import zipfile
    z = zipfile.ZipFile(showdown)
    ids = lambda f: set(re.findall(r"^  ([a-z0-9]+): \{", z.read(f).decode(), re.M))
    moves, abilities = ids("data/moves.js"), ids("data/abilities.js")
    bad = []
    for sp, c in SPECIES.items():
        evo_moves = (c["evolve"][2] if c["evolve"] else []) + (c["evolve_stone"][2] if c.get("evolve_stone") else [])
        for mv in [m for _, m in c["moves"]] + c["tm"] + c["egg"] + evo_moves:
            if mv not in moves and mv not in CUSTOM_MOVES and mv not in EXTERNAL_MOVES:
                bad.append(f"{sp}: move {mv}")
        for eg in c["egg_groups"]:                           # Cobblemon's EggGroup ids (a wrong one stops the server)
            if eg not in EGG_GROUPS:
                bad.append(f"{sp}: egg group {eg}")
        for ab in c["abilities"]:
            if ab.removeprefix("h:") not in abilities and ab.removeprefix("h:") not in CUSTOM_ABILITIES:
                bad.append(f"{sp}: ability {ab}")
    if bad:
        raise SystemExit("unknown in Showdown: " + ", ".join(bad))


def is_digimon(sp):
    return "digimon" in SPECIES[sp].get("labels", [])


def is_encore(sp):
    return "encore" in SPECIES[sp].get("labels", [])


def remove_core_copy(sp, core_lang):
    """Everything a Digimon used to have in the core jar (before it moved to CobbleEffort: Digital)."""
    import shutil
    a = CORE_RES / "assets" / MOD
    for kind in ("textures/pokemon", "bedrock/pokemon/models", "bedrock/pokemon/posers", "bedrock/pokemon/animations",
                 "bedrock/pokemon/resolvers"):
        d = a / kind / folder(sp)
        if d.is_dir():
            shutil.rmtree(d)
    d = CORE_RES / "data" / MOD
    for f in list((d / "species").glob(f"*/{sp}.json")) + [d / "spawn_pool_world" / f"{sp}.json",
                                                          d / "dex_entries" / "pokemon" / f"{sp}.json"]:
        f.unlink(missing_ok=True)
    for k in (f"{MOD}.species.{sp}.name", f"{MOD}.species.{sp}.desc"):
        core_lang.pop(k, None)


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--showdown", type=Path, help="Cobblemon's data/cobblemon/showdown.zip: check moves and abilities")
    ap.add_argument("--data-only", action="store_true",
                    help="keep the written models/textures/resolvers, rebuild data (new species still get models)")
    args = ap.parse_args()
    global DATA_ONLY
    DATA_ONLY = args.data_only
    if args.showdown:
        check(args.showdown)
    global RES
    data = RES / "data" / MOD
    lang_path = RES / "assets" / MOD / "lang" / "en_us.json"
    lang = json.loads(lang_path.read_text())
    core_lang = lang
    dlang_path = DIGI_RES / "assets" / DIGI_NS / "lang" / "en_us.json"
    dlang = json.loads(dlang_path.read_text())
    elang_path = ENCORE_RES / "assets" / ENCORE_NS / "lang" / "en_us.json"      # (make_encore.py writes the discs')
    elang = json.loads(elang_path.read_text()) if elang_path.exists() else {}
    manifest, readme = [], []
    for sp, c in SPECIES.items():
        digi = is_digimon(sp)
        if digi:
            remove_core_copy(sp, core_lang)
        enc = is_encore(sp)
        RES = DIGI_RES if digi else ENCORE_RES if enc else CORE_RES
        data = RES / "data" / MOD
        lang = dlang if digi else elang if enc else core_lang
        build_model(sp)
        for stale in (data / "species").glob(f"*/{sp}.json"):      # a species that moved to another line's folder
            if stale.parent.name != c["line"]:
                stale.unlink()
        write_json(data / "species" / c["line"] / f"{sp}.json", species_json(sp))
        for rel, content in c.get("data_files", {}).items():   # extra data files (features, MoLang callbacks)
            out = RES / "data" / rel
            out.parent.mkdir(parents=True, exist_ok=True)
            if isinstance(content, str):
                out.write_text(content)
            else:
                write_json(out, content)
        if c.get("evolves_from"):                          # another mod's species evolves into ours (Cobblemon appends)
            target, name, evo = c["evolves_from"]
            write_json(data / "species_additions" / f"{name}.json",
                       {"target": target, "evolutions": evo if isinstance(evo, list) else [evo]})
        spawns = [dict(s, pokemon=f"{MOD}:{sp}") for s in c["spawns"]]
        pool = data / "spawn_pool_world" / f"{sp}.json"
        if spawns:
            write_json(pool, {"enabled": True, "neededInstalledMods": [], "neededUninstalledMods": [], "spawns": spawns})
        elif pool.exists():
            pool.unlink()
        write_json(data / "dex_entries" / "pokemon" / f"{sp}.json", {
            "id": f"{MOD}:{sp}", "speciesId": f"{MOD}:{sp}", "displayAspects": [], "conditionAspects": [],
            "forms": [{"displayForm": "Normal", "unlockForms": ["Normal"]}], "variations": []})
        lang[f"{MOD}.species.{sp}.name"] = c["name"]
        lang[f"{MOD}.species.{sp}.desc"] = c["entry"]
        for sfx in ("", "_shiny"):
            lay = [{"original": None, "emissive": bool(l.get("emissive")),
                    "retextured": (l["texture"]["frames"][0] if isinstance(l["texture"], dict) else l["texture"])}
                   for l in c["layers"][sfx]]
            manifest.append({"species": f"{sp}{sfx}", "folder": folder(sp), "model": f"{MOD}:{sp}.geo", "original": None,
                             "retextured": f"{MOD}:textures/pokemon/{folder(sp)}/{sp}{sfx}.png", "layers": lay})
        for mod_name, fl in c.get("form_layers", {}).items():     # forms with their own model
            for sfx in ("", "_shiny"):
                lay = [{"original": None, "emissive": bool(l.get("emissive")),
                        "retextured": (l["texture"]["frames"][0] if isinstance(l["texture"], dict) else l["texture"])}
                       for l in fl[sfx]]
                manifest.append({"species": f"{mod_name}{sfx}", "folder": folder(sp), "model": f"{MOD}:{mod_name}.geo",
                                 "original": None, "layers": lay,
                                 "retextured": f"{MOD}:textures/pokemon/{folder(sp)}/{mod_name}{sfx}.png"})
        types = " / ".join(t.title() for t in c["types"])
        st = c["stats"]
        if digi or enc:                                      # Digimon / Encore are listed in their add-ons, not here
            (TOOLS / "readme" / f"_new_{sp}.json").unlink(missing_ok=True)
            continue
        write_json(TOOLS / "readme" / f"_new_{sp}.json", {
            "dex": c["dex"], "name": c["name"], "types": types, "ability": c["ability_names"], "look": c["look"],
            "entry": c["entry"], "how": c["how"],
            "stats": [st["hp"], st["attack"], st["defence"], st["special_attack"], st["special_defence"], st["speed"]]})
        readme.append(c)
    RES, data, lang = CORE_RES, CORE_RES / "data" / MOD, core_lang
    for mid, mv in CUSTOM_MOVES.items():
        if mv.get("digital"):                                # a Digimon's signature move ships with the Digimon
            (CORE_RES / "data" / MOD / "moves" / f"{mid}.js").unlink(missing_ok=True)
            for k in (f"cobblemon.move.{mid}", f"cobblemon.move.{mid}.desc"):
                core_lang.pop(k, None)
            data, lang = DIGI_RES / "data" / MOD, dlang
        elif mv.get("encore"):                               # Music moves and the singers' signatures: Encore's jar
            data, lang = ENCORE_RES / "data" / MOD, elang
        else:
            data, lang = CORE_RES / "data" / MOD, core_lang
        if "js" in mv:                                       # a whole move of our own (with its own condition)
            js = mv["js"]
        else:                                                # a twist on an existing move
            fields = {k: v for k, v in mv.items() if k not in ("base", "lang", "digital", "encore")}
            fields.update(isNonstandard=None, zMove={"basePower": 140}, maxMove={"basePower": 130})
            js = f'Object.assign({{}}, Dex.data.Moves["{mv['base']}"], {json.dumps(fields)})\n'
        lang.update(mv.get("battle", {}))
        (data / "moves").mkdir(parents=True, exist_ok=True)
        (data / "moves" / f"{mid}.js").write_text(js)
        lang[f"cobblemon.move.{mid}"] = mv["name"]
        lang[f"cobblemon.move.{mid}.desc"] = mv["lang"]
    enc_moves = {mid for mid, mv in CUSTOM_MOVES.items() if mv.get("encore")}   # Encore's moves since dropped
    for f in (ENCORE_RES / "data" / MOD / "moves").glob("*.js"):
        if f.stem not in enc_moves:
            f.unlink()
    for k in [k for k in elang if k.startswith("cobblemon.move.")]:
        if k.split(".")[2] not in enc_moves:
            elang.pop(k)
    data, lang = CORE_RES / "data" / MOD, core_lang
    for aid, ab in CUSTOM_ABILITIES.items():
        adata, alang = (ENCORE_RES / "data" / MOD, elang) if ab.get("encore") else (data, lang)
        (adata / "abilities").mkdir(parents=True, exist_ok=True)
        (adata / "abilities" / f"{aid}.js").write_text(ab["js"])
        alang[f"cobblemon.ability.{aid}"] = ab["name"]
        alang[f"cobblemon.ability.{aid}.desc"] = ab["lang"]
        alang.update(ab.get("battle", {}))
    for name, order, key, mons in STARTER_CATEGORIES:
        write_json(data / "starters" / f"{key}.json", {
            "name": name, "order": order, "displayName": f"cobblemon.starterselection.category.{key}",
            "pokemon": [f"{m} level=10" for m in mons]})
    for key, (name, order, mons) in (("cobbleeffort", OUR_STARTERS), ("afakemon", FAKEMON_STARTERS),
                                      ("afakemon2", FAKEMON_STARTERS_2)):
        write_json(data / "starters" / f"{key}.json", {
            "name": name, "order": order, "displayName": f"cobbleeffort.starterselection.category.{key}",
            "pokemon": [f"{m} level=10" for m in mons]})
    import fossils                                           # fossil items, structures and Cobblemon fossil entries
    fossils.build(lang)
    import nests                                             # nest structures (the pinbirds spawn at theirs)
    nests.build(lang)
    manifest += gi.build(lang, SPECIES, model_module, write_model_assets)                     # Sawk/Throh/Kiq Gi forms, the Master's Gi, the dojo
    _tufts.build(lang)                                       # Aetherim's elemental tufts (cosmetic items + named tufts)
    import subprocess                                       # the creative tab's item list (fossils, tufts, collections)
    subprocess.run([sys.executable, str(HERE.parent / "make_creative_tab.py")], check=True)
    lang["cobbleeffort.starterselection.category.cobbleeffort"] = "CobbleEffort"
    lang["cobbleeffort.starterselection.category.afakemon"] = "A. Fakemon"
    lang["cobbleeffort.starterselection.category.afakemon2"] = "A. Fakemon II"
    lang["cobblemon.ui.pokedex.region.cobbleeffort"] = "CobbleEffort"
    write_json(lang_path, dict(sorted(lang.items())))
    write_json(data / "dexes" / "cobbleeffort.json", {
        "type": "cobblemon:simple_pokedex_def", "id": f"{MOD}:cobbleeffort", "sortOrder": 30,
        "entries": [f"{MOD}:{sp}" for sp in sorted(SPECIES, key=lambda s: SPECIES[s]["dex"])
                    if not is_digimon(sp) and not is_encore(sp)]})
    # the Digimon's own Pokédex, added by the Digital jar (its own dex_additions path, so neither jar overrides the other)
    ddata = DIGI_RES / "data" / MOD
    write_json(ddata / "dexes" / "digimon.json", {
        "type": "cobblemon:simple_pokedex_def", "id": f"{MOD}:digimon", "sortOrder": 31,
        "entries": [f"{MOD}:{sp}" for sp in sorted(SPECIES, key=lambda s: SPECIES[s]["dex"]) if is_digimon(sp)]})
    write_json(DIGI_RES / "data" / DIGI_NS / "dex_additions" / "national.json",
               {"dexId": "cobblemon:national", "entries": [f"{MOD}:digimon"]})
    dlang["cobblemon.ui.pokedex.region.digimon"] = "Digimon"
    write_json(dlang_path, dict(sorted(dlang.items())))
    digital_readme([sp for sp in sorted(SPECIES, key=lambda s: SPECIES[s]["dex"]) if is_digimon(sp)])
    import digital_check                                     # the Digital tree has no validateData of its own
    digital_check.run(DIGI_RES, MOD)
    encore_out([sp for sp in sorted(SPECIES, key=lambda s: SPECIES[s]["dex"]) if is_encore(sp)], elang, elang_path)
    digital_check.run(ENCORE_RES, MOD)
    write_json(data / "dex_additions" / "national.json", {"dexId": "cobblemon:national", "entries": [f"{MOD}:cobbleeffort"]})
    write_json(TOOLS / "preview" / "manifest_newmons.json", manifest)
    readme_table(readme)


def encore_out(sps, elang, elang_path):
    """CobbleEffort: Encore's own Pokédex (added to the national one from its own namespace), lang and the species
    list in encore/README.txt (between its "-- Encore Pokémon (generated) --" and "-- end --" lines)."""
    edata = ENCORE_RES / "data" / MOD
    write_json(edata / "dexes" / "encore.json", {"type": "cobblemon:simple_pokedex_def", "id": f"{MOD}:encore",
                                                 "sortOrder": 32, "entries": [f"{MOD}:{sp}" for sp in sps]})
    write_json(ENCORE_RES / "data" / ENCORE_NS / "dex_additions" / "national.json",
               {"dexId": "cobblemon:national", "entries": [f"{MOD}:encore"]})
    elang["cobblemon.ui.pokedex.region.encore"] = "Encore"
    write_json(elang_path, dict(sorted(elang.items())))
    out = ROOT / "encore" / "README.txt"
    if not out.exists():
        return
    lines = []
    for sp in sps:
        c = SPECIES[sp]
        st = c["stats"]
        if sp == "omnitone":                                 # the secret stays secret
            lines.append(f"#{c['dex']} ???: a secret singer, for those who find the secret disc.")
            continue
        lines.append(f"#{c['dex']} {c['name']} ({' / '.join(t.title() for t in c['types'])}): {c['ability_names']}; "
                     f"{st['hp']}/{st['attack']}/{st['defence']}/{st['special_attack']}/{st['special_defence']}/"
                     f"{st['speed']}")
        lines.append(f"    {c['look'][0].upper() + c['look'][1:]}.")
        lines += [f"    {h}" for h in c["how"]]
    text = out.read_text()
    a = text.index("-- Encore Pokémon (generated) --")
    b = text.index("-- end --", a)
    out.write_text(text[:a] + "-- Encore Pokémon (generated) --\n" + "\n".join(lines) + "\n" + text[b:])


def digital_readme(sps):
    """The Digimon list in CobbleEffort: Digital's README, between its "-- Digimon --" markers."""
    path = ROOT / "digital" / "README.txt"
    text = path.read_text()
    a, b = "-- Digimon (generated) --", "-- end of the Digimon list --"
    rows = []
    for sp in sps:
        c = SPECIES[sp]
        rows.append(f"#{c['dex']} {c['name']} ({' / '.join(t.title() for t in c['types'])}): {' '.join(c['how'])}")
    path.write_text(text[:text.index(a) + len(a)] + "\n" + "\n".join(rows) + "\n" + text[text.index(b):])


def readme_table(cfgs):
    """The new-Pokémon table in README.md, between its <!-- newmons --> markers."""
    path = ROOT / "README.md"
    text = path.read_text()
    a, b = "<!-- newmons:start -->", "<!-- newmons:end -->"
    rows = ["| # | Pokémon | Types | Abilities | HP / Atk / Def / SpA / SpD / Spe | Height / Weight | How to get it | Pokédex |",
            "|---|---|---|---|---|---|---|---|"]
    for c in cfgs:
        st = c["stats"]
        nums = " / ".join(str(st[k]) for k in ("hp", "attack", "defence", "special_attack", "special_defence", "speed"))
        inches = round(c["height"] * 10 / 2.54)
        size = f"{inches // 12}'{inches % 12}\" ({c['height'] / 10:g} m) / {c['weight'] / 10:g} kg"
        rows.append(f"| {c['dex']} | **{c['name']}** | {' / '.join(t.title() for t in c['types'])} | {c['ability_names']} | "
                    f"{nums} | {size} | {' '.join(c['how'])} | {c['entry']} |")
    path.write_text(text[:text.index(a) + len(a)] + "\n" + "\n".join(rows) + "\n" + text[text.index(b):])


if __name__ == "__main__":
    main()
