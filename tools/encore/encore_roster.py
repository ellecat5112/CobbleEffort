"""CobbleEffort: Encore's roster (the user's request): Melodroid, a plain grey singing robot tied to Meloetta and the
paradox Pokémon, evolves into one singer per type (all 18 + Distortion's Shadow and Crystal), each inspired by a
singing-synthesizer voice (Vocaloid, UTAU, CeVIO, Synthesizer V and fan voices), when it is out of its ball within 20
blocks of a jukebox playing that voice's evolution song. Three discs per voice (+ one secret disc) play ORIGINAL
stand-in tunes composed by tools/encore/compose.py in each voice's style, labelled with the song they stand in for;
players can put the real recordings in with a resource pack (README). Every evolution is Music + its type and knows
a signature move named after the evolution song.

One source of truth for tools/encore/make_encore.py (discs, songs, audio), tools/newmons/build.py (species, moves)
and the models (tools/newmons/models/<species>.py on _singer.py).
"""
from __future__ import annotations

NS = "cobbleeffort_encore"

# a song: (slug, title, bpm, mode, groove); the first is the evolution song and names the signature move
# modes: major, minor, dorian, mixo, phrygian, harmonic, yo (Japanese pentatonic), insen, pmajor, pminor
# grooves: pop, rock, electro, ballad, swing, waltz, metal, disco, chant, march, trap
VOICES = [
    dict(key="miku", voice="Hatsune Miku", type="water", species="mikumarine", name="Mikumarine", dex=3250,
         colour=(57, 197, 187), stats=(90, 60, 70, 110, 105, 90), ability="swiftswim",
         songs=[("world_is_mine", "World is Mine", 140, "major", "pop"),
                ("senbonzakura", "Senbonzakura", 154, "yo", "rock"),
                ("melt", "Melt", 124, "major", "ballad")],
         timbre="bright", register=12,
         sig=dict(id="worldismine", base="sparklingaria", category="Special", basePower=90, accuracy=100, pp=10,
                  secondary={"chance": 30, "self": {"boosts": {"spa": 1}}},
                  desc="Has a 30% chance to raise the user's Special Attack by 1.",
                  lang="The user sings like the princess of the whole world, a tidal wave of song. It may raise the "
                       "user's Sp. Atk stat.")),
    dict(key="teto", voice="Kasane Teto", type="fire", species="tetoblaze", name="Tetoblaze", dex=3251,
         colour=(214, 56, 76), stats=(80, 100, 70, 105, 70, 100), ability="flashfire",
         songs=[("birdbrain", "Birdbrain", 150, "major", "electro"),          # (the user's picks, Encore 0.1.1)
                ("machine_love", "Machine Love", 122, "dorian", "disco"),
                ("spoken_for", "Spoken For", 136, "minor", "pop")],
         timbre="nasal", register=7,
         sig=dict(id="birdbrain", base="torchsong", category="Special", basePower=85, accuracy=100, pp=10,
                  desc="Has a 100% chance to raise the user's Special Attack by 1.",
                  lang="The user sings a giddy, bird-brained tune so loud it sets the air alight. This raises the "
                       "user's Sp. Atk stat.")),
    dict(key="neru", voice="Akita Neru", type="electric", species="neruvolt", name="Neruvolt", dex=3252,
         colour=(240, 200, 40), stats=(65, 60, 65, 120, 85, 130), ability="motordrive",
         songs=[("gocha_gocha_urusee", "Gocha Gocha Urusee!", 166, "minor", "metal"),
                ("tsumanne", "Tsumanne?", 136, "dorian", "electro"),
                ("ok_green_is_the_enemy", "Okay, Green Is the Enemy", 150, "phrygian", "rock")],
         timbre="nasal", register=9,
         sig=dict(id="gochagochaurusee", base="overdrive", category="Special", basePower=90, accuracy=100, pp=10,
                  secondary={"chance": 30, "status": "par"},
                  desc="Hits adjacent foes. Has a 30% chance to paralyze the target.",
                  lang="The user shrieks at its foes to shut up, a crackling wall of noise. It may leave them "
                       "paralyzed.")),
    dict(key="kaito", voice="KAITO", type="ice", species="kaitofrost", name="Kaitofrost", dex=3253,
         colour=(40, 90, 200), stats=(100, 75, 90, 105, 100, 55), ability="icebody",
         songs=[("snowman", "Snowman", 96, "major", "waltz"),
                ("thousand_year_solo", "Thousand Year Solo", 128, "harmonic", "ballad"),
                ("cantarella", "Cantarella", 112, "minor", "swing")],
         timbre="soft", register=-5,
         sig=dict(id="snowman", base="icebeam", category="Special", basePower=90, accuracy=100, pp=10,
                  flags={"protect": 1, "mirror": 1, "metronome": 1, "sound": 1, "bypasssub": 1},
                  desc="Has a 10% chance to freeze the target. Sound move.",
                  lang="The user sings a gentle winter song that builds a snowman round the target. It may freeze "
                       "the target.")),
    dict(key="rin", voice="Kagamine Rin", type="steel", species="rintanium", name="Rintanium", dex=3254,
         colour=(250, 220, 60), stats=(75, 95, 115, 95, 90, 55), ability="steelworker",
         songs=[("meltdown", "Meltdown", 150, "minor", "rock"),
                ("kokoro", "Kokoro", 92, "major", "ballad"),
                ("daughter_of_evil", "Daughter of Evil", 132, "harmonic", "march")],
         timbre="bright", register=10,
         sig=dict(id="meltdown", base="flashcannon", category="Special", basePower=95, accuracy=100, pp=10,
                  secondary={"chance": 20, "status": "brn"},
                  flags={"protect": 1, "mirror": 1, "metronome": 1, "sound": 1, "bypasssub": 1},
                  desc="Has a 20% chance to burn the target. Sound move.",
                  lang="The user's voice heats its steel body to melting point and pours it over the target. It may "
                       "leave the target with a burn.")),
    dict(key="len", voice="Kagamine Len", type="bug", species="lensect", name="Lensect", dex=3255,
         colour=(240, 200, 70), stats=(70, 105, 80, 95, 75, 100), ability="swarm",
         songs=[("paradichlorobenzene", "Paradichlorobenzene", 172, "phrygian", "metal"),
                ("butterfly_on_your_right_shoulder", "Butterfly on Your Right Shoulder", 136, "minor", "ballad"),
                ("servant_of_evil", "Servant of Evil", 126, "harmonic", "march")],
         timbre="bright", register=5,
         sig=dict(id="paradichlorobenzene", base="bugbuzz", category="Special", basePower=95, accuracy=100, pp=10,
                  desc="Has a 10% chance to lower the target's Special Defense by 1. Sound move.",
                  lang="The user buzzes a stinging, moth-repelling song. It may lower the target's Sp. Def stat.")),
    dict(key="luka", voice="Megurine Luka", type="fighting", species="lukariat", name="Lukariat", dex=3256,
         colour=(240, 150, 180), stats=(85, 125, 90, 75, 80, 70), ability="ironfist",
         songs=[("double_lariat", "Double Lariat", 140, "minor", "electro"),
                ("just_be_friends", "Just Be Friends", 132, "minor", "pop"),
                ("luka_luka_night_fever", "Luka Luka Night Fever", 128, "dorian", "disco")],
         timbre="soft", register=0,
         sig=dict(id="doublelariat", base="doublekick", category="Physical", basePower=50, accuracy=100, pp=10,
                  multihit=2, flags={"contact": 1, "protect": 1, "mirror": 1, "metronome": 1},
                  desc="Hits 2 times in one turn.",
                  lang="The user spins round and round with its arms out, striking the target twice in one turn.")),
    dict(key="meiko", voice="MEIKO", type="poison", species="meitoxin", name="Meitoxin", dex=3257,
         colour=(200, 40, 50), stats=(100, 110, 85, 85, 80, 65), ability="poisontouch",
         songs=[("evil_food_eater_conchita", "Evil Food Eater Conchita", 118, "harmonic", "swing"),
                ("jitterbug", "Jitterbug", 168, "mixo", "swing"),
                ("moonlight_children", "Moonlight Children", 104, "minor", "ballad")],
         timbre="soft", register=2,
         sig=dict(id="evilfoodeaterconchita", base="drainpunch", type="Poison", category="Physical", basePower=85,
                  accuracy=100, pp=10, drain=[1, 2],
                  flags={"contact": 1, "protect": 1, "mirror": 1, "heal": 1, "bite": 1, "metronome": 1},
                  desc="User recovers 50% of the damage dealt.",
                  lang="The user devours the target with a poisonous banquet of a bite. It restores half the damage "
                       "dealt to its own HP.")),
    dict(key="flower", voice="v flower", type="grass", species="vflorette", name="Vflorette", dex=3258,
         colour=(140, 70, 190), stats=(70, 70, 85, 110, 90, 100), ability="leafguard",
         songs=[("goodbye_declaration", "Goodbye Declaration", 160, "minor", "rock"),
                ("its_just_life", "It's Just Life", 140, "dorian", "pop"),
                ("baba_yaga", "Baba Yaga", 120, "phrygian", "trap")],
         timbre="breathy", register=4,
         sig=dict(id="goodbyedeclaration", base="voltswitch", type="Grass", category="Special", basePower=75,
                  accuracy=100, pp=20,
                  flags={"protect": 1, "mirror": 1, "metronome": 1, "sound": 1, "bypasssub": 1},
                  desc="User switches out after damaging the target. Sound move.",
                  lang="The user declares goodbye in a storm of petals, then switches places with a party "
                       "Pokémon.")),
    dict(key="gumi", voice="GUMI", type="ground", species="gumiquake", name="Gumiquake", dex=3259,
         colour=(110, 200, 70), stats=(95, 100, 90, 90, 80, 70), ability="sandforce",
         songs=[("echo", "Echo", 140, "minor", "electro"),
                ("mozaik_role", "Mozaik Role", 168, "minor", "rock"),
                ("matryoshka", "Matryoshka", 175, "phrygian", "rock")],
         timbre="nasal", register=6,
         sig=dict(id="echo", base="earthpower", category="Special", basePower=90, accuracy=100, pp=10,
                  flags={"protect": 1, "mirror": 1, "nonsky": 1, "metronome": 1, "sound": 1, "bypasssub": 1},
                  desc="Has a 10% chance to lower the target's Special Defense by 1. Sound move.",
                  lang="The user's voice echoes up through the ground under the target. It may lower the target's "
                       "Sp. Def stat.")),
    dict(key="akari", voice="Kizuna Akari", type="flying", species="akarigust", name="Akarigust", dex=3260,
         colour=(250, 190, 210), stats=(70, 80, 70, 105, 80, 120), ability="bigpecks",
         songs=[("kyofuu_all_back", "Kyofuu All Back", 140, "major", "pop"),
                ("lollipop_to_yobanaide", "Lollipop to Yobanaide", 120, "pmajor", "electro"),
                ("quiet_room", "quiet room", 96, "minor", "ballad")],
         timbre="bright", register=9,
         sig=dict(id="kyofuuallback", base="airslash", category="Special", basePower=85, accuracy=95, pp=15,
                  flags={"protect": 1, "mirror": 1, "distance": 1, "metronome": 1, "slicing": 1, "wind": 1, "sound": 1,
                         "bypasssub": 1},
                  desc="Has a 30% chance to make the target flinch. Sound and wind move.",
                  lang="The user sings up a howling gale that blows everything all the way back. It may make the "
                       "target flinch.")),
    dict(key="yukari", voice="Yuzuki Yukari", type="psychic", species="yukarimoon", name="Yukarimoon", dex=3261,
         colour=(160, 100, 200), stats=(70, 55, 75, 125, 105, 95), ability="synchronize",
         songs=[("tsukitabi", "Tsukitabi", 128, "dorian", "electro"),
                ("getsudatsu_sensation", "Getsudatsu Sensation", 186, "minor", "rock"),
                ("datura_and_apple", "Datura and Apple", 110, "harmonic", "waltz")],
         timbre="soft", register=5,
         sig=dict(id="tsukitabi", base="psychic", category="Special", basePower=90, accuracy=100, pp=10,
                  flags={"protect": 1, "mirror": 1, "metronome": 1, "sound": 1, "bypasssub": 1},
                  desc="Has a 10% chance to lower the target's Special Defense by 1. Sound move.",
                  lang="The user sings the target on a journey to the moon and back. It may lower the target's "
                       "Sp. Def stat.")),
    dict(key="ia", voice="IA", type="ghost", species="spectria", name="Spectria", dex=3262,
         colour=(240, 220, 230), stats=(65, 60, 80, 120, 100, 100), ability="cursedbody",
         songs=[("kagerou_days", "Kagerou Days", 200, "minor", "rock"),
                ("lost_time_memory", "Lost Time Memory", 205, "minor", "rock"),
                ("outer_science", "Outer Science", 180, "phrygian", "metal")],
         timbre="breathy", register=10,
         sig=dict(id="kageroudays", base="shadowball", category="Special", basePower=90, accuracy=100, pp=10,
                  secondary={"chance": 30, "boosts": {"accuracy": -1}},
                  flags={"protect": 1, "mirror": 1, "metronome": 1, "sound": 1, "bypasssub": 1},
                  desc="Has a 30% chance to lower the target's accuracy by 1. Sound move.",
                  lang="The user sings of the same summer day over and over, and a heat haze swallows the target. "
                       "It may lower the target's accuracy.")),
    dict(key="gakupo", voice="Kamui Gakupo", type="dragon", species="gakudrake", name="Gakudrake", dex=3263,
         colour=(120, 80, 180), stats=(80, 120, 85, 90, 70, 80), ability="roughskin",
         songs=[("dancing_samurai", "Dancing Samurai", 150, "insen", "rock"),
                ("bushido_romantika", "Bushido Romantika", 140, "yo", "march"),
                ("episode_0", "Episode 0", 136, "minor", "pop")],
         timbre="soft", register=-7,
         sig=dict(id="dancingsamurai", base="dragonclaw", category="Physical", basePower=90, accuracy=100, pp=15,
                  secondary={"chance": 30, "self": {"boosts": {"atk": 1}}},
                  flags={"contact": 1, "protect": 1, "mirror": 1, "metronome": 1, "dance": 1, "slicing": 1},
                  desc="Has a 30% chance to raise the user's Attack by 1. Dance move.",
                  lang="The user dances in with its blade drawn and cuts the target. It may raise the user's Attack "
                       "stat.")),
    dict(key="mayu", voice="MAYU", type="dark", species="mayumare", name="Mayumare", dex=3264,
         colour=(250, 220, 120), stats=(70, 110, 70, 100, 70, 105), ability="moxie",
         songs=[("lies_and_plushies", "Lies and Plushies", 146, "minor", "electro"),
                ("i_just_love_you", "I Just Love You", 160, "harmonic", "pop"),
                ("escape_from_dystopia", "Escape from Dystopia", 170, "phrygian", "rock")],
         timbre="breathy", register=11,
         sig=dict(id="liesandplushies", base="darkpulse", category="Special", basePower=90, accuracy=100, pp=15,
                  flags={"protect": 1, "mirror": 1, "distance": 1, "metronome": 1, "sound": 1, "bypasssub": 1},
                  desc="Has a 20% chance to make the target flinch. Sound move.",
                  lang="The user sings a sweet song full of lies while hugging a sinister plushie. It may make the "
                       "target flinch.")),
    dict(key="zunko", voice="Tohoku Zunko", type="normal", species="zunkotune", name="Zunkotune", dex=3265,
         colour=(120, 190, 90), stats=(110, 85, 85, 85, 85, 75), ability="scrappy",
         songs=[("ai_no_princess", "Ai no Princess", 136, "major", "pop"),
                ("green_white", "Green White", 112, "pmajor", "ballad"),
                ("zoom_down_cafe", "Zoom Down Cafe", 124, "mixo", "swing")],
         timbre="bright", register=7,
         sig=dict(id="ainoprincess", base="hypervoice", category="Special", basePower=90, accuracy=100, pp=10,
                  target="normal", secondary={"chance": 30, "boosts": {"atk": -1}},
                  desc="Has a 30% chance to lower the target's Attack by 1. Sound move.",
                  lang="The user sings a sugary song of love, smiling sweetly. It may lower the target's Attack "
                       "stat.")),
    dict(key="lily", voice="Lily", type="rock", species="lilyrock", name="Lilyrock", dex=3266,
         colour=(250, 220, 110), stats=(85, 115, 115, 70, 70, 70), ability="solidrock",
         songs=[("collapsing_dystopia", "Collapsing Dystopia", 158, "phrygian", "metal"),
                ("lying_and_lying", "Lying and Lying", 148, "minor", "rock"),
                ("feel", "feel", 132, "major", "rock")],
         timbre="nasal", register=3,
         sig=dict(id="collapsingdystopia", base="rockslide", category="Physical", basePower=95, accuracy=90, pp=10,
                  target="normal", secondary={"chance": 30, "volatileStatus": "flinch"},
                  desc="Has a 30% chance to make the target flinch.",
                  lang="The user's power chords bring a whole city of stone crashing down on the target. It may "
                       "make the target flinch.")),
    dict(key="kafu", voice="KAFU", type="fairy", species="kafairy", name="Kafairy", dex=3267,
         colour=(210, 230, 250), stats=(75, 55, 85, 115, 115, 80), ability="cutecharm",
         songs=[("kyu_kurarin", "Kyu-kurarin", 120, "minor", "electro"),
                ("night_rule", "Night Rule", 110, "dorian", "trap"),
                ("social_distance", "Social Distance", 128, "minor", "pop")],
         timbre="breathy", register=8,
         sig=dict(id="kyukurarin", base="alluringvoice", category="Special", basePower=90, accuracy=100, pp=10,
                  desc="Confuses the target if its stats were raised this turn. Sound move.",
                  lang="The user sings in a quiet, wavering voice that makes the target's head spin. It confuses a "
                       "target that raised its stats this turn.")),
    dict(key="fukase", voice="Fukase", type="shadow", species="fukashade", name="Fukashade", dex=3268,
         colour=(220, 40, 60), stats=(80, 100, 75, 105, 75, 90), ability="pressure",
         songs=[("dead_end_street", "Dead End Street", 150, "phrygian", "trap"),
                ("hold_fire", "Hold Fire", 142, "minor", "rock"),
                ("a_happy_ending_nobody_knows", "A Happy Ending Nobody Knows", 100, "harmonic", "ballad")],
         timbre="growl", register=-2,
         sig=dict(id="deadendstreet", base="darkpulse", type="Shadow", category="Special", basePower=80, accuracy=100,
                  pp=10, secondary=None,
                  flags={"protect": 1, "mirror": 1, "distance": 1, "metronome": 1, "sound": 1, "bypasssub": 1},
                  desc="Shadow move: 2x on every non-Shadow Pokemon. Sound move.",
                  lang="The user sings the target down a dark street with no way out. Like every Shadow move, it's "
                       "super effective on any Pokémon that isn't a Shadow Pokémon.")),
    dict(key="seeu", voice="SeeU", type="crystal", species="seeuprism", name="Seeuprism", dex=3269,
         colour=(250, 210, 90), stats=(80, 60, 110, 105, 110, 60), ability="prismarmor",
         songs=[("i_fantasy", "I=Fantasy", 144, "major", "pop"),
                ("i_nightmare", "I=Nightmare", 150, "minor", "electro"),
                ("asteroid", "ASTEROiD", 156, "dorian", "rock")],
         timbre="bright", register=8,
         sig=dict(id="ifantasy", base="powergem", type="Crystal", category="Special", basePower=90, accuracy=100,
                  pp=15, flags={"protect": 1, "mirror": 1, "metronome": 1, "sound": 1, "bypasssub": 1},
                  desc="No additional effect. Sound move.",
                  lang="The user sings a fantasy of light that splits into dazzling crystal beams.")),
]

