# CobbleEffort: project rules

Cobblemon sidemod (one jar for Fabric and NeoForge; all data and assets except the creative tab) adding cosmetic
forms via Cobblemon's cosmetic slot and aspects. Built against Cobblemon 1.8.4 / Minecraft 1.21.1.

## Rules that always apply

1. **Cosmetics cover whole evolutionary lines.** Never give a cosmetic to a single stage. Collection configs
   (`tools/collections/<name>.json`) list one species per line in `lines`. The generator expands each one to its
   full family (pre-evolutions, evolutions, branches) from Cobblemon's species data, and fails if any member can't be
   retextured. Don't hand-edit generated files; change the config/style and rerun the generator.
2. **Mirror every vanilla resolver variation** (shiny, female, regional, model swaps, layers) with the cosmetic aspect
   added, in Cobblemon's order, in an `order: 9000` resolver. Each style sets `EMISSIVE` ("disable" for Backrooms,
   "retexture" for Thanksgiving/Halloween). Styles may set `FRAMES`/`FPS` for animated textures (Halloween: 4 @ 5fps).
3. **Each collection has its own cosmetic item** (unique across collections; the generator enforces it). Until #23
   collections never shared species; the unused lines then ran out, so since #24 they may overlap (the user's call):
   `generate.py pick` (random, fully modelled) takes never-used lines first, then the least-used. Lines the user asks
   for by name go in `lines` first, then `pick` the rest.
4. **Every jar produced is delivered as a zip containing the .jar.** `./gradlew build` → `build/libs/<name>.zip`;
   the bare jar is only an intermediate in `build/tmp/jar/`. Hand users the zip, never a loose jar.
5. Generated textures are adaptations of Cobblemon assets (CC BY-NC 3.0), plus Mega Showdown's (CC BY-NC-SA 4.0,
   under `compat/mega_showdown/`): keep `CREDITS.md` accurate; non-commercial.
6. **Always build for the user's mod stack** (`tools/compat/mods.json`): Mega Showdown (+ Extra Megas, Ores),
   Cobblemon: AllTheMons x Mega Showdown, Cobblemon Baby Legends, Cobblemon Lost Lore, Legendary Monuments, Fully
   Hisuian Starters RP, Poke Costumes DP, Planeta Cobblemon free pack RP (bridged, below). The generator reads their jars from `tools/compat/jars/` (gitignored; ask the
   user for any that are missing, and never commit them). It merges species data (other mods' pre-evolutions and evolutions
   join families), retextures forms from `derivatives: true` mods, passes through forms from the others, pins
   model+poser on every copy, and vendors Cobblemon's model/poser/animations when a no-derivatives mod overwrites
   them. Members modelled only by a no-derivatives mod go under `painted` in mods.json.
   **Never name a model another mod/pack provides** in a resolver: Cobblemon loads every named model at startup and the
   game hangs on the Mojang loading screen if one is missing (data packs' and disabled resource packs' assets never
   load). Only `cobblemon:` models Cobblemon ships, or `cobbleeffort:` copies (Vendor), are allowed. Posers too (they're
   resolved at render time). The generator (`check_launch_safe`) and `validateData` enforce it. When a mod is added to the
   stack, add it to mods.json and rebuild everything.
   **Old-layout resource packs** (`bedrock/models|posers|animations|species`, e.g. Planeta Cobblemon): Cobblemon loads
   that layout first into the same names, so their meshes lose to any mod's while their textures win (scrambled).
   Mark them `"bridge": true` in mods.json (last): `tools/bridge.py` turns the user's copy into a current-layout pack
   (files at every competing path, its resolver at the lowest order, other resolvers for those species cut to forms
   with their own mesh) in `build/bridge/` (also run by `generate.py build`), never committed or shipped, and Stack
   sees that layer as its bridge so cosmetics vendor the models it replaces. Hand the user the bridge zip.

## Workflow

- Collections: `tools/collections/<name>.json` (aspect, feature, style, cosmetic_items, lines, optional `line_styles`)
  + `tools/styles/<style>.py` (`retexture(base, eyes, seed, shiny, frame=0, layer=False)`, `EMISSIVE`, optional
  `FRAMES`/`FPS`). `layer` is False for body textures, "emissive" or "plain" for layers. Optional
  `EXTRA_LAYERS` (list of {name, emissive, translucent, frames, fps}) + `extra_layer(name, base, eyes, seed, shiny,
  frame) -> Image | None` adds style-owned layers (named `cobbleeffort_<name>`), e.g. Christmas lights.
