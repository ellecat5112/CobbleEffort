"""CobbleEffort: Encore's discs: songs, sounds, icons, recipes, lang and the add-on's README.

Writes into encore/src/main/resources (the species, models and moves are written there by tools/newmons/build.py):
  assets/cobbleeffort_encore/sounds/music/<voice>/<song>.ogg   original stand-in tunes (compose.py; --audio redoes them)
  assets/cobbleeffort_encore/sounds.json                       one streamed sound event per song
  data/cobbleeffort_encore/jukebox_song/<voice>/<song>.json    jukebox songs (inline sound events: Encore has no code)
  data/cobbleeffort_encore/recipe/disc/<voice>_<song>.json     a stonecutter turns any music disc into any Encore disc
  assets/minecraft/models/item/music_disc_13.json              the discs' icons (custom_model_data overrides)
  assets/cobbleeffort_encore/lang/en_us.json                   merged into (build.py writes the species' lang there)
  ../../../README.txt                                          the add-on's player guide
An Encore disc is a Music Disc 13 carrying our song in its jukebox_playable component, its own name, lore and icon.

    python3 tools/encore/make_encore.py [--audio]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
import compose  # noqa: E402
import encore_roster as roster  # noqa: E402

ENC = ROOT / "encore"
RES = ENC / "common" / "src" / "main" / "resources"     # (an Architectury add-on since 0.2.0: common/fabric/neoforge)
NS = roster.NS
CMD_BASE = 794900                    # custom_model_data of the discs (794901...)
DISC = "minecraft:music_disc_13"


def write_json(path: Path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=1, ensure_ascii=False) + "\n")


def version():
    for line in (ENC / "gradle.properties").read_text().splitlines():
        if line.startswith("mod_version="):
            return line.split("=", 1)[1].strip()
    raise SystemExit("encore/gradle.properties has no mod_version")


def disc_list():
    """(number from 1, voice, index, slug, title, bpm, mode, groove)."""
    return [(n,) + s for n, s in enumerate(roster.songs(), 1)]


def evolves_with(v, i):
    return i == 0                                    # each voice's first song is its evolution song


def disc_stack(v, i, slug, n):
    """The ItemStack JSON of one disc (recipes, drops, /give)."""
    secret = v["key"] == "secret"
    lore = [json.dumps({"translate": f"item.{NS}.disc.standin", "color": "gray", "italic": False}),
            json.dumps({"translate": f"item.{NS}.disc.override", "color": "dark_gray", "italic": False})]
    if evolves_with(v, i):
        who = "???" if secret else v["name"]
        lore.insert(0, json.dumps({"translate": f"item.{NS}.disc.evolves", "with": [who], "color": "light_purple",
                                   "italic": False}))
    return {"id": DISC, "count": 1, "components": {
        "minecraft:jukebox_playable": {"song": roster.song_id(v, slug)},
        "minecraft:item_name": json.dumps({"translate": f"item.{NS}.disc" + (".secret" if secret else "")}),
        "minecraft:lore": lore,
        "minecraft:custom_model_data": CMD_BASE + n,
        "minecraft:rarity": "epic" if secret else "rare",
        "minecraft:custom_data": {"cobbleeffort_encore_disc": f"{v['key']}/{slug}"},
    }}


def length(v, slug):
    spec = next(s for s in v["songs"] if s[0] == slug)
    return compose.Song(v, slug, spec[2], spec[3], spec[4]).n / compose.SR


# --- icons ---------------------------------------------------------------------------------------------------------------
def icon(v, i):
    """A 16 px disc seen at a slant (an ellipse 15 x 10), grooved dark vinyl round a label in the voice's colour; one,
    two or three notches on the label tell the voice's three songs apart. The secret disc is saffron and gold."""
    secret = v["key"] == "secret"
    img = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    lab = tuple(v["colour"])
    dark = (40, 30, 22) if secret else (30, 30, 38)
    groove = (120, 84, 30) if secret else (70, 70, 84)
    rim = (200, 150, 60) if secret else (96, 96, 112)
    cx, cy, rx, ry = 7.0, 7.5, 7.5, 5.0
    for y in range(16):
        for x in range(16):
            d = ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2
            if d > 1.0:
                continue
            r = d ** 0.5
            c = dark
            if r > 0.86:
                c = rim if y < cy else dark
            elif 0.55 < r < 0.62 or 0.72 < r < 0.78:
                c = groove
            if r < 0.42:
                c = lab
                if r < 0.13:
                    c = (12, 12, 16)                                     # the spindle hole
            img.putpixel((x, y), c + (255,))
    shine = (255, 255, 255, 255) if not secret else (255, 236, 170, 255)
    for x, y in ((3, 5), (4, 4)):                                       # a glint on the vinyl
        img.putpixel((x, y), shine)
    marks = [(9, 6), (9, 8), (10, 7)][: i + 1] if not secret else [(5, 7), (9, 7), (7, 6), (7, 9)]
    accent = tuple(max(0, c - 90) for c in lab) if sum(lab) > 420 else tuple(min(255, c + 110) for c in lab)
    for x, y in marks:
        img.putpixel((x, y), accent + (255,))
    return img