# the secret: no voice we know of, so its disc is an original meditation chant; it is never sold or crafted, only
# dropped (rarely) by Melodroid and its kin, and by Meloetta
SECRET = dict(key="secret", voice="Unknown Voice", type="psychic", species="omnitone", name="Omnitone", dex=3270,
              colour=(200, 120, 40), stats=(100, 70, 100, 120, 120, 70), ability="serenegrace",
              songs=[("inner_peace", "Inner Peace", 66, "pmajor", "chant")],
              timbre="chant", register=-12,
              sig=dict(id="innerpeace", category="Status", pp=5,
                       js=("{\n  num: -5031, accuracy: true, basePower: 0, category: \"Status\", name: \"Inner Peace\", pp: 5,"
                           "\n  priority: 0, flags: {snatch: 1, heal: 1, metronome: 1},\n  onHit(pokemon) {\n"
                           "    const healed = pokemon.hp < pokemon.maxhp && !!this.heal(this.modify(pokemon.maxhp, 0.5), pokemon);\n"
                           "    const boosted = !!this.boost({spa: 1, spd: 1}, pokemon);\n"
                           "    const cured = pokemon.cureStatus();\n    return healed || boosted || cured;\n  },\n"
                           "  secondary: null, target: \"self\", type: \"Psychic\", zMove: {effect: \"clearnegativeboost\"},\n"
                           "  contestType: \"Beautiful\",\n  desc: \"Heals the user by 50% of its max HP, cures its status and raises"
                           " its Special Attack and Special Defense by 1.\",\n  shortDesc: \"Heals 50%, cures status, +1 SpA and SpD.\",\n}\n"),
                       desc="Heals the user by 50% of its max HP, cures its status, raises its Sp. Atk and Sp. Def.",
                       lang="The user chants with a calm and kind heart. It heals itself by half its max HP, cures "
                            "its status condition and raises its Sp. Atk and Sp. Def stats."))

BASE = dict(species="melodroid", name="Melodroid", dex=3249)

ALL = VOICES + [SECRET]


def songs():
    """Every disc: (voice dict, index, slug, title, bpm, mode, groove), in a fixed order (their icon numbers)."""
    out = []
    for v in ALL:
        for i, (slug, title, bpm, mode, groove) in enumerate(v["songs"]):
            out.append((v, i, slug, title, bpm, mode, groove))
    return out


def song_id(v, slug):
    return f"{NS}:{v['key']}/{slug}"


def aspect(v, slug):
    """The forced aspect Distortion's EncoreJukebox gives a singer that hears this song."""
    return f"encore_{v['key']}_{slug}"