- Sprite collections (`"mode": "sprite"`, no style; `tools/sprites.py`, Game Boy Sprites): the model itself is
  replaced. For every union of the species' variation aspect sets, what Cobblemon resolves (model, poser, texture) is
  posed (standing pose's animations at t=0, transformedParts hidden), software-rendered front/back at 1 px/unit in
  depth slices, quantised to Game Boy tones (GBC palette from the shiny texture), and written as a layered plane model
  (`cobbleeffort:gb_<model>_<digest>.geo`) + poser (`cobbleeffort:gb_<poser>`, original portrait framing) + our
  animation group `cobbleeffort_gbsprite`; each copy pins all three and switches every layer off (no passthrough:
  their model can't be named). Preview manifests carry `retextured_model`; render.js uses it.
- Shared helpers: `styles/_horror.py` (Halloween), `styles/_festive.py` (Christmas), `styles/_spring.py` (Easter),
  `styles/_animatronic.py` (FNAF; one thin `fnaf_<look>.py` module per look).
  Numpy-painted collections share `styles/_fx.py` (`make(painter, look, animate, paint_layers)`; paint_layers also
  paints plain layers and emissive layers covering >15% of the texture): Deep Sea `_abyss.py`, Arc Light `_arc.py`
  (`bolts()` = branching arcs, re-struck per frame in `animate`), Abyss `_void.py` (`void_*`; the void, not the sea),
  Ancient Ruins `_ruins.py` (`courses()`, `glyphs()`; not Stone Statues), Gilded `_gilded.py` (shiny = platinum).
  Glacial `_glacial.py` (not Ice Sculptures), Kitsune `_kitsune.py` (`face_marks()` from face hints; foxfire = top of
  the height map). Cosmetic items must be unique across collections (incl. multi-item ones; generate.py checks), and
  not one Cobblemon itself uses as a cosmetic for one of the species (e.g. its dyes: Gengar takes pink dye). #24-28:
  Super Mario `_mario.py` (eyes keep their colours; shiny = the other power-ups), Nimbus `_nimbus.py` (`clouds()`),
  Pajama `_pajama.py`, Pinkan Island `_pinkan.py`, Prismatic `_prism.py` (shiny = black opal).
  #29-33: Sakura `_sakura.py` (blossoms at least 2.2 px), Shadow `_shadow.py` (Colosseum/XD), Slayer `_slayer.py`
  (Demon Slayer-inspired haori + breathing), Sunburst `_sunburst.py` (`sun_*`), Toxic Chain `_toxic.py`.
  #34-38: Undertale `_undertale.py` (`soul_*`; `heart()` shared), Pokemon Unite `_unite.py` (purple team, shiny
  orange), Zelda `_hyrule.py`, Valentine's Day `_valentine.py`, St. Patrick's Day `_patrick.py`.
  #39-41: April Fools' Day `_fools.py`, Star Wars `_galaxy.py`, LGBTQIA+ Pride `_pride.py` (flags by height, like
  Trans Pride #10).
  Patterns must read at u = 1 (one texel per model unit): test the small textures, not just the big ones.
- `WANTS_HINTS = True` on a style makes the generator pass `hints=` (from the model's `.geo.json`: `tex_size`,
  `head_front`, `head_top`, `torso_front` rects in geo UV units). Many Cobblemon models have separate eye cubes, so
  don't locate a face from the eye mask; use the hints. `WANTS_HEIGHTS = True` passes `heights=` (a float array the
  size of the model's texture in geo UV units: each texel's height on the model, 0 bottom to 1 top, NaN if unused),
  for effects that must line up across the whole body (Trans Pride's flag stripes).
- `addon_lines` in a collection config: cosmetics for Pokémon modelled by another mod (e.g. Xurkitree from ATM x MSD /
  Ultra-Beasts). Never copy or recolour another mod's art unless its licence allows it. Extract only the UV layout
  (`tools/addons/extract_layout.py`, run with `python3 -I` from outside their checkout) and paint an original texture in a
  builder (`tools/addons/<name>.py`: `build(out_tex_root, aspect, mod_id) -> (variations, manifest_entry)`).
  Disable their glow layers by name if the texture changes.
- When a requested Pokémon isn't modelled by Cobblemon, check the stack's mods first (ATM x MSD models many,
  e.g. Xurkitree), then other public mods (e.g. Cobblemon Ultra-Beasts).
- Regenerate: `python3 tools/generate.py --cobblemon <cobblemon>/common/src/main/resources build [collection]`
  (needs `assets/cobblemon` incl. posers/animations + `data/cobblemon`, the compat jars in `tools/compat/jars/`
  (Lost Lore: a directory of its `common/src/main/resources`), and Cobblemon's Kotlin sources next to the resources
  for converting Kotlin posers). The output is deterministic, so check reruns with md5.
- Release zips also contain `README.txt`, the player guide (`dist/README.txt`, written by `tools/make_readme.py` at
  the end of every `generate.py build` from each config's `readme` block and `tools/readme/<name>.json`). A new
  collection needs a `readme` block (number, title, example, summary, looks, optional specials/warning).
- New Pokémon (species Cobblemon has data for but no model): one builder per species in `tools/models/<name>.py`
  using `tools/models/_voxel.py` (OBJ/mesh -> voxels -> boxes -> box-UV texture; Cobblemon only supports box UV, laid
  out as vanilla's ModelPart; `load_mesh` reads GLB/glTF, textured OBJ zips and low-poly meshes, `pip install scipy
  trimesh`). Ask the user for Tripo exports as GLB with a reduced face count (~20k faces is plenty at this voxel
  size and fits the chat upload limit). Commit the voxels npz, not the source mesh. All ids in the cobbleeffort namespace, the
  animation group `cobbleeffort_<name>`; `species_additions` sets `implemented`; spawns in `spawn_pool_world`.
  Never copy another pack's model/art without a licence or written permission (the user's own models are fine).
  Cobblemon-style cleanup (all builders): `vx.keep_largest` drops loose bits a generated mesh carries (not for
  models made of separate pieces), `vx.smooth` (blurred SDF, keeps parts up to 2 voxels thick, never splits a
  piece), `vx.fit_bone_boxes` (fewer, chunkier boxes; or `vx.fit_budget(bone, n, MAX_CUBES, lam, weights)` for a cube
  limit: candidate boxes at several tolerances/grids, greedy non-overlapping pick, then growth) and
  `vx.paint_box_shaded` with `vx.exposure` (lit tops, side
  gradients, darker silhouette/crease edges; one-voxel stair steps don't count as edges). Keep per-voxel noise tiny.
- **CobbleEffort's own Pokémon** (original species, the user's idea and look; I write names, Pokédex entries, stats,
  moves): `tools/newmons/build.py [--showdown <cobblemon>/data/cobblemon/showdown.zip]` (the flag checks every move
  and ability). SPECIES config (dex from 3001: the stack uses none of 3000-3999; types, abilities, stats, learnset, TMs,
  egg moves, evolution, drops, spawns, entry, how-to-get), one hand-built box model per species in
  `tools/newmons/models/<name>.py` on `tools/megas/_boxmodel.py` (`K` texels per unit: `paint(..., k=K)` makes the
  image K times the geo's texture size so faces stay sharp) + the shared rig `tools/megas/_rig.py` (animations/poser
  from bone names, also used by the megas). Species `cobbleeffort:<name>` in `data/cobbleeffort/species/<line>/`,
  dex entries + the `cobbleeffort:cobbleeffort` sub-dex added to `cobblemon:national` (dex_additions), spawns in
  `spawn_pool_world`, lang `cobbleeffort.species.<name>.name|desc`, resolver order 0, README table between
  `<!-- newmons -->` markers, player guide from `tools/readme/_new_<name>.json`. Layers come from the shaders: a glow
  colour -> emissive `cobbleeffort_glow` layer (3 flicker frames); an alpha between 0 and 255 -> translucent
  `cobbleeffort_shell` layer (cut out of the base texture; listed after the glow so the shell doesn't hide it). Rig:
  `spin*` bones turn round z in battle idle and fast in physical moves (gun drums). CUSTOM_MOVES -> Cobblemon datapack
  moves `data/cobbleeffort/moves/<id>.js` (`Object.assign({}, Dex.data.Moves[base], {...})`, lang `cobblemon.move.<id>`);
  test them in node against Cobblemon's Showdown, sending the species as Cobblemon does (id `cobbleeffort<name>`,
  name `cobbleeffort:<Name>`). Starters: data-pack categories in `data/cobbleeffort/starters/`; Cobblemon shows ONLY
  data-pack categories once any exist (default `useConfigStarters=false`), so STARTER_CATEGORIES ships its built-in
  regions (copied from its default config) plus ours (OUR_STARTERS). Lines so far: dentistry (Cavitot -> Amalgum lv 24
  -> Orthodread lv 42; Dark, Dark/Steel; shiny = minty enamel + gold metal; `models/_teeth.py`); coal butterfly, the
  starter (Coalarva -> Cinderoon lv 16 -> Gatterfly lv 36; Fire/Bug; Blaze / Skill Link; translucent ash cocoon with
  the larva inside; Gatling arms; Machine Gun Stinger; shiny = blue fire; `models/_coal.py`); mantis (Prayling ->
  Mawntis lv 22 -> Mantasma lv 40 at night; Grass/Bug, Grass/Ghost; eyeless; ability Blindsight = its own moves always
  hit, incl. semi-invulnerable targets; shiny = orchid pink; `models/_mantis.py`). CUSTOM_ABILITIES -> Cobblemon
  datapack abilities `data/cobbleeffort/abilities/<id>.js` (raw Showdown ability object, lang `cobblemon.ability.<id>`);
  an `evolve` tuple may carry a 4th item: extra requirements (e.g. `time_range` night). The mantis reference is a
  free-to-use picture found online (untagged; its labels Blygentom/Briartom/Xygenthorn are the fakemon's names, not an
  artist tag); the user's description led, and our names and models are our own.
  Mummy line, the water starter (Mumpillar -> Sarcoon lv 16 -> Pharantis lv 36; Water/Bug; ability Pharaoh's Curse:
  once per battle (`target.m.pharaohsCurse`) a KO hit leaves it at half HP, healing up to half if lower, +2 Atk/SpA;
  hidden Torrent; shiny = turquoise + rose gold; `models/_pharaoh.py`); OUR_STARTERS holds Coalarva and Mumpillar.
  Route one (#3013-3023, line "route_one", `models/_route.py` helpers + `_knife.py`, `_cardinal.py`, `_radish.py`):
  Pipider -> Blanketula (Bug/Grass, 14), Shivnymph -> Sheathalis -> Cutlassfly (Bug/Steel, 7/10, floater with blade
  wings), Cardling -> Rubraptor (Fairy/Flying, 22), Squeakling -> Elastigoose (Water/Flying, 25, "swims": surface
  spawns), Raddent -> Rattlebunch (Grass/Normal, 20). Plane parts (leaves, blades, feathers) are edge-on from the
  side: tilt them (rotation) so their faces show. Rod boxes run along -z before rotating (`along()`).
  Fossils (#3024-3027, line "fossil", `tools/newmons/fossils.py`, data only): fossil items are echo shards with
  custom_data `{cobbleeffort_fossil: <key>}` + name/lore/custom_model_data icon (overrides in
  `assets/minecraft/models/item/echo_shard.json`); Cobblemon fossil entries match them with the legacy predicate
  `{"item", "nbt"}`. Found by brushing suspicious gravel (archaeology loot tables) in our structures (`spire_stump`
  in forests/swamps, `riverbed`, `seabed`: 8 suspicious gravel + bone-block markers since 0.69.0); templates via the
  Kanto NBT writer. Petroleodd's fossil is a Bucket of Tar from CobbleEffort: Kanto (0.69.0, the user's call): tar is
  a real fluid there (`kanto/.../Tar.java`: Architectury fluid/LiquidBlock/BucketItem, sticky; `kanto/tools/make_tar.py`:
  textures, fossil entry `data/cobbleeffort_kanto/fossils/`, the bucket in `#cobblemon:fossils` so the client inserts
  instead of pouring, tar lakes surface (rarity 12) + underground via BiomeModifications, the `tar_pit` structure moved
  there); Ancient Tar is `legacy` (keeps its fossil json + icon, no longer found). Fossil items join the creative tab
  via `tools/newmons/creative_items.json`; newmons build.py reruns `tools/make_creative_tab.py` (it was stale from
  0.49.0 to 0.68.0 because only generate.py ran it).
  **Held-item evolutions**: Cobblemon takes the held item when it OFFERS a level_up evolution and drops offers whose
  requirements stop passing unless `permanent: true` (as its Happiny/Oval Stone has); build.py sets it with `consume`. Petroleodd -> Petroleossil (Rock ->
  Rock/Dragon, lv 45 holding a King's Rock, `consume`; design by @aalacer398, with permission, names kept); Mycolith ->
  Taxitower (Rock/Poison, lv 38; Gemini's Prototaxites idea; ability Paleomycelium = Grass forceSTAB + immune to
  powder/Leech Seed; move Devonian Drift = a foeSide condition, raw JS move with its own `condition` and battle lang
  `cobblemon.battle.sidestart|sideend.ally|opponent.<id>`, `cobblemon.battle.damage.<id>`). A CUSTOM_MOVES entry
  with "js" is a whole move; without, it's Object.assign on "base".
  Jerboa mice (#3028-3029, `models/_jerboa.py`; design by NyonTox, with permission): Jerbolt -> Mesmerboa
  (Electric/Psychic, `evolve_stone` = item_interact with a Thunder Stone), floaters whose tail is a `ring` bone: a
  circle of rod segments banded yellow/violet (violet glows) + a bolt plane; the rig turns `ring*` bones round z in
  idle (slow), walk and battle (faster).
  Land sharks, the pseudo-legendary (#3030-3032, `models/_landshark.py`: polygon fins, flame-tongue planes, translucent
  smoke): Sharkindle -> Forgnash (40) -> Magmalodon (60), Steel/Fire, `growth: slow`, 300/420/600.
  Jormbuoy -> Jorminous (#3033-3034, `models/_jorm.py`; Zorneo x Norden region series, creators' permission, names
  kept): Water -> Water/Ghost by Dusk Stone at level 45+ (`evolve_stone` with a 4th item: extra requirements),
  `aquatic` (swims, breathes underwater), surface spawns on oceans; oars are `oar_*` bones (they sway).
  Type: Error (#3035, `models/typeerror.py`): species type Normal, ability System Error makes it the "Error" type in
  battle (onEffectiveness: neutral except Normal = 2x; onNegateImmunity for Ghost; its Normal moves get
  ignoreImmunity + their own onEffectiveness: 2x on Normal, else neutral). Genderless (`male: -1`), catch 3.
  Tanhyll (#3036, `models/tanhyll.py`; the art's own name): Normal/Fighting anteater, ability Insectivore (its
  attacks' onEffectiveness = 4x on any Bug-type target, plus onAnyNegateImmunity for Bug targets of its own attacks);
  Cobblemon's Showdown reports 4x hits as `-extremelyeffective`.
  Tikimp -> Tikilla (#3037-3038, `models/_tiki.py`): Normal/Fighting kickboxing apes (skull face, tiki-mask fists), lv 32.
  Mousense -> Sensarat (#3039-3040, `models/_sense.py`; the art's names): Normal rodents with eyes always closed, lv 22;
  `_sense.whisker` = thin whisker ribbons (a 0 x 1 rod cut to a tapering line; plain rods under 1 unit round to nothing).
  Gigantler (#3041, `models/gigantler.py`; art by @rontoregion, name kept): Normal moose, three palmate crown antlers
  (palms = wide flat rods aimed along the palm, `t2` = palm height; lobed `tine`s); LIFT raises all non-leg boxes for long legs.
  Assoulsect (#3042, `models/assoulsect.py`; art by @mazenta_inku, name kept; the user's idea: fallen Bug Pokémon
  bound into a hive mind by Ophiocordyceps): Bug/Ghost, genderless, undiscovered, single stage; ability Hive Mind
  (`onTryHit`: a Bug-type foe's move on it is cancelled with `-activate`; a damaging one hits a random active member
  of the attacker's own side via `this.actions.getDamage(source, victim, move)`; battle lang via the ability's
  "battle" dict); hidden Effect Spore. Fog = `clump()` stacks, translucent soul wisps (shell layer), `cordyceps()`
  stalks with glowing tips; extra head bones `head_top`/`head_mask`/`head_green` sway.
  Capybrute (#3043, `models/capybrute.py`; art by @Kai_FakemonsR, name kept; capybara/marmot): Ground/Fighting,
  Guts / Thick Fat / Unaware; a domed back built as front-to-back slices under a dome curve (smoother than stacked
  tiers), `slash()` markings, low head with buck teeth.
  **Regional forms** (`tools/newmons/regional.py --cobblemon <res>`, standalone): aspect `cobbleeffortian` (flag
  species feature + assignment), form "CobbleEffort" appended via species_additions (Cobblemon appends `forms` and
  `evolutions`; getForm picks the last form whose aspects all match), types/abilities/moves/pokedex/evolutions per form
  (evolution results "<next> cobbleeffortian"), texture-only resolvers at order 5 in `resolvers/regional/` (Cobblemon's
  models stay; female/regional model swaps below still apply; cosmetics at 9000 win), textures recoloured from
  Cobblemon's by HSV rules + warning `spots()`, spawns in `spawn_pool_world/regional_<line>.json`, README section by
  hand. Lines: Caterpie/Metapod/Butterfree (Bug/Poison, art by @MerphISC for Caterpie; shiny electric blue + orange);
  Mudbray (Dark, emo; art by @wescos_region): LINE entries may set `generation`, one type, `geo` (the painter then gets
  `geo_rects` box-UV face rects to paint by bone), `model`, `how_where`; an evolve result with a namespace is a species
  of its own (Sirfetch'd style): Mudbray -> `cobbleeffort:ignitemare` (#3057, Dark/Fire, `models/ignitemare.py`, a
  gaunt wendigo-like skeletal fire horse), whose SPECIES `pre` = "mudbray cobbleeffortian" sets its preEvolution.
  Spawns for all regional forms go in `spawn_pool_world/regional.json`.
  A LINE entry with `box` = a box-model module (`tools/newmons/models/<name>.py`) gets a model of its own:
  `build.write_model_assets(name, hand, folder)` writes geo/poser/animations/textures (`<sp>_cobbleeffortian`), the
  form gets the module's baseScale + hitbox, and the resolver pins model + poser and switches off every layer Cobblemon
  gives the species (`base_layer_names`). Also `moves_drop`, and `spawns` = full rules (position, condition, bucket,
  level, weight; submerged ones get the "water" preset). Tentacool/Tentacruel (Water/Dark deep-sea squids, `_squid.py`,
  `tentacool_cobbleeffortian.py`, `tentacruel_cobbleeffortian.py`; the user's art, artist not named): submerged spawns
  in `#cobblemon:is_deep_ocean` at maxSkyLight 7.
  Foongus/Amoonguss (Grass/Steel Phillips-head screw mushrooms, `_screw.py`: `capf` cross slot + rivets, `threadf`
  slanted threads, `screw()` tapering threaded shafts, `facef` spiral eyes; the user's art, artist not named):
  underground (canSeeSky false, maxY) and mineshaft (`structures`) spawns.
  Kyogre (Ground mud fish, the user's idea), Groudon (Steel/Fire, Hoops and Hiphop's art), Rayquaza (Flying, long and
  coiled, Pigeon Chop's art): `box` models `*_cobbleeffortian.py`; Mega Showdown models and implements Kyogre/Groudon, so
  `base_layer_names` also reads the stack's jars (its `emissive`/`alpha_eyes`/`translucent` layers are switched off);
  LINE `behaviour` = a form-level behaviour override (the mud fish walks); model `LOCATORS` {name: (bone, pivot)} adds
  locators (MSD's riding seats `seat_1`/`seat_2`); the preview manifest's `original` is null when Cobblemon has no texture.
  Rayquaza's coil = rods along a helix in chained `coil_*`/`neck_*` bones (they ripple), cut-out hex fins/ribbon links.
  Nidoran♂/Nidorino/Nidoking (Fire/Dragon, the user's "Kiruvian" art, artist not named; `_nidoflame.py`: `patched()`
  glowing hex magma patches, `plate()`, `earf()` red-edged ears, `hexplate()` stone armour, translucent `crystal()`
  quartz): NIDO_REPLACE poison -> fire/dragon moves; LINE evolve lvl "<x>_stone" = item_interact with
  `cobblemon:<x>_stone` (Nidorino's Moon Stone); badlands/volcanic/savanna spawns.
  Bulbasaur/Ivysaur/Venusaur (Grass/Psychic mushroom frogs, the user's art, artist not named; `_shroomsaur.py`: palette,
  `skin(pads)` teal skin with orange joint pads, `stem` gilled cream flesh, `capf` speckled caps (`speck()` jittered
  grid, some speckles glow), `face_eye` (cheek rings), `cone`/`mushroom`/`leg` builders; caps on a `cap` bone):
  SHROOM_REPLACE poison -> psychic moves; Venusaur's Slumbering Aura (build.py CUSTOM_ABILITIES, also written by
  regional.py: onStart flag, first onResidual sleeps every other active Pokémon; tested `scratchpad/tools/slumber_sim.js`);
  regional.py writes the starter page `data/cobbleeffort/starters/regional.json` ("CobbleEffort Regional", order -96,
  REGIONAL_STARTERS as "<sp> cobbleeffortian level=10"); spawns in mushroom fields / dark forests.
  Gastly/Haunter/Gengar (Ghost/Fire hellfire forms, after @tomats_art's art; `_hellfire.py`: palette, `gas()` glowing
  translucent puffs, `flames()` fans of flame spikes, `red_spotted()`): FIRE_REPLACE swaps poison moves for fire ones,
  spawns HELLFIRE = hot biomes at night + the Nether (`dimensions` the_nether, `#minecraft:is_nether`). LINE `evolve`
  may be (next, "trade", learn): a trade evolution (Haunter -> Gengar). The preview manifest lists glow and shell layers.
  Chawp -> Sawk / Throh / Kiq (#3146-3147, line "cornera_fighters", @magikdex's Cornera art, names kept;
  `models/_gi.py` palette + `seamed()` quilted seams, `fan`, `ring_spikes`, `zigzag`; `_kiq.py` body shared with Kiq's
  Gi): Tyrogue-style branching at 20 (`stat_compare` / `stat_equal`); `evolve`/`evolve_alt` targets may be namespaced
  (another mod's species). **Gi forms** (`tools/newmons/gi.py`, run by build.py): flag aspect `gi`; species_additions
  append a "Gi" form (own empty evolutions) + an item_interact evolution whose result is the SAME species with the
  aspect (Cobblemon applies it in place; the item unlocks the Evolve button and is used up) + preEvolution Chawp for
  Sawk/Throh; resolvers order 5 pin `<sp>_gi` box models. The Master's Gi = echo shard custom_data
  {cobbleeffort_gi: "masters_gi"} (cmd 10; its override is appended last in fossils.build: overrides need ascending
  custom_model_data), shaped recipe, `dojo` structure (chest loot). Shaders take the face as the keyword `face`.
  Tardigrub -> Aristograd (#3148-3149, line "tardigrade", `models/_tardi.py`: palette, `face_ring()` mouth ring in a
  black X, `grub(m, bone, c, s, P, leg_bone, head_bone)` = a whole Tardigrub at any scale; @victorious_trainer's Pokémon
  Victory art, names kept): Water/Bug at 35, 8 legs `leg_<n>_<side>`; Aristograd = sliced ball with four pods painted
  by angle (PODS directions), mini Tardigrubs on `pod_*` bones in two; ability Cryptobiosis (once per battle, a KO hit
  leaves 1 HP, `target.m.cryptobiosis`); move Grub Volley (dragondarts base, Bug, smartTarget). Tested: tardi_sim.js.
  Sparkling (#3150, line "starling", `models/_starling.py`: palette, `eye_on`, `dotted()` = tiny birds' glowing eyes
  on a jittered grid; the user's design and art, our name): Electric/Flying solo/swarm like Wishiwashi. SPECIES
  `form_models` [(aspect, module)] (build.py): a form with its own model (`sparkling_swarm.py`, ~20 blocks at baseScale
  8), resolver one order up, the form gets the module's size/hitbox. Battle-only form "Swarm" (aspect swarm-form);
  ability Murmuration = Schooling on Showdown names `cobbleeffort:Sparkling[-Swarm]` (ids `cobbleeffortsparkling[swarm]`;
  Cobblemon names form species "<ns>:<Name>-<Form>"). Wings are xy planes swept back (rotation y): xz planes are
  edge-on from the front. `ring_swarm` = a vortex of little birds. Tested: swarm_sim.js.
  Ufly (#3159, line "ufly", `models/_ufly.py`: palette, `spotted()` glowing teal lights, `compound_eye`, `wing()`
  translucent oval planes, `mini_bug()`; @maumesdex's art, name kept): Bug/Psychic solo/swarm like Sparkling, Swarm Form
  `ufly_swarm.py` (a ~10-block flying saucer on a stalk planted in an arch, baseScale 3.3); ability Neon Swarm =
  Murmuration's script with Ufly's Showdown names (built from it in build.py). Tested: ufly_sim.js.
  Stackid -> Stackoulder -> Piloulder (#3160-3162, line "cairn", `models/_cairn.py`: palette, `stone()` with fine
  wandering cracks (thin ones turn to speckles at low K), `pebble()` = a flattened 3-layer stone, eyes `slit`/`stern`/
  `angry`; the user's art, artist not named, names kept): pure Rock at 20/40, Sturdy / Rock Head / Stamina; a cairn of
  faced stones, a boulder balancing stones, an inukshuk with floating standing-stone arms.
  Snowy Routes (#3163-3168, the user's art, artist not named, names kept): Fridgimp -> Freelzebub (Ice/Dark, line
  "snow_imp", `models/_snowimp.py`: `frosty()`, `icicle()`, `horn()`, `slant_eye()`; lv 45 while snowing = SNOWING
  requirements weather isRaining + biome `#cobblemon:is_freezing`), Awkwaddle -> Waddical (Ice/Water, "snow_penguin",
  `_penguin.py`: `penguin()` oval belly, `lens()` goggles; swim ring = 16 boxes round a circle; translucent cut-out
  surfboard on arm_right; lv 33), Fluffear -> Coateary (Normal -> Normal/Psychic, "snow_fluff", `_fluff.py`: `fluff()`,
  `pompom()`, `boa()` thick fur rods; Coateary's fur loops on a `mane` bone, the wrap on `skirt`; lv 20). SNOWY biomes.
  Squirmlet -> Nozzlurm -> Onychydra (#3169-3171, line "velvet_worm", `models/_velvet.py`: palette, `segf()` rings with
  a cyan jelly band at the front end + yellow back spots, `jelly` glossy water sacs, `eye_disc`, `toes()` lobed pads;
  art by the user's friend on r/fakemon, signed "sno", with permission; our names): Bug -> Bug/Water -> Bug/Dragon
  (the user wanted Bug; the art says Normal / Normal-Water / Dragon-Water) at 18/40; Onychydra's Hydrostatic = Primal
  Mimicry's script renamed (Water forceSTAB). Jungle/swamp/bamboo spawns (forests in rain).
  Kidlope -> Shadelope -> Ghillope (#3151-3153, line "goatrabbit", `models/_lope.py`: palette, `furry()` vine bands +
  crossing chest vines, `hoofed()` split hooves, `horn()` ridged, `ear()` (a rod pointing up shows its local "up" face
  to the front: INNER), `ruff()` leaf lumps round a ring, `sprig()`, `eye()` with lid/slant; the user's art, artist not
  named, our names): Grass/Dark at 16/36, Overgrow / Pickpocket; Ghillope's Bramble Ambush = Grass Sucker Punch (80).
  CobbleEffortian Slugma (regional.py, Poison/Fire, `slugma_cobbleeffortian.py`; `_petro.py`: palette, glowing
  oil-slick `sheen()`, `trubbish(m, bone, c, s)` mini Trubbish) -> Petroil (#3154, `pre` "slugma cobbleeffortian";
  @Kai_FakemonsR's art, name kept): LINE evolve (next, "garbage_bag", learn) = item_interact with the Garbage Bag
  (`tools/newmons/garbage.py`: echo shard custom_data {cobbleeffort_item: "garbage_bag"}, cmd 11; Garbodor drops it at 3%
  via species_additions `drops` = Cobblemon's own entries + ours: drop entries take item `components`; Garbodor's
  table draws 4 times a defeat, so 1% a draw is ~4% a defeat). LINE
  `spawns_kanto` -> `spawn_pool_world/regional_kanto.json` (neededInstalledMods cobbleeffort_kanto: tar_pit structure,
  near `cobbleeffort_kanto:tar`). Entourage: herd spawns (`pokemon-herd`, Petroil leader + Trubbish followers) and
  Trubbish's `behaviour` (species_additions REPLACE it: copied from Cobblemon + Petroil as a tolerated leader).
  Kanto 0.11.0 `KantoDrops`: `/kanto drops [roll N | give N | force] <pokemon greedy>` (rolls form.drops like a defeat;
  item names read from the components' translate key) and `/kanto dna [battles]` (Distortion's 3-8 Mew DNA per defeat).
  Pure Galar fossils Dracomizer, Velozolt, Arctosaur, Dunclovish (#3155-3158, line "pure_fossils", `models/_purefossil.py`:
  `slab_z`/`body_along` front-to-back bodies, `plates`, `eye_at`; the user's art, names kept): no spawns; made by
  Distortion 0.13.0's DNA Purifier (`dna/DnaStationBlock` = Analyzer/Purifier, placed beside either half of the DNA
  machine; `DnaMachineBlockEntity.MIXED` maps dracozolt/arctozolt/dracovish/arctovish to their two halves; a mixed
  fossil goes in with no Mew DNA, the Purifier cycles `target`, sneak-use starts PURIFY_TICKS (1 min), then
  `pokemon.setSpecies(cobbleeffort:<target>)` (keeps level/nature/IVs/moves, re-checks ability)). Synced Target and
  PurifyStarted; the renderer looks namespaced species up by identifier. It also purifies Shadow/Crystal Pokémon
  (Distortion 0.14.0, `aligned` synced: `Alignment.restore`).
  Regideity (#3058, `models/regideity.py`; art by @trainer_matz): Normal, Regigigas evolved, baseScale 4.4 (~23 blocks);
  SPECIES `evolves_from` = (target, file, evolution) writes `species_additions/<file>.json` adding the evolution to
  another mod's species (Regigigas + a Nether Star, item_interact); halos are `ring_*` bones (always turning).
  **HITBOX is in model units**: Cobblemon multiplies it by baseScale (build.py fails when hitbox x SCALE is far from the
  model's height); 20 old models were fixed in 0.61.0 (Calligrimm's was 15 blocks tall, small ones were 0.1).
  Pinlet -> Pinnant -> Pennacrest (#3059-3061, line "pinbird", `models/_pinbird.py`: `wingf` cut-out feather planes,
  `streamer()` banded tail streamers, `eye()`; the user's art, artist not named, inspired by pin-tailed whydahs; our
  names): Normal/Flying at 16/36; spawn ONLY at the `pinbird_nest` structure (`tools/newmons/nests.py`, run by
  build.py: a rocky crag with ledges and an overhanging hay nest + loot chest `chests/pinbird_nest`; spawn condition
  `structures`). Structures share `fossils.write_structure(name, spec, folder)`.
  Lesbeon (#3062, `models/lesbeon.py`; the meme art's own name, artist not named): Fairy/Fighting Eeveelution, female
  only; `evolves_from` may hold a LIST of evolutions: Eevee evolves on level-up when female (`properties`
  gender=female) with another female Eevee in the party (`party_member`, which skips the Pokémon itself), or with a
  Lesbeon in the party (so the second Eevee evolves too). Venus earrings are boxes >= 1 unit thick (thinner parts
  round to nothing in the texture); ears are triangle planes.
  **Level-up evolutions are passive**: Cobblemon tests a party's `level_up` evolutions every second and offers the
  passing ones with the Evolve button (optional), so requirement-only evolutions trigger without levelling.
  Ibuprofeon (#3063, `models/ibuprofeon.py`; art by psychedelic-lemur, name kept): Poison/Normal Eeveelution; SPECIES
  `data_files` writes extra data: a flag feature `ibuprofeon_ready` (assigned to Eevee) and a MoLang callback
  `data/cobblemon/callbacks/battle_ended/cobbleeffort_ibuprofeon.molang` (like Cobblemon's burmy one: c.players ->
  battle_pokemon -> original_pokemon; `current_hp == 1` + has_faced_opponents -> `apply('ibuprofeon_ready')`); Eevee's
  evolution requires `properties: ibuprofeon_ready`. Cone of shame = overlapping rings of plates; blister-pack tail.
  Tyrucrab -> Crabgron -> Primaclaw (#3064-3066, line "mimic_crab", `models/_mimic.py`: crab body/legs/pincer; art by
  @dude.dude.art, Tyrucrab/Crabgron names kept, Primaclaw ours): Bug/Rock -> Bug/Steel -> Bug/Ground at 32/50, claws
  imitating Tyrunt/Aggron/Groudon+Kyogre heads (the user's suggestion, 0.68.0: the REAL heads, borrowed); ability
  Primal Mimicry = Water forceSTAB (like Paleomycelium).
  **Borrowed model parts**: `tools/newmons/borrow_heads.py --cobblemon <res> --msd <MSD jar>` copies a bone subtree
  (head + ancestors as empty bones for the pose; glow/eyelid/closed/mouth_open/locator bones skipped, per-source `skip`)
  and packs its cubes' box-UV footprints (plain, shiny, emissive) into committed `tools/newmons/borrowed/<src>.*`.
  A model module's `BORROW = [{src, parent, at, rotation, prefix}]` mounts it (write_model_assets): footprints go below
  our texture area (width >= 256), bones get the prefix and move so the anchor (the head bone's pivot) lands on `at`,
  a `<prefix>mount` bone turns them (rotation y +90 points a -z snout to -x); not animated by the rig. Box UV can't be
  scaled, so bodies are built around the borrowed parts' native size. Only licences that allow it: Cobblemon (CC
  BY-NC), Mega Showdown (CC BY-NC-SA: models carrying its parts are shared under it); never no-derivatives mods.
  Larvorub -> Ovarupa -> Dracarabo (#3067-3069, line "dragon_beetle", `models/_scarab.py`: palette, `horn()` brown root
  + chevroned yellow tip, `clover()` pupils, `slab_xy()` = a slab along z rounded in cross-section, `lemniscate()`; art by
  @artworks218_, Ozera region, creator's permission, names kept): Bug -> Bug/Dragon at 20/42; Ovarupa's ball is 1-unit
  slices with radii in half units (whole box sizes, so the steps stay symmetric); Dracarabo's dragon-skull horn has a
  `jaw` bone. Shiny = teal + navy, pink eyes.
  Whippersnap -> Karkuttle (#3070-3071, line "whip_crab", `models/_whip.py`: palette, `sleepy_eye()`, `antenna()` rod
  chains, `leg()` jointed legs, `tipped()` orange-tipped fangs/claws; Zorneo region commission art by @RedmondJake,
  names kept): Bug at 30, Long Reach / Keen Eye / Sniper; long whip antennae arch back over the body.
  A. Fakemon starters (#3072-3080, art of the A. Fakemon fanpage, names/types/abilities from its cards; `_afake.py`:
  `round_eye`, `tongues()` edge peaks, `bx()`, `solid_of`/`ramp_of`; palettes `_wolfpup.py`, `_firebat.py` (`membrane()`
  cut-out wing/cape planes), `_fishface.py` (`grimace()`, `ring_eye()`, `fin()` planes)): Wigwoof -> Wolfevel ->
  Lycanmoon (Grass, Grass/Fighting; vine lasso on arm_right), Sounflame -> Operbat -> Nosfiretu (Fire/Flying),
  Fangfosh -> Fishugly -> Creepish (Water, Water/Ground, Water/Dark) at 16/36; their own starter page FAKEMON_STARTERS
  ("A. Fakemon", order -98, key afakemon).
  Phanturn (#3081, `models/phanturn.py`; the user's art, artist and name not given, our name): Ghost/Electric,
  Lanturn + Reaper Cloth (`evolves_from`, item_interact), a floater; golden pearl lures on swaying `lure_*` bones.
  Boracle (#3082, Psychic; Grumpig at 45+ holding a Twisted Spoon: level_up, consume + permanent, spring coil of rods,
  translucent crystal ball/veil = alpha colours) and Sunflare (#3083, Grass/Fire; Sunflora + Fire Stone; `disc()` =
  a front-facing round disc of crossed boxes, glowing flame petals): the user's art, artists and names not given.
  Second A. Fakemon trio (#3084-3092, @a.fakemon art; palettes `_splashmonkey.py`, `_songbird.py`, `_firepup.py`
  (`flame` glowing flame spikes, translucent `ghost`, `fur()` two-tone)): Brenkey -> Splakey -> Slackey (Water,
  Water/Fighting; swim ring = rods round a circle), Whissant -> Arpsant -> Violinisant (Grass, Grass/Psychic), Flachiko
  -> Blaxer -> Cerbego (Fire, Fire/Ghost; translucent phantom heads on `ghost_*` bones) at 16/36; starter page
  FAKEMON_STARTERS_2 ("A. Fakemon II", order -97, key afakemon2).
  UFO Magnemite line (A. Fakemon art): CobbleEffortian Magnemite/Magneton (regional.py, Electric/Psychic, `box`
  models `*_cobbleeffortian.py`, UFO_REPLACE swaps Steel moves for Psychic ones, night spawns) -> Magnalien (#3093,
  `models/magnalien.py`, `pre` "magneton cobbleeffortian", lv 45); `_ufo.py`: `hull()` banded running lights,
  `eye_at`, `antenna`, translucent `beam`, `ring()` rainbow rings (Magneton's spins on a `ring_orbit` bone).
  Tearion -> Shallorn -> Pungallium (#3094-3096, line "onion", A. Fakemon art, our names; `_onion.py`: `bulb()`
  stacked slices ~1.8 units thick (thinner reads as brickwork), `teary_eye()`): Grass -> Grass/Poison at 18/34.
  The Nicodex (#3097-3115, the user's designs: one per type, nicotine/tobacco themed, spawning ONLY in Kanto's
  Ashtray Wastes via `#cobbleeffort_kanto:is_ashtray`): models on `models/_nico.py` (palette BASE, `tube_z`, `disc_z`,
  `puff`, `eye_on`, `ring_pts`), one module per species; their 8 abilities + 10 moves live in `tools/newmons/nico_battle.py`
  (NICO_ABILITIES/NICO_MOVES merged into CUSTOM_*), engine-tested with a node harness (field conditions = an ability's
  own `condition` started as a pseudoWeather; onFaint works). Bongwater -> Hookahdra (36) is the only evolution.
  The Liquor Meadows' Pokémon (#3116-3135, the user's designs: one per type, alcohol-themed, spawning ONLY in Kanto's
  Liquor Meadows via `#cobbleeffort_kanto:is_liquor`; Sakekoi is aquatic, submerged spawns with the "water" preset):
  models on `models/_liquor.py` (palette, `tiers()` = solids of revolution, `helix()`, `glow_of`; `_hound.py` dog(m, s,
  adult), `_raccoon.py`), 7 abilities + 11 moves in `tools/newmons/liquor_battle.py` (LIQ_*), engine-tested (Showdown's
  `attackedBy` has no turn stamp: Roast & Press checks the LAST attack's type; `target.m` carries per-hit flags).
  Bootlegger -> Moonshiner (34, night). Names may hold spaces/accents (Avalanche Hound, Flambéer): species json names
  are ASCII (`ascii_name`, like Cobblemon's "Flabebe"), the lang keeps the accent.
  **Evolution lines (0.80.0, the user's design)**: `tools/newmons/evo_battle.py` (EVO_*: 9 abilities, 6 moves) and a
  block after the Liquor species that `.update()`s the old entries (first stages weaker, finals = the user's stats/types)
  and adds Curedrake, Smolderstump, Modwing, Subohmega, Maltwort, Avalanche Hound, Copperpot, Alembix (#3136-3143);
  Tavern Hound became Kegguard (#3132). Lines nico_leaf/nico_ember/nico_vapor, liq_brew/liq_hound/liq_still. `evolve_alt`
  = more level-up routes (Curedrake -> Cartelord holding King's Rock OR Relic Coin: no Amulet Coin in Cobblemon 1.8.4);
  requirements used: time_range + weather (sun), held_item, has_move, biome `#cobblemon:is_freezing`, party_member
  `type=fire`. build.py deletes a species json left in another line's folder (moved species); delete removed species'
  outputs by hand. Showdown's snow weather id is `snow` (not snowscape).
  Hopple -> Rabbrute (#3144-3145, line "den", Sundor Region art, names kept; `models/_den.py` palette + `dotted()` red-eye
  fur): a Wishiwashi-like solo/horde. Rabbrute = the permanent "family" form, baseScale 32 (~80 blocks, the user's
  ask). Fusion lives in CobbleEffort: Kanto (`DenCall` + `client/DenCallWheelOption`, 0.10.0): interaction-wheel
  option on a Hopple knowing `calloftheden` with 3+ Hopples in the party; the server removes every other Hopple (held
  items back), applies the `den_called` flag (species feature from SPECIES data_files) and `forceEvolve`s the
  Hopple's evolution (level_up + properties den_called, so it never triggers by itself). In battle the move is
  +1 Atk/Def per other Hopple/Rabbrute in the party (max 2; species id regex /hopple|rabbrute/).
  Writhing Rot (#3044, `models/writhingrot.py`; the user's art, artist not named, also "Infestower"): Bug/Dragon
  ancient paradox of Sudowoodo, Protosynthesis, genderless, labels ["paradox"]; hollow log body (`hollowf` ringed
  front), grub neck/feelers/tail from `segment_chain()` (per-rod `segf(az)` seams every 2.2 units), head bone under a
  `neck` bone so it follows the neck. Cobblemon 1.8.4 has no Booster Energy item (don't use it in drops).
  Wrapiglet -> Croissoar (#3045-3046, line "blanket", `models/_blanket.py`; r/fakemon art, artist not named; our
  names): Normal -> Normal/Flying at 26, pigs in a blanket; Croissoar is a floater whose paraglider (`cap` bone) is
  one continuous arch of slabs placed round a circle (each rotated by its angle about its own centre), ears = wings.
  Minnolith -> Placofin (#3047-3048, line "minnow", `models/_minnow.py`; art by Fionn Keeley, our names): Rock/Water
  fossils, level 38, aquatic; Minnow Fossil (fossils.py key "minnow", cmd 3) from the `riverbed` structure: a 2-layer
  bed (only its own blocks set, so the water stays) at OCEAN_FLOOR_WG with start_height -1 in rivers and swamps.
  Scorpaddle -> Pterygant (#3049-3050, line "eurypterid", `models/_eurypterid.py`; the user's art, artist not named; our
  names/types): Bug/Water fossils, level 40, aquatic floaters (paddles = arm bones); Telson Fossil (key "telson", cmd 4)
  from `seabed` (the riverbed builder with its own loot table) on ocean floors (`#minecraft:is_ocean`).
  Obubby -> Mumossum (#3051-3052, line "possum", `models/_opossum.py` with `baby(m, bone, c, s)` = a whole Obubby at
  any scale; art by @Fakemanss, names kept): Normal -> Normal/Fairy at 30, female-only (male 0.0); Mumossum carries six
  mini Obubbies as `joey_1..6` bones (they sway); custom move Joey Slingshot (populationbomb base, 15 power,
  `multihit` 6, `multiaccuracy` false; tested: 6 hits, Ghost immune). Ear planes tilt OUTWARD with rotation z = +sx*deg.
  Aetherim (#3053, `models/aetherim.py`; art by @LMRTRAINER, name kept): Normal; its type follows the tuft in its
  cosmetic slot (`tools/newmons/tufts.py`, run by build.py): Cobblemon cosmetic items match the ITEM only (no
  components), so each type uses its own vanilla item (16 wool colours + feather for Flying); named Tufts = that item
  with name/lore/custom_model_data (overrides on the vanilla item models), shapeless recipes; cosmetic_items/aetherim.json
  sets aspect `<type>-tuft` -> species form "<Type>" (SPECIES "forms"). Models may declare `FORM_VARIANTS` [(aspect,
  key)]: build.py paints each as variant key and key_shiny (+ glow layer) and adds resolver variations. Revelation
  Dance = its type-following attack (Judgment would stay Normal without a plate).
  Incl -> Incwell -> Calligrimm (#3054-3056, line "ink", `models/_ink.py`; the art's names, artist not named):
  Water/Steel -> Dark/Steel -> Dark/Steel at 30/50, growth slow; nibs are cut-out xy planes (`nibf(cx, tip_y, w, h,
  tip_up)`), ink-fire horns crossed planes (`firef(axis, centre, base, height, width)`), Calligrimm's maw = dark plate
  + glass-shard spikes (translucent shell) with a `jaw` bone, base tentacles in a `skirt` bone; baseScale 2.2 (kaiju).
  Engine tests for our moves/abilities: node scripts against Cobblemon's Showdown (team string field 4 = current HP).
  Egg groups are Cobblemon's ids (`water_1`, not `water1`): a wrong one stops the server at startup; build.py checks them.
  **Reference pictures for new Pokémon** (user's rule): unless the user says a picture is paid for or licensed, treat
  it as shared in good faith from a free source (fakemon art posted as free to use) and use it as the design
  reference without questioning it. Credit the artist in CREDITS.md when the user names one. Models are still built
  by hand from the description and picture; no pixels are copied.
- **Digimon crossover** (the user's request, 0.95.0): Digimon are CobbleEffort species (newmons build.py, block after
  the velvet worms; dex #3172+, label `digimon`, genderless) that spawn/battle/evolve like Pokémon, models hand-built
  after the official art the user shares (`models/_digi.py` palette + `striped()`/`eye`/`claw_fan`/`teeth_row`,
  `_greymon.py` Greymon/MetalGreymon body, `_omega.py` both Omegamon Alter knights (SCHEMES S/B)). Agumon line:
  Koromon -> Agumon 10 -> Greymon 20 -> MetalGreymon 35 -> BlitzGreymon 45 -> Omegamon Alter-S 55 -> Alter-B 70
  (legendary). **Sizes are lore sizes** (the user's call, Digital 0.18.0; the old "Greymon >= 15 blocks, +10 per
  stage" rule and the 35-block Demon Lords are gone): `tools/digimon/sizes.py` -> committed `data/sizes.json` (slug ->
  metres = blocks): LORE = heights as drawn next to people in the anime/manga/games (wikimon states a body size only for
  Valdurmon: 30 m wingspan), variants (X-Antibody, Black, G Erosion...) inherit their base's, everyone else = wikimon
  type -> body-plan group x level (GROUPS/TYPE_GROUP). build.py's `model_module` rescales a Digimon module's SCALE to
  it (the `_digi.sized(blocks, ...)` blocks in modules only set the starting point), `--data-only` refreshes the
  posers' portrait framing, digimon_gen/build.py set Pokédex height/weight from it. Signature
  moves pepperbreath/megaflame/gigadestroyer/greysword/garurucannon (-3045..-3049). Shiny = "Black" colours.
  **CobbleEffort: Digital** (`digital/`, fifth add-on, Architectury like Fusion; `./gradlew build` ->
  `build/libs/cobbleeffort-digital-<v>.zip`; `tools/make_assets.py <Cobblemon jar>`): the Digiball = a real
  `PokeBallItem` whose `PokeBall` (LabelModifier 3x on label `digimon`) is put into PokeBalls' private `defaults` map
  by reflection at class load (Cobblemon 1.8.4 has no datapack balls); its look is data (bedrock/poke_balls/variations
  resolver on cobblemon:poke_ball geo/poser, item/digiball 2D + item/digiball_model 3D, which Cobblemon's Fabric
  client registers for every ball in PokeBalls.all()); textures recoloured from Cobblemon's Poké Ball. Digitama =
  `DigitamaItem` (custom data `warmth`, +20 a second in a player's inventory, hatches at 6000 into HATCHES via
  PokemonProperties -> party or PC), 5% from defeated Digimon (BATTLE_FAINTED, like Kanto's Essence) + chest loot
  (Architectury LootEvent.MODIFY_LOOT_TABLE). make_share takes `--digital`.
  **The A-Z roster** (0.96.0, the user's plan: every Digimon in wikimon.net's alphabetical order, batch by batch,
  wikimon deciding evolutions): `tools/digimon/wikimon.py fetch <letters> | parse | image <names>` (wikimon.net is an
  allowed host; cache in $WIKIMON_CACHE, never committed; facts -> committed `tools/digimon/data/wikimon.json`: levels,
  attributes, types, fields, techniques, from/to with `card`/`main`/`with`/`warp`), `tools/digimon/roster.py`
  (ROSTER in order: name, types, role, abilities, our entry, optional stage/legendary; "(2006 Anime Version)" skipped),
  `tools/newmons/digimon_gen.py` (called from build.py after the Agumon line: dex 3301 + roster index; STAGE table =
  evolve level / blocks / BST / catch / spawn; ROLE stat spreads; TYPE_MOVES/TYPE_TM/TYPE_BIOMES/DROPS; links =
  wikimon to/from between implemented Digimon, minus card-only/DNA/warp, never both in the hand line; same-stage only
  one-way, +10 levels; several at one level are all offered). Models: one module per species (`models/<slug>.py`,
  slug = name lower-cased letters+digits), sized by `_digi.sized(blocks, HEIGHT, width)`; shared builders `_agumon.py`
  (variants), `_aegio.py` (goat-gods), `_digiwar.py` (armoured humanoid warriors). Batch 1 = Abbadomon..Agumon Hakase.
  **Digimon live in CobbleEffort: Digital** (0.97.0 / Digital 0.2.0, the user's call): build.py writes every species
  labelled `digimon` (and CUSTOM_MOVES with `"digital": True`) into `digital/common/src/main/resources` (RES switched
  per species; `remove_core_copy` clears old core files; ids stay `cobbleeffort:`), lang in
  `assets/cobbleeffort_digital/lang/en_us.json` (digital/tools/make_assets.py merges into it), own dex `cobbleeffort:
  digimon` + `data/cobbleeffort_digital/dex_additions/national.json`, `digital_check.py` validates that tree, the
  Digimon list in `digital/README.txt` between its "-- Digimon (generated) --" markers. make_share splits the Digital
  jar into "CobbleEffort: Digital Textures N" jars like the core (OWNERS, split_jar).
  **Detail standard** (the user's ask: much more detailed, from batch 2): ~64-unit humanoids on `_digibody.humanoid`
  (anatomical pieces, anchors dict; `shell()` curved plates, `dome()` caps), 100-250 boxes, K 3-4, shaders from
  `_digidetail.py` (skin with Bulge muscles + veins, armour = smooth plates with top/bottom trim, metal, strands,
  twisted vines, riveted, feathers, scales, fabric, leather, flame_inside cut-outs, eye()). Check every model with
  `scratchpad/tools/big.sh <module> "<wikimon name>"` (large front/3-4/side/back next to the art). Official designs
  only: no nude or sexualised anatomy added.
  The whole A section is in (0.98.0 / Digital 0.3.0, 98 roster entries; the 2006 anime versions skipped). Shared
  builders: `_digibeast.py` (`theropod()`, `quadruped()`, `ball()`, `slab_z/x`, `feather_wing()`, `bat_wing()`,
  `jaws()` with lower teeth placed by `rot_x`), `_digibody.cape()` (tattered panels), line palettes `_algo.py`,
  `_arkadi.py`; variants share one module's `make(name, ...)` (Allomon/X, Alphamon/Ouryuken, Andiramon/Deva,
  Angewomon/X, Anomalocarimon/X, Apollomon modes, Armamon/Burst, Arresterdramon modes, Atlur Kabuterimon colours).
  Boxes with x0 > x1 (or round_box with r < cut) come out EMPTY: use sorted()/min/max for mirrored planes;
  `scratchpad/tools/digicheck.py [start]` builds every roster module and reports errors and negative-size boxes.
  The whole B section is in (0.99.0 / Digital 0.4.0, 117 entries; Beelzebumon 2010 anime / + Revolmon / + Starmons,
  Black Seraphimon (DW3) and Bun skipped, the user's call). New line builders `_guilmon.py`, `_gaogamon.py`,
  `_galgomon.py`, `_tailmon.py`, `_wargreymon.py` (`make(name, ...)` with a black/variant flag: the Black recolours);
  Bushi Agumon builds on `_agumon.build_agumon`. `_digibeast.jaws` is centred on x = 0 (heads off the centre line,
  e.g. Breakdramon's two, need their own jaws). Roster slugs NFKD-transliterate accents (Būmon -> `bumon`).
  The whole C section is in (1.0.0 / Digital 0.5.0, 95 entries). **Standing skip rule (the user's, "for the foreseeable
  future")**: skip anime-version entries and "+" combo entries (C: Cyberdramon (2010 Anime Version), Craniummon +
  Enbarrmon); entries with no picture on wikimon are skipped too (Cheer Galmon). A roster entry may carry `"wikimon":
  "<page title>"` when the list name differs from the page (Chibi Kamemon -> Kamemon): digimon_gen reads that page's
  facts and maps its evolution links onto our slug (skip K's Kamemon later as a duplicate). New builders: `_cardmon.py`
  (floating head + cards on `ring_*` bones that orbit), `_blobbaby.py`, `_cerberumon.py`, `_chaosdukemon.py`,
  `_cherubimon.py`, `_chaosdramon.py`, `_chaosmon.py`, `_chronomon.py`, `_coredramon.py`, `_craniummon.py`,
  `_cyberdramon.py`; Chaos Greymon is `_wargreymon.make(..., "chaos")`. `scratchpad/addroster.py <entries.py>` appends
  wrapped ROSTER entries (E = [(name, types, role, stage, abilities, entry[, extra])]). Shields meant to read from the
  front must face -z (a side-facing disc vanishes at the 30° preview).
  The whole D section is in (1.1.0 / Digital 0.6.0, 111 entries; skipped the "+" combos Dorulumon + Starmons and
  Dracomon + Cyberdramon; C'mon Digimon manga forms are kept, they aren't anime versions). Aliases: Dark Knightmon
  (Bagramon) -> "Darkness Bagramon (Dark Knightmon)", Digimon Slingshot -> "Pickmons Slingshot". New helpers:
  `_variant.clone(src, name, base, shiny)` = a FRESH copy of an existing module with its BASE/SHINY updated and its
  Model renamed (shaders read the palette at paint time, so never patch the shared module; Death Airdramon, Death
  Meramon (C'mon), Death Tyranomon); `_dot.make(name, rows, palette, ...)` = a pixel sprite (text rows, one character
  a pixel, palette keyed by character, left to right as seen from the front) extruded into merged-run boxes, `deep`
  per character (face pixels deeper than the body or they hide inside it); `_dorbickmon.mount(m, i_box, i_bone, dy,
  dz, parent)` moves everything built since (i_box, i_bone) onto a mount, renames its bones `rider_*` and wraps each
  shader so it still reads its original coordinates (Dorbickmon's dragon modes, Dullahamon's seated rider with its legs
  replaced by thighs). Other builders: `_deathmon`, `_tuwar`, `_doru` (gamon/guremon/goramon, looks "death"/"doru"),
  `_deckerdramon`, `_demon` (base/x/super), `_diablomon`, `_dobermon`, `_duftmon` (base/x/leopard), `_dukemon`
  (base/x/crimson), `_dynasmon`, `_dracomon`, `_duramon`, plus `_darkknightmon`, `_darktyranomon`,
  `_darknessbagramon`. Cut-out `inside` functions take (x, y, z, face, box) and call `local()` themselves. Lances
  aimed straight along -z vanish from the front: angle them down.
  The whole E section is in (1.2.0 / Digital 0.7.0, 30 entries; Earthdramon skipped, no picture on wikimon). New
  builders: `_ebemon`, `_elecmon` (violet flag), `_eosmon` (stage adult/perfect/ultimate: translucent hexagon-paned
  wings via `panef`, rainbow blades), `_erlangmon` (blast flag), `_examon` (x flag: the quadruped dragon vs the upright
  knight). Seated figures (Enmamon on its throne) use `_dorbickmon.mount()` after dropping the humanoid's leg bones.
  Round masses read better from `_digibeast.ball()` than from one big round_box (Etemon Chaos's cable sphere).
  The whole F section is in (1.3.0 / Digital 0.8.0, 34 entries; Falcomon (2006 Anime Version) skipped). New builder
  `_fenriloogamon.make(name, take)` (spirit-fire wolf; `take` adds thrusters + the sword in its jaws); Flare Lizamon is
  `_variant.clone("darklizamon", ...)`. Fujitsumon (no level on wikimon, an anime still) and Fuxishou (no facts) are
  Child. `spike(..., tip=t)` tips under ~0.8 units barely show: use tip >= 0.8 where the spike must read (Filmon's quills).
  The whole G section is in (1.4.0 / Digital 0.9.0, 125 entries; skipped: Greymon (already the Agumon line's own
  species), Greymon (2010 Anime Version), Greymon + Skull Knightmon, Gaiamon (no picture)). Aliases: Gargamon ->
  wikimon "Gaagamon", Grottomon -> "Grottemon" (wikimon's spellings). New builders: `_gabumon` (base/black/x),
  `_gaioumon` (itto), `_gammamon` (child/adult; Gulus Gammamon clones it black), `_ganimon`, `_gankoomon`,
  `_garudamon`, `_garurumon` (base/black/x/gururu), `_gazimon`, `_gesomon`, `_numemon` (Geremon, Gigantic and Gold
  Numemon; `wings`), `_ginkakumon` (promote), `_gizmon` (AT/XT), `_goddramon`, `_gomamon`, `_gottsumon`,
  `_grademon` (vice), `_kuwaga` (Grandis, Honey Mode, Gran Kuwagamon), `_gravimon` (darkness), `_guardromon` (gold).
  `_greyvar.make(name, base, shiny)` recolours the Agumon line's Greymon body: Greymon's shaders read the SHARED
  `_digi` palette, so it loads fresh copies of `_digi` and `_greymon` and rebinds them (the Greymon colour variants,
  "G" Erosion Mode). `_guilmon.make(..., colours=, shiny_colours=)` for the Guilmon/Growmon colour variants.
  `_variant.clone` also works on a builder module with its own BASE (`_dukemon` for Gallantmon Chaos Mode, `_gammamon`).
  H, I and J are in (1.5.0 / Digital 0.10.0, 97 entries; Huntermon and Jiko Tyumon skipped: wikimon's "Digimon
  noimage.jpg" placeholder counts as no picture). The rest of the alphabet (K..Z, the user's "do ALL THE REST") ships
  in letter chunks the same way. New builders: `_hagurumon` (`disc()`, `cog()`), `_herakle`, `_holyangemon`,
  `_holydramon`, `_hououmon`, `_huanglong` (ruin: three heads + blue fire), `_icedevimon` (absorbent), `_rockmon`
  (chunk golems: Icemon, Insekimon), `_imperial` (mode dragon/fighter/paladin, black), `_impmon` (x), `_jesmon`
  (look base/x/gx), `_junomon` (hysteric), `_jupitermon` (wrath; `bolt()`), `_justimon` (arm accel/blitz/critical, x),
  `_jyureimon` (xmas). Translucent parts (alpha flames, crystal shards) DO render in boxprev; tiles are just small.
  K and L are in (1.6.0 / Digital 0.11.0, 108 entries; Kamemon already in as Chibi Kamemon; Kandoushichaundamon and
  Kyukanchoumon skipped, no picture). The K..Z worklist is built from the user's pasted list (transcript) minus the
  skip rules; wikimon pages for all of K..Z are cached and parsed into tools/digimon/data/wikimon.json. Builders:
  `_rockmon` (chunk golems), `_keramon`, `_knightchess`, `_knightmon` (wise), `_kodoku` (child), `_kekomon` (crest),
  `_kuwagamon`, `_kuzuha` (miko), `_kyubimon` (silver), `_lavo` (bird), `_ladydevimon`, `_leomon`, `_leviamon`,
  `_lilimon`, `_lilithmon`, `_lopmon`, `_lordknightmon` (x each).
  Revealing official art (Luminamon Nene Ver., Lilithmon, Jet Mervamon...) is built covered (tunics, robes, armour).
  **The A-Z roster is complete** (1.7.0 / Digital 0.12.0, M..Z = 748 entries, ROSTER 1563, last Zurumon). Skipped in
  K..Z: Nüwashou (silhouette only) and Xros Up Opossummon (Candmon) (only a wide anime still); "Unnamed ..." pages with
  pictures are kept under their wikimon titles; the Xros Up forms (`_xrosup.base(src, name, fn, *args)` = a FRESH copy
  of the base module, root bone renamed, `hand`/`top` find attach points) take the base Digimon's level. New shared
  builders M..Z include `_trailmon` (looks per Trailmon, `_hue` shiny), `_takutoumon`, `_taomon`, `_tailmon`
  (colours/xab), `_terriermon`, `_thunderball`, `_togemon`, `_toyagumon`, `_triceramon`, `_tylomon`, `_ulforce`,
  `_vademon`, `_vamdemon`, `_venomvamdemon`, `_weregarurumon`, `_whamon`, `_wizarmon`, `_xvmon`, `_zubamon`,
  `_jellyhat` (ribbon tentacles, sparks); `_vdramon`/`_seadramon` take colours/shiny_colours; `_digi` has snow keys
  (Yuki Agumon). Checks: `scratchpad/tools/modcheck.py` (errors, NEG boxes, y range vs HEIGHT), `fixh.py` (HEIGHT =
  model top), `paintcheck.py` (paints every texel, plain + shiny: modcheck's sampling missed a missing palette key).
- **Digital 0.13.0, Tamer basics** (the user's Digivice requests, staged in `/root/.claude/plans/hashed-prancing-clock.md`):
  `digimon_gen` writes labels `digimon_<stage>` (baby1, baby2, child, adult, perfect, ultimate, super_ultimate),
  `digimon_<attribute>` (wikimon's first: vaccine/data/virus/free/variable) and `digimon_field_<field>`; a Vaccine/Data/
  Virus Digimon's route into one of the other two needs `aspect=digi_<attr>` (forced aspect from fragments/chips);
  Jogress table `data/cobbleeffort_digital/digital/jogress.json` (wikimon DNA links + XV-mon/Stingmon, War Greymon/Metal
  Garurumon); Digi-Eggs = `evolve_items` (item_interact) in build.py. **`build.py --data-only`** rebuilds species data in
  ~80 s, reusing the written models/resolvers (use it whenever only data changes). Java (`digital/`): Attributes +
  AttributeItem, DigitalEngine (`digital/digital_engine.js`: triangle 1.25x/0.8x, field 1.15x, Bug Code inverts;
  tables `__ceDigi`/`__ceDigiField` by UUID on BATTLE_STARTED_PRE), FieldBuffs, Digivice (SimpleBagItemLike: scan, PC,
  Tamer Energy on the stack, warp/Jogress via Cobblemon `TransformEffect` + `bag_items/digivolve.js`), DigiModifyCard
  (`bag_items/digimodify.js`; Dot Virus/Bug Code are datapack moves `moves/dotvirus.js`, `bugcode.js` whose
  conditions the cards add; GlitchLook shrinks on `-formechange <sp>-Pixelated`/`-Restored`), DigiFood/DigiCropBlock,
  Training/TrainingBlock, DigiBall tiers + CatchRules (Perfect+ only by the Chrome ball), Chrome Digizoid, DarkAura.
  Assets: `digital/tools/make_tamer.py` (run by make_assets.py). Engine test: `scratchpad/tools/digi_sim.js`. Bag items
  are used by right-clicking your battling Pokémon (Cobblemon's own route); custom ones must be added to
  `BagItems.bagItems` (done at SERVER_STARTING).
- **Digital 0.14.0, the Digital World**: `digital/tools/make_world.py` (run by make_assets.py; loads Kanto's `Nbt`/
  `Template` by path because `digital/tools` has its own make_assets.py): blocks (textures drawn), dimension
  `cobbleeffort_digital:digital_world` (overworld noise settings + surface rules for server_continent/dark_area, a
  4-biome multi_noise list, biome features = plains' lists minus trees + ours appended per step), structures
  (server_terminal, primary_village, socket_cliff, dark_tower; random_spread), chest loot, and
  `data/cobbleeffort/spawn_pool_world/digital_world.json` read from the species labels (rerun after species data
  changes). Java: DigitalWorld (Ancient Terminal + Digivice travel, returns SavedData, rifts, data streams), WorldBlocks
  (Terminal, Cradle; trade cradles keep Elecmon Guards), DarkTower (core BE registers with DarkAura; breaking it spawns
  the guardian battle), DarkSporeItem, BlackMarket (tagged Vademon/Etemon, vanilla MerchantMenu via a Merchant),
  DigitalClient (cut-out render types). Structure previews: `scratchpad/tools/world2vox.py` + nestprev.
- **Digital 0.15.0**: Crests (8) + Tag (`digimon_tag`, in the Accessories `necklace` tag; AccessoriesCompat is a soft
  dependency, compileOnly), charge from events, full Tag = Crest digivolution / free 2-stage sneak-warp; Raids (3-phase
  level-80 Demon Lord/Royal Knight, boss bar, rewards to everyone who battled it, digitization saved in SavedData and
  restored; gamerule digitalDigitization); MoveEffects + mixin `MoveInstructionMixin` (TAIL of Cobblemon's
  MoveInstruction.invoke; gamerule digitalMoveGriefing, off by default); `/digital raid start|stop`, `rift`, `world`,
  `crest <charge>`.
- **Digital 0.16.0, Tamer life** (`digital/tools/make_gear.py`, run by make_assets.py): `DigizoidGear` (Red/Blue/Gold/
  Black Digizoid armor + swords above Netherite: smithing template + coloured ingot on Netherite gear; Red knockback
  resistance, Blue speed, Gold reflects projectiles (`rehurting` guard), Black sneak-blink), `DigiFarm` (terminal BE +
  dispenser menu: tethered Digimon at nearby pastures earn goods by the blocks around), `PartnerUtility` (sneak + empty
  hand on your own Digimon: Chest Harness storage in persistentData, Fire = fuel-free blast furnace per player, Ground/
  Rock/Steel = 3-wide mining while out), `Tamers` (wandering themed Tamers, overworld `colosseum` structure with
  1v1/2v2/3v3 NPCs, Tamer Rank SavedData, `/digital rank`).
- **Digital 0.17.0, Spirit Evolution + Bio-Merge** (`SpiritEvolution`, `digital/tools/make_spirit.py`: icons, ten
  `spirit_temple_<element>` structures in ONE structure set (a placement tries each temple until one fits the biome),
  loot, recipes, lang): no client code. The look = a server-side costume PokemonEntity (noAi, invulnerable, silent,
  `uncatchable`, forced aspect `cobbleeffort_costume`, scaleModifier to ~2.2 blocks, collision-free scoreboard team)
  moved onto the player every tick while the player is invisible; `mixin/CostumePickMixin` makes LivingEntity.isPickable
  false for it on both sides (else the crosshair, punches and the player's own projectiles hit it at distance 0). The
  hotbar is saved to SavedData `<mod>_spirits` and replaced by `spirit_attack` items (custom_data action attack/dash/
  revert; never on the ground: EntityEvent.ADD drops them); restored on revert, join and respawn, and on LIVING_DEATH
  BEFORE the death drops. Leftover costumes (a crash) are refused by EntityEvent.ADD, battles with them cancelled.
  Bio-Merge = sneak + Digivice on your own Digimon at friendship 255 (50 energy): furthest open evolution up to stage
  `ultimate`, element from its primary type, partner recalled.
- **Game rules and commands** (the user's request; Digital 0.19.0, Kanto 0.13.0, Distortion 0.16.0, Fusion 0.3.0):
  each add-on has a rules class (`DigitalRules`, `KantoRules`, `DistortionGameRules`, `FusionGameRules`) registering
  `GameRules` keys (BooleanValue/IntegerValue.create are public in 1.21.1) into an `ALL` map that `/<mod> rules`
  lists: declare the map BEFORE the keys (static init order: Digital 0.19.0 first crashed at startup on it). Lang
  `gamerule.<name>` lives in each add-on's generator (digital make_world.py, kanto make_assets.py LANG, distortion
  make_alignment.py LANG, fusion make_assets.py) and its en_us.json. Digital: digitalDigimonOnly (ENTITY_SPAWN at
  Priority.LOW, after Kanto's region swap: a same-type Digimon at a stage by level band, shiny kept),
  digitalNoWildDigimon (cancels Digimon spawns outside the Digital World), digitalAutoHatch +
  digitalDigitamaHatchSeconds (the need is copied into the Digitama's custom data "need" so the client bar reads it),
  digitalDigitamaDropChance, digitalFreeDigivolution, digitalRaids, digitalRifts, digitalDarkTowerAura,
  digitalStrictCatching; /digital hatch|digitama|energy|attribute|rules. Kanto: kantoRegionSpawns,
  kantoOverworldGeneration (0-9), kantoEssenceDropChance, kantoBossRespawnMinutes, kantoEliteFourNeedsBadges;
  /kanto travel|home|badges [give|clear]|rules. Distortion: distortionWildDistort, distortionShadowChance,
  distortionCrystalChance; /distortion convert|purify|distort|revert|rules (the root is no longer op-only: each
  child carries its own permission). Fusion: fusionInfiniteSplicers, fusionHigherLevel; /fusion
  fuse|unfuse|reverse|rules. Client-side checks can't read game rules (not synced), so no rule may loosen a check the
  client also makes (e.g. Distortion's band/crystal requirement). Player commands and spawn rules need a real client
  to test: the console test server can't spawn naturally or target players.
- **Extra Rotom forms** (1.8.0, the user's request; `tools/newmons/rotom.py --cobblemon <res>`, standalone, then
  `build.py --data-only` so fossils.build picks up the items): 32 forms (FORMS: name, types, form-change move, item,
  recipe, entry, credit; Joseon Region, The_Aussie_Artist's Pokémon Abyss, CaligoMilites' Rotom Boy, the user's doodle
  sheets) on Cobblemon's OWN `appliance` feature: Mega Showdown's AspectUtils sets features as raw StringSpeciesFeatures
  ("appliance=drill" -> aspect "drill-appliance"; Cobblemon's choice list isn't checked) and Cobblemon loads saved
  features without validating, so MSD's Rotom Units/Catalogue replace ours naturally. species_additions append the forms
  (Heat's stats/learnset + `form_change:<move>`), one resolver at order 9001 (above MSD's 0-5 and our cosmetics' 9000,
  which mirror only vanilla forms) pins model/poser/texture, layers off. Models `models/rotom_<key>.py` on
  `_rotomform.py` (palette with shiny pink-red, `rotom_eye`, `grin`, `face_on`, `bolt_plane` glowing plasma bolts, `ball`,
  `tyre`, `cone`, ABYSS palette + `abyss_eye`, `disc_z`, `note_plane`). Items: echo shards cmd 794820+ with MSD's data
  components `mega_showdown:registry_type_component` = "form_change_interact" + `registry_location_component` =
  cobbleeffort:rotom_<key> (MSD's ItemStackMixin runs `data/cobbleeffort/mega_showdown/form_change_interact/rotom_<key>.json`
  on any stack carrying them; a malformed entry stops worlds loading, so keep to its codec), effect = MSD's own
  `mega_showdown:rotom_effect`; recipes round a Cell Battery with `fabric:load_conditions`/`neoforge:conditions` on
  mega_showdown; icons `rotom_icons.py` (shapes + auto outline). The Catalogue's cycle is hard-coded in MSD:
  Distortion 0.15.0's `@Pseudo` `RotomCatalogueMixin` (string target, remap=false, no MSD compile dependency) extends its
  three lists on first use with every other "<x>-appliance" form Rotom has. Previews: `scratchpad/tools/rprev.sh <key>`
  / `rbatch.sh <keys...>` next to `scratchpad/rotom/ref_<key>.png`.
- **Paradox Regis** (1.9.0, #3179-3184, newmons build.py block after the velvet worms, line "paradox_regis";
  `models/_regi.py`: dot patterns CROSS/HEX/H + `dot_at`, `speck`/`glowing` white-flecked energy, `ellipsoid` (whole-unit
  slices, radii to half units), `threads` (drill rings + dark `groove` core), `lit` (even light for sliced balls)):
  Iron Freeze/Sentry/Tower/Duality after @Alex_LR04's art (names kept), Iron Titan after pixel art (artist not named),
  Iron Dynamo (Electric/Ground, our name) after an unnamed paradox Regieleki; Quark Drive, labels legendary + paradox,
  ultra-rare spawns by place (`#cobblemon:is_freezing`/`is_glacial`, `is_badlands`/`is_peak`, structures
  `minecraft:trial_chambers` / `minecraft:ancient_city`, `isThundering`, `minecraft:dripstone_caves`). Shaders on rods
  get the box's OWN unrotated coordinates: z runs back from the rod's start, x and y are centred on the start point,
  not on 0 (teeth/slits drawn as if centred on 0 come out solid). `build.py --data-only` now still builds models for
  species that have none yet (no resolver), so a new species needs no full rebuild.
  **Gen 1 paradox legends** (1.10.0, #3185-3194, block after the Regis, line "paradox_gen1"; G1P_ANCIENT/G1P_FUTURE):
  Frigid Crest / Shock Spine / Molten Frill (ancient birds, art's names), Iron Aurora / Tempest / Pyre (robot birds, our
  names), Iron Sequencer (@professorkauri) and Genesis One (@amalryart) the Mews (labels mythical + paradox), Iron Blast
  (Elesteva076) and Feral Mind (our name) the Mewtwos. `models/_pgen1.py`: `Curve2`/`band_wing` (a wing = a band
  hanging off its arm curve, cut out of an xy plane; u = side * x), `inside`/`scaled` polygon cut-outs, `stars`,
  `smooth_path` (Catmull-Rom), `ribbon`, `helix` (DNA double helix). `models/_mewtwo.py` = humanoid with Mewtwo's
  proportions, head, tube and tail. Model +x is the creature's LEFT = the viewer's right in a front preview. Rods that
  point up show their local "down" face to the front (paint throats on "down"). Invasion Rotom (Unknown-Dan's art)
  is the 33rd extra Rotom form (rotom.py, icon in rotom_icons.py).
  **Gen 2 paradox legends** (1.11.0, #3195-3202, line "paradox_gen2"): future beasts Iron Thunder / Caldera /
  Current (Cobblemon already has the ancient ones), Proto Lugia (@indigo_region), Iron Storm (@CaligoMilites), Shimmer
  Wing / Iron Radiance / Tangled Time (@goldmills_). Beasts on `_digibeast.quadruped`; its leg rods need shaders by
  distance along the rod (`box`), not by y. Flying sea legends spawn with position "surface".
  **Gen 3 paradox legends** (1.12.0, #3203-3210, line "paradox_gen3"): Iron Eon / Eternal Wings (Glowing_Shark),
  Pristine Aqua / Ancient Rogue (sub_arashii), Iron Magma (Cupnoodlez), Iron Ascent (@pokefeast), Iron Deluge and
  Smoldering Crust (our names). `models/_kyogre.py` (whale body, `fin_box` = flat fin rotated (0, -sx*sweep, sx*down):
  that sign tilts it down and forward), `_serpent.py` (`serpent` crossed-rod tapering body along a path, `ring_path`,
  `at`/`tangent`). Kyogres are `aquatic` with surface spawns. Jirachi/Deoxys: no art yet.
  **Gen 4 paradox legends** (1.13.0, #3211-3231, line "paradox_gen4"): the lake trio on `models/_lake.py` (`body`,
  `tail` = a tail ending in a `trident` plane of three gem lobes, `fins`, `brow_gem`, `scallop`), the Dialgas on
  `_dialga.py`, the Palkias on `_palkia.py` (theropod + shoulder pearls), the Heatrans on `_heatran.py`; mythicals' forms
  add G4P_MYTH (labels mythical + paradox). Bristle Horn's Sky Forme = SPECIES `forms` "Sky" (aspect sky-forme) +
  `form_models` [("sky-forme", "bristlehorn_sky")] + `data_files` cosmetic_items (Pink Petals). Cobblemon 1.8.4 has no
  `cobblemon:charcoal` (it is `charcoal_stick`) and no plates: check drop ids against its lang (1.13.0 fixed Gen 1-3's).
  **Gen 5 paradox legends** (1.14.0, #3232-3248, line "paradox_gen5"): the Tao dragons on `_tao.py` (theropod),
  Kyurems/Keldeo/Tornadus on `_digibeast.quadruped`, Landorus on `_digibody.humanoid`. Whole Kyurem's Sheer Frost =
  CUSTOM_ABILITIES (ignoreAbility + 30% freeze on contact either way; engine-tested). Hewing Horn has no spawns: the Axe
  Fossil (fossils.py key "axe", cmd 5) is in spire_stump's archaeology loot. Iron Pilot's Drives = cosmetic items (Blaze
  Rod / Prismarine Shard / Blue Ice) -> forms Burn/Douse/Chill (secondaryType) + FORM_VARIANTS texture variants; its P()
  parses "<drive>[_shiny]". Rods lying in the xy plane get ry ~ +-90: their width `t` becomes depth and `t2` the in-plane
  width, and their broad faces are "east"/"west" (paint stripes there); near-vertical rods with a slight x lean flip
  the same way, so build tall cones as stacked boxes. `_boxmodel.layout` starts wide enough for the widest box.
- **CobbleEffort: Encore** (`encore/`, a fifth add-on; Architectury common/fabric/neoforge since 0.2.0, copied from
  Fusion's setup; resources in `encore/common/src/main/resources`; `./gradlew build` in `encore/` ->
  `build/libs/cobbleeffort-encore-<v>.zip`; the user's request):
  Melodroid (#3249, Music) + one evolution per type (#3250-3269, Music/<type>, 18 types + Shadow + Crystal) + a secret
  one (Omnitone #3270, Music/Psychic, a respectful monk-inspired robot; secret disc, never crafted). Roster, songs,
  signature moves: `tools/encore/encore_roster.py` (a song = (slug, title, bpm, mode, groove); the first per voice is
  the evolution song and names the signature move). The **Music type and the jukebox listener live in Distortion**
  (0.17.0: `Alignment.MUSIC` textureX 20, icon 3 of alignment_types.png, chart in alignment_engine.js;
  `EncoreJukebox`: once a second, a sent-out Pokémon whose species has label `encore_singer` within 20 blocks of a
  jukebox playing a `cobbleeffort_encore:<voice>/<song>` song gets forced aspect `encore_<voice>_<song>`; evolutions
  are level_up + `properties aspect=...`; Cobblemon's `new Pokemon()` takes the Tera type of the PRIMARY type and
  throws when there is none, which stops data loading: `Alignment.registerTera` puts Shadow/Crystal/Music Tera types
  into TeraTypes' private map by reflection). Species are built by newmons build.py (label `encore` -> RES switched to
  `encore/src/main/resources` like Digital's; lang `assets/cobbleeffort_encore/lang/en_us.json`, own dex
  `cobbleeffort:encore`, moves/abilities with `"encore": True`, `EXTERNAL_MOVES` = Distortion's Shadow/Crystal moves
  for check()), models on `models/_singer.py` (robot idol: hair styles twintails/drills/side/long/ponytail/short/
  braids, bottoms, sleeves, `arms="forward"`, `wings()`, props). Discs: `tools/encore/make_encore.py [--audio]`
  (Music Disc 13 + components jukebox_playable/item_name/lore/custom_model_data 794901+, inline sound events in
  `jukebox_song`, stonecutter recipes from `#minecraft:creeper_drop_music_discs`, drops via component drop entries);
  audio = ORIGINAL tunes from `tools/encore/compose.py` (additive formant "la-la" voice, ~43 s, mono 22 kHz Vorbis
  q0, ~145 KB): never download or ship the real songs (the user asked for MP3s; we declined: copyrighted).
  make_share takes `--encore` (the -fabric jar). make_encore removes files of songs dropped from the roster and runs a
  check (JSON, sounds, textures). **Recording Studio** (0.2.0, the user's request: their friend's own songs, with
  permission): `StudioBlock` (hold `blank_disc`/`burned_disc`, use -> client `StudioScreen`, files from
  `<game dir>/encore_music`, not a pause screen), chunked upload (`Packets`: C2S UploadStart/Chunk(30 000 B; serverbound
  payloads cap at 32767)/End, S2C Status) -> `Uploads` (rules encoreUploads/encoreMaxUploadMb, SHA-1 + format check)
  -> `Tracks` (<world>/cobbleeffort_encore/tracks/<sha1>.<mp3|ogg> + tracks.json; import/ + `/encore import|tracks|disc|
  delete`) -> `BurnedDiscItem` (custom_data cobbleeffort_encore_track {id, format, size, seconds, title, artist};
  jukebox_playable = the silent hour-long placeholder `encore_burned:disc`, its own namespace so Distortion's listener
  ignores it). `Radio`: every 10 ticks per player, burned discs in jukeboxes within 64 blocks -> PlayTrack (elapsed
  ticks) / StopTrack (Told = id + start tick, so a restart re-announces); stops the jukebox when the song ends; serves
  RequestTrack as 256 KB TrackData chunks, 2 a tick. Client (`client/`): `EncoreClient` (cache <game dir>/
  cobbleeffort_encore/cache/<sha1>.<fmt>), `DiscSound` (records, volume 4, linear; sound event `burned_disc` = streamed
  `silence.ogg`) whose platform subclass hands the engine our stream (Fabric `FabricSoundInstance.getAudioStream`,
  NeoForge `SoundInstance.getStream`), `Mp3Stream` (JLayer -> 16-bit MONO: stereo would not attenuate), `MonoStream`
  (Minecraft's JOrbisAudioStream folded to mono). JLayer 1.0.1 (LGPL) is nested unmodified (`include` in both platform
  builds) from `encore/libs/` (a copy of Central's jar: Central rate-limited this machine). The client half can't be
  run here (no display): test MP3 decoding with the javac harness in the scratchpad (stubs for AudioStream/BufferUtils).
  Engine test: `scratchpad/tools/music_sim.js <sd> <distortion data> <encore data/cobbleeffort>`.
- **CobbleEffort: Pokeizer** (`pokeizer/`, a sixth add-on, Architectury like Kanto (compiles against Cobblemon);
  `./gradlew build` in `pokeizer/` -> `build/libs/cobbleeffort-pokeizer-<v>.zip`; `tools/make_assets.py` draws the block and
  writes its data; the user's request: a block that turns any model file into a new Pokémon). The pure-Java pipeline
  (`pipeline/`, no Minecraft imports, testable with javac + Gson: `scratchpad/pkz/harness/run.sh <detail> files...` and
  `render.py` -> contact sheet incl. a by-bone view): `ModelFile` -> `Gltf` (GLB/glTF: node TRS/matrices, base colour
  factor/texture, COLOR_0; Draco/meshopt refused), `Obj` (+MTL Kd/map_Kd, vertex colours), `Stl` (ASCII/binary, VisCAM
  colours), `Ply` (ascii/binary, vertex/face colours, TextureFile); .blend/.fbx get an "export glTF/OBJ" note. `Mesh.orient`
  (up axis, quarter turns, mirror; frame = glTF's: y up, front +z, +x the creature's left) -> `Voxels.of` (triangle sampling
  <= 0.35 voxel, nearest-sample colour per voxel: crisp part boundaries, outside flood fill, pieces < 2% of the biggest
  dropped, z mirrored to Cobblemon's front -z, CIELAB k-means palette) -> `Rig.of` (legs = leg-shaped ground pieces of
  the highest slab with the most of them (span <= 1.6x height, sizes within 0.3-3.5x the median, <= 8); head = narrowest
  neck slice (upright) or front slice (long bodies), else top 30% (bipeds) / front 25% (quadrupeds, serpents); torso =
  largest component of a Euclidean opening (Felzenszwalb EDT; the dilation EDT must NOT treat the grid border as seed),
  r = 0.72 x max depth, shrunk x0.8 while a "limb" outgrows the core; voxels within 2.6 of the core stay torso; parts:
  flat pairs = wings, side pairs = arms, back-pointing = tail, a big top/front part = head when none was found; others
  `part<n>[_left|_right]` sway; serpents split their back 55% into `tail`; floaters lifted 15%; `backwards` flags long
  bodies whose back end is bigger and higher) -> `ModelBuilder` (greedy covering boxes per bone (6 growth orders, most new
  voxels), shelf-packed box UV (_boxmodel's face layout), K = 4/2/1 by size, shading: lit tops, dark bottoms, side
  gradient by global height, crease AO, darker silhouette rims; shiny = hue turn 0.4 of colourful colours; geo + locators,
  `Anims` = a Java port of tools/megas/_rig.py (animations + poser), resolver) -> `Designer` (types from colour hue/sat/val by
  surface area + shape: wings Flying, floater Ghost/Psychic, 6+ legs Bug, serpent Dragon; BST from height; stat weights
  from fill/legs/arms/wings/kind/types; abilities/moves/TMs/biomes tables like digimon_gen's; `check()` validates a design)
  -> `SpeciesWriter` (species, species_additions for the pre-evolution, spawn_pool_world, dex entry, lang).
  Mod: `PokeizerBlock` (use -> client screen), `PokeizerScreen` (page 1 file list from <game dir>/pokeizer_models, options,
  software `Preview` turntable in a DynamicTexture; pages 2-5 builder), `Packets` (Upload chunks <= 30 000 B, Analyse,
  Create, RequestFile; Reply/Manifest/FileData), `Workshop` (analyse/create on a single worker thread, `KNOWN` = Cobblemon
  registries, names -> ids via `Designer.slug`, dex from 7001), `Store` (<world>/pokeizer/{creations.json, designs, voxels,
  import, pack/} + <world>/datapacks/pokeizer (format 48; enabled automatically at the next start), shared lang + Pokeizer
  dex rebuilt each time), `Sync` (manifest on join/after creating; files 4 x 256 KB a tick), client `ClientPack`
  (<game dir>/pokeizer/pack mirrors the server's, reloads resources once) added by `mixin/PackRepositoryMixin` (client
  only, `require = 0`, keeps `sources` mutable for NeoForge's addPackFinder). Species are NOT hot-loaded (Cobblemon:
  "species are not safe to reload"): creations join after a restart. `/pokeizer list|info|delete|import`, rules
  pokeizerOpsOnly / pokeizerMaxPerPlayer / pokeizerMaxDetail. Client test without a display: `scratchpad/client/run.sh
  <model>` = production Fabric client (loader 0.17.2 from srv/libraries, Loom-cached client jar, libraries, assets) under
  xvfb-run with Mesa swrast, joining `scratchpad/srv2` (port 25566, Cobblemon + Pokeizer only); `client/SelfTest`
  (-Dpokeizer.selftest=<file> -Dpokeizer.server=host:port) walks the screen and saves screenshots/pokeizer_*.png.
- Paradox megas: `tools/megas/build.py --cobblemon <res>` (switches off every layer the stack's resolvers give the base
  form, since Cobblemon merges layers by name into the mega; config for all 22 in MEGAS: types, ability, stats = base + 100 with Ancient
  odd / Future even, stone, recipe, dex text). One hand-built box model per mega in `tools/megas/models/<species>.py`
  on `tools/megas/_boxmodel.py` (bones + boxes placed by coordinate, front = -z; `round_box` for rounded parts;
  zero-thickness planes with cut-out shaders for feathers/moss/frills; `rod`/`chain`/`spike` aim boxes along a
  direction for tusks, horns, tails; shaders paint each texel from its model-space position, clean colours + soft
  baked shading, no noise; glow by returning (colour, glow)). Module: `build()`, SCALE, HITBOX, KIND, LOOK, optional
  ANIM; own SHINY palette. Only species with a module are built; the build writes data, stones, lang, creative tab,
  README table and readme json. Design from the official art (Fandom wiki, `pokemon.fandom.com/api.php`); never copy
  ATM x MSD's models (no derivatives). Brute Bonnet's mega is prototaxite-inspired (user's request).
- New lines: `python3 tools/generate.py --cobblemon ... pick --count 18 --seed <text>`.
- Creative tab (the only code, `src/main/java`): Minecraft has no data-driven tabs, so `CreativeTab.java` builds one by
  reflection with every Minecraft name given twice (Mojang for NeoForge, intermediary for Fabric; check new ones against
  the 1.21.1 mappings), started by `fabric/CobbleEffortFabric` (entrypoint) and `neoforge/CobbleEffortNeoForge` (`@Mod`,
  `javafml`). It compiles against the JDK plus `src/stubs/java` (loader stand-ins, never packaged), and every failure
  only logs. Its items: `cobbleeffort_creative_tab.json` from `tools/make_creative_tab.py` (run by `generate.py build`),
  so new collections' items join the tab automatically. Keep any further code
  this way (no loader-specific builds).
- **CobbleEffort: Distortion** (`distortion/`, a separate add-on jar; design in `docs/distortion_design.md`): the
  "Distortion" battle gimmick (types turn into their weaknesses, TYPE_CHART in `distortion/tools/make_assets.py`).
  Unlike CobbleEffort it's a real code mod, an Architectury build (common/fabric/neoforge, mojmap) against
  Cobblemon 1.8.4, Mega Showdown 1.3.3, Accessories and Architectury API (all required); its own `./gradlew build` in
  `distortion/` -> `build/libs/cobbleeffort-distortion-<v>.zip` (both jars + README + LICENSE, CC BY-NC-SA because its
  textures adapt Mega Showdown's). Items via Architectury registries; the accessory slot, Distorted forms (aspect
  `distorted`, appended forms so `getForm` picks `<form>-Distorted`), resolvers and recoloured textures are written by
  `tools/make_assets.py` (DISTORTABLE: Giratina, Dialga, Palkia, Arceus incl. Origin and plate forms; every other Pokémon with a Cobblemon/MSD model, whole lines (THEMED_LINES in `parts/themed_lines.json`, `parts/themed.py` + `parts/_themes.py`: looks from each form's NEW types, one motif per type placed by bone names; Gen 1 in 0.9.0, the rest in 0.12.0); the Gen 2 legendaries and mythicals; every starter line
  Gen 1-9 (STARTER_LINES), no stone megas/primals; inputs: COBBLEMON_JAR + the MSD jar in `tools/compat/jars/`). Gen 2-9 starters' TYPES are random per line since 0.12.0, Gen 1's keep the chart (CHART_STARTERS; `make_assets.starter_charts()`: seeded per line, never own/chart type; also CHART_OVERRIDES in make_battle, `distortChartBySpecies` in the engine, ability twins keyed "Species:Types"; their twins get generic names). Starter looks:
  water -> plant-inspired, grass -> natural disasters, fire -> sea life (the user's direction; Squirtle prototaxites,
  Bulbasaur raging flames, Charmander mermaid). One module per line in `tools/parts/<first stage>.py` (LINE, build(kit),
  RECOLOUR type-hue shift, optional UNIFY/GLOW_DST) on the part kit (`parts/_kit.py`: hide/reskin/box/plane/cross/flat,
  upright()/wbox() for rotated bones, UVs in an added texture area, animated layers; `parts/_materials.py`). Mirrored
  variations resolve model/texture/layers like Cobblemon (female/Hisuian model swaps pinned, per-model parts). Preview
  with `tools/preview` + `EXTRA_MODEL_ROOTS`/`CAM_UP`. One Distortion Crystal for every Pokémon (Arceus uses its plate).
  Battle (`tools/make_battle.py --showdown <dump_showdown.js output> --cobblemon-jar <jar>`): twin moves and type-bound
  ability twins (existing exact match, e.g. Blaze -> Torrent, or generated from the code: Solar Power -> Storm Power)
  as Cobblemon datapack moves/abilities (`data/<ns>/moves|abilities/*.js`), Mega Showdown scripts (`side`/`queue`/`actions`: choice `move N distort`, a queued distort
  action at Tera priority, forme change + move swap), `MoveActionResponse.isValid` mixin (band), client Distort button
  mixin on `BattleMoveSelection`, `AIDistortMixin` (wild/NPC AI actors distort on their first move; the side script
  turns a disallowed distort into the plain move so AI choices never fail). Since 0.6.0 distortion is a free toggle
  (distort/revert any turn) and the engine keeps the real species (`pokemon` script re-inverts types on setSpecies;
  `-formechange` "<species>-Distorted"/"-Reverted" drive the aspect), so item-free form changes stack (Gmax, Ash-
  Greninja, move megas); only forms needing a held item (stone megas, primals) are skipped. The add-on's resolvers may
  name Mega Showdown's models (a required dependency), e.g. its Gigantamax models. Test the engine in node against Cobblemon's Showdown + MSD's patches before a build, loading scripts and held items the way MSD does (`content.replace("\n", "")`: lines joined with no separator, so no `//` comments in generated JS; `make_battle.write` strips them).
  Distortion Crystal ore (0.12.0; stone + deepslate, coal heights, 2-4 Distortion Shards, stone pickaxe; worldgen via Architectury BiomeModifications; recipes for crystal and band): `tools/make_ore.py`.
  DNA machine (0.11.0, the user's design: Mew DNA from battles with Mew in the party + Mew -> Mewtwo in 5 min): `dna/` package + `client/DnaMachineRenderer` (display PokemonEntity in the tank) + `tools/make_dna_machine.py` (its assets/data).
  **Shadow and Crystal types** (0.14.0, the user's design: every Pokémon has both counterparts; Shadow = XD's, Crystal =
  the Crystal Onix's): `Alignment` registers both ElementalTypes (common init; textureXMultiplier 18/19, never drawn
  from Cobblemon's sheet), flags `shadow_pokemon`/`crystal_pokemon` are GLOBAL species features (aspects: "shadow" is
  taken by the core Shadow cosmetic), types = [first type, Shadow|Crystal] (`AlignTypesMixin` RETURN on getTypes /
  getSecondaryType; Fusion's HEAD cancel wins for fusions), `convert` swaps counterpart moves into the first slots
  (originals in persistentData `cobbleeffort_alignment`), `restore` (DNA Purifier) undoes it. Items Shadow Heart /
  Prism Crystal (`ConvertItem.interactLivingEntity` on your sent-out Pokémon), wild 1/256 (Shadow at night under
  sky, Crystal underground below y 40). Battle: `data/<mod>/distortion/alignment_engine.js`, evaluated in the Graal
  context like Fusion's (AlignmentEngine; SERVER_STARTED + `AlignBattleMixin` on startBattle): patches every loaded
  dex's TypeChart (replaces the frozen entries, clears dex.types caches; isNonstandard Custom keeps them out of
  random type picks), wraps runEffectiveness (a Shadow move = +1 on non-Shadow, -1 on Shadow targets, per Pokémon),
  setSpecies (types from `__ceAlign[uuid]`; re-wraps when another add-on wrapped since) and BattleActions
  modifyDamage (special x0.75 on Crystal). Moves/lang/icons/items from `tools/make_alignment.py` (22 moves, nums
  -4001.. / -4101..; make_battle keeps their lang). Tested: `scratchpad/tools/align_sim.js`, `/distortion align
  <shadow|crystal> <pokemon>` (ops). Client: `client/AlignmentLook` recolours textures (`AlignTextureMixin` RETURN
  on VaryingModelRepository.getTexture, priority 1100 so it runs after Fusion's), `AlignRenderTypeMixin`
  (LivingEntityRenderer.getRenderType -> entityTranslucent for `aligned/crystal_*` textures), aura particles,
  `TypeIconMixin`/`TypeWidgetMixin` draw our icons (`textures/gui/alignment_types[_small].png`). Preview renders
  take a manifest `translucent` flag.
  Wheel (radial menu): Cobblemon's `POKEMON_INTERACTION_GUI_CREATION` event (as Mega Showdown does; no mixin) adds
  Distort/Revert, a C2S `DistortPacket` toggles the `distorted` flag feature server-side (`DistortionWheel`); rules shared
  in `DistortionRules`. Phases 1 items/slot/forms, 2 battle gimmick, 3 radial entry: all done.
  Specialised distortions (user designs): TYPE_OVERRIDES (make_assets) + CHART_OVERRIDES (make_battle; per-species twin
  tables in the engine and move_twins.json {"default", "species"}): Mew and Mewtwo Normal/Fighting (Mew: placenta orb +
  umbilical tail; Mewtwo: translucent pink Conkeldurr arms + bulk). Parts may use RECOLOUR "keep", kit.rotate_bone,
  kit.bulk, translucent non-emissive layers (Membrane, Muscle); the kit widens the texture when a part needs it.
  RECOLOUR "negative" (Lugia). A Pokémon modelled only by a no-derivatives mod (Celebi: ATM x MSD) gets an ADDON module:
  paint(layout, shiny) on its extracted UV layout (`parts/layouts/`), texture-only resolver (names no model).
- **CobbleEffort: Kanto** (`kanto/`, a third add-on jar, the user's design; built like Distortion: Architectury,
  requires Cobblemon + Distortion for the crystal; `./gradlew build` in `kanto/` -> `build/libs/cobbleeffort-kanto-<v>.zip`).
  Stage 1 (0.1.0): Gen 1 Bricks (black/white/grey), a Gen 1-styled lab (original layout, `tools/make_assets.py` writes
  its structure NBT) joined to every village's house pool at server start (`StructureTemplatePoolAccessor`), Essence of
  Olde (5% from Gen 1 Pokémon defeated in battle), Kantonian Orb (crystal + essence, 16 uses) waking the glitchy PC,
  which teleports to the `cobbleeffort_kanto:kanto` dimension (large-biome terrain; arrival pad with a return PC;
  return position in SavedData) where non-Gen-1 spawns become a same-type Gen 1 Pokémon (ENTITY_SPAWN). Stage 2 (0.2.0):
  8 gyms + the Elite Four hall (LEADERS/ELITE in make_assets: original leaders, Gen 1 teams; templates + `kanto/sites.json`;
  Cobblemon NPC classes, dialogues, recoloured trainer.png variations), built by `KantoGyms` on first arrival (one per
  tick, foundation, doors face the centre, NPCs spawned invulnerable), badges on BATTLE_VICTORY, Elite Four gated on 8
  badges in BATTLE_STARTED_PRE, Champion Ribbon; `/kanto gyms|rebuild`. Stage 3 (0.2.0, `tools/make_kantonian.py`):
  Kantonian ore (iron's bands x1.2, Kanto only via the `cobbleeffort_kanto:in_kanto` placement filter), raw/ingot/block,
  armor (`KantoArmor`, one armor material per outfit; dye or wool in the shape's gap picks the outfit).
  0.3.0 (`tools/make_regions.py`, the user's design): Johto..Paldea, a dimension each (`Region` enum: dex ranges; spawn
  swap generalised in KantoEvents; dimension type shared with Kanto; per-region multi_noise biome lists, noise settings:
  amplified Sinnoh, large-biome Galar/Paldea, own sea levels for Hoenn/Alola) and a landmark each (jigsaw structures
  from single templates, biome tags, random_spread sets; built by Python builders on `S` shape helpers) holding the
  region's portal block (`Regions` + `RegionPortalBlock`: Plain/Facing/Tall/Parts; any block of the statue, ball or
  telescope works): pagoda bell, cave Groudon statue, manor basement boarded doorway, castle golden wardrobe
  (Magearna engraving), factory giant Poké Ball, observatory telescope, giant tree's engraved bark (300 tall from root
  tip: starts 60 below ground, terrain_adaptation none), academy PC. `KantoTravel.travel(player, region)`: home from
  inside, else arrival pad with a return portal. Previews: voxel renders (instanced three.js) of each template.
  0.4.0 (`tools/make_leagues.py` + `make_league_teams.py` -> committed `tools/league_teams.json`): every region's own
  league: 8 gyms + Elite Four (original names in NAMES, teams from that generation's dex by type and strength),
  `sites_<region>.json`, `gym/<region>_<type>.nbt`, badges `<region>_<type>_badge` + `<region>_champion_ribbon`
  (registered from `kanto/league_items.json`); KantoGyms keys roles/badges/ribbons by Region; sites build via a
  non-persistent chunk ticket (Job queue) so chunk generation never blocks a tick (the watchdog killed a synchronous
  version). `/kanto gyms [region]`, `/kanto rebuild [region]`.
  0.5.0: Region.HISUI (`allows(Species)`: Sinnoh dex + 899-905 + anything with a Hisuian form, spawned Hisuian;
  large-biome Hisui biomes), landmark `hisui_mountain` (shell mountain with a cavern core, spiral path, summit ruins,
  `arceus_statue` = portal `hisui_arceus_statue`); sites may carry `bosses` (KantoGyms: giant uncatchable wild
  Pokémon tagged `cobbleeffort_kanto_boss` = site id, glowing + particle aura, respawn 3 min after defeat when a player
  is near, rewards on BATTLE_VICTORY of the wild actor): Hisui's five frenzied Nobles (seals, Hero Ribbon) and
  Alola's eight totem trials (league_teams.json `alola_totems`, trial stamps = the alola badge ids, MSD Z-Crystals).
  Built SavedData has a per-region `layout` (layoutOf): a changed layout rebuilds that region (Alola gyms -> trials).
  0.7.0: the Ashtray Wastes (the user's design; `Ashtray.java`, `tools/make_ashtray.py`): an overworld biome added
  WITHOUT touching the overworld's biome list: `MultiNoiseBiomeSourceMixin` (only the vanilla overworld preset,
  `stable(OVERWORLD)`) swaps host biomes (plains, savanna(+plateau), desert, badlands) for `cobbleeffort_kanto:ashtray`
  where a seeded value noise (CELL 64 quarts, threshold 0.68) is high, and adds it to `collectPossibleBiomes` (holder
  + seed captured at SERVER_BEFORE_START, before levels exist) so its features generate. Biome json copies desert's
  carvers/ores (feature order must stay consistent with other biomes: append new features, never reorder);
  `AshtraySurfaceFeature` (top_layer_modification, per chunk) turns ground to ash, water to tar, clears plants;
  `GiantCigaretteFeature` (giant / butt) draws tilted cylinders (reach capped at 12 so writes stay in the 3x3 chunk
  window). Blocks: ash (ColoredFallingBlock), cigarette_paper/filter, cigarette_ember (light 12, smoke particles, hot
  floor). Biome tags: `minecraft:is_overworld` + `cobbleeffort_kanto:is_ashtray` (for its future Pokémon spawns).
  Check worldgen by parsing saved region files (`scratchpad/ashtray/region.py`) and the voxel renderer.
  0.8.0: the Liquor Meadows (the user's design; `Liquor.java`, `GiantBottleFeature`, `tools/make_liquor.py`): the same
  patch mechanism as the Ashtray Wastes (`Ashtray.noise(qx, qz, cell, seed ^ SALT)`; the mixin asks Ashtray first,
  then Liquor), hosts forest/flower/birch/old-growth birch forest, sunflower plains, plains, meadow (NOT rivers: a
  river strip through a desert became the nearest "meadow"), threshold 0.66; biome = vanilla plains' features in
  plains' order minus trees + whisky water colour 0xC9802A, grass 0x3FE53A, no precipitation; `liquor_pond`
  (minecraft:lake, water) makes its whisky water. Bottles: one-block shell (body, smoothstep shoulder, neck, lip, top
  block), label band + stripe, drink filled below a WORLD-height level (flat however it leans), written via a
  priority map (top > shell > inside) so overlapping samples never punch holes; kinds wine/champagne/beer/whisky/
  vodka/sake. Blocks cork, bottle_cap, bottle_label. Spawn tag `cobbleeffort_kanto:is_liquor`.
  0.9.0 (the user's request): `KantoConfig` (config/cobbleeffort_kanto.json, read in Ashtray's SERVER_BEFORE_START,
  which Liquor's runs after): per biome `frequency` (share of host land; turned into a noise threshold by sampling
  the noise's quantile) and `patch_size` (blocks; cell = size/4 quarts); defaults 35% / 192 (was ~15% / 256).
  `TestTools` (creative operators): Biome Wand + Structure Wand (custom_data "target", sneak cycles; use = vanilla
  `/locate` run as the player at permission 2; on a block = `forceBiome` (fillBiomesFromNoise over a 65-block square +
  `chunkMap.resendBiomesForChunks`, then the biome's configured features) or vanilla `/place structure`); also
  `/kanto forcebiome`. `Spawners`: Pokémon/Trainer Spawner blocks (BaseEntityBlock, one BE type `spawner`, config
  CompoundTag cleaned server-side, synced to the client via getUpdateTag; rising redstone -> scheduleTick -> spawn;
  C2S `SavePacket`; `client/SpawnerScreen` opened through `Spawners.screenOpener`, set by `client/KantoClient` when
  Env.CLIENT). Trainers: NPC class `spawner_trainer` WITHOUT a party (NPCEntity.getPartyForChallenge then keeps the
  NPCPartyStore we set), Cobblemon's standard trainer look, skin via `loadTextureFromGameProfileName`; battles via
  `BattleBuilder.pvn/pve` 10 ticks after the spawn (own delayed queue); `Leave after losing` = entity tag read in a
  BATTLE_VICTORY listener. Uncatchable = Cobblemon's `uncatchable` flag property appended. SNBT can't hold \n: test
  team strings with ";".
  0.12.0 starter kit (the user's request; `StarterKit.java`, `tools/make_starter.py`): the Starter Bundle is given once
  on PLAYER_JOIN (entity tag `cobbleeffort_kanto_starter_kit`; only if the player's PLAY_TIME < 10 min, i.e. a new
  world; KantoConfig `give_starter_kit`), opened = logs, cobblestone, Poké Balls, Exp. Candy S, porkchops + the Starter
  Base Token; the token's useOn builds `structure/starter_base.nbt` (34 x 34 x 27, ground = template y 10, anchor
  (8, 10, -1) on the clicked block, rotated so the door faces the player), clears above, dirt foundation below, then
  places Cobblemon's `cobblemon:<colour>_apricorn_tree` configured features at TREES and ripens apricorns (age max) and
  bonemeals the berry bushes until they fruit (berries need farmland: `#cobblemon:berry_soil`). Chests/barrels carry
  LootTable `chests/starter/*`. `/kanto starterkit [players]`, `/kanto starterbase <pos> [facing]` (ops). Preview:
  `scratchpad/tools/tpl2vox.py` -> nestprev voxel renderer.
  `/place structure` anchors a piece at the given position (not centred) and needs every chunk it may touch loaded;
  `fill ... replace X` with X itself reports nothing changed, so count blocks by replacing them with another block.
  Copying a log's properties (`ofFullCopy(DARK_OAK_LOG)`) copies a map colour that reads `axis`: override mapColor.
  No replicas of the games' maps and no official characters or outfits: original, Kanto-inspired designs only.
  0.14.0's generated Gen 1-3 landmarks + shrines were removed in 0.15.0 (the user builds structures by hand): don't
  generate overworld landmark structures unless asked again.
  **Fabric remapping**: `fabric/build.gradle` (Kanto and Distortion) needs `modCompileOnly com.cobblemon:fabric`, or
  vanilla methods called on Cobblemon classes (`PokemonEntity.level()`, `NPCEntity.moveTo`) stay unmapped and throw
  NoSuchMethodError on Fabric only. Test on a real server: a Fabric server in the scratchpad (loader 0.17.2 launcher,
  loom's cached minecraft-server.jar, owo-lib from maven.wispforest.io) with commands piped through a fifo.
- **CobbleEffort: Fusion** (`fusion/`, a fourth add-on jar; Infinite Fusion's DNA Splicers and head/body rules, the
  user's request; built like Kanto: Architectury, requires Cobblemon + Architectury API, recommends CobbleEffort;
  `./gradlew build` in `fusion/` -> `build/libs/cobbleeffort-fusion-<v>.zip`; `tools/make_assets.py` writes item
  textures/models, lang, recipes). Items (`SplicerItem`): DNA Splicers (average level, used up), Super Splicers (higher
  level), Infinite Splicers (never used up), DNA Reversers (swap head/body); picking a fusion with splicers unfuses it.
  Party picks via `PartySelectCallbacks`; not in battle. The fusion is the BODY's Pokemon object; the head is forced
  aspects `fusion_head=<species id>` + `fusion_head_aspect=<aspect>` (saved + synced), and the whole head NBT plus the
  body's ability/nickname sit in `persistentData["cobbleeffort_fusion"]` (`Fusing`: fuse/unfuse/reverse, overloads
  taking party/PC/registry access so `/fusion selftest` (ops) runs them in a scratch party). Rules (`FusionRules`): HP,
  SpA, SpD = (2 head + body)/3, Atk, Def, Spe = (2 body + head)/3; types = head's primary (Flying for Normal/Flying
  heads) + body's secondary or only type, a duplicate becomes the body's primary; name = head's first half + body's
  last half; ability = body's, clickable choice of the head's (`/fusion ability <uuid> head|body`); the head's moves
  become benched moves. Stats/types outside battle: mixins on `CobblemonStatProvider.getStatForPokemon` and
  `Pokemon.getTypes/getPrimaryType/getSecondaryType` (aspects can be null while a Pokemon is constructed: guard).
  Battle: `FusionEngine` evals JS into the Graal Showdown context by reflection (wraps `Pokemon.prototype.setSpecies`,
  table `__ceFusion[uuid] = {base, types}`; composes with Distortion's instance script), registered on fuse and in a
  static HEAD mixin on `BattleRegistry.startBattle`; tested in node (`fusion_sim`-style: Water Gun not super effective
  on a Bulbasaur-head Charmander). Look (client, `FusionRender` + `PosableModelMixin` on `PosableModel.render`): the
  body model's `head` bone is hidden and the head species' `head` ModelPart drawn on the body's head joint (bone chain
  transforms), scaled to the replaced head's size (0.5-2.5x), with the head's own texture/aspects; models without a
  `head` bone show the plain body. Custom per-pair forms: later (the user's plan).
  **Fusion designs (0.2.0, the user's call: "use the Infinite Dex to decide the designs")**: colours, names and credits
  from Pokémon Infinite Fusion's custom sprites via infinitefusiondex.com (hosts allowed in the environment: the site +
  `ifd-spaces.sfo2.cdn.digitaloceanspaces.com`; the user OK'd reading the sprites). Its API: `/api/filter?page=N&base=0&
  triple=0&head=<id>` (50 per page; default lists custom art only; `real_id` "head.body", main sprite = `alts` entry
  with `default_extension`, `/custom/<real_id><ext>.png`, 288 px = 96 px art x3), `/api/initial/dropdown-data` (its
  576 Pokémon, nat ids). Data goes to a gitignored dex dir in the scratchpad (heads/<id>.json, hist.jsonl = each
  sprite's colour histogram with outline counts; sprites are never stored or shipped). `fusion/tools/`:
  `fusion_species.py` (dex id -> Cobblemon key `species[:form]` + base texture; 543 of 576 modelled),
  `fusion_palette.py` (CIELAB k-means K=8; sprite palette down-weights outline/line-art pixels; assign = per part
  keep or repaint by lightness rank into the sprite's palette, best fit to the sprite + small change cost; small
  colours already in the sprite stay; recolour = soft-weighted Lab shift, same maths as `client/FusionColours.java`),
  `make_designs.py <cobblemon res> <dex dir> [--preview N]` -> gzip `designs.bin` (species palettes + IF name parts,
  credit strings, per pair 3-byte Lab targets with a changed-mask), CREDITS.txt (all artists) and designs_count.txt
  (README @DESIGNS@), `preview_fusions.py <res> <dex> out.png Head/Body ...` (3D: `tools/preview/fusion.html` +
  `render_fusion.js` mimic FusionRender). Runtime: `FusionDesigns` (both sides: `/fusion info` + fuse message credit
  the artist, `Fusing.fusionName` uses IF's name parts), `TextureMixin` (RETURN of `VaryingModelRepository.getTexture`:
  fused body -> recoloured DynamicTexture, also remembers body species per render state for the head), head recoloured
  in `FusionRender.prepare`; shiny parts = designed colours turned by a per-pair hue angle (IF's shiny style).
- Build and check: `./gradlew build` (runs `validateData`). Bump `mod_version` in `gradle.properties` per update.
- Shareable packages (the user's ask: all mods in zips under 20 MB, e.g. for Discord): `tools/make_share.py --out <dir>
  --base build/tmp/jar/cobbleeffort-<v>+1.21.1.jar --distortion/--kanto/--fusion <loader jars from their release zips>
  --readme "<Mod>=<file>" ... [--limit 19.5] [--loader Fabric]`. Repacks every jar (oxipng, >256-colour textures to
  their best 256, minified JSON; cached by hash), splits CobbleEffort into a core jar + texture-only jars
  (`cobbleeffort_textures_N`, whole `textures/pokemon/<folder>`s, fabric.mod.json + lowcodefml mods.toml, depend on
  the exact core version) sized to fill each zip's leftover room, and writes as few zips as fit, each with INSTALL.txt.
  Boot-test the unzipped jars on the Fabric test server. The Planeta bridge pack is the user's own, never shared.
- Preview renders: `tools/preview/` (three.js in headless Chromium; `node render.js <cobblemon-res> ../../src/main/resources out manifest_<aspect>.json`;
  `EXTRA_ROOTS=<extracted jar>:...` for other mods' forms; manifest entries with `form` are other-mod forms).