def main():
    audio = "--audio" in sys.argv
    discs = disc_list()
    snd = RES / "assets" / NS / "sounds" / "music"
    sounds, lang = {}, {}
    for n, v, i, slug, title, bpm, mode, groove in discs:
        ogg = snd / v["key"] / f"{slug}.ogg"
        if audio or not ogg.exists():
            secs = compose.compose(v, slug, ogg)
            print(f"{v['key']}/{slug}: {secs:.1f} s, {ogg.stat().st_size // 1024} KB")
        ev = f"music.{v['key']}.{slug}"
        sounds[ev] = {"sounds": [{"name": f"{NS}:music/{v['key']}/{slug}", "stream": True}]}
        write_json(RES / "data" / NS / "jukebox_song" / v["key"] / f"{slug}.json", {
            "sound_event": {"sound_id": f"{NS}:{ev}"},
            "description": {"translate": f"jukebox_song.{NS}.{v['key']}.{slug}"},
            "length_in_seconds": round(length(v, slug), 2), "comparator_output": (n - 1) % 15 + 1})
        lang[f"jukebox_song.{NS}.{v['key']}.{slug}"] = ("??? - " if v["key"] == "secret" else f"{v['voice']} - ") + title
        stack = disc_stack(v, i, slug, n)
        rec = RES / "data" / NS / "recipe" / "disc" / f"{v['key']}_{slug}.json"
        if v["key"] == "secret":                       # never crafted: dropped, rarely, by Melodroid
            rec.unlink(missing_ok=True)
        else:
            write_json(rec, {"type": "minecraft:stonecutting", "ingredient": {"tag": "minecraft:creeper_drop_music_discs"},
                             "result": stack})
        tex = RES / "assets" / NS / "textures" / "item" / "disc" / f"{v['key']}_{slug}.png"
        tex.parent.mkdir(parents=True, exist_ok=True)
        icon(v, i).save(tex, optimize=True)
        write_json(RES / "assets" / NS / "models" / "item" / "disc" / f"{v['key']}_{slug}.json", {
            "parent": "minecraft:item/template_music_disc", "textures": {"layer0": f"{NS}:item/disc/{v['key']}_{slug}"}})
    stale(discs)
    sounds.update(studio(lang))
    write_json(RES / "assets" / NS / "sounds.json", sounds)
    write_json(RES / "assets" / "minecraft" / "models" / "item" / "music_disc_13.json", {
        "parent": "minecraft:item/template_music_disc", "textures": {"layer0": "minecraft:item/music_disc_13"},
        "overrides": [{"predicate": {"custom_model_data": CMD_BASE + n}, "model": f"{NS}:item/disc/{v['key']}_{slug}"}
                      for n, v, i, slug, *_ in discs]})
    write_json(RES / "data" / NS / "encore" / "discs.json", [disc_stack(v, i, slug, n) for n, v, i, slug, *_ in discs])
    lang.update({
        f"item.{NS}.disc": "Encore Disc",
        f"item.{NS}.disc.secret": "??? Disc",
        f"item.{NS}.disc.evolves": "♪ Melodroid evolves to this song: %s",
        f"item.{NS}.disc.standin": "An original stand-in tune in this song's style",
        f"item.{NS}.disc.override": "(a resource pack can put the real song in)",
    })
    lp = RES / "assets" / NS / "lang" / "en_us.json"
    have = json.loads(lp.read_text()) if lp.exists() else {}
    have = {k: v for k, v in have.items() if not k.startswith(f"jukebox_song.{NS}.")}   # songs since dropped
    have.update(lang)
    write_json(lp, dict(sorted(have.items())))
    meta(version())
    readme(discs)
    check()
    print(f"{len(discs)} discs, {sum(1 for _ in snd.rglob('*.ogg'))} songs, "
          f"{sum(f.stat().st_size for f in snd.rglob('*.ogg')) // 1024} KB of audio")


