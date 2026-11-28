CobbleEffort: Pokeizer @VERSION@  (Minecraft 1.21.1, Cobblemon 1.8.4, Fabric and NeoForge)
==========================================================================================

Turn your own 3D models into new Pokémon.

INSTALL
  Put the jar for your loader (cobbleeffort-pokeizer-fabric-*.jar or -neoforge-*.jar) in mods/, with Cobblemon 1.8.4,
  Architectury API 13 and (Fabric) Fabric API. Every player needs it too (the screen and the creations' textures
  live on the client). CobbleEffort itself is not required.

THE POKEIZER BLOCK
  Craft it:   iron ingot | redstone   | iron ingot
              glass pane | Poké Ball  | glass pane
              iron ingot | crafting table | iron ingot
  (or find it in the Functional Blocks creative tab). Right-click it to open the Pokeizer screen.

1. MODEL
  Put model files in your game folder's  pokeizer_models  folder ("Open folder" opens it).
  Readable: .glb / .gltf (best: keeps colours and textures), .obj (+ its .mtl and texture files next to it),
  .stl (one colour), .ply (vertex colours).
  Blender (.blend), .fbx and other formats can't be read inside the game: open them in Blender and use
  File > Export > glTF 2.0 (.glb) or Wavefront (.obj). Tripo/Meshy exports work as they are (use a few
  thousand to ~50,000 faces; compressed "Draco" glTF files must be exported again without compression).
  Pick a file: it is turned into coloured voxels and shown turning. Set:
    Up axis    which way is up (STL files usually stand on Z)
    Turn       so the model faces you in the preview (its front becomes the Pokémon's front)
    Mirror     swaps left and right
    Detail     voxels along its longest side (more detail = more boxes; 32-48 suits most)
    Colours    how many flat colours it is painted with
    Prefab     Auto, or force Biped / Quadruped / Floater / Serpent
    Show bones colours each animated part differently, so you can see what the rigger found
  Then press "Analyse".

  The rigger (rule-based, no internet, nothing leaves your world) finds legs (pieces that stand on the ground
  and stay apart), the head (a narrow neck, or the top/front of the body), arms, wings (flat pairs), a tail and
  other parts, and picks a prefab: biped (2 legs), quadruped (3+ legs, insects too), floater (no legs: it hovers)
  or serpent (long and low). Each prefab has its own animations: idle, walking, battle stance, sleeping, cry,
  physical/special/status moves and fainting. Parts it can't name sway gently.

2-5. THE BUILDER
  The server suggests everything from the model: types from its colours and shape (wings: Flying, floating:
  Ghost/Psychic, many legs: Bug...), base stats from its size and build, abilities and moves usual for its types,
  catch rate, growth, egg groups, spawns and a Pokédex entry. Change anything:
    Basics     name, size in blocks (its longest side: height, or length for long bodies), legendary, types (modded types too), gender, base stats,
               abilities (Showdown ids: "flashfire", "levitate"), catch rate, growth, egg groups
    Moves      level-up moves as level:move ("1:tackle, 7:ember"), TM moves, egg moves
    Evolution  what it evolves into and from (any species id: "pikachu", "cobblemon:eevee" or another creation
               "pokeizer:<name>"), by level, item used on it ("fire_stone") or friendship; spawns: on/off,
               rarity, time, levels, biomes (biome tags like #cobblemon:is_forest, or biomes like minecraft:plains)
    Pokédex    its entry
  Press "Create!". The server checks every move, ability, type, species and item, then builds the model
  (boxes, Cobblemon-style shaded textures + a shiny version, animations, poser) and its species data.

  A new Pokémon joins the game when the world restarts (Cobblemon loads species once per server):
  in single player Save and Quit, then open the world again; on a server, restart it. Then it spawns where you
  chose, shows in the Pokédex (Pokeizer list) and works with /pokegive, /pokespawn etc.: pokeizer:<name>.
  Every player downloads the creations' models and textures automatically when they join.

WHERE THINGS ARE SAVED (in the world folder)
  pokeizer/creations.json, designs/, voxels/   the creations (keep them to rebuild)
  pokeizer/pack/                               the models/textures every player downloads
  datapacks/pokeizer/                          the species, spawns, evolutions and Pokédex
  pokeizer/import/                             model files for /pokeizer import

COMMANDS
  /pokeizer list                 creations, and which are waiting for a restart
  /pokeizer info <name>          its types, stats, abilities, evolution
  /pokeizer delete <name>        (operators or its creator) gone after the next restart
  /pokeizer import <file> [prefab] [detail] [size]   (operators) build from a file in pokeizer/import/
                                 with the suggested design

GAME RULES
  pokeizerOpsOnly (false)        only operators may create
  pokeizerMaxPerPlayer (20)      creations per player (operators: no limit)
  pokeizerMaxDetail (64)         the most detail allowed

Your models stay yours: only use models you made or may use. Licence: CC BY-NC 4.0 (non-commercial).
