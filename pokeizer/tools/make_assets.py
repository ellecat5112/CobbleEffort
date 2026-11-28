"""Pokeizer's own assets: the block's textures (drawn here), models, blockstate, loot, recipe, tags, lang, icon."""
import json
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1] / "common" / "src" / "main" / "resources"
MOD = "cobbleeffort_pokeizer"
A, D = ROOT / "assets" / MOD, ROOT / "data" / MOD


def wj(p, o):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(o, indent=1, ensure_ascii=False) + "\n")


RED, DRED, WHITE, GREY, DARK, BLACK = (214, 52, 52), (150, 30, 36), (236, 236, 240), (168, 170, 180), (60, 62, 72), (24, 24, 30)
CYAN, CYAN2 = (90, 230, 255), (40, 150, 210)


def casing(top_red=True):
    """16x16 machine casing: red upper half, white lower half, a black band with a button (Poké Ball colours)."""
    im = Image.new("RGBA", (16, 16), WHITE + (255,))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 15, 6), fill=RED + (255,))
    d.rectangle((0, 7, 15, 8), fill=BLACK + (255,))
    d.rectangle((0, 0, 15, 0), fill=(236, 90, 90, 255))
    d.rectangle((0, 15, 15, 15), fill=GREY + (255,))
    for x in (0, 15):
        d.line((x, 0, x, 15), fill=DARK + (255,))
    return im


def side():
    im = casing()
    d = ImageDraw.Draw(im)
    for y in (10, 12):                                         # vents
        d.line((4, y, 11, y), fill=GREY + (255,))
    return im


def front():
    """A screen showing a little voxel creature and its bone lines, over the Poké Ball casing."""
    im = casing()
    d = ImageDraw.Draw(im)
    d.rectangle((2, 1, 13, 12), fill=DARK + (255,))
    d.rectangle((3, 2, 12, 11), fill=(14, 40, 60, 255))
    for x, y in [(7, 3), (8, 3), (6, 4), (7, 4), (8, 4), (9, 4), (7, 5), (8, 5), (5, 6), (6, 6), (7, 6), (8, 6), (9, 6), (10, 6),
                 (6, 7), (7, 7), (8, 7), (9, 7), (6, 8), (9, 8), (6, 9), (9, 9)]:
        im.putpixel((x, y), CYAN + (255,))
    for x, y in [(7, 4), (8, 6), (7, 7)]:
        im.putpixel((x, y), CYAN2 + (255,))
    d.rectangle((6, 13, 9, 14), fill=BLACK + (255,))
    d.rectangle((7, 13, 8, 14), fill=WHITE + (255,))
    return im


def top():
    im = Image.new("RGBA", (16, 16), RED + (255,))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 15, 15), outline=DRED + (255,))
    d.ellipse((4, 4, 11, 11), fill=BLACK + (255,))
    d.ellipse((6, 6, 9, 9), fill=WHITE + (255,))
    return im


def bottom():
    im = Image.new("RGBA", (16, 16), GREY + (255,))
    ImageDraw.Draw(im).rectangle((0, 0, 15, 15), outline=DARK + (255,))
    return im


tex = A / "textures" / "block"
tex.mkdir(parents=True, exist_ok=True)
for n, f in (("pokeizer_front", front), ("pokeizer_side", side), ("pokeizer_top", top), ("pokeizer_bottom", bottom)):
    f().save(tex / f"{n}.png")
icon = front().resize((128, 128), Image.NEAREST)
icon.save(A / "icon.png")

wj(A / "models" / "block" / "pokeizer.json", {"parent": "minecraft:block/orientable_with_bottom", "textures": {
    "front": f"{MOD}:block/pokeizer_front", "side": f"{MOD}:block/pokeizer_side", "top": f"{MOD}:block/pokeizer_top",
    "bottom": f"{MOD}:block/pokeizer_bottom"}})
wj(A / "models" / "item" / "pokeizer.json", {"parent": f"{MOD}:block/pokeizer"})
wj(A / "blockstates" / "pokeizer.json", {"variants": {f"facing={f}": {"model": f"{MOD}:block/pokeizer", **({"y": r} if r else {})}
                                                      for f, r in (("north", 0), ("east", 90), ("south", 180), ("west", 270))}})
wj(D / "loot_table" / "blocks" / "pokeizer.json", {"type": "minecraft:block", "pools": [{"rolls": 1, "entries": [
    {"type": "minecraft:item", "name": f"{MOD}:pokeizer"}], "conditions": [{"condition": "minecraft:survives_explosion"}]}]})
wj(D / "recipe" / "pokeizer.json", {"type": "minecraft:crafting_shaped", "category": "misc",
                                     "pattern": ["IRI", "GPG", "ICI"],
                                     "key": {"I": {"item": "minecraft:iron_ingot"}, "R": {"item": "minecraft:redstone"},
                                             "G": {"item": "minecraft:glass_pane"}, "P": {"item": "cobblemon:poke_ball"},
                                             "C": {"item": "minecraft:crafting_table"}},
                                     "result": {"id": f"{MOD}:pokeizer", "count": 1}})
wj(ROOT / "data" / "minecraft" / "tags" / "block" / "mineable" / "pickaxe.json", {"replace": False, "values": [f"{MOD}:pokeizer"]})
wj(A / "lang" / "en_us.json", {
    f"block.{MOD}.pokeizer": "Pokeizer",
    "gamerule.pokeizerOpsOnly": "Pokeizer: only operators may create",
    "gamerule.pokeizerMaxPerPlayer": "Pokeizer: creations per player",
    "gamerule.pokeizerMaxDetail": "Pokeizer: most detail (voxels on the longest side)",
})
print("ok")