def check():
    """Every JSON parses, every sound has its .ogg, every item model's texture exists (Encore has no validateData)."""
    n = 0
    for f in RES.rglob("*.json"):
        json.loads(f.read_text())
        n += 1
    snd = json.loads((RES / "assets" / NS / "sounds.json").read_text())
    for ev, spec in snd.items():
        for s_ in spec["sounds"]:
            ns, path = s_["name"].split(":", 1)
            if not (RES / "assets" / ns / "sounds" / f"{path}.ogg").is_file():
                raise SystemExit(f"sound {ev}: missing {path}.ogg")
    for f in (RES / "assets" / NS / "models").rglob("*.json"):
        for tex in json.loads(f.read_text()).get("textures", {}).values():
            ns, path = tex.split(":", 1)
            if ns == NS and not (RES / "assets" / ns / "textures" / f"{path}.png").is_file():
                raise SystemExit(f"{f.name}: missing texture {tex}")
    print(f"encore check: {n} JSON files, {len(snd)} sounds OK")


# --- the Recording Studio (0.2.0) ------------------------------------------------------------------------------------
def _px(img, pts, c):
    for x, y in pts:
        img.putpixel((x, y), c + (255,))


def studio_textures():
    """16 px textures: the studio's front (two speaker cones in a wooden cabinet), top (a mixing desk with faders,
    LEDs and a disc slot), side (planks with a vent), and the blank and burned discs."""
    wood, wood_d, wood_l = (122, 84, 52), (88, 58, 36), (150, 108, 70)
    metal, metal_d, black = (150, 152, 160), (90, 92, 100), (24, 24, 28)
    tex = {}

    def cabinet():
        im = Image.new("RGBA", (16, 16), wood + (255,))
        for y in range(16):
            for x in range(16):
                if x in (0, 15) or y in (0, 15):
                    im.putpixel((x, y), wood_d + (255,))
                elif (y % 5 == 0):
                    im.putpixel((x, y), wood_l + (255,))
        return im

    front = cabinet()
    for cy, r in ((4.6, 3.0), (11.4, 2.7)):                    # speaker cones
        for y in range(16):
            for x in range(16):
                d = ((x - 7.5) ** 2 + (y - cy) ** 2) ** 0.5
                if d <= r:
                    front.putpixel((x, y), (black if d < r * 0.35 else metal_d if d > r - 0.8 else (52, 52, 60)) + (255,))
    tex["block/recording_studio_front"] = front
    top = Image.new("RGBA", (16, 16), metal + (255,))
    for y in range(16):
        for x in range(16):
            if x in (0, 15) or y in (0, 15):
                top.putpixel((x, y), wood_d + (255,))
    for x in range(2, 14):                                      # the disc slot
        top.putpixel((x, 2), black + (255,))
    for i, (x, h, c) in enumerate(((3, 8, (230, 80, 80)), (6, 11, (80, 200, 120)), (9, 7, (80, 150, 240)), (12, 10, (240, 200, 60)))):
        for y in range(5, 14):                                   # fader tracks and knobs
            top.putpixel((x, y), metal_d + (255,))
        for y in (h, h + 1):
            for dx in (-1, 0, 1):
                top.putpixel((x + dx, y), c + (255,))
    _px(top, [(13, 4)], (80, 255, 120))                          # an LED
    tex["block/recording_studio_top"] = top
    side = cabinet()
    for y in range(4, 12, 2):
        for x in range(4, 12):
            side.putpixel((x, y), wood_d + (255,))
    tex["block/recording_studio_side"] = side

    def disc(label, sheen, scribble=False):
        im = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
        for y in range(16):
            for x in range(16):
                d = (((x - 7.0) / 7.5) ** 2 + ((y - 7.5) / 5.0) ** 2) ** 0.5
                if d > 1:
                    continue
                c = sheen[int((x + y) / 4) % len(sheen)] if d > 0.42 else label
                if d < 0.13:
                    c = (12, 12, 16)
                im.putpixel((x, y), c + (255,))
        if scribble:
            _px(im, [(4, 9), (5, 9), (6, 10), (7, 9), (8, 9), (9, 10)], (40, 40, 160))   # a handwritten title
        return im
    tex["item/blank_disc"] = disc((210, 212, 220), [(170, 174, 186), (200, 204, 214), (150, 154, 166)])
    tex["item/burned_disc"] = disc((246, 246, 240), [(150, 110, 210), (110, 160, 230), (200, 130, 200), (120, 200, 210)],
                                   scribble=True)
    return tex


