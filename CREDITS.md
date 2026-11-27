# Credits & licensing

## Cobblemon assets (modified)

Every texture under `src/main/resources/assets/cobbleeffort/textures/pokemon/` (except the `compat/` folders
described further down, and the Xurkitree addon textures, which are original) is an **adaptation** of a texture
from [Cobblemon](https://gitlab.com/cable-mc/cobblemon) (tag `1.8.4`, `common/src/main/resources/assets/cobblemon/textures/pokemon/`),
made by the Cobblemon team and contributors.

**Changes made:** `tools/generate.py` transforms the originals with one style per collection:

* **Backrooms** (`tools/styles/backrooms.py`, textures under `.../pokemon/backrooms/`): colours remapped to a
  plaster/clay palette; stain, grain, seam and row-shift effects added; eyes repainted, duplicated and smeared,
  located with Cobblemon's `*_alpha.png` eye masks.
* **Thanksgiving** (`tools/styles/thanksgiving.py`, textures under `.../pokemon/thanksgiving/`): colours remapped to
  an autumn harvest palette; edge "glaze" darkening and small maple-leaf stamps added; eyes left as in the original.
* **Halloween** (`tools/styles/halloween.py`, `halloween_skeleton.py`, `_horror.py`; textures under
  `.../pokemon/halloween/`): colours darkened and mottled; wounds, stitches, lumps, blood splatters and drips,
  extra eyes and toothed mouths painted on and animated across 4 frames; the Charmander line repainted as bone,
  ribs and rotting flesh, with its flame layer recoloured pink.
* **Christmas** (`tools/styles/christmas*.py`, `_festive.py`; textures under `.../pokemon/christmas/`): colours
  remapped to a Christmas palette; snow, snowflakes and light garlands added, with an extra emissive layer of
  twinkling bulbs; the Snorlax, Turtwig, Trubbish and Phantump lines repainted as Santa Claus, Christmas trees,
  wrapped gifts and Krampus.
* **Easter** (`tools/styles/easter*.py`, `_spring.py`; textures under `.../pokemon/easter/`): colours turned
  pastel (or chocolate for shinies); painted-egg bands, zigzag ribbons, daisies and sprinkles added; the Togepi
  line repainted as Easter eggs (golden Fabergé for shinies) and the Lopunny line as the Easter Bunny (a chocolate
  bunny for shinies).
* **Five Nights at Freddy's** (`tools/styles/fnaf_*.py`, `_animatronic.py`; textures under `.../pokemon/animatronic/`):
  colours remapped per look (classic, withered, toy, springtrap, nightmare, funtime, scrap); felt, seams, rivets,
  grime, endoskeleton tears, teeth and glowing eyes added; the Teddiursa, Torchic and Sandile lines repainted after
  Freddy, Chica and Foxy.
* **Ice Sculptures** (`tools/styles/ice_sculpture.py`; textures under `.../pokemon/ice_sculpture/`): colours remapped
  to an ice palette by lightness; facets, refraction streaks, cracks, bubbles and a frosted rim added; eyes darkened;
  an extra emissive layer of twinkling glints; shinies tinted teal-to-violet.
* **Stone Statues** (`tools/styles/stone_statue.py`; textures under `.../pokemon/stone_statue/`): colours remapped to
  stone by lightness; grain, speckles, chisel strokes, weathered edges, cracks, moss and lichen added; shinies remapped
  to veined white marble with gilded eyes.
* **Naruto** (`tools/styles/naruto_*.py`, `_shinobi.py`; textures under `.../pokemon/shinobi/`): colours remapped per
  look; clouds, flak vests, forehead protectors, masks, sage pigment, flame hems, whiskers, swirls, veins, Karma
  seals and glowing eyes added; the Vulpix line repainted as Kurama with a flickering chakra layer.
* **Trans Pride** (`tools/styles/trans_pride.py`; textures under `.../pokemon/trans_pride/`): recoloured into the
  transgender pride flag's five stripes by height on the model, keeping the original's shading, outlines and eyes;
  shinies get pastel glitter and an extra emissive layer of twinkling sparkles.
* **Tarot** (`tools/styles/tarot_*.py`, `_tarot.py`; textures under `.../pokemon/tarot/`): colours remapped to each
  Major Arcana card's palette with a faint card pattern; a gold-framed card with the card's symbol (drawn from scratch)
  painted on the chest, the Roman numeral on the forehead, glowing eyes and an animated gold-foil layer; shinies
  reversed (hue turned, silver foil, symbol and numeral upside down).
* **Game Boy Sprites** (`tools/sprites.py`; textures under `.../pokemon/gb_sprite/`, models/posers under
  `.../bedrock/pokemon/*/gb_sprite/`): each model is posed in its idle pose and rendered front and back (a software
  renderer) at one pixel per model unit in depth slices, reduced to four Game Boy tones (Game Boy Color palettes from
  the shiny textures for shinies) with outlines, shading and dithering, and rebuilt as flat stacked planes with a poser
  of its own (the original's portrait/profile framing) and an animation group of ours (`cobbleeffort_gbsprite`).
* **Cosmic Starlight** (`tools/styles/cosmic_*.py`, `_cosmic.py`; textures under `.../pokemon/cosmic/`): colours
  remapped per celestial look (nebula clouds, galaxy spiral, solar granulation, craters, comet streaks, accretion ring,
  gas-giant bands, aurora curtains, eclipse corona), stars added, and an animated emissive layer of twinkling stars and
  glows; shinies hue-turned (the moon a blood moon).
* **80s Neon Cyberpunk** (`tools/styles/neon_*.py`, `_neon.py`; textures under `.../pokemon/neon/`): colours remapped
  per look (synthwave, outrun sunset by height on the model, Tron circuit traces, vaporwave pastels and checker floor,
  acid glitch scanlines, chrome horizon), neon outlines round the main parts, glowing visor eyes, and an animated
  emissive neon layer that pulses and flickers; shinies hue-turned.
* **Bioluminescent Deep Sea** (`tools/styles/abyss_*.py`, `_abyss.py`, `_fx.py`; textures under `.../pokemon/deep_sea/`):
  colours remapped to dark abyssal tones with mottling, lights added per look (lure, canals and rim, photophores, comb
  rows, speckles, red lights) and an animated emissive layer where they pulse, ripple or twinkle; shinies hue-turned.
* **Stained Glass** (`tools/styles/glass_*.py`, `_glass.py`; textures under `.../pokemon/stained_glass/`): the texture
  cut into Voronoi panes, each recoloured from the original's mean colour there into the look's glass palette, with
  lead lines, bevel highlights and glass streaks, and a translucent emissive backlight layer; shinies gold came.
* **Steampunk** (`tools/styles/steam_*.py`, `_steam.py`; textures under `.../pokemon/steampunk/`): colours remapped to
  each look's metal or leather with riveted plates, pipes, a chest gear (turning in an animated texture for
  clockwork), goggles and furnace vents with a flickering emissive layer; shinies silver and blued steel.
* **Arc Light** (`tools/styles/arc_*.py`, `_arc.py`, `_fx.py`; textures under `.../pokemon/arc_light/`): colours remapped
  to each look's dark metal, glass or storm cloud, with Lichtenberg scars, a plasma heart, molten seams, copper rails or
  light orbs, and an animated emissive layer where freshly generated branching arcs strike every frame; shinies hue-turned.
* **Abyss** (`tools/styles/void_*.py`, `_void.py`; textures under `.../pokemon/abyss/`): colours remapped to void
  darks, with glowing Voronoi rifts, painted eyes, rising flames, rune circles or branching veins, and an animated
  emissive layer (motes drift, rifts throb, eyes blink, flames flicker, veins pulse); shinies hue-turned. Both paint
  plain texture layers and large emissive layers too.
* **Ancient Ruins** (`tools/styles/ruins_*.py`, `_ruins.py`; textures under `.../pokemon/ancient_ruins/`): colours
  remapped to each look's stone (sandstone, limestone, mossy granite, sea-worn stone, strata, basalt), cut into courses
  and staggered blocks with cracks, moss, vines, barnacles or sand, and procedural glyphs that glow in a pulsing
  emissive layer; shinies paler with hue-turned glyphs.
* **Gilded** (`tools/styles/gilded_*.py`, `_gilded.py`; textures under `.../pokemon/gilded/`): polished gold, rose gold
  or (shiny) platinum shading with reflection bands; gold leaf over lacquer, kintsugi seams over the original colours
  glazed, a filigree trellis, diamonds, cabochon gems or gold-veined marble, and an emissive layer of glints.
* **Glacial** (`tools/styles/glacial_*.py`, `_glacial.py`; textures under `.../pokemon/glacial/`): the original frosted
  from the edges in, banded glacier ice, frozen earth with ice lenses, aurora-tinted ice, the original seen through
  blue ice, or snow drifts and flakes, with an emissive layer of glints (and a moving aurora); shinies hue-turned.
* **Kitsune** (`tools/styles/kitsune_*.py`, `_kitsune.py`; textures under `.../pokemon/kitsune/`): fur recoloured to
  each fox's palette with combed strokes, kitsune mask markings placed from the model's face hints, foxfire on the
  topmost parts, rope and paper shide, maple leaves or stars, and an emissive layer where the fire flickers and wisps
  drift; shinies hue-turned.
* **Super Mario** (`tools/styles/mario_*.py`, `_mario.py`; textures under `.../pokemon/super_mario/`): original painted
  patterns inspired by the Super Mario games (Nintendo's; no sprites or art copied): spotted caps, flower emblems,
  stars, ? blocks, overalls and shell plates over the original's shading, with an emissive layer for fireballs, ?
  marks and the star's flashing colours.
* **Nimbus** (`tools/styles/nimbus_*.py`, `_nimbus.py`; textures under `.../pokemon/nimbus/`): procedural clouds over
  sky gradients, with rain, lightning, silver linings and stars in an animated emissive layer; shinies hue-turned.
* **Pajama** (`tools/styles/pajama_*.py`, `_pajama.py`; textures under `.../pokemon/pajama/`): fabric prints (stripes,
  dots, plaid, moons and stars, fleece, gingham) with flannel shading, a button placket and cuffs; glow-in-the-dark
  stars in an emissive layer.
* **Pinkan Island** (`tools/styles/pinkan_*.py`, `_pinkan.py`; textures under `.../pokemon/pinkan/`): the original's
  light and dark remapped to six pinks (an idea from the anime's Pinkan Island), with berries, highlights or a leaf
  print and twinkling sparkles.
* **Prismatic** (`tools/styles/prism_*.py`, `_prism.py`; textures under `.../pokemon/prismatic/`): rainbow foil,
  spectrum, crystal facets, opal, oil-slick and refracted-light patterns, with an emissive layer whose colours cycle.
* **Sakura** (`tools/styles/sakura_*.py`, `_sakura.py`; textures under `.../pokemon/sakura/`): five-petalled blossoms,
  branches, kimono silk and an obi, lanterns and drifting petals over pink, cream, navy or green.
* **Shadow** (`tools/styles/shadow_*.py`, `_shadow.py`; textures under `.../pokemon/shadow/`): the original darkened
  and tinted, after the shadow Pokémon of Colosseum and XD (no game art copied), with an aura, smoke, cracks or
  scanlines in a flickering emissive layer.
* **Slayer** (`tools/styles/slayer_*.py`, `_slayer.py`; textures under `.../pokemon/slayer/`): traditional Japanese
  patterns (ichimatsu, seigaiha, uroko) and painted haori inspired by the Demon Slayer anime (no art copied), over a
  dark uniform, with breathing-style effects in an emissive layer.
* **Sunburst** (`tools/styles/sun_*.py`, `_sunburst.py`; textures under `.../pokemon/sunburst/`): radial rays, sunrise
  gradients, flares, sunflower petals, art-deco fans and little suns with a shimmering emissive layer.
* **Toxic Chain** (`tools/styles/toxic_*.py`, `_toxic.py`; textures under `.../pokemon/toxic_chain/`): chain links,
  mochi gloss, drips, bubbles, veins and gas after Pecharunt's Toxic Chain (no game art copied), glowing and moving
  in an emissive layer.
* **Undertale** (`tools/styles/soul_*.py`, `_undertale.py`; textures under `.../pokemon/undertale/`): dithered
  three-tone monochrome, a battle-box outline, SOUL hearts and soul-coloured motifs, inspired by Undertale (Toby Fox;
  no game art copied).
* **Pokémon Unite** (`tools/styles/unite_*.py`, `_unite.py`; textures under `.../pokemon/unite/`): team-colour outfit
  patterns (jersey, hex holowear, sequins, tuxedo, yukata, Hawaiian shirt), inspired by Pokémon Unite's holowear (no
  game art copied).
* **Zelda** (`tools/styles/hyrule_*.py`, `_hyrule.py`; textures under `.../pokemon/zelda/`): tunic, ancient-tech
  circuits, scales, rock, desert jewellery and bark patterns inspired by The Legend of Zelda (Nintendo; no game art
  copied).
* **Valentine's Day** (`tools/styles/valentine_*.py`, `_valentine.py`) and **St. Patrick's Day**
  (`tools/styles/patrick_*.py`, `_patrick.py`): procedural hearts, letters, chocolate, roses, candy hearts, shamrocks,
  coins, rainbows, knotwork and tartan.
* **April Fools' Day** (`tools/styles/fools_*.py`, `_fools.py`): harlequin diamonds, polka dots, googly eyes, swapped
  palettes, pixelation and confetti.
* **Star Wars** (`tools/styles/galaxy_*.py`, `_galaxy.py`; textures under `.../pokemon/star_wars/`): robes, blades,
  armour plates, a droid shell and a flight suit inspired by Star Wars (Lucasfilm; no film art copied).
* **LGBTQIA+ Pride** (`tools/styles/pride_*.py`, `_pride.py`): the rainbow, bisexual, pansexual, lesbian, asexual and
  nonbinary flags' stripes by model height over the original's shading.

Cobblemon ships many of its Pokémon models and textures under the **Creative Commons
Attribution-NonCommercial 3.0** licence (see the `license` files next to the models in Cobblemon's repository,
e.g. `assets/cobblemon/bedrock/pokemon/models/0082_magneton/license`):
<https://creativecommons.org/licenses/by-nc/3.0/>.
The adapted textures are shared under those same terms. **No commercial use.**

The `docs/*_preview.png` images show Cobblemon models rendered with both the original and the adapted
textures, and are covered by the same terms. `docs/compat_forms_preview.png` also shows Mega Showdown's models and
textures (CC BY-NC-SA 4.0) and the painted Baby Legends members (no Baby Legends texture is shown).

## Mega Showdown assets (modified): CC BY-NC-SA 4.0

Textures under `src/main/resources/assets/cobbleeffort/textures/pokemon/<aspect>/compat/mega_showdown/` are
**adaptations** of textures from [Mega Showdown](https://github.com/yajatkaul/CobblemonMegaShowdown) by yajatkaul and
contributors (version 1.3.3 for Cobblemon 1.8.4 / Minecraft 1.21.1). These are its mega, Gigantamax, Eternamax and
mode forms, plus the Cobblemon textures it replaces. They were changed by the same collection styles as above.
Mega Showdown's assets are licensed under the
**Creative Commons Attribution-NonCommercial-ShareAlike 4.0** licence
(<https://creativecommons.org/licenses/by-nc-sa/4.0/>), and these adapted textures are shared under that same
licence. **No commercial use.**

## Mega Showdown: Extra Megas assets (modified)

Textures under `.../<aspect>/compat/msdextramegas/` are adaptations of textures from **MSD Extra Megas**
(<https://modrinth.com/mod/msd-extra-megas>), released under the Unlicense. Changed by the collection styles as above.

## Vendored Cobblemon models, posers and animations

**Cobblemon: AllTheMons x Mega Showdown** replaces some of Cobblemon's models, posers and animations with its own.
The cosmetic textures are painted for Cobblemon's models, so unmodified copies of Cobblemon's files for those
Pokémon are included under `src/main/resources/assets/cobbleeffort/bedrock/pokemon/{models,posers,animations}/<aspect>/`.
Animation groups are renamed `ce_<name>` because Cobblemon keys animation groups by file name. Some posers are JSON
conversions of Cobblemon's Kotlin posers (`tools/kotlin_poser.py`). These copies are covered by Cobblemon's terms:
CC BY-NC 3.0 for the models and animations, MPL-2.0 for the code the posers were converted from.

A few **Mega Showdown** models, posers and animations (Mega Absol / Mega Absol Z, Gmax Garbodor, Gmax Coalossal,
Bloodmoon Ursaluna, Xerneas' neutral mode) are copied, unmodified apart from renamed animation groups, into the same
folders. A resolver may only name models that always exist, so these copies ensure CobbleEffort never depends on
another mod being installed. They remain under Mega Showdown's **CC BY-NC-SA 4.0** licence, credited to yajatkaul
and contributors.

## Other mods (referenced, never copied)

* **Xurkitree as Sasuke** is made for the Xurkitree model shipped by **Cobblemon: AllTheMons x Mega Showdown**
  (<https://github.com/Lvnatic-T/AllTheMons-x-Mega-Showdown>) and by **Cobblemon Ultra-Beasts** by BileulDevs
  (<https://github.com/BileulDevs/cobblemon-ultra-beasts>). Neither model nor any of their textures is included in
  CobbleEffort. Only the UV layouts (cube positions, no art) are stored in `tools/addons/atm_xurkitree_layout.json` and
  `tools/addons/ultrabeasts_xurkitree_layout.json`, so an original texture can be painted to fit either.
* **Cobblemon Baby Legends** (All Rights Reserved): the cosmetic textures for **Xerfawn** and **Latot** are painted
  from scratch (`tools/painter.py`) onto the UV layout of that mod's models, in colours taken from Cobblemon's Xerneas,
  Latios and Latias textures (so they are Cobblemon adaptations, CC BY-NC 3.0). No Baby Legends texture is read or
  included.
* **Cobblemon: AllTheMons x Mega Showdown** (ALLTHEMONS LICENSE v3.2), **Cobblemon Lost Lore** (Lvnatic's General
  License 1.3), **Fully Hisuian Starters** by its author and **Poke Costumes** by RedRibbon (no licence stated): their
  forms are only referenced by id in "passthrough" resolver entries, so they show unchanged under a cosmetic. None of
  their files is included or modified.
* **Planeta Cobblemon free pack** by Planeta Cobblemon (no licence stated): read locally to build its compatibility
  bridge (`tools/bridge.py`) from the user's own copy, for their own use, and to know which Cobblemon models it
  replaces. None of its files is included in CobbleEffort or committed.
* **Legendary Monuments** by JorgaoMC (All Rights Reserved) is read only to confirm it doesn't touch Pokémon visuals.
* The generator reads these mods' jars locally at build time (`tools/compat/`, gitignored). They are never committed.

## Paradox mega models

The Paradox Pokémon's Mega Evolution models, textures, animations and posers (`.../<dex>_<species>/*_mega.*`) are
original, hand-built from boxes by `tools/megas/` after the Pokémon's official designs (as shown on the Pokémon Fandom
wiki; no pixels of the artwork are used). Their stats, abilities, stone icons and recipes are original too. They plug
into **Mega Showdown**'s data-driven mega system.

## CobbleEffort's own Pokémon

Cavitot, Amalgum and Orthodread (the dentistry line) and Coalarva, Cinderoon and Gatterfly (the coal butterfly line,
with its move Machine Gun Stinger) and Prayling, Mawntis and Mantasma (the mantis line, with its ability Blindsight), and Mumpillar, Sarcoon and Pharantis
(the mummy line, with its ability Pharaoh's Curse), all under `.../300x_<species>/*`, are original Pokémon: the idea and look are
the user's own design, and the names, Pokédex entries, stats, models, textures, animations and posers were made for
CobbleEffort (hand-built from boxes by `tools/newmons/`). No other mod's or game's art is used. The mantis and mummy lines were designed
from the user's descriptions with free-to-use reference pictures found online (the mummy line's: a fakemon design
posted on Pinterest by **LAB fakemon**), and the route-one lines from the user's descriptions with free-to-use
reference pictures found online; none of their pixels are used. Petroleodd and Petroleossil (names
and design) are by **@aalacer398** (Instagram), used with their permission; our models are built by hand after their
art. The Prototaxites line (Mycolith, Taxitower, Paleomycelium, Devonian Drift) is an idea the user brought from
Google's Gemini; its models are our own. Jerbolt and Mesmerboa are after a design by **NyonTox**
(Pinterest), used with their permission; the names and models are our own. The land shark line was designed from
the user's description with a free-to-use reference picture; its names and models are our own. Jormbuoy and
Jorminous (names, types, evolution and design) come from the **Zorneo × Norden region** fakemon series (YouTube and
Instagram), used with its creators' permission; our models are built by hand after their art. Type: Error is after the user's
idea and the concept art they shared; its model is our own. Tanhyll (its name and design) is after
the concept art the user shared; its model is our own. Tikimp and Tikilla are after the user's idea
and the concept art they shared; their names and models are our own. Mousense and Sensarat (their names and
designs) are after the concept art the user shared; their models are our own. Gigantler (its name and design) is
after the Ronto region fakemon art by **@rontoregion** that the user shared; its model and Pokédex entry are our own. Assoulsect
(its name and design) is after the fakemon art by **@mazenta_inku** that the user shared, with the user's idea of a
cordyceps-bound hive mind of fallen Bug Pokémon; its model, ability and Pokédex entry are our own. Capybrute
(its name and design) is after the fakemon art by **@Kai_FakemonsR** that the user shared; its model and Pokédex entry
are our own. The CobbleEffort regional Caterpie line follows the regional Caterpie art by **@MerphISC** that the
user shared (purple, with a pink feeler and a yellow tail curl); its textures are recoloured from Cobblemon's own, and
the Metapod and Butterfree forms and all Pokédex entries are our own. Writhing Rot (its name, types and design; the art also
calls it "Infestower") is after the paradox Sudowoodo concept art the user shared (artist not named); its model and
Pokédex entry are our own. The extra Rotom forms follow art the user shared: Drill, Jetski, ATV and Harvester Rotom the **Joseon Region** fakemon cards; String, Beat, Brass and Grand Rotom **@The_Aussie_Artist**'s Pokémon Abyss art; Rotom Boy **CaligoMilites**' art; Watch Rotom and the 22 forms from the two Rotom doodle sheets art whose artists aren't named. Their types (where the art gave none), moves, models, item icons and Pokédex entries are our own. The paradox Regis follow art the user shared: Iron Freeze, Iron Sentry, Iron Tower and Iron Duality **@Alex_LR04**'s paradox Regi art (names kept); Iron Titan pixel art whose artist isn't named; Iron Dynamo an unnamed paradox Regieleki picture whose artist isn't named (our name). Their models are built by hand from boxes (no pixels copied); stats, moves and Pokédex entries are our own. The Gen 1 paradox legends follow art the user shared: Frigid Crest, Shock Spine and Molten Frill art whose artist isn't named (names kept); Iron Aurora, Iron Tempest and Iron Pyre robot-bird art whose artist isn't named (our names); Iron Sequencer **@professorkauri**'s paradox Mew; Genesis One **@amalryart**'s art (Brasto region); Iron Blast **Elesteva076**'s art (names kept); Feral Mind an unnamed ancient Mewtwo picture whose artist isn't named (our name). The Gen 2 paradox legends follow art the user shared: Iron Thunder, Iron Caldera and Iron Current robot beast art whose artist isn't named (our names); Proto Lugia **@indigo_region**'s art; Iron Storm **@CaligoMilites**' art; Shimmer Wing, Iron Radiance and Tangled Time **@goldmills_**'s art (names kept). The Gen 3 paradox legends follow art the user shared: Iron Eon and Eternal Wings **Glowing_Shark**'s art; Pristine Aqua and Ancient Rogue **sub_arashii**'s (@MadZygardeCore); Iron Magma **Cupnoodlez**'s; Iron Ascent **@pokefeast**'s (names kept); Iron Deluge a signed future Kyogre whose artist isn't named and Smoldering Crust an unsigned ancient Groudon (our names). The Gen 4 paradox legends follow art the user shared: Scaled Acuity, Sparkling Verity, Sunken Valor and Crescent Dream **@Alex_LR04**'s paradox art; Burning Verdure and Bristle Horn (both formes) **sub_arashii**'s (@MadZygardeCore); Iron Abyss **@pokefeast**'s; Iron Grace **elite.4**'s (names kept); Exiled Shade and Gnashing Night **@ArtWithAlfred**'s art (our names); Proto-Dialga and Proto-Palkia unsigned art (names kept); Iron Epoch, Iron Expanse, Iron Renegade, Iron Forge, Iron Crescent, Gleaming Tide, Iron Nightmare, Hallowed Wings and Iron Deity art whose artists aren't named (our names). The Gen 5 paradox legends follow art the user shared: Typhortra **@artworks218_**'s art; Unstoppable Storm and Eternal Overheating **@amalryart**'s (Brasto region); Iron Engine **@Je_Fakemon_San**'s; False Deity and Iron Utopia **@goldmills_**'s commissions; Iron Idol **Void Arkana**'s; Iron Pilot **@gooompy**'s; Iron Boom the "Unovan paradoxes" art; Whole Kyurem (with its stats and ability) and Lagging Luck art whose artists aren't named (names kept); Iron Triumph **@poketrainervb**'s red Victini; Galloping Gale, Soaring Bounty, Iron Resolve, Stone Refrain (watermarked art) and Hewing Horn (with its Axe Fossil) art whose artists aren't named (our names). Invasion Rotom follows **Unknown-Dan**'s art (@unknown__dan; its "Cosmic" type is Psychic here). Their models are built by hand from boxes (no pixels copied); types where the art gave none, stats, moves and Pokédex entries are our own. Wrapiglet and Croissoar follow the pigs-in-a-blanket fakemon art from the r/fakemon
community that the user shared (artist not named); their names, models and Pokédex entries are our own. Minnolith and
Placofin (and the Minnow Fossil) follow the fossil fish fakemon art by **Fionn Keeley** (@fionnkeeley, @miscfionn,
aegiro) that the user shared; their names, models and Pokédex entries are our own. Scorpaddle and Pterygant
(and the Telson Fossil) follow the eurypterid fossil fakemon art the user shared (a watermarked DeviantArt piece; the
artist isn't named); their names, types, models and Pokédex entries are our own. Obubby and Mumossum (their
names and designs) are after the fakemon art by **@Fakemanss** that the user shared; their models, Joey Slingshot
and Pokédex entries are our own. Aetherim (its name and design) is after the fakemon art by **@LMRTRAINER** that the user
shared, with the user's idea of it taking the type of the tuft of hair it holds; its model, type forms, Tufts and
Pokédex entry are our own. Incl, Incwell and Calligrimm (their names, types and designs) are after the fakemon art the user
shared (artist not named), with the user's additions (the inkwell, the kaiju size and the glass-shard maw); their
models and Pokédex entries are our own. The CobbleEffort regional Mudbray and Ignitemare (its name and design) follow
the fakemon art by **@wescos_region** that the user shared, with the user's ideas (emo culture; an almost wendigo-like
fire and dark evolution); Mudbray's texture is repainted from Cobblemon's own, and Ignitemare's model and both Pokédex
entries are our own. Regideity (its name and design) is after the Regigigas evolution fakemon art by
**@trainer_matz** that the user shared, with the user's idea of its titanic size; its model and Pokédex entry are our
own. Pinlet, Pinnant and Pennacrest follow the pin-tailed bird family art the user shared
(artist not named); their names, models, nest structure and Pokédex entries are our own. The CobbleEffort Tentacool and Tentacruel (deep-sea squids) follow the squid art the user
shared (artist not named); their models and Pokédex entries are our own. The CobbleEffort Foongus and Amoonguss (Phillips-head screw mushrooms) follow the art the
user shared (artist not named); their models and Pokédex entries are our own. Lesbeon (its name and design) is after
the Lesbeon meme art the user shared (artist not named); its model, stats and Pokédex entry are our own. Ibuprofeon (its name and design) is after
the art by **psychedelic-lemur** that the user shared; its model, stats and Pokédex entry are our own. Tyrucrab and Crabgron
(their names and designs) and the design of Primaclaw (shown in the art as a variant Crabgron) are after the fakemon art
by **@dude.dude.art** that the user shared, with the user's idea of crabs whose claws imitate dangerous Pokémon;
Primaclaw's name, the crab bodies, Primal Mimicry and the Pokédex entries are our own. Their claws are **borrowed model
parts** (bones, cubes and texture pixels, copied unchanged by `tools/newmons/borrow_heads.py`): Tyrunt's and Aggron's
heads from **Cobblemon**'s models (Tyrucrab, Crabgron), and Groudon's head and Kyogre's body from **Mega Showdown**'s
models (Primaclaw). Primaclaw's model and textures therefore contain Mega Showdown assets and are shared under
**CC BY-NC-SA 4.0**, like the other Mega Showdown adaptations below. Larvorub, Ovarupa and Dracarabo (their names and designs) are after
the fakemon art by **@artworks218_** (Ozera region, on Instagram), used with the creator's permission; their models,
stats, moves and Pokédex entries are our own. Whippersnap and Karkuttle (their names and designs) are after the
Zorneo region commission art by **@RedmondJake** (Zorneo region designs are used with the creators' permission); their
models, stats, moves and Pokédex entries are our own. Wigwoof, Wolfevel, Lycanmoon, Sounflame, Operbat, Nosfiretu, Fangfosh,
Fishugly and Creepish (their names, designs, types and abilities) are after the fakemon art of the **A. Fakemon**
fanpage; their models, stats, moves and Pokédex entries are our own. Brenkey, Splakey, Slackey, Whissant, Arpsant, Violinisant,
Flachiko, Blaxer and Cerbego (their names, designs and types) are after the fakemon art of the same fanpage
(@a.fakemon); their models, abilities, stats, moves and Pokédex entries are our own. The CobbleEffortian (UFO) Magnemite and Magneton and
Magnalien (its name and design) are after the same fanpage's art; their models, stats, moves and Pokédex entries are
our own. The designs of Tearion, Shallorn and Pungallium are after the same fanpage's
art; their names, models, stats, moves and Pokédex entries are our own. Phanturn (its design) is after art the user shared (artist not
named); its name, model, stats, moves and Pokédex entry are our own. Boracle and Sunflare (their designs) are after art the user shared
(artists not named); their names, models, stats, moves and Pokédex entries are our own. The Nicodex (Nicotiny to Nicodrake, #3097-3115:
their names, types, concepts, signature moves and abilities and Pokédex entries) is the user's design; Bongwater's name and
entry, the models, stats and other moves are our own.
The Liquor Meadows' Pokémon (Hopsprout to Bacchudrake, #3116-3135: their names, types, concepts, signature moves and
abilities and Pokédex entries) are the user's design; Bootlegger's entry, the models, stats and other moves are our own.
The evolution lines of 0.80.0 (Curedrake, Smolderstump, Modwing, Subohmega, Maltwort, Kegguard, Avalanche Hound,
Copperpot, Alembix: names, types, methods, signature abilities and moves, concepts, final stats) are the user's design;
the abilities' effects, models and the middle stages' stats are our own.
Hopple and Rabbrute (their names and designs) are after the Sundor Region's fakemon art (#102, #103); their models,
stats, moves, Pokédex entries and the Call of the Den fusion are our own (the fusion is the user's idea).
The CobbleEffortian (Ghost/Fire) Gastly, Haunter and Gengar designs are after @tomats_art's art; their models, moves
and Pokédex entries are our own.
Chawp, Kiq and the Gi forms of Sawk, Throh and Kiq are after @magikdex's Cornera region art (Chawp and Kiq keep
their names); the models, moves, the Master's Gi and the dojo are our own.
Tardigrub and Aristograd are after @victorious_trainer's Pokémon Victory art (names kept); the models, Cryptobiosis,
Grub Volley and Pokédex entries are our own.
Sparkling and its Swarm Form are the user's design, after art they shared (artist not named); the name, models,
Murmuration and Pokédex entry are our own.
Kidlope, Shadelope and Ghillope are after art the user shared (artist not named); the names, models, Bramble Ambush
and Pokédex entries are our own.
The CobbleEffortian Slugma and Petroil are after @Kai_FakemonsR's art (Petroil keeps its name; the user made them
Poison/Fire); the models, the Garbage Bag and Pokédex entries are our own.
Dracomizer, Velozolt, Arctosaur and Dunclovish are after art the user shared (names kept, artist not named); the
models and Pokédex entries are our own.
Fridgimp, Freelzebub, Awkwaddle, Waddical, Fluffear and Coateary are after the "Snowy Routes" art the user
shared (names kept, artist not named); the models and Pokédex entries are our own.
Stackid, Stackoulder and Piloulder are after art the user shared (names kept, artist not named); the models and
Pokédex entries are our own.
Ufly and its Swarm Form are after @maumesdex's art (name kept); the models, Neon Swarm and Pokédex entry are our
own.
The CobbleEffortian Groudon (Steel/Fire) is after the regional Groudon art by Hoops and Hiphop, and the
CobbleEffortian Rayquaza (Flying) after Pigeon Chop's art; the CobbleEffortian Kyogre (Ground mud fish) is the user's
idea. Their models, moves and Pokédex entries are our own.
The CobbleEffortian Nidoran♂, Nidorino and Nidoking (Fire/Dragon) are after the user's "Kiruvian" regional art
(artist not named; its types were set aside for Fire/Dragon at the user's request); models, moves and Pokédex entries
are our own.
Squirmlet, Nozzlurm and Onychydra are after the velvet worm art by the user's friend on r/fakemon (signed "sno"),
used with the artist's permission; names, Bug typing (the user's call), models, Hydrostatic and Pokédex entries are
our own.

The Digimon (Koromon, Agumon, Greymon, MetalGreymon, BlitzGreymon, Omegamon Alter-S and Alter-B) belong to
Bandai / Toei Animation; their models are built by hand after the official art the user shared (no pixels copied),
and their moves, stats and Pokédex entries are ours. An unofficial, non-commercial fan crossover.
The Digimon roster, levels and evolution links come from wikimon.net (facts only, kept in
`tools/digimon/data/wikimon.json`; no wikimon text or images are copied or shipped; its art is only looked at to
build our models by hand).

CobbleEffort: Encore's singers (Melodroid and its 21 evolutions) are original Pokémon whose looks are inspired by
singing-synthesizer voices and their characters (Hatsune Miku, Kagamine Rin and Len, Megurine Luka, MEIKO and KAITO
by Crypton Future Media; Kasane Teto; Akita Neru; GUMI and Kamui Gakupo; Lily; IA; Yuzuki Yukari; Kizuna Akari;
Tohoku Zunko; MAYU; v flower; KAFU; Fukase; SeeU; each belongs to its owner). The models (built by hand, no art
copied), names, moves and Pokédex entries are our own; the signature moves and discs are named after songs those
voices sang. **The discs' music is original**: stand-in tunes generated by `tools/encore/compose.py` in each song's
style (tempo, mode, groove, a synthesized "la-la" voice); no recordings, melodies or lyrics of the real songs are
used or shipped. The secret singer is a calm, monk-inspired robot made respectfully at the user's request, not a
likeness of any real person. A non-commercial fan work, not affiliated with any of the voices' owners.

CobbleEffort: Encore bundles **JLayer 1.0.1** (javazoom.net), the MP3 decoder its Recording Studio uses, unmodified as
a nested library jar, under the GNU LGPL 2.1 (text in `encore/LICENSE-JLayer-LGPL.txt`, shipped in the release zip;
source: Maven Central `javazoom:jlayer:1.0.1`). Songs players burn are their own responsibility.

## Code and data

The build scripts, generator, data and resolver JSON are licensed under the
[Mozilla Public License 2.0](LICENSE), the same licence Cobblemon's code uses.

## Inspiration

* **CobblemonMoreCosmetics** (Archaeus) set the "more cosmetic forms through the cosmetic slot" model this mod follows.
* **The Backrooms** by Kane Parsons (Kane Pixels) is the source of the Still Lifes and the Level 0 look. This is fan
  work; no footage or art from the series is used.

* **Five Nights at Freddy's** by Scott Cawthon inspired collection #6 (fan work; no art or assets from the games
  are used).

* The **transgender pride flag** was designed by Monica Helms (1999) and inspired collection #10.

* The **Major Arcana** of the tarot (the traditional imagery, as in the public-domain Rider-Waite-Smith deck of 1909)
  inspired collection #11; the symbols are drawn from scratch.

* **Naruto**, **Naruto Shippuden** and **Boruto** by Masashi Kishimoto (and Mikio Ikemoto / Ukyo Kodachi) inspired
  collection #9 (fan work; no art from the series is used).

Pokémon and all related names are trademarks of Nintendo, Game Freak and The Pokémon Company.
CobbleEffort is not affiliated with or endorsed by them, the Cobblemon team, or Kane Parsons / A24.