def studio(lang):
    """The Recording Studio block, the Blank and Burned Discs: textures, models, blockstate, loot, recipes, the
    placeholder jukebox song (encore_burned:disc, silent, an hour long: the server stops the jukebox when the real song
    ends) and its streamed silent sound event. Returns the sounds.json entries."""
    for rel, img in studio_textures().items():
        out = RES / "assets" / NS / "textures" / f"{rel}.png"
        out.parent.mkdir(parents=True, exist_ok=True)
        img.save(out, optimize=True)
    m = RES / "assets" / NS / "models"
    write_json(m / "block" / "recording_studio.json", {"parent": "minecraft:block/orientable", "textures": {
        "top": f"{NS}:block/recording_studio_top", "front": f"{NS}:block/recording_studio_front",
        "side": f"{NS}:block/recording_studio_side"}})
    write_json(m / "item" / "recording_studio.json", {"parent": f"{NS}:block/recording_studio"})
    for it in ("blank_disc", "burned_disc"):
        write_json(m / "item" / f"{it}.json", {"parent": "minecraft:item/template_music_disc",
                                               "textures": {"layer0": f"{NS}:item/{it}"}})
    write_json(RES / "assets" / NS / "blockstates" / "recording_studio.json", {"variants": {
        f"facing={f}": {"model": f"{NS}:block/recording_studio", **({"y": r} if r else {})}
        for f, r in (("north", 0), ("east", 90), ("south", 180), ("west", 270))}})
    d = RES / "data" / NS
    write_json(d / "loot_table" / "blocks" / "recording_studio.json", {"type": "minecraft:block", "pools": [{
        "rolls": 1, "entries": [{"type": "minecraft:item", "name": f"{NS}:recording_studio"}],
        "conditions": [{"condition": "minecraft:survives_explosion"}]}]})
    write_json(RES / "data" / "minecraft" / "tags" / "block" / "mineable" / "axe.json",
               {"replace": False, "values": [f"{NS}:recording_studio"]})
    write_json(d / "recipe" / "recording_studio.json", {
        "type": "minecraft:crafting_shaped", "category": "misc", "pattern": ["ANA", "PJP", "PPP"],
        "key": {"A": {"item": "minecraft:amethyst_shard"}, "N": {"item": "minecraft:note_block"},
                "J": {"item": "minecraft:jukebox"}, "P": {"tag": "minecraft:planks"}},
        "result": {"id": f"{NS}:recording_studio", "count": 1}})
    write_json(d / "recipe" / "blank_disc.json", {
        "type": "minecraft:crafting_shaped", "category": "misc", "pattern": [" C ", "CAC", " C "],
        "key": {"C": {"tag": "minecraft:coals"}, "A": {"item": "minecraft:amethyst_shard"}},
        "result": {"id": f"{NS}:blank_disc", "count": 2}})
    write_json(d / "recipe" / "blank_disc_from_disc.json", {
        "type": "minecraft:stonecutting", "ingredient": {"tag": "minecraft:creeper_drop_music_discs"},
        "result": {"id": f"{NS}:blank_disc", "count": 1}})
    write_json(RES / "data" / "encore_burned" / "jukebox_song" / "disc.json", {
        "sound_event": {"sound_id": f"{NS}:burned_disc"}, "description": {"translate": f"jukebox_song.{NS}.burned"},
        "length_in_seconds": 3600.0, "comparator_output": 15})
    silence = RES / "assets" / NS / "sounds" / "silence.ogg"
    if not silence.exists():
        import subprocess
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=22050:cl=mono", "-t", "1",
                        "-c:a", "libvorbis", "-q:a", "0", str(silence)], check=True)
    lang.update({
        f"block.{NS}.recording_studio": "Recording Studio",
        f"item.{NS}.blank_disc": "Blank Disc",
        f"item.{NS}.burned_disc": "Burned Disc",
        f"{NS}.burned_disc.named": "Burned Disc: %s",
        f"{NS}.burned_disc.empty": "Burn a song onto it at a Recording Studio",
        f"jukebox_song.{NS}.burned": "♪",
        f"itemGroup.{NS}": "CobbleEffort: Encore",
        f"{NS}.studio.need_disc": "Hold a Blank Disc (or a Burned Disc) and use the Recording Studio to burn a song.",
        f"{NS}.studio.burned": "♪ Burned \"%s\" onto the disc!",
        f"{NS}.studio.title": "Title",
        f"{NS}.studio.artist": "Artist",
        f"{NS}.studio.burn": "Burn",
        f"{NS}.studio.folder": "Open folder",
        f"{NS}.studio.refresh": "Refresh",
        f"{NS}.studio.pick": "Pick a song (MP3 or OGG) from your encore_music folder:",
        f"{NS}.studio.empty": "No songs yet: put MP3 or OGG files in your Minecraft folder's",
        f"{NS}.studio.hint": "The disc in your hand becomes a Burned Disc: play it in any jukebox.",
        "gamerule.encoreUploads": "Players may burn their own songs at the Recording Studio",
        "gamerule.encoreMaxUploadMb": "Largest song file (MB) the Recording Studio takes",
    })
    return {"burned_disc": {"sounds": [{"name": f"{NS}:silence", "stream": True}]}}


def stale(discs):
    """Removes the files of songs no longer in the roster (a voice's songs were changed)."""
    keep = {f"{v['key']}/{slug}" for n, v, i, slug, *_ in discs}
    for root, pattern, key in (
            (RES / "assets" / NS / "sounds" / "music", "*/*.ogg", lambda f: f"{f.parent.name}/{f.stem}"),
            (RES / "data" / NS / "jukebox_song", "*/*.json", lambda f: f"{f.parent.name}/{f.stem}"),
            (RES / "data" / NS / "recipe" / "disc", "*.json", lambda f: f.stem.replace("_", "/", 1)),
            (RES / "assets" / NS / "textures" / "item" / "disc", "*.png", lambda f: f.stem.replace("_", "/", 1)),
            (RES / "assets" / NS / "models" / "item" / "disc", "*.json", lambda f: f.stem.replace("_", "/", 1))):
        for f in root.glob(pattern):
            if key(f) not in keep:
                print("removed stale", f.relative_to(RES))
                f.unlink()


def meta(v):
    """The mod logo (fabric.mod.json and neoforge.mods.toml live in encore/fabric and encore/neoforge since 0.2.0)."""
    for stale_f in (RES / "fabric.mod.json", RES / "META-INF" / "neoforge.mods.toml"):
        stale_f.unlink(missing_ok=True)
    logo = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
    big = icon(roster.VOICES[0], 0).resize((64, 64), Image.NEAREST)
    logo.alpha_composite(big)
    logo.save(RES / "cobbleeffort_encore.png", optimize=True)


def readme(discs):
    sp = lambda v: f"{v['name']} ({v['type'].title() if v['key'] != 'secret' else '???'})"
    lines = [
        "CobbleEffort: Encore " + version(),
        "=" * 40,
        "",
        "A singing robot, 61 music discs and a Recording Studio for your own songs, for Cobblemon 1.8.4",
        "(Minecraft 1.21.1, Fabric or NeoForge; put ONE jar in your mods folder: -fabric or -neoforge).",
        "Needs CobbleEffort: Distortion 0.17.0 or later (it adds the Music type and listens to jukeboxes) and",
        "Architectury API.",
        "",
        "RECORDING STUDIO: BURN YOUR OWN SONGS (0.2.0)",
        "Put MP3 or OGG files in the encore_music folder inside your Minecraft folder (.minecraft/encore_music; the",
        "Studio's Open folder button opens it). Craft a Recording Studio (amethyst shard, note block, amethyst shard /",
        "planks, jukebox, planks / three planks) and Blank Discs (four coal or charcoal round an amethyst shard makes two;",
        "or any music disc in a stonecutter). Hold a Blank Disc, use the Studio, pick a song, set its title and artist",
        "(read from the MP3's tags when it has them) and press Burn: the song uploads to the server and the disc in your",
        "hand becomes a Burned Disc. Play it in any jukebox: everyone nearby hears it, positioned at the jukebox like",
        "any record, and the jukebox stops when the song ends. Other players' games download the song the first time",
        "they hear it (it's cached in .minecraft/cobbleeffort_encore/cache). Burn over a Burned Disc to change its song.",
        "Songs are stored with the world (<world>/cobbleeffort_encore/tracks); a song burned twice is kept once.",
        "Server owners: game rules encoreUploads (true) and encoreMaxUploadMb (24); ops can also drop files into",
        "<world>/cobbleeffort_encore/import and use /encore import <file> [title], /encore tracks, /encore disc <id>",
        "[player] and /encore delete <id>. Only burn music you have the right to use (your own, or with permission).",
        "MP3 decoding: JLayer 1.0.1 (LGPL 2.1), bundled unmodified; see LICENSE-JLayer-LGPL.txt.",
        "",
        "MELODROID",
        "Melodroid (#3249, Music type) is a plain grey robot that sings. It was born when Meloetta's song echoed",
        "through a paradox rift into a scrapped machine, and it copies any voice it hears. Find it (rare) in",
        "meadows, cherry groves, flower forests and plains by day, and in ancient cities.",
        "",
        "HOW IT EVOLVES",
        "Send Melodroid out of its ball and play its evolution song on a jukebox within 20 blocks. It resonates",
        "with the song (a chat message and music notes), then Cobblemon offers the evolution (the Evolve button).",
        "Each singer is Music + one type, inspired by one singing-synthesizer voice, and knows a signature move",
        "named after that voice's song. The disc's tooltip says which singer it makes.",
        "",
        f"{'Song (evolution disc)':42} Evolves into",
    ]
    for v in roster.VOICES:
        lines.append(f"  {v['voice'] + ' - ' + v['songs'][0][1]:40} {sp(v)}, signature move {v['songs'][0][1]}")
    lines += [
        "  ??? (a secret disc)                      ??? (a secret singer)",
        "",
        "THE DISCS",
        "Put any music disc (one a creeper drops) in a stonecutter to get any Encore disc. Each voice has three",
        "discs; the first is its evolution song. Every singer also drops its own discs now and then. The secret",
        "disc is never crafted: Melodroid drops it, very rarely.",
        "",
        "The discs play ORIGINAL stand-in tunes, composed for this mod in each song's style (tempo, mode, groove,",
        "a synthesized la-la voice). No real recordings are included: they belong to their producers. To hear a",
        "real song you own, make a resource pack with your own Ogg Vorbis file (mono, so it fades with distance)",
        "at the disc's path below; a data pack can set the song's length in",
        "data/cobbleeffort_encore/jukebox_song/<voice>/<song>.json (length_in_seconds; the jukebox stops there).",
        "",
    ]
    for n, v, i, slug, title, *_ in discs:
        name = "??? - ???" if v["key"] == "secret" else f"{v['voice']} - {title}"
        lines.append(f"  {name:52} assets/cobbleeffort_encore/sounds/music/{v['key']}/{slug}.ogg")
    lines += [
        "",
        "Give one: /give @s minecraft:music_disc_13[minecraft:jukebox_playable={song:\"cobbleeffort_encore:miku/"
        "world_is_mine\"},minecraft:custom_model_data=794901]",
        "",
        "THE MUSIC TYPE (from CobbleEffort: Distortion)",
        "Music attacks hit Ghost, Psychic, Dragon and Crystal for 2x and Steel, Rock and Music for 0.5x.",
        "Music Pokémon are weak to Dark, Ground and Steel, and resist Normal, Fairy, Fighting and Music.",
        "",
        "-- Encore Pokémon (generated) --",
        "-- end --",
        "",
        "Licence: CC BY-NC 4.0 (see LICENSE.txt). The singers are original Pokémon inspired by the voices' colours",
        "and looks; the voices, their characters and the songs named here belong to their respective owners.",
        "CobbleEffort: Encore is a non-commercial fan work, not affiliated with any of them.",
    ]
    out = ENC / "README.txt"
    old = out.read_text() if out.exists() else ""
    if "-- Encore Pokémon (generated) --" in old:                # keep the species list build.py wrote
        a = old.index("-- Encore Pokémon (generated) --")
        b = old.index("-- end --", a)
        keep = old[a:b]
        text = "\n".join(lines)
        text = text.replace("-- Encore Pokémon (generated) --\n", keep)
    else:
        text = "\n".join(lines)
    out.write_text(text + "\n")


if __name__ == "__main__":
    main()
