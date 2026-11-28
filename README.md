# CobbleEffort

A Cobblemon sidemod that adds **extra cosmetic forms** for existing Cobblemon models, in the spirit of
[CobblemonMoreCosmetics](https://modrinth.com/resourcepack/cobblemonmorecosmetics). It changes no models:
each form is a new texture applied through Cobblemon's own cosmetic-slot and aspect system.

**Collections so far:** #1 Backrooms (41 Pokémon) · #2 Thanksgiving (37 Pokémon) · #3 Halloween (33 Pokémon) · #4 Christmas (40 Pokémon) · #5 Easter (40 Pokémon) · #6 Five Nights at Freddy's (40 Pokémon) · #7 Ice Sculptures (42 Pokémon) · #8 Stone Statues (41 Pokémon) · #9 Naruto (35 Pokémon + Xurkitree) · #10 Trans Pride (34 Pokémon) · #11 Tarot (41 Pokémon) · #12 Game Boy Sprites (33 Pokémon) · #13 Cosmic Starlight (34 Pokémon) · #14 80s Neon Cyberpunk (34 Pokémon) · #15 Bioluminescent Deep Sea (44 Pokémon) · #16 Stained Glass (37 Pokémon) · #17 Steampunk (34 Pokémon) · #18 Arc Light (35 Pokémon) · #19 Abyss (49 Pokémon) · #20 Ancient Ruins (33 Pokémon) · #21 Gilded (36 Pokémon) · #22 Glacial (32 Pokémon) · #23 Kitsune (35 Pokémon) · #24 Super Mario (33 Pokémon) · #25 Nimbus (28 Pokémon) · #26 Pajama (30 Pokémon) · #27 Pinkan Island (36 Pokémon) · #28 Prismatic (37 Pokémon) · #29 Sakura (44 Pokémon) · #30 Shadow (34 Pokémon) · #31 Slayer (37 Pokémon) · #32 Sunburst (26 Pokémon) · #33 Toxic Chain (29 Pokémon) · #34 Undertale (42 Pokémon) · #35 Pokémon Unite (35 Pokémon) · #36 Zelda (37 Pokémon) · #37 Valentine's Day (38 Pokémon) · #38 St. Patrick's Day (36 Pokémon) · #39 April Fools' Day (34 Pokémon) · #40 Star Wars (34 Pokémon) · #41 LGBTQIA+ Pride (38 Pokémon). Since #24, collections may share Pokémon (the unused lines ran out): each still has its own item, and a Pokémon wears whichever collection's item is in its cosmetic slot.

**Creative tab (since v0.15.1):** every collection's cosmetic items and the Paradox mega stones are in the
**CobbleEffort** tab of the creative inventory (the stones show when Mega Showdown is installed).

**House rule: every cosmetic covers whole evolutionary lines.** If one stage gets a form, every pre-evolution,
evolution and branch of that Pokémon gets it too. The generator enforces this (see [Collection rules](#collection-rules)).

**Built for a mod stack (since v0.10.0).** CobbleEffort is made to run alongside Mega Showdown (+ Extra Megas,
Ores), Cobblemon: AllTheMons x Mega Showdown, Cobblemon Baby Legends, Cobblemon Lost Lore, Legendary Monuments,
the Fully Hisuian Starters resource pack, the Poke Costumes data pack and the Planeta Cobblemon free pack (through a
bridge, see [Planeta Cobblemon](#planeta-cobblemon-free-pack-the-bridge)) (all checked against their files). Megas, Gigantamax and other new forms keep
the cosmetic, and other mods' model replacements don't break it. See [Compatibility](#compatibility).

## Collection #1: Backrooms (Still Lifes)

18 evolutionary lines (**41 Pokémon**) re-imagined as **Still Lifes** from Kane Pixels' *Backrooms*. A Still Life is an imperfect
copy of something real that the Backrooms rebuilt from memory. Here that means:

* colour drained into a sallow **plaster / wet-clay** palette, lit by Level 0's mono-yellow fluorescent light
* **damp blotches**, clay grain and wobbly **seams** where the "pieces" were pressed together
* rows that **slipped sideways**, like a bad copy
* **matte painted-on eyes** with a second, misplaced set just below and a **smear** running down from them
* no glow: emissive layers (Magnezone, Sizzlipede, Centiskorch, Nymble, Lokix) are switched off

Shiny Pokémon get their own Still Life, built from the shiny texture so a faint trace of the shiny colour shows through.

![Original vs. Still Life](docs/backrooms_preview.png)

| Line | Pokémon |
|------|---------|
| Magnemite | Magnemite → Magneton → Magnezone |
| Omanyte | Omanyte → Omastar |
| Nincada | Nincada → Ninjask / Shedinja |
| Torkoal | Torkoal |
| Anorith | Anorith → Armaldo |
| Snorunt | Snorunt → Glalie / Froslass |
| Piplup | Piplup → Prinplup → Empoleon |
| Blitzle | Blitzle → Zebstrika |
| Shelmet | Shelmet → Accelgor |
| Fletchling | Fletchling → Fletchinder → Talonflame |
| Swirlix | Swirlix → Slurpuff |
| Amaura | Amaura → Aurorus |
| Xerneas | Xerfawn (Baby Legends), Xerneas |
| Silicobra | Silicobra → Sandaconda |
| Sizzlipede | Sizzlipede → Centiskorch |
| Impidimp | Impidimp → Morgrem → Grimmsnarl |
| Nymble | Nymble → Lokix |
| Maschiff | Maschiff → Mabosstiff |

The 18 lines were picked at random (`random.Random("kane-pixels-level-0").sample(...)`) and then expanded to
their full evolutionary families from Cobblemon's species data. Torkoal has no evolutions; Xerneas' line includes Baby Legends' Xerfawn.

### How to get one

**Cosmetic slot (survival):** give a supported Pokémon one **Yellow Carpet** (Level 0's damp carpet) as its
*cosmetic item*, the same way you would put any Cobblemon cosmetic on it (open your Pokémon's interaction
menu while holding the carpet and choose the cosmetic slot). Take the carpet back to undo it.

**Commands (testing / servers):** the form is also a species feature, so it works anywhere Pokémon properties do:

```
/pokegive magnemite backrooms
/pokegive glalie backrooms shiny
/spawnpokemon slurpuff backrooms
```

**Pack makers:** the accepted items come from the item tag `#cobbleeffort:backrooms_cosmetics`. Add items to it
with a datapack (`data/cobbleeffort/tags/item/backrooms_cosmetics.json`).

## Collection #2: Thanksgiving (Harvest)

18 more evolutionary lines (**37 Pokémon**) dressed for a Thanksgiving table:

* colours moved onto a **harvest palette** that keeps the original markings readable: deep reds become cranberry,
  pinks peach, oranges pumpkin, yellows maize gold, greens sage, blues and cyans chestnut and toasted squash,
  purples plum
* greys, whites and blacks turned into warm neutrals: **pie-crust cream, cinnamon, dark roast**
* a golden-brown **roast glaze** along the edges of each painted area
* a few **fallen maple leaves** (pumpkin, amber, gold) stuck to the fur
* **eyes keep their original colours**, so every Pokémon still looks like itself
* **shiny → golden harvest**: everything pulled toward honey-gold
* glowing parts keep glowing, recoloured like candlelight

![Original vs. Harvest](docs/thanksgiving_preview.png)

| Line | Pokémon |
|------|---------|
| Squirtle | Squirtle → Wartortle → Blastoise |
| Meowth | Meowth (incl. Alolan & Galarian) → Persian / Perrserker |
| Porygon | Porygon → Porygon2 → Porygon-Z |
| Corsola | Corsola (incl. Galarian) → Cursola |
| Miltank | Miltank |
| Kecleon | Kecleon |
| Bagon | Bagon → Shelgon → Salamence |
| Croagunk | Croagunk → Toxicroak |
| Carnivine | Carnivine |
| Munna | Munna → Musharna |
| Tirtouga | Tirtouga → Carracosta |
| Ferroseed | Ferroseed → Ferrothorn |
| Mienfoo | Mienfoo → Mienshao |
| Grubbin | Grubbin → Charjabug → Vikavolt |
| Bounsweet | Bounsweet → Steenee → Tsareena |
| Pyukumuku | Pyukumuku |
| Squawkabilly | Squawkabilly (all four plumages) |
| Wiglett | Wiglett → Wugtrio |

Picked with `generate.py pick --count 18 --seed thanksgiving-2026`: 18 random lines out of the 417 that are fully
modelled in Cobblemon and not already in another collection.

### How to get one

Give a supported Pokémon one **Pumpkin Pie** as its cosmetic item. With commands: `/pokegive miltank thanksgiving`,
`/pokegive squirtle thanksgiving shiny`. Pack makers can extend the item tag `#cobbleeffort:thanksgiving_cosmetics`.

## Collection #3: Halloween (Nightmare) ⚠️ gore

> **Content warning:** this collection is deliberately horrific. It has blood, gore, rotting flesh, wounds and
> body horror. Players who don't want it simply never use the Carved Pumpkin cosmetic.

18 evolutionary lines (**33 Pokémon**) turned into nightmares. These are **animated textures** (4 frames, 5 fps):

* colour drained and darkened, mottled with **bruise-purple and rot-green**, grime along every edge
* swollen **bruised lumps**, **torn patches of raw flesh**, some crudely **stitched** shut
* **blood splatters** with drips running down, and a drop that creeps further each frame
* **lots of extra, misplaced eyes**: bloodshot, with darting pupils, some blinking, some weeping blood
* the Pokémon's own eyes turn blood red, and **misplaced copies** of them grow elsewhere on the body
* **mouths full of jagged, yellowed, bloody teeth that gnash** open and shut
* shiny → **pale corpse**: cold grey-blue skin, so the blood stands out more
* glowing parts become a sickly **ghost-green**. Full-body glow layers (Shinx line) keep only their hottest spots,
  so they don't hide the gore

**Charmander line ("Bone-Rot"):** Charmander, Charmeleon and Charizard are **skeletons with flesh rotting off the
bones**: cracked ivory bone, an exposed **rib cage** where the belly was, ragged rotting flesh with blood, ichor and
maggots, hollow eye sockets with a flickering pink ember, a gnashing skeletal grin, and the tail fire burning
**pink**. Shiny Charmanders have charred black bones.

![Original vs. Nightmare](docs/halloween_preview.png)

![Gnashing animation](docs/halloween_animation.gif)

| Line | Pokémon |
|------|---------|
| **Charmander** (Bone-Rot) | Charmander → Charmeleon → Charizard |
| Koffing | Koffing → Weezing (incl. Galarian) |
| Sentret | Sentret → Furret |
| Misdreavus | Misdreavus → Mismagius |
| Absol | Absol |
| Shinx | Shinx → Luxio → Luxray |
| Glameow | Glameow → Purugly |
| Timburr | Timburr → Gurdurr → Conkeldurr |
| Sigilyph | Sigilyph |
| Ducklett | Ducklett → Swanna |
| Pancham | Pancham → Pangoro |
| Comfey | Comfey |
| Komala | Komala |
| Dracovish | Dracovish |
| Tarountula | Tarountula → Spidops |
| Nacli | Nacli → Naclstack → Garganacl |
| Klawf | Klawf |
| Veluza | Veluza |

The Charmander line was chosen by request. The other 17 were picked with
`generate.py pick --count 17 --seed halloween-2026` from the 398 remaining eligible lines.

Models aren't changed (this mod only retextures). The deformities, extra eyes and mouths are painted onto the
existing models.

### How to get one

Give a supported Pokémon a **Carved Pumpkin** as its cosmetic item. With commands: `/pokegive charmander halloween`,
`/pokegive tarountula halloween shiny`. Pack makers can extend the item tag `#cobbleeffort:halloween_cosmetics`.

## Collection #4: Christmas

18 evolutionary lines (**40 Pokémon**). Four of them have their own costume:

| Line | Look |
|------|------|
| **Munchlax → Snorlax** | **Santa Claus**: red suit, a red coat front with white fur trim, a black belt with a gold buckle, and a white fluffy beard and cuffs. Shiny: an old-world **Father Christmas** in green |
| **Turtwig → Grotle → Torterra** | **Christmas tree**: every leafy part becomes a pine tree hung with baubles and gold tinsel, wound with **twinkling fairy lights**, and topped with snow. Shiny: a white **flocked** tree |
| **Trubbish → Garbodor** | **Christmas gift**: wrapped in candy-stripe paper with a green satin ribbon, a bow and a gift tag. Shiny: gold foil with a red ribbon |
| **Phantump → Trevenant** | **Krampus**: shaggy black goat fur, ridged ram's horns, **red eyes that glow in the dark**, a long red tongue, and iron chains hung with gold bells. Shiny: a white-furred Krampus with gold horns |

The other 14 lines get the **Festive** look: a Christmas palette (crimson, gold, pine, icy blue, berry, with snowy
whites), snow settled on top of every surface, snowflakes, and strings of **fairy lights that glow in the dark and
twinkle**. Shiny: **Frosted** (silver, ice and snow).

Weedle → Kakuna → Beedrill · Mankey → Primeape → Annihilape · Shellder → Cloyster · Girafarig → Farigiraf ·
Pineco → Forretress · Heracross · Makuhita → Hariyama · Spiritomb · Skorupi → Drapion ·
Sewaddle → Swadloon → Leavanny · Yamask (incl. Galarian) → Cofagrigus / Runerigus · Larvesta → Volcarona ·
Litleo → Pyroar · Dreepy → Drakloak → Dragapult

The four costume lines were chosen by request; the other 14 were picked with
`generate.py pick --count 14 --seed christmas-2026` from the 377 remaining eligible lines.

![Original vs. Christmas](docs/christmas_preview.png)

![Twinkling lights](docs/christmas_lights.gif)

### How to get one

Give a supported Pokémon a **Snowball** as its cosmetic item. With commands: `/pokegive snorlax christmas`,
`/pokegive turtwig christmas shiny`. Pack makers can extend the item tag `#cobbleeffort:christmas_cosmetics`.

## Collection #5: Easter

18 evolutionary lines (**40 Pokémon**). Two of them have their own costume:

| Line | Look |
|------|------|
| **Togepi → Togetic → Togekiss** | **Easter egg**: the white shell and body become a hand-painted egg with pastel bands of solid colour, zigzags, polka dots and white pin-stripes. Togepi's red and blue triangles are repainted raspberry and periwinkle as part of the decoration. Shiny: a **golden Fabergé egg** set with ruby, sapphire, emerald and pearl |
| **Buneary → Lopunny** | **Easter Bunny**: soft white bunny fur with a lavender shadow, pastel-pink fluffy ears, spring daisies and a painted-egg ribbon. Shiny: a **chocolate bunny** in milk and white chocolate with a dark drizzle and gold-foil trim |

The other 16 lines get the **Pastel** look: every colour becomes its soft pastel version, plus a hand-painted
zigzag ribbon like the decoration round an Easter egg and little spring daisies. Shiny: **chocolate** with rainbow
candy sprinkles.

Jigglypuff (incl. Igglybuff, Wigglytuff) · Diglett → Dugtrio · Aerodactyl · Chinchou → Lanturn ·
Mareep → Flaaffy → Ampharos · Smeargle · Slakoth → Vigoroth → Slaking · Latot (Baby Legends) → Latias / Latios · Drifloon → Drifblim ·
Roggenrola → Boldore → Gigalith · Litten → Torracat → Incineroar · Cutiefly → Ribombee · Snom → Frosmoth ·
Eternatus · Wattrel → Kilowattrel · Finizen → Palafin

Togepi and Lopunny were chosen by request. The other 16 were picked with `generate.py pick --count 16 --seed easter-2027`
from the 361 remaining eligible lines.

![Original vs. Easter](docs/easter_preview.png)

![Easter eggs and bunnies, normal and shiny](docs/easter_specials.png)

### How to get one

Give a supported Pokémon an **Egg** as its cosmetic item. With commands: `/pokegive togepi easter`,
`/pokegive lopunny easter shiny`. Pack makers can extend the item tag `#cobbleeffort:easter_cosmetics`.

## Collection #6: Five Nights at Freddy's (Animatronics)

18 evolutionary lines (**40 Pokémon**) rebuilt as pizzeria animatronics, with **eyes that glow in the dark**
(an extra emissive layer). Three of them are the classic cast:

| Line | Look | Shiny |
|------|------|-------|
| **Teddiursa → Ursaring → Ursaluna** | **Classic Freddy**: brown felt bear, pale muzzle, black top hat, bow tie, animatronic grin, glowing blue eyes | **Golden Freddy** |
| **Torchic → Combusken → Blaziken** | **Classic Chica**: yellow felt chicken, orange beak and feet, the "LET'S EAT!!!" bib, teeth, glowing violet eyes | **Toy Chica**: brighter, with rosy cheeks |
| **Sandile → Krokorok → Krookodile** | **Classic Foxy**: rust-red fox suit torn open to the metal endoskeleton, eye patch with strap, sharp teeth, one glowing amber eye | **Mangle**: white and pink |

The other 15 lines each wear the look of one game (dealt round-robin):

| Game | Look | Lines |
|------|------|-------|
| FNAF 1 | **Classic**: worn felt, stitched seams, rivets, square teeth, white pinprick eyes | Seel, Pidove, Fidough |
| FNAF 2 | **Withered**: faded, filthy, torn to the endoskeleton and wires, one eye dark | Horsea, Audino |
| FNAF 2 | **Toy**: glossy plastic, brighter colours, rosy cheeks, shiny eyes | Sunkern, Maractus |
| FNAF 3 | **Springtrap**: rotten olive-yellow suit, stains, wires | Murkrow, Zorua |
| FNAF 4 | **Nightmare**: near-black, jagged tears lined with teeth, red pinprick eyes | Unown, Gothita |
| FNAF 5 | **Funtime**: white glossy plating, pink/purple panels, faceplate seams, rosy cheeks | Finneon, Vanillite |
| FNAF 6 | **Scrap**: rusted and patched with mismatched panels, burns and wires | Patrat, Helioptile |

(each with its whole evolutionary line). Shinies of the generic looks are **Golden** animatronics.

Teddiursa, Torchic and Sandile were chosen by request. The other 15 were picked with `generate.py pick --count 15 --seed fnaf-1987`.

![Freddy, Chica and Foxy](docs/fnaf_characters.png)

![Original vs. animatronic](docs/fnaf_preview.png)

### How to get one

Give a supported Pokémon a **Clock** (the night shift, 12 to 6 AM) as its cosmetic item. With commands:
`/pokegive teddiursa animatronic`, `/pokegive sandile animatronic shiny`. Pack makers can extend the item tag
`#cobbleeffort:animatronic_cosmetics`.

## Collection #7: Ice Sculptures

18 evolutionary lines (**42 Pokémon**) carved out of a block of ice:

* recoloured in clear **glacier-ice blues**, mapped from each Pokémon's own light and shade, so every marking
  is still there, chiselled into the ice
* **faceted chisel planes** that each catch the light differently, **light streaks** refracting through,
  hairline **cracks** and trapped **air bubbles**
* a **frosted rim** along every edge, and **eyes carved** as deeper-blue hollows
* a layer of **glints that twinkle and glow in the dark** (4-frame emissive layer)
* glowing parts (Crocalor's and Skeledirge's fire, for example) turn into an **icy cyan glow**
* shiny: **Aurora Ice**, the same sculpture shimmering teal-to-violet like the northern lights

Zubat → Golbat → Crobat · Oddish → Gloom → Vileplume / Bellossom · Drowzee → Hypno · Lickitung → Lickilicky ·
Shuckle · Whismur → Loudred → Exploud · Cranidos → Rampardos · Hippopotas → Hippowdon · Snover → Abomasnow ·
Axew → Fraxure → Haxorus · Skiddo → Gogoat · Dedenne · Poipole → Naganadel · Sobble → Drizzile → Inteleon ·
Wooloo → Dubwool · Sprigatito → Floragato → Meowscarada · Fuecoco → Crocalor → Skeledirge · Toedscool → Toedscruel

Picked with `generate.py pick --count 18 --seed ice-sculpture-2026` from the 327 remaining eligible lines.

![Original vs. ice sculpture](docs/ice_sculpture_preview.png)

![Normal and shiny Aurora Ice](docs/ice_sculpture_closeup.png)

![Twinkling glints](docs/ice_sculpture_glints.gif)

### How to get one

Give a supported Pokémon **Ice, Packed Ice or Blue Ice** as its cosmetic item. With commands:
`/pokegive axew ice_sculpture`, `/pokegive sprigatito ice_sculpture shiny`. Pack makers can extend the item tag
`#cobbleeffort:ice_sculpture_cosmetics`.

## Collection #8: Stone Statues

18 evolutionary lines (**41 Pokémon**) turned into solid stone statues:

* **granite-grey stone**, mapped from each Pokémon's own light and shade, so its markings remain as carved relief
* mottled **stone grain** with speckles and fine **chisel strokes**
* **weathering**: sunlit top edges, shadowed undersides, small chips, dark **cracks** and the odd patch of
  **moss and lichen**
* **blank, carved eyes**, like a real statue
* **no glow**: flames, lights and other glowing parts are turned off or turned to stone (Quilava's and
  Typhlosion's flames become carved stone flames)
* shiny: polished white **marble** with flowing grey veins and **gold-leaf eyes**

Pidgey → Pidgeotto → Pidgeot · Goldeen → Seaking · Tauros (incl. Paldean breeds) · Cyndaquil → Quilava → Typhlosion
(incl. Hisuian) · Qwilfish → Overqwil · Phanpy → Donphan · Aron → Lairon → Aggron · Trapinch → Vibrava → Flygon ·
Cherubi → Cherrim · Deerling → Sawsbuck (all seasons) · Fennekin → Braixen → Delphox · Rowlet → Dartrix → Decidueye ·
Rookidee → Corvisquire → Corviknight · Rolycoly → Carkol → Coalossal · Stonjourner · Regidrago ·
Tadbulb → Bellibolt · Capsakid → Scovillain

Picked with `generate.py pick --count 18 --seed stone-statue-2026` from the 309 remaining eligible lines.

![Original vs. stone statue](docs/stone_statue_preview.png)

![Stone and shiny marble](docs/stone_statue_closeup.png)

### How to get one

Give a supported Pokémon **Stone, Smooth Stone or Chiseled Stone Bricks** as its cosmetic item. With commands:
`/pokegive aron stone_statue`, `/pokegive fennekin stone_statue shiny`. Pack makers can extend the item tag
`#cobbleeffort:stone_statue_cosmetics`.

## Collection #9: Naruto / Naruto Shippuden / Boruto (Shinobi)

18 evolutionary lines (**35 Pokémon, plus Xurkitree**) as shinobi. Two of them are characters:

| Line | Look | Shiny |
|------|------|-------|
| **Vulpix → Ninetales** (incl. Alolan) | **Kurama**, the Nine-Tails: orange fox fur, black eye markings and ear tips, red slit eyes, and an orange chakra glow flickering on every edge | **Kurama Link Mode**: gold with black seal lines |
| **Xurkitree** ⚠️ *needs AllTheMons x Mega Showdown (or Cobblemon Ultra-Beasts) for its model* | **Sasuke Uchiha**: spiky blue-black star "hair", glowing Sharingan eyes, the Uchiha crest on the back, navy sleeves and trousers with white shin wraps, a purple rope belt, and **Chidori** lightning crackling on both claws (glowing, animated) | Rinnegan purple, with purple-black lightning |

The other 16 lines each get one look:

| Look | What it is | Lines |
|------|------------|-------|
| **Akatsuki** | black cloak with red, white-edged clouds; glowing Sharingan eyes | Venonat, Swinub, Cetoddle |
| **Leaf Shinobi** | navy-toned uniform, olive flak vest with scroll pockets, Leaf forehead protector | Onix, Mantine, Iron Leaves |
| **ANBU** | grey armour, white porcelain mask with red markings | Voltorb, Solrock |
| **Sage Mode** | orange sage pigment, glowing toad eyes, red cloak hem with black flames | Cubone, Popplio |
| **Uzumaki** | Naruto's orange and black, whisker marks, red swirl, forehead protector | Hoothoot, Toxel |
| **Byakugan** | pale lavender robes, pupil-less glowing eyes, bulging veins | Spinarak, Cufant |
| **Karma** (Boruto) | a bold black Karma seal and one glowing blue Jōgan eye | Dunsparce, Rellor |

(each with its whole evolutionary line). Vulpix was chosen by request. The other 16 were picked with
`generate.py pick --count 16 --seed naruto-shippuden`.

**About Xurkitree:** Cobblemon 1.8.4 has no Xurkitree model. **Cobblemon: AllTheMons x Mega Showdown** ships one,
and so does **Cobblemon Ultra-Beasts** (by BileulDevs). ATM's is the same model with a few small glow bulbs added.
CobbleEffort doesn't include either model or any of their art: the Sasuke texture is painted from scratch onto the
union of both UV layouts, so it fits whichever one is installed. Without either mod it does nothing.

![Kurama and Sasuke](docs/naruto_kurama_sasuke.png)

![Original vs. shinobi](docs/naruto_preview.png)

### How to get one

Give a supported Pokémon **Flint** (a kunai) as its cosmetic item. With commands: `/pokegive vulpix shinobi`,
`/pokegive xurkitree shinobi shiny`. Pack makers can extend the item tag `#cobbleeffort:shinobi_cosmetics`.

## Collection #10: Trans Pride

18 evolutionary lines (**34 Pokémon**) wearing the transgender pride flag:

* the flag's five stripes (light blue, pink, white, pink, light blue) run across the **whole body from head to toe**.
  The generator works out how high on the model every texture pixel sits, so a stripe lines up across head, arms,
  body and legs instead of following the texture layout
* each stripe keeps the Pokémon's own light and shade, so markings, fur and plating still read, and outlines stay dark
* the eyes keep their own colours
* glowing parts (Charcadet's line, Lunatone's eyes…) glow in the flag's colours
* megas (Mega Tyranitar, Mega Banette, Mega Meganium) wear it too
* shiny: pastel glitter over the stripes, plus a layer of sparkles that twinkle and glow in the dark

Growlithe → Arcanine (incl. Hisuian) · Chikorita → Bayleef → Meganium · Larvitar → Pupitar → Tyranitar ·
Zigzagoon → Linoone → Obstagoon (incl. Galarian) · Lunatone · Shuppet → Banette · Bronzor → Bronzong · Azelf ·
Panpour → Simipour · Tympole → Palpitoad → Seismitoad · Emolga · Cobalion · Thundurus · Stufful → Bewear ·
Togedemaru · Dhelmise · Lechonk → Oinkologne · Charcadet → Armarouge / Ceruledge

Picked with `generate.py pick --count 18 --seed trans-pride-2026` from the 307 remaining eligible lines.

![Original vs. trans pride](docs/trans_pride_preview.png)

![Shinies: glitter and sparkles](docs/trans_pride_shiny.png)

### How to get one

Give a supported Pokémon a **Light Blue, Pink or White Banner** (the flag's colours) as its cosmetic item. With
commands: `/pokegive togedemaru trans_pride`, `/pokegive emolga trans_pride shiny`. Pack makers can extend the item
tag `#cobbleeffort:trans_pride_cosmetics`.

## Collection #11: Tarot (Major Arcana)

18 evolutionary lines (**41 Pokémon**), each one card of the Major Arcana:

* each line is its card, in that card's colours with a faint pattern behind (harlequin diamonds, pomegranates,
  little hearts, a starry canopy, falling snow, chains, bricks, falling drops, sunflowers…)
* a **tarot card on the chest**: a gold frame round parchment with the card's symbol, drawn from the traditional
  imagery: the Fool's white rose, the High Priestess's crescent between the pillars, the Emperor's ankh, the Lovers'
  heart, the Chariot's winged disc, Strength's infinity sign, the Hermit's lantern, the Wheel, Justice's scales,
  Death's white rose banner, Temperance's triangle in a square, the Devil's inverted pentagram, the Tower struck by
  lightning, the Star, the Moon, the Sun, Judgement's cross banner and the World's laurel wreath
* the card's **Roman numeral** on the forehead, **glowing eyes**, and a **gold-foil sheen** that sweeps over the
  gilding (stars twinkle)
* forms from Mega Showdown and Extra Megas (Mega Sharpedo, Mega Altaria, Mega Infernape, Gigantamax Flapple and
  Appletun) are cards too
* shiny: the card **reversed**: colours turned round, silver foil, the symbol and numeral upside down

Mr. Mime → Mr. Rime (incl. Mime Jr., Galarian): 0 The Fool · Carbink: II The High Priestess ·
Jangmo-o → Hakamo-o → Kommo-o: IV The Emperor · Applin → Flapple / Appletun / Dipplin → Hydrapple: VI The Lovers ·
Walking Wake: VII The Chariot · Cubchoo → Beartic: VIII Strength · Pincurchin: IX The Hermit ·
Delibird: X Wheel of Fortune · Zangoose: XI Justice · Carvanha → Sharpedo: XIII Death · Swablu → Altaria: XIV
Temperance · Salandit → Salazzle: XV The Devil · Chimchar → Monferno → Infernape: XVI The Tower ·
Azurill → Marill → Azumarill: XVII The Star · Kabuto → Kabutops: XVIII The Moon · Lotad → Lombre → Ludicolo:
XIX The Sun · Spearow → Fearow: XX Judgement · Cosmog → Cosmoem → Solgaleo / Lunala: XXI The World

Picked with `generate.py pick --count 18 --seed tarot-major-arcana` from the 289 remaining eligible lines; each line
was given the card that suits it (Mr. Mime the Fool, Kabuto the Moon's crayfish, Chimchar's fire the Tower…).

![Original vs. tarot](docs/tarot_preview.png)

### How to get one

Give a supported Pokémon **Paper** as its cosmetic item. With commands: `/pokegive azumarill tarot`,
`/pokegive zangoose tarot shiny`. Pack makers can extend the item tag `#cobbleeffort:tarot_cosmetics`.

## Collection #12: Game Boy Sprites (2D)

18 evolutionary lines (**33 Pokémon**) turned into flat **Game Boy sprites**, made of layers of 2D artwork:

* the Pokémon is drawn from its own model in its idle pose, **one pixel per model unit**, in the Game Boy's four
  greens, with dark outlines (round the sprite and wherever one part overlaps another), light from the top left and
  a little dithering
* the sprite is split by depth into a few **flat layers** stacked a little apart: head-on it is a sprite, from an
  angle the layers pop out like a paper cut-out, and from behind you see its **back sprite**
* it moves like one: an 8-bit **bob** when standing, a **hop** on every step, a jump for its cry
* every form gets its own sprite: female forms, regional forms, Gigantamax Kingler, the Hisuian/Paldean forms…
* shiny: a **Game Boy Color** sprite, in a four-colour palette taken from the shiny's own colours

Doduo → Dodrio · Krabby → Kingler · Tyrogue → Hitmonlee / Hitmonchan / Hitmontop · Aipom → Ambipom ·
Snubbull → Granbull · Minun · Tropius · Chingling → Chimecho · Relicanth · Pansear → Simisear ·
Bunnelby → Diggersby · Honedge → Doublade → Aegislash · Volcanion · Yungoos → Gumshoos · Minior ·
Shroodle → Grafaiai · Flittle → Espathra · Ogerpon

Picked with `generate.py pick --count 18 --seed gameboy-2d-sprites` from the 271 remaining eligible lines. The
sprites are rendered by the generator from Cobblemon's own models (`tools/sprites.py`, collection `"mode": "sprite"`):
no art from the games is used.

![Original vs. Game Boy sprite](docs/gameboy_preview.png)

### How to get one

Give a supported Pokémon **Lime Dye** (the Game Boy's green) as its cosmetic item. With commands:
`/pokegive krabby gb_sprite`, `/pokegive aipom gb_sprite shiny`. Pack makers can extend the item tag
`#cobbleeffort:gb_sprite_cosmetics`.

## Collection #13: Cosmic Starlight

18 evolutionary lines (**34 Pokémon**), each one a celestial body (two lines per look):

* **nebula** (Bulbasaur, Frillish): deep violets and magentas in drifting gas clouds with teal wisps
* **galaxy** (Ekans, Spoink): midnight blue with pale spiral arms and pink dust swirling round a bright core on the chest
* **sun** (Victini, Archen): a burning, granulated surface with sunspots and a glowing corona
* **moon** (Karrablast, Fomantis): grey regolith, dark maria, cratered rims; shiny: a **blood moon**
* **comet** (Electrike, Buizel): icy blue with glowing tail streaks running back across the body
* **black hole** (Stunky, Genesect): near-black with a blazing accretion ring round the chest and a purple rim
* **ringed planet** (Spritzee, Bruxish): pastel gas-giant bands from head to toe and a bright ring round the middle
* **aurora** (Feebas, Pansage): a night-blue body with green and pink aurora curtains that ripple
* **eclipse** (Pawniard, Falinks): black, with a white-gold corona round its outline
* stars scattered over every dark part **twinkle and glow in the dark**, as do coronas, rings, tails and auroras; eyes glow
* other forms (Mega and Gigantamax Venusaur, Mega Manectric, Mega Falinks, Genesect's drives) are cosmic too
* shiny: the colours turned round the colour wheel (a blue sun, a green nebula…)

Bulbasaur → Ivysaur → Venusaur · Ekans → Arbok · Electrike → Manectric · Spoink → Grumpig · Feebas → Milotic ·
Buizel → Floatzel · Stunky → Skuntank · Victini · Pansage → Simisage · Archen → Archeops ·
Karrablast → Escavalier · Frillish → Jellicent · Pawniard → Bisharp → Kingambit · Genesect · Spritzee → Aromatisse ·
Fomantis → Lurantis · Bruxish · Falinks

Picked with `generate.py pick --count 18 --seed cosmic-starlight` from the 253 remaining eligible lines.

![Original vs. cosmic](docs/cosmic_preview.png)

### How to get one

Give a supported Pokémon **Glowstone Dust** as its cosmetic item. With commands: `/pokegive victini cosmic`,
`/pokegive escavalier cosmic shiny`. Pack makers can extend the item tag `#cobbleeffort:cosmic_cosmetics`.

## Collection #14: 80s Neon Cyberpunk

18 evolutionary lines (**34 Pokémon**) in 80s neon (three lines per look):

* **synthwave** (Duskull, Combee, Purrloin): dark violet with a hot-pink grid and cyan neon outlines
* **outrun** (Kangaskhan, Gible, Heatran): a retro sunset from head to toe (yellow, orange, magenta, purple) cut by
  sunset stripes, pink neon
* **Tron** (Pikachu, Chewtle, Yamper): black with cyan circuit traces and nodes, cyan neon
* **vaporwave** (Goomy, Eiscue, Tandemaus): pastel pink, teal and lavender, a black-and-white checker floor at the feet
* **acid** (Seviper, Corphish, Munkidori): near-black with glitched scanlines in toxic green and purple
* **chrome** (Pinsir, Beldum, Bouffalant): 80s chrome, a sky-blue-to-pink horizon reflection down the body
* **neon outlines** round its main parts and **glowing visor eyes**: the neon pulses, a tube flickers now and then,
  and it all glows in the dark
* megas and Gigantamax forms (Mega Pinsir, Mega Metagross, Mega Garchomp, Mega Raichu X and Y, Gigantamax Pikachu, cosplay Pikachu…) are neon too
* shiny: the neon turned round the colour wheel (pink becomes green, cyan becomes orange…)

Pichu → Pikachu → Raichu · Kangaskhan · Pinsir · Seviper · Corphish → Crawdaunt · Duskull → Dusclops → Dusknoir ·
Beldum → Metang → Metagross · Combee → Vespiquen · Gible → Gabite → Garchomp · Heatran · Purrloin → Liepard ·
Bouffalant · Goomy → Sliggoo → Goodra · Chewtle → Drednaw · Yamper → Boltund · Eiscue · Tandemaus → Maushold ·
Munkidori

Picked with `generate.py pick --count 18 --seed neon-cyberpunk-1985` from the 235 remaining eligible lines.

![Original vs. neon](docs/neon_preview.png)

### How to get one

Give a supported Pokémon a **Glow Ink Sac** as its cosmetic item. With commands: `/pokegive pikachu neon`,
`/pokegive metagross neon shiny`. Pack makers can extend the item tag `#cobbleeffort:neon_cosmetics`.

## Collection #15: Bioluminescent Deep Sea

18 evolutionary lines (**44 Pokémon**) as glowing creatures of the deep, dark abyssal bodies with living light (three
lines per look):

* **anglerfish** (Slowpoke, Rufflet, Quaxly): near-black and warty, a glowing lure over the forehead
* **jellyfish** (Skitty, Calyrex, Smoliv): pale violet with glowing radial canals and a glowing rim
* **lanternfish** (Spheal, Bergmite, Frigibax): dark silver-blue with rows of cyan photophores along the belly
* **comb jelly** (Paras, Gligar, Clauncher): glassy blue with comb rows of rainbow light that **ripple**
* **firefly squid** (Nidoran♀, Elekid, Zarude): deep blue speckled with tiny blue lights that **twinkle**
* **dragonfish** (Magby, Klink, Grookey): velvet black with red lights under the eyes and down the body
* the lights **glow in the dark** and pulse; glowing eyes
* other forms (Mega Slowbro, Mega Baxcalibur, Gigantamax Rillaboom, Ice and Shadow Rider Calyrex) glow too
* shiny: the lights' colours turned round the colour wheel

Nidoran♀ → Nidorina → Nidoqueen · Paras → Parasect · Slowpoke → Slowbro / Slowking (incl. Galarian) ·
Elekid → Electabuzz → Electivire · Magby → Magmar → Magmortar · Gligar → Gliscor · Skitty → Delcatty ·
Spheal → Sealeo → Walrein · Klink → Klang → Klinklang · Rufflet → Braviary (incl. Hisuian) · Clauncher → Clawitzer ·
Bergmite → Avalugg (incl. Hisuian) · Grookey → Thwackey → Rillaboom · Zarude · Calyrex · Quaxly → Quaxwell → Quaquaval ·
Smoliv → Dolliv → Arboliva · Frigibax → Arctibax → Baxcalibur

Picked with `generate.py pick --count 18 --seed bioluminescent-abyss` from the 217 remaining eligible lines.

![Original vs. deep sea](docs/deep_sea_preview.png)

### How to get one

Give a supported Pokémon a **Sea Pickle** as its cosmetic item. With commands: `/pokegive slowpoke deep_sea`,
`/pokegive spheal deep_sea shiny`. Pack makers can extend the item tag `#cobbleeffort:deep_sea_cosmetics`.

## Collection #16: Stained Glass

18 evolutionary lines (**37 Pokémon**) as leaded stained-glass windows, lit from behind:

* the body is cut into irregular **panes of glass** with dark **lead came** between them and round every part; each
  pane takes its colour from the original's colour there, with a bevel highlight and a streaky glass texture
* each line's glass (three lines each): **cathedral** jewels (Totodile, Uxie, Hatenna), **Tiffany** ambers and greens
  (Seedot, Cacnea, Kricketot), **rose window** blues and reds (Poliwag, Mudkip, Luvdisc), **art nouveau** pastels
  (Cottonee, Solosis, Elgyem), **grisaille** grey with yellow stain (Grimer, Klefki, Arctozolt), **kaleidoscope**
  (Basculin, Hawlucha, Cyclizar)
* the glass glows softly as if light shines through it, so it **shines in the dark**; clear glowing eyes
* other forms (Mega Feraligatr, Mega Swampert, Mega Hawlucha, Gigantamax Hatterene) are glass too
* shiny: **gold came** instead of lead, and the glass turned round the colour wheel

Poliwag → Poliwhirl → Poliwrath / Politoed · Grimer → Muk (incl. Alolan) · Totodile → Croconaw → Feraligatr ·
Mudkip → Marshtomp → Swampert · Seedot → Nuzleaf → Shiftry · Cacnea → Cacturne · Luvdisc ·
Kricketot → Kricketune · Uxie · Cottonee → Whimsicott · Basculin → Basculegion · Solosis → Duosion → Reuniclus ·
Elgyem → Beheeyem · Hawlucha · Klefki · Hatenna → Hattrem → Hatterene · Arctozolt · Cyclizar

Picked with `generate.py pick --count 18 --seed stained-glass-window` from the 199 remaining eligible lines.

![Original vs. stained glass](docs/stained_glass_preview.png)

### How to get one

Give a supported Pokémon a **Glass Pane** as its cosmetic item. With commands: `/pokegive uxie stained_glass`,
`/pokegive mudkip stained_glass shiny`. Pack makers can extend the item tag `#cobbleeffort:stained_glass_cosmetics`.

## Collection #17: Steampunk

18 evolutionary lines (**34 Pokémon**) as riveted, gear-driven contraptions:

* the body in its metal, cut into **riveted plates**, a **gear** on the chest, **brass goggles** round the eyes with
  glowing amber lenses, and **furnace vents** low on the body that glow and flicker in the dark
* each line's metal (three lines each): **brass** (Clefairy, Jynx, Terapagos), **copper** gone green with verdigris
  (Tangela, Barboach, Tynamo), gunmetal **iron** with brass rivets (Crabrawler, Marshadow, Clobbopus),
  **clockwork** with exposed gears that **turn** (Mesprit, Durant, Hoopa), **airship** leather with brass straps
  (Bidoof, Pikipek, Rockruff), black-iron **boiler** with pipes and many vents (Tepig, Drilbur, Ting-Lu)
* other forms (Mega Clefable, Mega Emboar, Mega Excadrill, Mega Eelektross, Mega Crabominable, Hoopa Unbound,
  Terastal and Stellar Terapagos) are steampunk too
* shiny: silver and blued steel instead of brass and copper

Cleffa → Clefairy → Clefable · Tangela → Tangrowth · Smoochum → Jynx · Barboach → Whiscash · Bidoof → Bibarel ·
Mesprit · Tepig → Pignite → Emboar · Drilbur → Excadrill · Tynamo → Eelektrik → Eelektross · Durant · Hoopa ·
Pikipek → Trumbeak → Toucannon · Crabrawler → Crabominable · Rockruff → Lycanroc · Marshadow ·
Clobbopus → Grapploct · Ting-Lu · Terapagos

Picked with `generate.py pick --count 18 --seed steampunk-clockwork` from the 181 remaining eligible lines.

![Original vs. steampunk](docs/steampunk_preview.png)

## Collection #18: Arc Light

18 evolutionary lines (**35 Pokémon**) crackling with electric light (three lines per look):

* **Tesla coil** (Skarmory, Baltoy, Blipbug): dark blued steel scarred with pale Lichtenberg branches, blue-white bolts
* **plasma globe** (Espurr, Mimikyu, Greavard): smoky violet glass with a glowing heart and pink filaments reaching out
* **welding** (Slugma, Throh, Mudbray): scorched, heat-tinted metal with white-hot molten seams and showers of sparks
* **thunderstorm** (Wingull, Cramorant, Scorbunny): storm-cloud grey with big yellow lightning forking downwards
* **Jacob's ladder** (Venipede, Wooper, Chi-Yu): dark slate with copper rails and violet arcs **climbing** the body
* **ball lightning** (Scatterbug, Nickit, Chatot): deep navy with glowing orbs of light in halos of crackling sparks
* the arcs **glow in the dark** and **re-strike** every frame; glowing eyes
* other forms (Mega Skarmory, Mega Scolipede, Mega Meowstic, Gigantamax Cinderace and Orbeetle, Busted Mimikyu,
  Gulping and Gorging Cramorant) wear the look too, and so do Vivillon's wing patterns
* shiny: the electric light turned round the colour wheel

Wooper → Quagsire / Clodsire · Slugma → Magcargo · Skarmory · Wingull → Pelipper · Baltoy → Claydol · Chatot · Throh · Venipede → Whirlipede → Scolipede · Scatterbug → Spewpa → Vivillon · Espurr → Meowstic · Mudbray → Mudsdale · Mimikyu · Scorbunny → Raboot → Cinderace · Blipbug → Dottler → Orbeetle · Nickit → Thievul · Cramorant · Greavard → Houndstone · Chi-Yu

Picked with `generate.py pick --count 18 --seed arc-light-tesla` from the 163 remaining eligible lines.

![Original vs. arc light](docs/arc_light_preview.png)

## Collection #19: Abyss

18 evolutionary lines (**49 Pokémon**) touched by the void that stares back (three lines per look; not the sea, that's
Deep Sea):

* **the void** (the Eevee family, Magikarp, Sandygast): inky starless black with a violet shimmer and drifting motes
* **rift** (Geodude, Nosepass, Tyrunt): obsidian split by a web of glowing magenta cracks that **throb**
* **eyes** (Natu, Caterpie, Gimmighoul): a dark hide covered in yellow slit-pupilled eyes that **blink**
* **shadowflame** (Sneasel, Nidoran♂, Chespin): black with violet flames that **flicker** up from the feet
* **sigil** (Tapu Koko, Tapu Fini, Dwebble): dark slate carved with glowing green rune circles and glyph bands
* **veins** (Clamperl, Snivy, Lillipup): crimson-black with branching red veins that **pulse** up the body
* other forms (Mega Gyarados, Mega Chesnaught, Gigantamax Eevee and Butterfree, and Extra Megas' Mega Flareon and Mega
  Espeon) wear the look too
* shiny: the void's light turned round the colour wheel

Caterpie → Metapod → Butterfree · Nidoran♂ → Nidorino → Nidoking · Geodude → Graveler → Golem · Magikarp → Gyarados · Eevee → Vaporeon / Jolteon / Flareon / Espeon / Umbreon / Leafeon / Glaceon / Sylveon · Natu → Xatu · Sneasel → Weavile / Sneasler · Nosepass → Probopass · Clamperl → Huntail / Gorebyss · Snivy → Servine → Serperior · Lillipup → Herdier → Stoutland · Dwebble → Crustle · Chespin → Quilladin → Chesnaught · Tyrunt → Tyrantrum · Sandygast → Palossand · Tapu Koko · Tapu Fini · Gimmighoul → Gholdengo

Picked with `generate.py pick --count 18 --seed abyss-void-gaze` from the 145 remaining eligible lines.

![Original vs. abyss](docs/abyss_preview.png)

## Collection #20: Ancient Ruins

18 evolutionary lines (**33 Pokémon**) as relics of lost temples: the body cut into carved stone courses and blocks,
cracked and weathered, with rows of ancient glyphs that still glow (three lines per look; not the plain Stone Statues
of #8):

* **Mesoamerican** (Numel, Flamigo, Darumaka): warm sandstone with stepped-fret bands, jade inlays, turquoise glyphs
* **hieroglyph** (Sinistea, Poltchageist, Enamorus): pale limestone with lapis-and-gold bands and amber glyph rows
* **overgrown** (Foongus, Joltik, Wurmple): jungle-temple stone swallowed by moss with vines hanging down
* **sunken** (Dondozo, Palkia, Illumise): sea-worn blue-grey stone with barnacles, coral, seaweed and aqua glyphs
* **sandstone** (Rhyhorn, Shieldon, Volbeat): wind-eroded strata in ochre and cream with sand drifted round the feet
* **guardian** (Deoxys, Tinkatink, Morpeko): black basalt cut with glowing orange dot-glyph circuits
* the glyphs and eyes **glow in the dark** and slowly **pulse**
* other forms (Mega Camerupt, Galarian Darumaka and Darmanitan incl. Zen Mode, Deoxys' Attack, Defense and Speed
  Formes, Origin Palkia, Therian Enamorus) wear the look too
* shiny: paler stone, the glyph light turned round the colour wheel

Rhyhorn → Rhydon → Rhyperior · Wurmple → Silcoon → Beautifly / Cascoon → Dustox · Volbeat · Illumise ·
Numel → Camerupt · Deoxys · Shieldon → Bastiodon · Palkia · Darumaka → Darmanitan · Foongus → Amoonguss ·
Joltik → Galvantula · Sinistea → Polteageist · Morpeko · Enamorus · Tinkatink → Tinkatuff → Tinkaton · Flamigo ·
Dondozo · Poltchageist → Sinistcha

Picked with `generate.py pick --count 18 --seed ancient-ruins-glyph` from the 127 remaining eligible lines.

![Original vs. ancient ruins](docs/ancient_ruins_preview.png)

## Collection #21: Gilded

18 evolutionary lines (**36 Pokémon**) made precious with gold (three lines per look):

* **gold leaf** (Machop, Landorus, Meltan): burnished gold leaf laid in squares over dark red lacquer
* **kintsugi** (Wobbuffet, Shellos, Binacle): its own colours as glazed ceramic, the cracks mended with gold
* **filigree** (Sableye, Mawile, Poochyena): black velvet worked with an open gold trellis (and scroll spirals on
  bigger textures)
* **rose gold** (Hoppip, Ponyta, Glimmet): polished rose gold set with tiny diamonds that **sparkle**
* **jewelled** (Dratini, Starly, Tatsugiri): polished gold studded with rubies, emeralds, sapphires and amethysts
* **gilded marble** (Stantler, Farfetch'd, Skrelp): white marble veined with grey and threaded with gold
* polished metal shading; light **glints** off the gold, runs along the gold seams and veins, the gems glow softly in
  the dark; gem-bright eyes
* other forms (Mega Dragonite, Sableye, Mawile, Staraptor, Barbaracle, Dragalge and Glimmora, Gigantamax Machamp and
  Melmetal, Therian Landorus) wear the look too
* shiny: platinum and silver instead of gold, the gems turned round the colour wheel

Machop → Machoke → Machamp · Ponyta → Rapidash · Farfetch'd → Sirfetch'd · Dratini → Dragonair → Dragonite ·
Hoppip → Skiploom → Jumpluff · Wynaut → Wobbuffet · Stantler → Wyrdeer · Poochyena → Mightyena · Sableye · Mawile ·
Starly → Staravia → Staraptor · Shellos → Gastrodon · Landorus · Binacle → Barbaracle · Skrelp → Dragalge ·
Meltan → Melmetal · Glimmet → Glimmora · Tatsugiri

Picked with `generate.py pick --count 18 --seed gilded-gold-leaf` from the 109 remaining eligible lines.

![Original vs. gilded](docs/gilded_preview.png)

## Collection #22: Glacial

18 evolutionary lines (**32 Pokémon**) in the grip of the deep cold (three lines per look; frost and glacier ice, not
the clear carved Ice Sculptures of #7):

* **frostbite** (Rattata, Taillow, Ledyba): its own colours frosted pale, white rime creeping in from every edge
* **glacier** (Golett, Duraludon, Diancie): deep blue banded glacier ice with dark crevasses and a snow cap
* **permafrost** (Sandshrew, Wimpod, Wo-Chien): frozen dark earth threaded with ice lenses and hoarfrost
* **aurora ice** (Noibat, Staryu, Plusle): pale clear ice with the northern lights' greens and violets **rippling** across
* **frozen in** (Mareanie, Turtonator, Dracozolt): its own colours seen through blue ice, with bubbles and white cracks
* **blizzard** (Litwick, Milcery, Gossifleur): crusted with snow drifts, snowflakes and wind-blown streaks
* the ice **glints and sparkles** in the dark; icy glowing eyes
* other forms (Mega Starmie, Golurk, Chandelure, Diancie and Golisopod, Extra Megas' Mega Raticate, Gigantamax
  Alcremie and Duraludon) wear the look too
* shiny: the ice's light turned round the colour wheel

Rattata → Raticate · Sandshrew → Sandslash · Staryu → Starmie · Ledyba → Ledian · Taillow → Swellow · Plusle ·
Litwick → Lampent → Chandelure · Golett → Golurk · Noibat → Noivern · Diancie · Mareanie → Toxapex ·
Wimpod → Golisopod · Turtonator · Gossifleur → Eldegoss · Milcery → Alcremie · Dracozolt ·
Duraludon → Archaludon · Wo-Chien

Picked with `generate.py pick --count 18 --seed glacial-permafrost` from the 91 remaining eligible lines.

![Original vs. glacial](docs/glacial_preview.png)

## Collection #23: Kitsune

18 evolutionary lines (**35 Pokémon**) as fox spirits of shrine and legend: kitsune mask markings on the face (a
forehead flame and swept cheek stripes), and ears, tails and crests burning with **foxfire** that flickers in the dark
(three lines per look):

* **Inari** (Riolu, Furfrou, Abra): the white shrine fox, snowy fur with vermilion markings and warm orange foxfire
* **kitsunebi** (Gastly, Rotom, Tentacool): dark indigo haunted by **drifting** blue-white foxfire wisps
* **nogitsune** (Scraggy, Okidogi, Varoom): the wild fox, black fur with gold markings and violet flames
* **tenko** (Shaymin, Castform, Flabébé): the celestial fox, pale gold fading to sky blue, dusted with stars
* **shrine** (Sudowoodo, Burmy, Lileep): vermilion lacquer over black, a straw shimenawa rope hung with paper shide
* **autumn** (Petilil, Shroomish, Yanma): russet fur scattered with red and gold maple leaves, ember-red fire
* other forms (Mega Alakazam, Gengar, Lucario incl. Mega Z, Scrafty and Eternal Floette, Gigantamax Gengar, every
  Rotom appliance, Castform's weather forms, Sky Shaymin) wear the look too; Poke Costumes' outfits for Lucario and
  Revavroom keep their own art (that pack allows no derivatives)
* shiny: the foxfire turned round the colour wheel

Abra → Kadabra → Alakazam · Tentacool → Tentacruel · Gastly → Haunter → Gengar · Bonsly → Sudowoodo ·
Yanma → Yanmega · Shroomish → Breloom · Lileep → Cradily · Castform · Burmy → Wormadam / Mothim · Riolu → Lucario ·
Rotom · Shaymin · Petilil → Lilligant · Scraggy → Scrafty · Flabébé → Floette → Florges · Furfrou ·
Varoom → Revavroom · Okidogi

Picked with `generate.py pick --count 18 --seed kitsune-foxfire` from the 73 remaining eligible lines.

![Original vs. kitsune](docs/kitsune_preview.png)

## Collection #24: Super Mario

18 evolutionary lines (**33 Pokémon**) dressed as power-ups and plumbing heroes (original patterns inspired by the
Super Mario games; three lines per look):

* **super mushroom** (Morelull, Chansey, Spinda): a red cap with big white spots over a cream stem
* **fire flower** (Heatmor, Oricorio, Bellsprout): white over red, a fire-flower emblem and **glowing fireballs**
* **super star** (Pachirisu, Ralts, Psyduck): star gold with a star on the chest, **flashing every colour**
* **? block** (Pumpkaboo, Bramblin, Lapras): golden ? blocks with **blinking** ? marks over a brick base
* **plumber** (Kubfu, Meditite, Indeedee): a red shirt, blue overalls with gold buttons and brown boots
* **koopa shell** (Dewpider, Woobat, Darkrai): green shell plates with cream seams over yellow skin
* the eyes keep their own colours; other forms (Mega Victreebel, Gardevoir, Gallade and Medicham, Gigantamax Lapras
  and Urshifu, every Oricorio style, Rapid Strike Urshifu) wear the look too
* shiny: the other power-ups: the green 1-up mushroom, the ice flower, blue underground blocks, green shirt and navy
  overalls, a red shell

Psyduck → Golduck · Bellsprout → Weepinbell → Victreebel · Happiny → Chansey → Blissey · Lapras ·
Ralts → Kirlia → Gardevoir / Gallade · Meditite → Medicham · Spinda · Pachirisu · Darkrai · Woobat → Swoobat ·
Heatmor · Pumpkaboo → Gourgeist · Oricorio · Dewpider → Araquanid · Morelull → Shiinotic · Indeedee ·
Kubfu → Urshifu · Bramblin → Brambleghast

Picked with `generate.py pick --count 18 --seed super-star-power-up` (all never-used lines).

![Original vs. Super Mario](docs/super_mario_preview.png)

## Collection #25: Nimbus

18 evolutionary lines (**28 Pokémon**) made of sky and cloud (three lines per look):

* **cumulus** (Lugia, Wailmer, Surskit): fluffy white clouds billowing over a blue sky
* **storm** (Tornadus, Druddigon, Scyther): a dark thunderhead with slanting rain; lightning **strikes** in the dark
* **sunset** (Fezandipiti, Exeggcute, Remoraid): clouds lit gold, pink and violet, their edges glowing
* **rain** (Wishiwashi, Stunfisk, Arctovish): grey clouds over the top, raindrops **falling** down the body
* **silver lining** (Type: Null, Glastrier, Inkay): dark clouds whose edges shine silver
* **cloud nine** (Meloetta, Tapu Lele, Oshawott): pastel dream clouds with **twinkling** stars
* soft glowing eyes; other forms (Mega Scizor and Malamar, Therian Tornadus, Pirouette Meloetta, School Wishiwashi)
  wear the look too
* shiny: the sky turned round the colour wheel

Exeggcute → Exeggutor · Scyther → Scizor / Kleavor · Remoraid → Octillery · Lugia · Surskit → Masquerain ·
Wailmer → Wailord · Oshawott → Dewott → Samurott · Stunfisk · Druddigon · Tornadus · Meloetta · Inkay → Malamar ·
Wishiwashi · Type: Null → Silvally · Tapu Lele · Arctovish · Glastrier · Fezandipiti

Picked with `generate.py pick --count 18 --seed nimbus-cloud-nine` (all never-used lines).

![Original vs. Nimbus](docs/nimbus_preview.png)

## Collection #26: Pajama

18 evolutionary lines (**30 Pokémon**) ready for bed in soft printed sleepwear, with flannel shading, a button
placket down the chest and ankle cuffs (three lines per look):

* **pinstripes** (Sawk, Arrokuda, Regieleki): classic sky-blue and white
* **polka dots** (Ditto, Alomomola, Roselia): pink with white dots
* **flannel plaid** (Terrakion, Tapu Bulu, Skwovet): red tartan
* **moons and stars** (Houndour, Deino, Spectrier): navy with yellow moons and **glow-in-the-dark** stars
* **footie onesie** (Minccino, Drampa, Orthworm): mint fleece with a cream belly and grippy soles
* **gingham** (Treecko, Froakie, Chien-Pao): sunny yellow check
* the eyes keep their own colours; other forms (Mega Houndoom, Sceptile, Greninja and Drampa, Ash-Greninja) wear the
  pajamas too
* shiny: the fabric's colours turned round the colour wheel

Ditto · Houndour → Houndoom · Treecko → Grovyle → Sceptile · Budew → Roselia → Roserade · Sawk ·
Minccino → Cinccino · Alomomola · Deino → Zweilous → Hydreigon · Terrakion · Froakie → Frogadier → Greninja ·
Drampa · Tapu Bulu · Skwovet → Greedent · Arrokuda → Barraskewda · Regieleki · Spectrier · Orthworm · Chien-Pao

Picked with `generate.py pick --count 18 --seed pajama-sleepover` (all never-used lines).

![Original vs. pajama](docs/pajama_preview.png)

## Collection #27: Pinkan Island

18 evolutionary lines (**36 Pokémon**) turned pink by Pinkan Berries, like the Pokémon of the anime's Pinkan Island
(three lines per pink):

* **Pinkan pink** (Growlithe, Doduo, Zigzagoon): the classic, light and dark kept
* **Pinkan Berries** (Skwovet, Carbink, Cryogonal): pink with clusters of darker berries
* **bubblegum** (Alomomola, Espurr, Spheal): soft pastel with white highlights
* **hot pink** (Scraggy, Honedge, Gastly): vivid magenta-pink
* **flamingo coral** (Skrelp, Tentacool, Drampa): warm coral pink
* **Pinkan jungle** (Petilil, Tapu Koko, Venipede): pink with a jungle-leaf print
* tiny pink sparkles **twinkle**; the eyes keep their own colours; other forms (Mega Gengar, Scolipede, Scrafty,
  Meowstic, Dragalge and Drampa, Gigantamax Gengar, Blade Forme Aegislash) are pink too
* shiny: lavender-pink instead of rose

Growlithe → Arcanine · Tentacool → Tentacruel · Doduo → Dodrio · Gastly → Haunter → Gengar ·
Zigzagoon → Linoone → Obstagoon · Spheal → Sealeo → Walrein · Venipede → Whirlipede → Scolipede ·
Petilil → Lilligant · Scraggy → Scrafty · Alomomola · Cryogonal · Espurr → Meowstic · Honedge → Doublade → Aegislash ·
Skrelp → Dragalge · Carbink · Drampa · Tapu Koko · Skwovet → Greedent

Picked with `generate.py pick --count 18 --seed pinkan-island-berry` (Cryogonal the last never-used line, the rest
lines already in one other collection).

![Original vs. Pinkan](docs/pinkan_preview.png)

## Collection #28: Prismatic

18 evolutionary lines (**37 Pokémon**) that split light into every colour (three lines per look):

* **holo foil** (Rattata, Bidoof, Pikipek): silver foil with rainbow sheen bands
* **spectrum** (Ekans, Poliwag, Basculin): the full spectrum from red feet to a violet top
* **crystal facets** (Sableye, Sandshrew, Crabrawler): facets each a different hue, bright white edges
* **opal** (Shuppet, Mimikyu, Lillipup): milky opal with flashes of play-of-colour
* **oil slick** (Nymble, Carnivine, Arctozolt): dark graphite with a swirling thin-film sheen
* **prism light** (Sudowoodo, Chespin, Mudbray): white glass crossed by beams of refracted light
* the colours **shift round the wheel** in the dark; rainbow eyes; other forms (Mega Sableye, Banette, Chesnaught and
  Crabominable, Extra Megas' Mega Raticate, Busted Mimikyu) wear the look too
* shiny: black opal, a darker body that makes the colours blaze

Rattata → Raticate · Ekans → Arbok · Sandshrew → Sandslash · Poliwag → Poliwhirl → Poliwrath / Politoed ·
Bonsly → Sudowoodo · Sableye · Shuppet → Banette · Bidoof → Bibarel · Carnivine · Lillipup → Herdier → Stoutland ·
Basculin → Basculegion · Chespin → Quilladin → Chesnaught · Pikipek → Trumbeak → Toucannon ·
Crabrawler → Crabominable · Mudbray → Mudsdale · Mimikyu · Arctozolt · Nymble → Lokix

Picked with `generate.py pick --count 18 --seed prismatic-spectrum` (lines already in one other collection).

![Original vs. prismatic](docs/prismatic_preview.png)

## Collection #29: Sakura

18 evolutionary lines (**44 Pokémon**) in cherry-blossom season (three lines per look):

* **blossom** (Flabébé, Swirlix, Marill): blush pink scattered with white-pink five-petalled blossoms
* **hanami** (Oddish, Shuckle, Stonjourner): pale cream with cherry branches in bloom
* **yozakura** (Gimmighoul, Kecleon, Tynamo): night sakura on deep navy, **glowing** blossoms and paper lanterns
* **kimono** (Rookidee, Cramorant, Bouffalant): pink silk printed with sakura, a red obi with a gold cord
* **petal storm** (Caterpie, Wurmple, Trapinch): blush pink with petals **drifting** across
* **spring** (Nacli, Bergmite, Magnemite): fresh green dotted with blossom
* the eyes keep their own colours; other forms (Mega Eelektross, Eternal Floette and its mega, Gigantamax Butterfree
  and Corviknight, Cramorant's Gulping and Gorging forms) bloom too
* shiny: white-and-gold plum blossom

Caterpie → Metapod → Butterfree · Oddish → Gloom → Vileplume / Bellossom · Magnemite → Magneton → Magnezone ·
Azurill → Marill → Azumarill · Shuckle · Wurmple → Silcoon → Beautifly / Cascoon → Dustox · Trapinch → Vibrava → Flygon ·
Kecleon · Tynamo → Eelektrik → Eelektross · Bouffalant · Flabébé → Floette → Florges · Swirlix → Slurpuff ·
Bergmite → Avalugg · Rookidee → Corvisquire → Corviknight · Cramorant · Stonjourner · Nacli → Naclstack → Garganacl ·
Gimmighoul → Gholdengo

![Original vs. sakura](docs/sakura_preview.png)

## Collection #30: Shadow

18 evolutionary lines (**34 Pokémon**) whose hearts have been closed, wreathed in a dark aura (after the shadow Pokémon of
Colosseum and XD; three lines per look):

* **shadow aura** (Misdreavus, Spiritomb, Unown): violet-black with a purple aura **flickering** off every edge
* **hyper mode** (Houndour, Totodile, Druddigon): crimson-black with a raging red aura and burning red eyes
* **eclipse** (Zorua, Diancie, Rowlet): near black, rimmed with thin violet light
* **smoke** (Lickitung, Dunsparce, Eiscue): smoky grey-black with dark wisps rising
* **ember** (Cyclizar, Hitmonlee, Yamper): charred dark with smouldering crimson cracks
* **cipher** (Spoink, Karrablast, Bramblin): dark violet broken up by glitching scanlines
* other forms (Mega Houndoom, Feraligatr and Diancie) are shadows too
* shiny: the aura's colour turned round the colour wheel

Tyrogue → Hitmonlee / Hitmonchan / Hitmontop · Lickitung → Lickilicky · Totodile → Croconaw → Feraligatr ·
Misdreavus → Mismagius · Unown · Dunsparce → Dudunsparce · Houndour → Houndoom · Spoink → Grumpig · Spiritomb ·
Zorua → Zoroark · Karrablast → Escavalier · Druddigon · Diancie · Rowlet → Dartrix → Decidueye · Yamper → Boltund ·
Eiscue · Bramblin → Brambleghast · Cyclizar

![Original vs. shadow](docs/shadow_preview.png)

## Collection #31: Slayer

18 evolutionary lines (**37 Pokémon**) as demon slayers: a patterned haori over a dark navy uniform with a white belt,
and a breathing style that glows in the dark (inspired by the Demon Slayer anime; the patterns are traditional
Japanese motifs; three lines per look):

* **checkered** (Kubfu, Spinda, Fidough): green-and-black ichimatsu checks, fire **flickering** at the hem
* **water** (Buizel, Bruxish, Quaxly): blue-and-white seigaiha wave scales; the waves **roll**
* **flame** (Seedot, Maractus, Spearow): a white haori with flames licking up from the hem
* **thunder** (Dreepy, Staryu, Poochyena): yellow with white uroko triangle scales; lightning **crackles**
* **insect** (Lileep, Bellsprout, Natu): a butterfly-wing haori with black veins and glowing spots
* **mist** (Trubbish, Terapagos, Smoliv): mist-white fading to cyan with mist **drifting** over it
* the eyes keep their own colours; other forms (Mega Starmie and Victreebel, Gigantamax Garbodor and Urshifu, Rapid
  Strike Urshifu, Terastal and Stellar Terapagos) wear the haori too
* shiny: the haori's colours turned round the colour wheel

Spearow → Fearow · Bellsprout → Weepinbell → Victreebel · Staryu → Starmie · Natu → Xatu · Poochyena → Mightyena ·
Seedot → Nuzleaf → Shiftry · Spinda · Lileep → Cradily · Buizel → Floatzel · Maractus · Trubbish → Garbodor · Bruxish ·
Dreepy → Drakloak → Dragapult · Kubfu → Urshifu · Quaxly → Quaxwell → Quaquaval · Fidough → Dachsbun ·
Smoliv → Dolliv → Arboliva · Terapagos

![Original vs. slayer](docs/slayer_preview.png)

## Collection #32: Sunburst

18 evolutionary lines (**26 Pokémon**) blazing with sunlight (three lines per look):

* **sun rays** (Victini, Nosepass, Skarmory): gold and orange rays bursting from the chest
* **sunrise** (Deerling, Mareep, Tatsugiri): rose, orange, gold and pale morning yellow from toe to head
* **solar flare** (Turtonator, Okidogi, Walking Wake): molten gold with a corona of flares **licking** off it
* **sunflower** (Snover, Foongus, Oricorio): petals radiating round a brown seed head on the chest
* **art deco** (Rotom, Seviper, Dracovish): black lacquer with gold sunburst fans and arcs
* **tropical** (Ditto, Nidoran♂, Thundurus): hot tropical orange and yellow with little suns
* the light **shimmers** in the dark; warm glowing eyes; other forms (Mega Skarmory, Ampharos and Abomasnow, every
  Rotom appliance and Oricorio style, Therian Thundurus) shine too
* shiny: a white-gold midnight sun

Nidoran♂ → Nidorino → Nidoking · Ditto · Mareep → Flaaffy → Ampharos · Skarmory · Nosepass → Probopass · Seviper ·
Snover → Abomasnow · Rotom · Victini · Deerling → Sawsbuck · Foongus → Amoonguss · Thundurus · Oricorio · Turtonator ·
Dracovish · Tatsugiri · Walking Wake · Okidogi

![Original vs. sunburst](docs/sunburst_preview.png)

## Collection #33: Toxic Chain

18 evolutionary lines (**29 Pokémon**) bound by poisonous chains and mochi (after Pecharunt's Toxic Chain; three lines
per look):

* **chains** (Darkrai, Duraludon, Dondozo): dark violet bound with glowing magenta chain links that **throb**
* **toxic mochi** (Audino, Chimecho, Castform): glossy lilac mochi with toxic speckles and glowing spots
* **ooze** (Tadbulb, Orthworm, Flamigo): toxic ooze **dripping** down from the top
* **sludge** (Teddiursa, Turtwig, Stunfisk): green-and-purple sludge whose bubbles **pop**
* **venom** (Dratini, Meditite, Emolga): glowing venom veins that **pulse**
* **poison haze** (Meloetta, Volbeat, Poltchageist): lavender wreathed in **swirling** poison gas
* glowing magenta eyes; other forms (Mega Dragonite, Medicham, Audino and Chimecho, Extra Megas' Mega Torterra,
  Gigantamax Duraludon, Bloodmoon Ursaluna, Castform's weather forms, Pirouette Meloetta) are poisoned too
* shiny: the poison turned round the colour wheel

Dratini → Dragonair → Dragonite · Teddiursa → Ursaring → Ursaluna · Meditite → Medicham · Volbeat · Castform ·
Chingling → Chimecho · Turtwig → Grotle → Torterra · Darkrai · Audino · Emolga · Stunfisk · Meloetta ·
Duraludon → Archaludon · Tadbulb → Bellibolt · Orthworm · Flamigo · Dondozo · Poltchageist → Sinistcha

All five picked with `generate.py pick --count 18` (seeds sakura-hanami, shadow-aura-snag, slayer-breathing,
sunburst-solstice, toxic-chain-mochi) from lines already in one other collection.

![Original vs. toxic chain](docs/toxic_chain_preview.png)

## Collection #34: Undertale

18 evolutionary lines (**42 Pokémon**) in the monochrome style of an underground RPG, each carrying a human SOUL
(inspired by Undertale; original art, no game sprites): dithered black, grey and white bodies with a white battle-box
outline, white eyes and a **SOUL heart on the chest that glows and beats** in the dark (three lines per SOUL):

* **determination** (Litten, Cyndaquil, Chansey): red, with save-point sparkles
* **bravery** (Corsola, Applin, Patrat): orange pellets
* **justice** (Sentret, Yanma, Smeargle): little yellow stars
* **kindness** (Lotad, Lechonk, Shellos): green plus-sign heals
* **patience** (Pyukumuku, Shellder, Glastrier): cyan rope bands
* **integrity** (Woobat, Duskull, Blipbug): blue diamonds
* other forms (Gigantamax Orbeetle, Flapple and Appletun) carry their SOULs too
* shiny: the SOUL colours turned round the colour wheel

Shellder → Cloyster · Happiny → Chansey → Blissey · Cyndaquil → Quilava → Typhlosion · Sentret → Furret ·
Yanma → Yanmega · Corsola → Cursola · Smeargle · Lotad → Lombre → Ludicolo · Duskull → Dusclops → Dusknoir ·
Shellos → Gastrodon · Patrat → Watchog · Woobat → Swoobat · Litten → Torracat → Incineroar · Pyukumuku ·
Blipbug → Dottler → Orbeetle · Applin → Flapple / Appletun / Dipplin → Hydrapple · Glastrier · Lechonk → Oinkologne

![Original vs. Undertale](docs/undertale_preview.png)

## Collection #35: Pokémon Unite

18 evolutionary lines (**35 Pokémon**) in team-colour holowear outfits (inspired by Pokémon Unite's holowear; original
designs); the regular look is the **purple team**, the shiny the **orange team** (three lines per outfit):

* **jersey** (Pikachu, Timburr, Blitzle): a team jersey with white bands and dark shorts
* **holowear** (Genesect, Beldum, Bronzor): dark navy with a glowing team-colour hex grid that **sparkles**
* **concert** (Cutiefly, Hatenna, Glimmet): a stage outfit glittering with sequins
* **formal** (Mawile, Snubbull, Komala): a black tuxedo with a white shirt front and a team bow tie
* **festival** (Cherubi, Delibird, Cubone): a team-colour yukata printed with white waves, an obi
* **beach** (Tyrunt, Cufant, Tapu Bulu): a Hawaiian shirt with white and yellow flowers
* the eyes keep their own colours; other forms (every costume Pikachu, Gigantamax Pikachu, Hatterene and Copperajah,
  Mega Raichu X and Y, Mega Mawile, Metagross and Glimmora, Genesect's drives) suit up too

Pichu → Pikachu → Raichu · Cubone → Marowak · Snubbull → Granbull · Delibird · Mawile · Beldum → Metang → Metagross ·
Cherubi → Cherrim · Bronzor → Bronzong · Blitzle → Zebstrika · Timburr → Gurdurr → Conkeldurr · Genesect ·
Tyrunt → Tyrantrum · Cutiefly → Ribombee · Komala · Tapu Bulu · Hatenna → Hattrem → Hatterene · Cufant → Copperajah ·
Glimmet → Glimmora

![Original vs. Unite](docs/unite_preview.png)

## Collection #36: Zelda

18 evolutionary lines (**37 Pokémon**) of the kingdom of Hyrule (inspired by The Legend of Zelda; original patterns;
three lines per look):

* **hero's tunic** (Falinks, Fomantis, Morpeko): a green tunic and brown belt with a golden triangle emblem that glows
* **ancient tech** (Kabuto, Omanyte, Solrock): slate stone carved with glowing cyan circuits that **pulse**
* **Zora** (Squirtle, Seel, Qwilfish): sleek blue scales with a silver-white belly
* **Goron** (Phanpy, Hippopotas, Wiglett): rocky brown hide with dark cracks and a warm belly
* **Gerudo** (Gothita, Larvesta, Drifloon): desert crimson with gold bands and gleaming turquoise gems
* **Korok** (Hoppip, Tarountula, Snorunt): wood bark with a crown of leaves
* the eyes keep their own colours; other forms (Mega Blastoise, Glalie, Froslass and Falinks, Gigantamax Blastoise)
  join Hyrule too
* shiny: twilight, the colours turned round the colour wheel

Squirtle → Wartortle → Blastoise · Seel → Dewgong · Omanyte → Omastar · Kabuto → Kabutops ·
Hoppip → Skiploom → Jumpluff · Qwilfish → Overqwil · Phanpy → Donphan · Solrock · Snorunt → Glalie / Froslass ·
Drifloon → Drifblim · Hippopotas → Hippowdon · Gothita → Gothorita → Gothitelle · Larvesta → Volcarona ·
Fomantis → Lurantis · Falinks · Morpeko · Tarountula → Spidops · Wiglett → Wugtrio

![Original vs. Zelda](docs/zelda_preview.png)

## Collection #37: Valentine's Day

18 evolutionary lines (**38 Pokémon**) full of love (three lines per look):

* **hearts** (Luvdisc, Clefairy, Buneary): sweet pink covered in red and white hearts
* **love letter** (Mr. Mime, Yamask, Hoopa): cream writing paper with a red wax heart seal
* **chocolate** (Bunnelby, Roggenrola, Makuhita): milk chocolate with drizzle, sprinkles and a frosted heart
* **cupid** (Snom, Flittle, Gligar): angel white with golden arrows and little pink hearts
* **roses** (Goldeen, Heatmor, Regieleki): swirling deep red rose petals with green leaves
* **candy hearts** (Goomy, Mankey, Anorith): white scattered with pastel candy hearts
* the hearts glow softly and **beat** in the dark; the eyes keep their own colours; other forms (Mega Clefable and
  Lopunny, Extra Megas' Mega Annihilape, Hoopa Unbound) fall in love too
* shiny: the love turned round the colour wheel

Cleffa → Clefairy → Clefable · Mankey → Primeape → Annihilape · Goldeen → Seaking · Mime Jr. → Mr. Mime → Mr. Rime ·
Gligar → Gliscor · Makuhita → Hariyama · Anorith → Armaldo · Buneary → Lopunny · Roggenrola → Boldore → Gigalith ·
Yamask → Cofagrigus / Runerigus · Heatmor · Bunnelby → Diggersby · Goomy → Sliggoo → Goodra · Hoopa · Luvdisc ·
Snom → Frosmoth · Regieleki · Flittle → Espathra

![Original vs. Valentine's Day](docs/valentine_preview.png)

## Collection #38: St. Patrick's Day

18 evolutionary lines (**36 Pokémon**) with the luck of the Irish (three lines per look):

* **shamrock** (Shaymin, Jigglypuff, Popplio): emerald green scattered with shamrocks, lucky sparkles **twinkling**
* **leprechaun** (Impidimp, Croagunk, Marshadow): a green coat, black belt and gold buckle, a gold hat band
* **pot of gold** (Heatran, Pawniard, Darumaka): heaped gold coins over a black iron pot; the gold **glints**
* **rainbow** (Lugia, Azelf, Shinx): rainbow bands from the feet up over white clouds
* **Celtic** (Stantler, Terrakion, Tirtouga): deep green worked with gold knotwork
* **tartan** (Sawk, Tepig, Jangmo-o): an Irish green tartan with white and orange stripes
* the eyes keep their own colours; other forms (Galarian Darumaka and Darmanitan incl. Zen Mode, Mega Emboar, Extra
  Megas' Mega Luxray, Gigantamax Grimmsnarl, Sky Shaymin) are lucky too
* shiny: the green turned to gold

Igglybuff → Jigglypuff → Wigglytuff · Stantler → Wyrdeer · Lugia · Marshadow · Shinx → Luxio → Luxray ·
Croagunk → Toxicroak · Azelf · Heatran · Shaymin · Tepig → Pignite → Emboar · Sawk · Darumaka → Darmanitan ·
Tirtouga → Carracosta · Pawniard → Bisharp → Kingambit · Terrakion · Popplio → Brionne → Primarina ·
Jangmo-o → Hakamo-o → Kommo-o · Impidimp → Morgrem → Grimmsnarl

All five picked with `generate.py pick --count 18` (seeds undertale-determination, unite-holowear, zelda-triforce,
valentine-hearts, st-patrick-shamrock; Luvdisc swapped from St. Patrick's Day into Valentine's Day for Marshadow) from
lines already in other collections.

![Original vs. St. Patrick's Day](docs/st_patrick_preview.png)

## Collection #39: April Fools' Day

18 evolutionary lines (**34 Pokémon**) playing pranks (three lines per prank):

* **jester** (Tapu Lele, Plusle, Capsakid): a red-and-yellow harlequin motley
* **clown** (Vanillite, Tandemaus, Carvanha): clown white with big polka dots and a red nose
* **googly eyes** (Geodude, Rhyhorn, Cryogonal): covered in googly eyes whose pupils **roll around**
* **wrong colours** (Paras, Aerodactyl, Cobalion): every colour swapped round the colour wheel
* **didn't load** (Archen, Varoom, Yungoos): pixelated into chunky blocks of few colours
* **confetti** (Stunky, Finneon, Sizzlipede): showered with confetti and streamers that **twinkle**
* other forms (Mega Aerodactyl, Sharpedo and Scovillain, Gigantamax Centiskorch) join the prank too
* shiny: the prank colours turned round the colour wheel

Paras → Parasect · Geodude → Graveler → Golem · Rhyhorn → Rhydon → Rhyperior · Aerodactyl · Plusle ·
Carvanha → Sharpedo · Stunky → Skuntank · Finneon → Lumineon · Archen → Archeops · Vanillite → Vanillish → Vanilluxe ·
Cryogonal · Cobalion · Yungoos → Gumshoos · Tapu Lele · Sizzlipede → Centiskorch · Tandemaus → Maushold ·
Capsakid → Scovillain · Varoom → Revavroom

![Original vs. April Fools](docs/april_fools_preview.png)

## Collection #40: Star Wars

18 evolutionary lines (**34 Pokémon**) from a galaxy far, far away (inspired by Star Wars; original patterns; three
lines per look):

* **Jedi** (Chimchar, Mudkip, Pansage): a cream tunic and belt under a brown robe, a blue blade that **hums**
* **Sith** (Munkidori, Inkay, Spinarak): a black robe with a red blade and red glowing eyes
* **trooper** (Miltank, Wobbuffet, Spritzee): white armour plates with black seams
* **beskar** (Palkia, Tornadus, Greavard): polished silver armour plates, a dark visor and a leather belt
* **astromech** (Toxel, Grimer, Ledyba): a white droid shell with blue panels and **blinking** lights
* **rebel pilot** (Bulbasaur, Noibat, Comfey): an orange flight suit with a white harness and a striped helmet top
* other forms (Mega Venusaur, Swampert and Malamar, Extra Megas' Mega Infernape, Gigantamax Venusaur and Toxtricity,
  Origin Palkia, Therian Tornadus) join up too
* shiny: the other side: a green blade, a purple blade, black shadow armour, gold beskar, red panels, a green suit

Bulbasaur → Ivysaur → Venusaur · Grimer → Muk · Ledyba → Ledian · Spinarak → Ariados · Wynaut → Wobbuffet · Miltank ·
Mudkip → Marshtomp → Swampert · Chimchar → Monferno → Infernape · Palkia · Pansage → Simisage · Tornadus ·
Spritzee → Aromatisse · Inkay → Malamar · Noibat → Noivern · Comfey · Toxel → Toxtricity · Greavard → Houndstone ·
Munkidori

![Original vs. Star Wars](docs/star_wars_preview.png)

## Collection #41: LGBTQIA+ Pride

18 evolutionary lines (**38 Pokémon**) wearing pride flags, each flag's stripes running across the **whole body** from
head to toe (by the height of every texel on the model, like collection #10, Trans Pride), the original's light and
shade kept inside each stripe and the eyes their own colours (three lines per flag):

* **rainbow** (Milcery, Ralts, Eternatus): red, orange, yellow, green, blue, violet
* **bisexual** (Fletchling, Rufflet, Pidove): magenta, lavender, royal blue
* **pansexual** (Indeedee, Ducklett, Binacle): pink, yellow, cyan
* **lesbian** (Zarude, Veluza, Sandile): dark orange, orange, white, pink, dark rose
* **asexual** (Koffing, Rolycoly, Arctovish): black, grey, white, purple
* **nonbinary** (Swinub, Cubchoo, Farfetch'd): yellow, white, purple, black
* other forms (Mega Gardevoir, Gallade and Barbaracle, Gigantamax Alcremie and Coalossal, Eternamax Eternatus) fly
  the flags too
* shiny: pastel glitter over the stripes, plus sparkles that **twinkle** in the dark

Farfetch'd → Sirfetch'd · Koffing → Weezing · Swinub → Piloswine → Mamoswine · Ralts → Kirlia → Gardevoir / Gallade ·
Pidove → Tranquill → Unfezant · Sandile → Krokorok → Krookodile · Ducklett → Swanna · Cubchoo → Beartic ·
Rufflet → Braviary · Fletchling → Fletchinder → Talonflame · Binacle → Barbaracle · Rolycoly → Carkol → Coalossal ·
Milcery → Alcremie · Indeedee · Arctovish · Eternatus · Zarude · Veluza

All three picked with `generate.py pick --count 18` (seeds april-fools-prank, star-wars-galaxy, lgbtqia-pride-flags)
from lines already in other collections.

![Original vs. Pride](docs/pride_preview.png)

### How to get one

Give a supported Pokémon a **Copper Ingot** as its cosmetic item. With commands: `/pokegive durant steampunk`,
`/pokegive tepig steampunk shiny`. Pack makers can extend the item tag `#cobbleeffort:steampunk_cosmetics`.

## New Pokémon (CobbleEffort's own)

Original Pokémon from the user's designs (idea and look), with names, Pokédex entries, stats and moves made up for
them. Each one has a hand-built box model in Cobblemon's style, a shiny, animations (idle, walking, battle stance,
sleep, cry, moves, fainting), wild spawns, drops and a CobbleEffort page in the Pokédex. They use National Pokédex
numbers from #3001, which nothing else in the supported mod stack uses. In commands, use the namespaced id:
`/pokegive cobbleeffort:cavitot`.

**The dentistry line** (Cavitot, Amalgum, Orthodread): shinies have minty enamel (fresh toothpaste) and gold metal:
gold fillings, caps and braces.

**The coal butterfly line** (Coalarva, Cinderoon, Gatterfly) is CobbleEffort's **starter**: Coalarva has its own
"CobbleEffort" page on Cobblemon's starter screen (with Mumpillar, the water starter), after the regions. (Cobblemon shows only data-pack starter pages
once any exist, so CobbleEffort ships Cobblemon's own region pages too, exactly as in its default config: every usual
starter stays available. If your server turns on `useConfigStarters`, the CobbleEffort page is simply added to your
config's list.) Cinderoon's cocoon is a see-through ash layer with the Coalarva visible inside; their abdomens, the
cocoon's embers and bands, and Gatterfly's wings, cracks and gun barrels glow in the dark. Shinies burn with blue fire.

Gatterfly learns its own move when it evolves, **Machine Gun Stinger**: Bug, physical, 25 power, 95% accuracy, 15 PP,
hits 2-5 times (always 5 with its hidden ability Skill Link), each hit with a 20% chance to burn. It is a bullet move
(Bulletproof blocks it). Its Gatling drums spin when it attacks.

**The mantis line** (Prayling, Mawntis, Mantasma) is blind: none of them has eyes. Their own ability, **Blindsight**,
makes every move they use hit, whatever its accuracy and whatever evasion boosts the target has, and even targets
that are flying, underground or underwater (like No Guard, but only for its own moves). Prayling and Mawntis are
Grass/Bug; Mawntis evolves into the Grass/Ghost Mantasma at level 40 **at night**, and it learns Poltergeist as it
does. Mantasma's maw, ghost blades, leg rings and abdomen stripes glow in the dark. Shinies are orchid mantises: petal
pink and white, glowing violet.

**The mummy line** (Mumpillar, Sarcoon, Pharantis) is CobbleEffort's **water starter** (Water/Bug), on the
CobbleEffort starter page next to Coalarva: a bandaged mummy caterpillar, a cocoon shaped like a pharaoh's
sarcophagus, and a nimble mantis pharaoh. Their own ability, **Pharaoh's Curse**: once per battle, a hit that would
knock the Pokémon out doesn't. It rises again at half its HP (healed up to half if it was lower) and its Attack and Sp.
Atk rise by two stages. Their eyes glow. Shinies are turquoise and rose gold.

**Route one**: the everyday Pokémon you meet first, all common in plains, grasslands, forests and by rivers, with low
levels and early evolutions:
- **Pipider → Blanketula** (Bug/Grass, level 14): a super tiny spider wearing a seed as a shell, then a fuzzy spider
  clutching a big leaf like a safety blanket.
- **Shivnymph → Sheathalis → Cutlassfly** (Bug/Steel, levels 7 and 10): a baby dragonfly with a kitchen knife for a
  tail, a knife-block cocoon, and a huge dragonfly with knife-blade wings (Sharpness boosts its slicing moves).
- **Cardling → Rubraptor** (Fairy/Flying, level 22): a cute round cardinal, then a red-winged hawk (hidden ability
  Pixilate).
- **Squeakling → Elastigoose** (Water/Flying, level 25): a stout rubber ducky floating on rivers and ponds, then a
  long-necked rubber goose honking with its bill wide open.
- **Raddent → Rattlebunch** (Grass/Normal, level 20): a rat whose body is a radish, then a rat king of four radish rats
  with their leafy tops knotted together in twine.

**Fossils** (revived at Cobblemon's Fossil Analyzer and Restoration Tank, like any fossil):
- **Petroleodd → Petroleossil** (Rock, then Rock/Dragon; design by @aalacer398, used with permission): a pile of
  ancient tar brought back to life with old Pokémon bones inside, evolving at **level 45 while holding a King's Rock**
  into a massive mound of tar with a tyrant's fossil skull rising out of it (the King's Rock is used up). Since 0.69.0
  its fossil is a **Bucket of Tar** (needs **CobbleEffort: Kanto** 0.6.0+, which adds tar): a slow, sticky black fluid
  that pools in **tar lakes** on the surface of badlands, deserts, savannas and swamps and underground, and in **tar
  pits** deep underground (around y -30). Scoop it up with an empty bucket and put the bucket in the Fossil Analyzer
  (the bucket goes in with it). Old Ancient Tar items still revive Petroleodd but are no longer found.
- **Mycolith → Taxitower** (Rock/Poison, level 38; the Prototaxites idea came from Gemini): a petrified fungal
  stump that grows into an 8-metre spire venting golden spores. Its fossil, the **Spire Fossil**, comes from
  **petrified spire stumps** in forests and swamps: brush the suspicious gravel round them. Its own ability
  **Paleomycelium** gives its Grass-type moves the same-type bonus and makes it immune to Leech Seed and to powder and
  spore moves; its own move **Devonian Drift** (Poison, status, 15 PP) covers the foe's side in ancient spores for five
  turns, hurting every grounded opponent that isn't Poison or Steel type by 1/8 of its HP each turn and lowering its
  Speed.

The Spire, Minnow and Telson Fossils are in the CobbleEffort creative tab; the Bucket of Tar is in Kanto's.

**Jerbolt → Mesmerboa** (Electric/Psychic; design by NyonTox, used with permission): CobbleEffort's Pikachu-like
mice, after desert hopping mice (jerboas). They float, and their excessively long tails curl into a full ring round
them, banded yellow and violet (the violet glows) with a lightning-bolt tip; the ring turns round and round, slowly at
rest and faster on the move or in battle. Jerbolt has hypnotic spiral eyes. Use a **Thunder Stone** on Jerbolt to
evolve it (it learns Psychic Noise). Uncommon in deserts, badlands and savannas at night; Mesmerboa is rare in deserts
at night. Shinies are lilac with a cyan ring.

**Sharkindle → Forgnash → Magmalodon** (Steel/Fire, levels 40 and 60): CobbleEffort's **pseudo-legendary** (600 base
stats, slow growth). A red and black land shark on four legs with glowing orange fins; then a two-legged land shark with
huge red claws, more fins and flames exploding from its back; then a huge, beefy land shark with a fanged mouth that
glows inside, flames round its arms and legs, and smoke pouring off its head and hanging down its back like dreads.
Rough Skin or Flash Fire, hidden Tough Claws. Very rare in volcanic biomes, badlands and underground near lava.
Shinies are steel-silver and cobalt with blue flames.

**Jormbuoy → Jorminous** (Water → Water/Ghost; from the **Zorneo × Norden region** fakemon series, used with the
creators' permission): Jörmungandr crossed with a Viking raid ship. Jormbuoy is a little sea serpent that bobs like a
buoy under a longship's wooden hull, shields along its sides; use a **Dusk Stone** on it at **level 45 or higher** and
it becomes Jorminous, a huge coiled serpent with a head carved like a dragon prow, oar fins fraying into ghostly foam,
shields along its coils, mast-like spikes and a tail trailing glowing sea mist. Both swim and breathe underwater.
Jormbuoy floats on oceans (uncommon, more in cold seas); Jorminous rises on deep oceans at night (very rare).
Shinies are sea-green with pale birch planks.

**Type: Error** (shown as Normal; genderless, sub-legendary rarity): like Type: Null but bipedal and more evil, built
for heavy attacks and speed (130 Attack, 114 Speed; low defences). Its own ability **System Error** gives it the
**Error type** in battle: every move hits it for neutral damage except Normal-type moves, which are super effective, and
its own Normal-type moves hit everything for neutral damage (ghosts included) and are super effective on Normal types.
Cobblemon has no way to add a new type, so its summary shows Normal while the ability does the rest. A spiked brown
mask with one glaring eye, a white mane, a silver pincer claw and a huge blue fin club. Learns Extreme Speed and Close
Combat. Extremely rare in the Deep Dark. Shiny: violet with a gold mask and a magenta club.

**Tanhyll** (Normal/Fighting): a hunched, shaggy anteater standing on two legs, with a long curved snout, a hooked pink
tongue, big white claws and a bushy tail. Its own ability **Insectivore** makes all of its attacks extremely super
effective (4×) on Bug-type Pokémon, whatever their other type, and no type immunity protects a Bug type from them
(Shedinja's Wonder Guard and Levitate included). Hidden ability Scrappy. Learns Crush Claw, Hammer Arm and Close Combat.
Uncommon in savannas and jungles, rare in forests and badlands. Shiny: rusty brown and tan.

**Tikimp → Tikilla** (Normal/Fighting, level 32): kickboxing apes with skull and tiki looks. Tikimp is a little black
monkey with spiky hair, a white skull face with a golden grin, bone stripes and huge white mitts and feet; Tikilla is a
big ape with a white shaggy mane and enormous white fists carved like tiki masks. Iron Fist or Reckless, hidden
Scrappy; kicks galore (Double Kick, Jump Kick, Mega Kick, Trop Kick, and High Jump Kick when it evolves). Uncommon in
jungles, bamboo jungles, beaches and tropical islands; Tikilla is rare. Shiny: bone-white with black markings and jade.

**Mousense → Sensarat** (Normal, level 22): rodents whose eyes never open; they feel their way with long whiskers.
Mousense is a chubby cream mouse sitting up with big round dark ears, a buck tooth and pink paws and tail; Sensarat is
a round, shaggy brown ball of a rat with a cream face, yellow-lined ears and very long feeler whiskers. Frisk or
Anticipation, hidden Hustle; sensing moves (Foresight, Detect, Mind Reader, and Sucker Punch when it evolves) plus Hyper
Fang, Crunch and Super Fang. Mousense is common in plains, grasslands, forests and hills; Sensarat is uncommon in plains
and forests. Shiny: pale blue with a dark eye mask (Mousense); navy with a white fringe and whiskers (Sensarat).

**Gigantler** (Normal): a huge, long-legged moose with a stern glare, a zigzag stripe down each flank, cream legs and
three massive crown-like antlers: a broad palm spreading out to each side and a tall crown rising from the middle.
Intimidate or Sap Sipper, hidden Sheer Force; Horn Leech, Head Charge, Megahorn and High Horsepower. Rare in taigas and
snowy forests, rarer in swamps and tundra. Shiny: a pale "ghost" moose with golden antlers.

**Assoulsect** (Bug/Ghost): thousands of fallen Bug Pokémon bound into one hive mind by a zombie-ant fungus
(Ophiocordyceps): a violet fog-cloud of souls on two thin black legs, with the heads of the fallen sunk in it (a red
horned beetle face, a cricket head with long antennae, a gold ninja mask, a green rock-scaled head), their blades,
horns, lances and a wing bristling out, cordyceps stalks with glowing spore tips sprouting all over and wisps of souls
drifting off. Its own ability **Hive Mind**: a Bug-type foe's moves never harm it; the hive seizes them, and the attack
strikes the foe's own side instead (the attacker, or its partner in a double battle), while its status moves just
fail. Hidden ability Effect Spore. Very rare at night in dark forests, jungles, swamps and mushroom fields, and in lush
caves and the deep dark. Shiny: the fungus has won (mossy green fog, dark teal armour, silver, red-glowing spores).

**Capybrute** (Ground/Fighting): a huge, hunched rodent after capybaras and marmots, with a great arched back like a
boulder and two pale-orange slash markings along it, a small low head with a tan muzzle, a scowling orange brow and
big buck teeth, thick tan forelegs with dark claws, short dark hind legs and spiky fur at the rump and tail. Guts or
Thick Fat, hidden Unaware (it couldn't care less about your stat boosts); Super Fang, Drain Punch, High Horsepower,
Close Combat and Earthquake, and it learns Yawn. Uncommon by rivers, in swamps and savannas, and in hills, mountains
and highlands. Shiny: a silver marmot with icy blue markings.

**Writhing Rot** (Bug/Dragon), the ancient paradox of Sudowoodo: a hollow, rotting log on four gnarled root legs, with
Sudowoodo's orange zigzags, pink wounds and a pink ringed hollow at the front, out of which a long white segmented grub
of a neck writhes up to a skull-like head with glowing yellow eyes and curved orange mandibles; four white feelers curl
back from the log and a segmented tail trails behind. Protosynthesis; genderless, labelled paradox. Glare, Coil,
Lunge, Dragon Claw, Sucker Punch, Wood Hammer, First Impression, Outrage and Head Smash. Very rare in old-growth
forests and taigas, dark forests and jungles. Shiny: a pale birch log with mint and lime and a creamy yellow grub.

**Wrapiglet → Croissoar** (Normal → Normal/Flying, level 26), pigs in a blanket taken literally: Wrapiglet is a round
pink piglet wrapped snugly in a golden crescent roll of dough, its head and trotters poking out of the top; Croissoar is
a plump dough-coloured pig gliding under a great arched paraglider of layered croissant dough, steering with its pale,
red-tied ears. Thick Fat or Gluttony, hidden Cheek Pouch; Rollout, Stockpile, Body Slam and Yawn, then Gust (on
evolving), Air Slash, Tailwind, Brave Bird and Hurricane. Wrapiglet is common in plains and grasslands and uncommon in
villages; Croissoar is uncommon in hills, plains and highlands. Shiny: pain au chocolat, with a pale cream pig.

**Minnolith → Placofin** (Rock/Water fossils, level 38), ancient armoured fish inspired by minnows and guppies.
Minnolith is a round pale-blue fry with a white face, big dark eyes, brown ear-like fins and a fan of tail fins;
Placofin is a long bullet-headed fish in armour plates with brown dorsal spikes, a fan of lobed tail fins and little
legs it walks along riverbeds on. Swift Swim or Shell Armor, hidden Rattled; Aqua Jet, Ancient Power, Aqua Tail and
Iron Defense, then Head Smash (on evolving), Liquidation, Stone Edge and Wave Crash. Revived from a **Minnow Fossil**,
found by brushing the suspicious gravel of fossil beds on the bottoms of rivers and swamps (a patch of gravel, clay and
sand under the water, marked by bone blocks; since 0.69.0 each bed has eight suspicious gravel and the fossil is the
likeliest find). Shiny: goldfish orange with deep red fins.

**Scorpaddle → Pterygant** (Bug/Water fossils, level 40), ancient sea scorpions (eurypterids). Scorpaddle is a round
yellow sea scorpion with a stepped magenta stripe down its ringed shell, big dark eyes, brown swimming paddles and a
pink telson spike; Pterygant is a giant one with a spiked head shield, overlapping plates marked magenta, great brown
paddles banded pink and a long segmented tail ending in the telson. Swift Swim or Battle Armor, hidden Tough Claws;
Fury Cutter, Aqua Jet, Razor Shell, X-Scissor and Swords Dance, then Crabhammer (on evolving), Leech Life, Liquidation,
First Impression and Wave Crash. Revived from a **Telson Fossil**, found by brushing the suspicious gravel of fossil
beds on the sea floor. Shiny: an aqua shell with orange markings.

**Obubby → Mumossum** (Normal → Normal/Fairy, level 30; always female), a baby opossum and the mother she grows up to
be. Obubby has a big round white head, huge dark ears, a pink snout and blush, and hugs its long pink tail; Mumossum,
smiling under a black frilly collar with pink hearts on her belly, carries six little Obubbies (one on her head, one on
each shoulder, two on her back and one in the curl of her tail). Her own move **Joey Slingshot** (Normal, physical,
15 power, hits six times) slings her babies at the target one after another. Pickup or Cute Charm (Obubby), Cute Charm
or Healer (Mumossum), hidden Friend Guard; Baby-Doll Eyes, Covet, Charm and Wish, then Life Dew, Dazzling Gleam,
Soft-Boiled and Moonblast. Common (Obubby) and uncommon (Mumossum) in forests and plains at night. Shiny: dusky purple
ears and a lilac tail.

**Aetherim** (Normal, and any type), a tiny golem of energy: a crest of three curved cream plates over a round head with
big blue eyes and a glowing pearl, a small body ending in a spike, and two big floating stone fists. Give it a tuft of
hair in its **cosmetic slot** and it becomes that type (its form changes, in and out of battle): a wool in the type's
colour (Fire red, Water blue, Grass lime, Electric yellow, Ice light blue, Fighting orange, Poison purple, Ground brown,
Psychic magenta, Bug green, Rock grey, Ghost white, Dragon cyan, Dark black, Steel light grey, Fairy pink) or a feather
for Flying. Named **Tufts** (e.g. Fire Tuft) are crafted from that item plus something of the type (shapeless: red wool
+ blaze powder, blue wool + kelp, lime wool + wheat seeds, yellow wool + glowstone dust, light blue wool + snowball,
orange wool + leather, purple wool + spider eye, brown wool + dirt, two feathers, magenta wool + amethyst shard, green
wool + string, grey wool + flint, white wool + phantom membrane, cyan wool + chorus fruit, black wool + ink sac, light grey
wool + iron ingot, pink wool + pink petals). Its pearls and eyes glow in the type's colour. Adaptability, hidden Levitate;
Swift, Tri Attack, Calm Mind, Hyper Voice and Revelation Dance, which takes its type. Genderless; rare in hills,
mountains and highlands. Shiny: a pale gold crest and bronze fists.

**Incl → Incwell → Calligrimm** (Water/Steel → Dark/Steel, levels 30 and 50), living ink. Incl is a small blob of
ink with glowing yellow eyes and a calligraphy pen nib for a face; Incwell rises out of a glass inkwell with a big nib for
a head and two long dripping arms; Calligrimm is a gargantuan ink kaiju (about seven blocks tall) crowned by a huge nib
and horns of glowing ink-fire, with claws of pen nibs on its two massive arms, ink tentacles spreading over the ground and
a gaping maw of broken-glass fangs in its chest. Liquid Ooze or Sticky Hold, hidden Clear Body; Octazooka, Mirror Shot,
Night Slash and Iron Head, then Dark Pulse, Knock Off, Flash Cannon, Foul Play and Nasty Plot, and Crunch, Throat Chop,
Steel Beam and Hammer Arm. Incl is rare at night in villages and in deep-dark and dripstone caves. Shiny: royal-blue ink
and gold nibs.

**Ignitemare** (Dark/Fire), after the art by **@wescos_region**: the CobbleEffort Mudbray (see the regional forms below)
evolves at level 30 into an almost wendigo-like steed of shadow and fire. Its white ribs and spine show through a gaunt
dark navy body as bone plates and spikes; its head is a long bare horse skull with glowing red eyes in hollow sockets and
short branching black-tipped horns, and it snorts fire. A ragged dark mane with a side-swept forelock (a red streak in
it), long thin legs cased in white bone armour split by glowing red cracks, huge white hooked claw-hooves and a spiky
tail with red marks. Moody or Flame Body, hidden Intimidate; Snarl, Fire Fang, Night Slash, Will-O-Wisp, Lash Out,
Flamethrower, Burning Jealousy, Foul Play, Flare Blitz and Overheat. Evolution only. Shiny: charcoal with blue fire.

**Regideity** (Normal, legendary), after the art by **@trainer_matz**: Regigigas evolved, and titanic: about 23 blocks
tall, each leg about as long as a huge Onix. Two immense black-banded white legs stride out from a glowing green orb
under flared gold cuffs; a banded neck climbs to a dotted white dome of a head set in the foot of a great upright gold
ring with two tall horns, dark spikes on its inner edge and Regigigas's six coloured gems. Two concentric halos of light
keep turning round it (one inside the ring, one behind), and six arms radiate from the ring like the spokes of a wheel,
each ending in a huge gold cup with three white fingers. Use a **Nether Star** on a Regigigas to evolve it (it learns
Meteor Mash). Pressure, hidden Sheer Force; Regigigas's moves plus Comet Punch, Meteor Mash, Headlong Rush and Judgment.
Shiny: rose gold, blue halos and a blue orb.

**Pinlet → Pinnant → Pennacrest** (Normal/Flying, levels 16 and 36), birds inspired by pin-tailed birds such as the
pin-tailed whydah, after the bird family art the user shared. They live only at **pinbird nests**, a new structure: a
rough rocky crag in plains, meadows, savannas and windswept hills, with a spiral of ledges up its side and a great hay
nest overhanging the top, a chest of berries, feathers and eggs in the middle. Pinlet is a round chick with a red cap,
a white face, big grey eyes with star glints and little raised wings; Pinnant is a red-brown bird with a white bib, a
swept-back red crest, half-open brown wings and two long black-and-grey streamers trailing like pennants; Pennacrest
is the nest's guardian, with a long white neck striped red, a broad red crest like the brim of a hat, a spiky white
chest ruff with black chevrons and four long streamers tipped red. Keen Eye or Big Pecks, hidden Cheek Pouch; Pluck,
Wing Attack, Agility, Aerial Ace, Roost, Air Slash, then Brave Bird, Double-Edge, Tailwind and Hurricane. Pinlet is
common at the nests, Pinnant uncommon and Pennacrest rare. Shiny: slate blue with gold-banded streamers.

**Lesbeon** (Fairy/Fighting), a new Eevee evolution after the Lesbeon meme art the user shared: a pink, slender
Eeveelution with a fierce red-eyed glare, a rainbow mohawk swept over one eye with a dark shaved undercut, tall pointed
ears, two pink Venus-symbol earrings (together the lesbian double Venus) and a short spiky-tipped tail. Female only.
**Put two female Eevee in your party and both get the chance to evolve into Lesbeon** (Cobblemon offers it with the
Evolve button within a second; the second can still evolve after the first, with the Lesbeon in the party). Friend Guard, hidden Competitive; Double Kick on
evolving, Draining Kiss, Low Sweep, Dazzling Gleam, Brick Break, Bulk Up, Play Rough, Close Combat and Moonblast. Shiny: a
lilac coat with a mohawk in the colours of the lesbian pride flag.

**Ibuprofeon** (Poison/Normal), a new Eevee evolution after the art by **psychedelic-lemur**: an Eeveelution that
pulled through, with a white coat patched with tan bandages, a blue-grey cone of shame, one red eye and a round eye
patch, dark red ear insides and a tail like a blister pack of pills. **An Eevee that ends a battle on exactly 1 HP gets
the chance to evolve into it** (a battle callback marks it; accept with the Evolve button). Sturdy, hidden Regenerator;
Life Dew on evolving, Poison Fang, Endure, Venoshock, Recover, Toxic, Sludge Bomb, Heal Bell and Pain Split; a bulky
110 / 65 / 110 / 60 / 120 / 60. Shiny: a cream coat, a mint cone, pale blue bandages and orange-coated pills.

**Tyrucrab → Crabgron → Primaclaw** (Bug/Rock → Bug/Steel → Bug/Ground, levels 32 and 50), imitator crabs after the art
by **@dude.dude.art** (Tyrucrab and Crabgron are the art's names; Primaclaw is ours): little crabs whose claws imitate
the heads of dangerous Pokémon, and the claws really are those heads, borrowed from the models themselves: Tyrucrab, a
brown crab with an angry face, holds up **Tyrunt's head** (from Cobblemon's Tyrunt); Crabgron, a charcoal crab with
glowing blue eyes, holds up **Aggron's head** (from Cobblemon's Aggron) beside a big white pincer; and in Primaclaw the
claws are nine tenths of it, a tiny spiky crab on long white legs holding up **Groudon's head** and **Kyogre** (from
Mega Showdown's Groudon and Kyogre). Shinies borrow the real shiny heads (blue Tyrunt, gold Groudon, purple Kyogre).
Strong Jaw or Shell Armor, hidden Intimidate; Primaclaw's own ability **Primal Mimicry** gives its Water-type moves the
same-type bonus too. Bite, Crunch, X-Scissor and Rock Slide, then Metal Claw, Iron Head and Heavy Slam, then
Crabhammer, Earthquake, Headlong Rush, Wave Crash and Precipice Blades. Tyrucrab is uncommon on beaches, stony shores,
mangrove swamps and in badlands, Crabgron rare there.

**Larvorub → Ovarupa → Dracarabo** (Bug → Bug/Dragon, levels 20 and 42), dragon beetles after the art by
**@artworks218_** (Ozera region; the art's names, used with the creator's permission). Larvorub is a plump lavender-white
grub with a cream-banded back, yellow side spots, round brown cheeks, huge green eyes with four-leaf clover pupils and
two yellow-tipped horns; Ovarupa is a round orange pupa with pale infinity marks and lavender spots, its head peeking
out of a jagged collar under a great barbed horn; Dracarabo is a beetle whose horn has grown into an orange **dragon's
skull** with jagged jaws and a tusk, over a small brown face with a yellow beak, a yellow abdomen licked by orange flames
and six spiky legs with yellow claws. Swarm or Shed Skin, hidden Strong Jaw; Bug Bite, Dragon Breath and Bite, then
Harden, Iron Defense, Dragon Tail and X-Scissor, then Crunch, Dragon Rush (on evolving), Megahorn, Dragon Dance and
Outrage. Larvorub is common in jungles and savannas, Ovarupa uncommon there, Dracarabo rare in jungles. Shiny: teal
with a navy head and pink eyes.

**Whippersnap → Karkuttle** (Bug, level 30), whip crabs from the **Zorneo** region, after the commission art by
**@RedmondJake** (the art's names). Whippersnap is a low, flat crab with a smooth teal shell over a tan face, sleepy
heavy-lidded yellow eyes, two little white fangs, very long whip antennae, thin tan legs and short teal arms with hooked
claws; Karkuttle stands high on very long legs, its teal shell striped with dark chevrons, a tan hood over its sleepy
eyes, orange-tipped fangs, and huge spiked teal arms ending in hooked orange-tipped claws. Long Reach or Keen Eye,
hidden Sniper; Fury Cutter, Bug Bite, Quick Attack, Feint, Skitter Smack, Night Slash and X-Scissor, then Lunge (on
evolving), Leech Life, First Impression, Throat Chop, Swords Dance and Megahorn. Whippersnap is uncommon in swamps,
jungles and on beaches, Karkuttle rare there. Shiny: violet with slate legs and red eyes.

**The A. Fakemon starters**, after the art of the **A. Fakemon** fanpage (the art's names): three new starter lines on
their own **A. Fakemon** page of the starter screen (after CobbleEffort's page), evolving at levels 16 and 36. Each
first stage is also very rarely found in the wild.
- **Wigwoof → Wolfevel → Lycanmoon** (Grass → Grass → Grass/Fighting; Overgrow, hidden Scrappy): a light green wolf pup
  with a blond wig of hair over its eyes; a scrappy two-legged werewolf with a wild orange mane, spiky fur cuffs and a
  red-tipped tail; and a towering brown werewolf brawler in a leafy loincloth, with spiky yellow shoulder pads, red
  fists, a flame-like tail and a vine lasso. Leafage, Bite, Razor Leaf, Howl, Leaf Blade and Bulk Up, then Drain Punch,
  Power Whip, Close Combat and Wood Hammer. Shiny: a moonlit night wolf (slate blue, silver hair).
- **Sounflame → Operbat → Nosfiretu** (Fire/Flying; Blaze, hidden Infiltrator): a little red bat with huge ears, a
  yellow beaky mask and wings of flame; an opera bat in a golden mask and ruffled collar with a tattered yellow cloak
  and a flame-tipped tail; and a gaunt vampire bat with crossed arms, a horned golden mask and a great purple cape of
  wings. Ember, Gust, Flame Charge, Air Slash, Leech Life, Flamethrower and Nasty Plot, then Bitter Blade, Hurricane,
  Heat Wave and Overheat. Shiny: blue flames and a crimson cape.
- **Fangfosh → Fishugly → Creepish** (Water → Water/Ground → Water/Dark; Torrent, hidden Protean): a little grimacing
  fish on frog legs; a gangly fin-legged walker with a fanged fish head; and a creepy lagoon fish-man with raised claws
  and a great black frill. Water Gun, Bite, Mud-Slap, Aqua Jet, Mud Shot, Crunch and Liquidation, then Throat Chop,
  Knock Off, Wave Crash and Sucker Punch. Shiny: violet and lilac.

**The second A. Fakemon trio**, also after the A. Fakemon fanpage's art (@a.fakemon; names and types from its art), on
their own **A. Fakemon II** page of the starter screen; levels 16 and 36, first stages very rare in the wild too.
- **Whissant → Arpsant → Violinisant** (Grass → Grass/Psychic; Overgrow, hidden Punk Rock): a round green chick
  whistling through its wing; a slender harpist bird with a lyre of a twig strung with orange leaves; and a tall
  violinist bird with a white crest playing its long beak with a twig bow. Sing, Magical Leaf, Disarming Voice,
  Confusion, Psybeam, Hyper Voice and Calm Mind, then Psychic Noise, Leaf Storm, Psychic, Boomburst and Perish Song.
  Shiny: rose pink.
- **Flachiko → Blaxer → Cerbego** (Fire → Fire → Fire/Ghost; Blaze, hidden Strong Jaw): a grumpy red-and-white pup
  with a flame tail; a bounding boxer dog in a lilac spiked collar; and a hellhound with a mane of flames and two
  phantom heads of purple ghost-fire. Ember, Bite, Flame Wheel, Fire Fang, Crunch, Fire Punch and Bulk Up, then
  Infernal Parade, Shadow Claw, Flare Blitz, Phantom Force and Overheat. Shiny: charcoal with green ghost-fire.
- **Brenkey → Splakey → Slackey** (Water → Water → Water/Fighting; Torrent, hidden Iron Fist): a squat monkey with a
  bamboo straw and a spiral tail; a lean dripping monkey posing in a headband; and a huge lazy ape lounging in a swim
  ring. Water Gun, Fury Swipes, Bubble Beam, Mach Punch, Aqua Jet, Brick Break and Bulk Up, then Slack Off,
  Liquidation, Drain Punch, Wave Crash and Close Combat. Shiny: teal-green and gold.

**Phanturn** (Ghost/Electric), Lanturn's ghostly evolution, after the art the user shared (artist not named; the name
Phanturn is ours): a deep-sea angler gone to the other side, a long blue body hanging like a tattered cloak behind a
golden cross-marked cap, a red eye, a fanged mouth caged by golden bars, spotted head fins, a swept tail fin and golden
threads dangling glowing pearls and a little golden ghost-fish lure. **Use a Reaper Cloth on a Lanturn** to evolve it
(it learns Hex). Volt Absorb or Cursed Body, hidden Illuminate; Spark, Hex, Electro Ball, Night Shade, Shadow Ball,
Discharge, Thunderbolt, Poltergeist and Zap Cannon. Shiny: violet with silver pearls and a green eye.

**Boracle** (Psychic), Grumpig's evolution, after art the user shared (artist not named; the name, boar + oracle, is
ours): a heavy charcoal pig seer bouncing on a coiled spring under stacked white rings, a purple face under a white
pointed hood, a necklace of black pearls and a pink crystal ball in a dripping veil of light. **Level up a Grumpig at 45
or higher while it holds a Twisted Spoon** (the spoon is used up; it learns Future Sight). Forewarn or Thick Fat, hidden
Own Tempo; Psybeam, Zen Headbutt, Power Gem, Psychic, Bounce, Calm Mind, Future Sight, Stored Power, Psyshock and Trick
Room. Shiny: slate blue with a teal face and a cyan crystal ball.

**CobbleEffortian Magnemite and Magneton → Magnalien** (Electric/Psychic), UFO forms after the A. Fakemon fanpage's art
(Magnalien is its name): Magnemite is a little silver flying saucer with one big glowing green eye, an antenna and a
yellow tractor beam; Magneton is three linked saucers in a spinning ring of rainbow light; and at level 45 it evolves
into **Magnalien** (#3093), a great mothership ringed with coloured running lights, a ridged dome with one huge eye, a
rainbow halo, four little saucer pods docked round its rim and a rainbow tractor beam. Levitate or Analytic, hidden
Telepathy; their Steel moves become Psychic ones (Confusion, Psybeam, Psychic, Future Sight). Found at night over
deserts, badlands and plains. Shiny: gold hulls with violet eyes.

**Tearion → Shallorn → Pungallium** (Grass → Grass/Poison, levels 18 and 34), an onion line after the A. Fakemon
fanpage's art (names ours): Tearion is a little white onion with big watery eyes that never stop crying; Shallorn a
gloomy brown shallot with droopy leaves like hair, a drooping root moustache and a budding stalk; Pungallium a green
bulb on thin legs under a great purple allium flower-head so pungent its own eyes stream, its tongue lolling out in
disgust. Stench or Harvest, hidden Aftermath; Fake Tears, Poison Powder, Mega Drain and Acid, then Sludge, Stun Spore,
Giga Drain, Venoshock and Synthesis, then Petal Dance, Sludge Bomb, Petal Blizzard and Sludge Wave. Tearion is common in
plains, grasslands and forests, Shallorn uncommon (also swamps), Pungallium rare in swamps and forests. Shiny: a red
onion line with a golden flower-head.

**The Nicodex** (#3097-3115), the user's 18 designs for the Ashtray Wastes (the cigarette biome of CobbleEffort: Kanto
0.7.0+), one Pokémon for each type, after the history, culture and products of nicotine and tobacco (names, concepts,
signature moves and abilities and Pokédex entries are the user's; models, stats and other moves ours). They spawn
**only in the Ashtray Wastes**, so they need CobbleEffort: Kanto installed:
Nicotiny (Grass, a dewy seedling; *Pest Deterrent*: lowers Bug foes' Attack), Emberbutt (Fire, a smouldering cigarette
butt; *Cherry Flick*: +1 priority, may burn), Bongwater → **Hookahdra** at level 36 (Water/Poison, a glass flask, then
a three-headed glass-and-brass hookah serpent; *Bubble Filter*: clears its side's hazards and its party's status),
Vapulon (Electric/Flying, a pod-vape hummingbird; *Cloud Chaser*: 5 turns of fog, Electric moves x1.3, non-Electric
Pokémon less accurate), Mentholynx (Ice/Dark, a menthol-frosted lynx; *Frostbite Drag*: moves last, goes through
Protect), Chawchamp (Fighting, a chaw-cheeked bullfrog brawler; *Spittoon Slug*: x1.5 on a target holding an item),
Tarragon (Poison/Dragon, a dripping tar wyvern; *Resin Coat*: contact damage halved, the attacker slowed), Ashtraylor
(Ground/Rock, an ashtray-basin tortoise; *Smother*: traps, burns sometimes), Wispuff (Flying/Ghost, second-hand smoke;
*Lingering Scent*: a haze after it faints that hurts non-Ghosts for 3 turns), Hypnodose (Psychic, a nicotine patch with
a turning spiral; *Steady Release*: cures confusion and restores PP on its side), Hornworm (Bug, the tobacco hornworm;
*Toxin Gourmet*: Poison and Grass moves heal it), Meerschaum (Rock/Fairy, a carved pipe-stone gargoyle; *Patina
Polish*: +1 Def/Sp. Def when hit by Fire or Poison), Cigarghast (Ghost/Fire, a cigar phantom, at night; *Smoke Ring*:
traps, -1 Sp. Def), Zynx (Fairy/Ice, a pouch sprite in a mint tin; *Lip Tingle*: +2 Speed/Sp. Atk, -1/-1 a turn later),
Zippolt (Steel/Electric, a flip-top lighter; *Flint Snap*: never misses, 50% burn), Snuffel (Normal, a snuff-dusted
mole; *Sneeze Fit*: forces a switch and clears hazards on both sides), Cartelord (Dark/Grass, a tobacco-bale baron in
a pinstripe suit; *Hooked*: Pokémon that touch it can't switch out next turn) and **Nicodrake** (Dragon/Poison, the
ultra-rare legendary, a serpentine dragon of iridescent smoke and golden ash; *Alkaloid Roar*: a sound move through
substitutes that paralyses or poisons by the target's higher defence). Common: Nicotiny, Emberbutt, Bongwater,
Ashtraylor, Wispuff, Hornworm, Snuffel; uncommon: Vapulon, Mentholynx, Chawchamp, Hypnodose, Zynx, Zippolt; rare:
Hookahdra, Tarragon, Meerschaum, Cigarghast, Cartelord; Nicodrake ultra-rare (level 60-70).

**The Liquor Meadows' Pokémon** (#3116-3135), the user's 18 designs for the Liquor Meadows (CobbleEffort: Kanto
0.8.0's biome of vibrant grass, whisky ponds and giant bottles), one for each type, inspired by brewing, distillation
and the culture of alcohol and spirits (names, concepts, signature moves and abilities and Pokédex entries are the
user's; models, stats and other moves ours, and Bootlegger's entry). They spawn **only in the
Liquor Meadows**, so they need CobbleEffort: Kanto 0.8.0 or later:
Hopsprout (Grass, a cone of hop bracts; *Aromatic Harvest*: it and its allies heal 1/16 each turn in sun or rain),
Flambéer (Fire/Water, a spirit in a snifter crowned with blue flame; *Blue Ignition*: super effective on Water, 30%
burn), Sakekoi (Water, a porcelain koi with a sake cup on its brow, in the ponds; *Warm Infusion*: Fire hits raise its
Sp. Atk, it thaws its party and can't freeze), Joltini (Electric/Fairy, a martini glass of neon liqueur; *Zest Shock*:
+2 Speed, wakes everyone), Ontherox (Ice/Rock, an ice-cube golem; *Slow Melt*: super-effective Fire halved, Fire hits
slow its foes), Brawlerry (Fighting, a barrel-chested bear with foam shoulders; *Barroom Blitz*: 2-5 hits, double
while confused), Absinthia (Poison/Psychic, the green fairy with a slotted spoon, at night; *Green Muse*: confuses,
-1 Sp. Def, +1 own Sp. Atk), Agavolem (Ground/Grass, a terracotta golem with an agave heart; *Roast & Press*: double
after a Fire hit), Corkscrew (Flying/Steel, a winged wine opener; *Pop Off*: high crits, breaks Protect and screens),
Sommelgeist (Psychic/Ghost, a spectral sommelier, at night; *Aged Vintage*: a random stat rises every turn), Meadbee
(Bug/Fairy, a mead bee with an amphora; *Nectar Toast*: it and its allies heal half and gain Attack), Peatling
(Rock/Fire, smouldering bog turf; *Smoky Cask*: Fire/Poison moves x1.3 and 5 turns of smoke in which stats can't be
lowered), Spiritskull (Ghost/Poison, a crystal skull of haunted liquor, at night; *Hangover*: double and clears boosts
after a boosting move), Caskade (Water/Grass, an oak-barrel tortoise under grapevines; *Oak Maturation*: Berries twice
as strong and regrown two turns later), Stillforge (Steel/Fire, a copper pot-still automaton; *Distill*: cures status
and stat drops into +2 Sp. Atk), Stumblepup (Normal, a Saint Bernard pup with a keg; *Liquid
Courage*: immune to Intimidate, +1 Attack on a status or confusion), Bootlegger → **Moonshiner** at 34 at night
(Dark, bandit raccoons with ceramic jugs, at night; *Contraband Swap*: steals the item and leaves a jug that explodes
next turn) and **Bacchudrake** (Dragon/Fairy, the ultra-rare legendary harvest dragon draped in grapes and rosé
ribbons; *Effervescent Roar*: hits all foes, cures its party, 3 turns of fizzing residual damage).

**Evolution lines** (0.80.0, the user's design: names, types, methods, signature abilities and moves, final stats):
six of the Nicodex and Liquor Meadows Pokémon now grow through three stages (8 new species, #3136-3143; Tavern Hound
became Kegguard, #3132). Nicotine (Ashtray Wastes): **Nicotiny → Curedrake** (Grass/Poison, level 22 in the sun: by
day while it isn't raining; *Alkaloid Sap*: contact may poison or confuse; *Golden Leaf Storm*: -1 Speed, 30% bad
poison) **→ Cartelord** (now Grass/Dark, level 38 holding a King's Rock or a Relic Coin, used up; Cobblemon 1.8.4 has
no Amulet Coin); **Emberbutt → Smolderstump** (Fire/Poison, level 20; *Secondhand Haze*: lowers foes' accuracy on
entry; *Ash Choke*: -1 accuracy, double on a burned target) **→ Cigarghast** (now Fire/Ghost, Dusk Stone; *Lingering
Ember*: burned foes lose another 1/16 each turn); **Vapulon → Modwing** (Electric/Flying, level 25; *Twin-Coil
Surge*: two hits and 5 turns of vapour that makes Flying types harder to hit) **→ Subohmega** (Electric/Steel,
Thunder Stone; *Overclocked Coil*: Electric moves x1.5 for 1/10 HP each). Alcohol (Liquor Meadows): **Hopsprout →
Maltwort** (Grass/Fairy, level 18; *Fermentation*: poison and burns heal 1/8 instead; *Yeast Bubble*: traps 4-5
turns while the user heals) **→ Brawlerry** (now Grass/Fighting, level 36 knowing Barroom Blitz; *Frothy Guard*:
contact damage -30%); **Stumblepup → Kegguard** (Normal/Ice, level 24; *Warming Draught*: user and allies cured of
freeze and burns, heal 35%) **→ Avalanche Hound** (Normal/Fighting, level 40 in a snowy area; *Alpine Spirit*: double
Speed in snow, no hail/sand damage, can't freeze); **Copperpot → Alembix** (Steel/Water, level 26; *Condenser*: Fire
moves heal it 1/4; *Condense*: clears weather and terrain, +1 Def/Sp. Def) **→ Stillforge** (level 42 with a
Fire-type in the party; *High Proof*: Fire moves x1.3 and not resisted by Water). The first stages are now first-stage
strength; the finals carry the user's stats.

**Hopple → Rabbrute** (#3144-3145, after the Sundor Region's art, names kept; the user's idea), a solo/horde Pokémon
like Wishiwashi. Hopple (Normal) is a cute grey bunny with huge ears, red eyes, a little fang and a fluffy white
collar, common in plains, grasslands and forests. With **three or more Hopples in the party**, open the interaction
wheel on a Hopple that knows **Call of the Den** (it knows it from level 1) and choose Call of the Den: every Hopple in
the party fuses into that one, which evolves for good into **Rabbrute** (Normal/Fighting, 125/150/110/40/85/90), its
titanic "family" form: a gorilla-like rabbit monster almost **80 blocks tall**, its fur dotted with the red eyes of
the little bunny faces it's made of. The others' held items go back to you. This needs CobbleEffort: Kanto 0.10.0 or
later. In battle, Call of the Den raises the user's Attack and Defense by 1 stage for each other Hopple in its party
(up to 2). Rabbrute isn't found in the wild.

**CobbleEffortian Gastly, Haunter and Gengar** (Ghost/Fire regional forms with their own models, after @tomats_art's
art): Gastly is a red cyclops ball with a horn, yellow spots and fangs in a cloud of glowing flame gas; Haunter a
horned red head with one glaring eye, a long blue ghost tongue for a tail, flame wings and floating clawed hands;
Gengar a squat orange grinning demon with a black bat mask, a third eye, two great horns and a mane of red-and-yellow
flames. Their Poison moves become Fire ones (Flamethrower, Heat Wave, Will-O-Wisp, Flare Blitz...), and they learn
Infernal Parade. Levitate / Flame Body (hidden) for Gastly and Haunter, Cursed Body / Flash Fire (hidden) for
Gengar. Gastly evolves at 25, Haunter when traded (like the originals). Found on hot nights in badlands, deserts and
savannas, and all over the Nether (Gengar ultra-rare there). Shiny: blue with cyan flames.

**CobbleEffortian Slugma and Petroil** (Poison/Fire, after @Kai_FakemonsR's art; Petroil keeps its name): the
CobbleEffortian Slugma is a slug of oily sludge rising from a lime puddle to a wavy, drippy cap, its edges burning with
a glowing oil-slick rainbow (Stench / Flame Body / Liquid Ooze (hidden); it learns Poison moves: Smog, Acid Spray,
Clear Smog, Sludge, Sludge Bomb, Gunk Shot). It lives mostly around tar: common at CobbleEffort: Kanto's tar pits and
tar lakes, and otherwise rare near lava in badlands and in the Nether's basalt deltas. Use a **Garbage Bag** on it (a
rare drop from Garbodor, about 1 in 25) and it evolves into **Petroil** (#3154), a tar-black slug hauling a rusty barrel like a
shell, never without its entourage: a Trubbish rides in the barrel and another trails behind, and wild Petroil lead a
band of Trubbish (wild Trubbish now follow a Petroil as their leader).

**Extra Rotom forms** (1.8.0, the user's request; Invasion Rotom 1.10.0): 33 new appliances for Rotom, each with its own form-change item,
built after art the user shared: the Joseon Region fakemon cards (Drill, Jetski, ATV, Harvester), The_Aussie_Artist's
Pokémon Abyss instruments (String, Beat, Brass, Grand), CaligoMilites' Rotom Boy, a smartwatch Rotom and two sheets
of Rotom doodles (artists not named). Every form has Levitate and the appliance forms' stats, Rotom's learnset and a
form-change move of its own. With **Mega Showdown** installed (it's in the stack), craft a form's item round a
**Cell Battery** (pattern: its theme item above and below, its frame item either side) and use it on your Rotom:
it changes into that form; use it again to change back. Mega Showdown's **Rotom Catalogue** cycles through all of them
too (with CobbleEffort: Distortion 0.15.0), and its Rotom Units still turn any of them into Heat, Wash and the rest.

| Form | Type | Form-change move | Item |
|---|---|---|---|
| Drill Rotom | Electric / Steel | Steel Beam | Drill Engine |
| Jetski Rotom | Electric / Dragon | Draco Meteor | Jet Ski Engine |
| ATV Rotom | Electric / Rock | Power Gem | ATV Engine |
| Harvester Rotom | Electric / Bug | Bug Buzz | Harvester Engine |
| String Rotom | Ghost / Grass | Energy Ball | Phantom Bow |
| Beat Rotom | Ghost / Fighting | Aura Sphere | Phantom Drumsticks |
| Brass Rotom | Ghost / Steel | Flash Cannon | Phantom Mouthpiece |
| Grand Rotom | Ghost / Psychic | Psychic | Phantom Piano Key |
| Rotom Boy | Electric / Ghost | Thunder | Retro Cartridge |
| Watch Rotom | Electric / Psychic | Future Sight | Watch Strap |
| Charger Rotom | Electric | Zap Cannon | Charging Cable |
| TV Rotom | Electric / Dark | Night Daze | Remote Control |
| Vacuum Rotom | Electric / Poison | Sludge Bomb | Vacuum Hose |
| Toaster Rotom | Electric / Fire | Fire Blast | Toaster Coil |
| Breaker Rotom | Electric / Ground | Earth Power | Circuit Fuse |
| Antenna Rotom | Electric / Fairy | Moonblast | Rabbit-Ear Antenna |
| Earbuds Rotom | Electric / Normal | Hyper Voice | Earbud Case |
| RC Car Rotom | Electric / Ground | Earth Power | RC Remote |
| Clippers Rotom | Electric / Steel | Mirror Shot | Clipper Blade |
| Phantom Rotom | Ghost / Dark | Shadow Ball | Frayed Cord |
| Mixer Rotom | Electric / Fighting | Focus Blast | Mixer Whisk |
| Keytar Rotom | Electric / Normal | Boomburst | Keytar Strap |
| Disc Rotom | Electric / Ice | Ice Beam | Compact Disc |
| Jet Rotom | Electric / Flying | Hurricane | Jet Turbine |
| Spider Rotom | Electric / Bug | Pollen Puff | Spider-Bot Core |
| Lighter Rotom | Electric / Fire | Flamethrower | Lighter Flint |
| Shredder Rotom | Electric / Dark | Dark Pulse | Shredder Blade |
| Lamp Rotom | Electric / Fairy | Dazzling Gleam | Light Bulb |
| Clock Rotom | Electric / Dragon | Roar of Time | Clock Hand |
| E-Reader Rotom | Electric / Psychic | Psyshock | E-Ink Screen |
| Curler Rotom | Electric / Fairy | Draining Kiss | Curling Wand |
| Tonic Rotom | Electric / Poison | Venoshock | Tonic Cap |
| Invasion Rotom | Electric / Psychic | Psycho Boost | Tripod Beacon |

![The extra Rotom forms](docs/rotom_forms.png)

**The paradox Regis** (1.9.0, the user's request): six future paradox Pokémon of the Regi golems, #3179-3184. Iron
Freeze (Ice/Electric, Regice), Iron Sentry (Steel/Electric, Registeel), Iron Tower (Rock/Electric, Regirock) and Iron
Duality (Dragon/Electric, Regieleki and Regidrago in one) follow **@Alex_LR04**'s art and keep its names; Iron Titan
(Normal/Fighting, Regigigas) follows pixel art the user shared; Iron Dynamo (Electric/Ground) is a paradox Regieleki
after another picture the user shared, named by us. All have Quark Drive, are legendary paradoxes (genderless, catch
rate 3) and appear very rarely, each where it fits: Iron Freeze in frozen biomes, Iron Tower in badlands and on peaks,
Iron Sentry inside trial chambers, Iron Duality anywhere outdoors in a thunderstorm, Iron Dynamo in dripstone caves and
Iron Titan in ancient cities. Their stats, moves (the Regis' own plus Electric ones; Iron Duality and Iron Dynamo learn
Thunder Cage, Iron Duality Dragon Energy, Iron Titan Crush Grip) and Pokédex entries are ours.

![The paradox Regis](docs/paradox_regis.png)

**The Gen 1 paradox legends** (1.10.0, the user's request): an ancient and a future paradox for each of Articuno,
Zapdos, Moltres, Mew and Mewtwo, #3185-3194. Ancient (Protosynthesis): **Frigid Crest** (Ice/Fairy), a feathered raptor
Articuno with a looping violet plume; **Shock Spine** (Electric/Fighting), a four-legged spinosaur Zapdos with a black
sail; **Molten Frill** (Fire/Dark), a frilled dinosaur Moltres (these three keep the art's names); **Genesis One**
(Psychic/Normal), a Mew curled in a ring of rainbow DNA, after **@amalryart**'s art (Brasto region); and **Feral Mind**
(Psychic/Rock), a wild-maned Mewtwo with crystal fists (our name). Future (Quark Drive): **Iron Aurora** (Ice/Psychic),
**Iron Tempest** (Electric/Steel) and **Iron Pyre** (Fire/Electric), robot birds with starry wings (our names);
**Iron Sequencer** (Steel/Psychic), a seated robot Mew with a gene-sequencer gun, after **@professorkauri**'s art; and
**Iron Blast** (Psychic/Dark), an armoured Mewtwo, after **Elesteva076**'s art (names kept). The birds and Mewtwos are
legendary paradoxes, the Mews mythical ones (genderless, catch rate 3). Each turns up very rarely where it fits: Frigid
Crest in snowy forests, Shock Spine in savannas and badlands in the rain, Molten Frill in volcanic biomes and the
Nether's basalt deltas, Iron Aurora at night on frozen peaks, Iron Tempest on mountains in thunderstorms, Iron Pyre in
the Nether, Genesis One in lush caves, Iron Sequencer in strongholds, Iron Blast in End cities and Feral Mind deep
underground. Their types (where the art gave none), stats, moves and Pokédex entries are ours.

![The Gen 1 paradox legends](docs/paradox_gen1.png)

**The Gen 2 paradox legends** (1.11.0, the user's request): #3195-3202. Raikou, Entei and Suicune already have
Cobblemon's ancient paradoxes (Raging Bolt, Gouging Fire, Walking Wake), so they get future ones: **Iron Thunder**
(Electric/Steel), a robot Raikou with five missile pods spitting lightning; **Iron Caldera** (Fire/Ground), a robot Entei
with a mane of fire, smoke and laser beams; and **Iron Current** (Water/Fairy), a glassy robot Suicune with tendrils of
starry pink light (art the user shared, our names). Lugia gets **Proto Lugia** (ancient, Water/Dragon), a spiny dark
Lugia after **@indigo_region**'s art, and **Iron Storm** (future, Electric/Psychic), a white-armoured Lugia after
**@CaligoMilites**' art. Ho-Oh gets **Shimmer Wing** (ancient, Fire/Fairy), a scarlet dinosaur-bird with a golden brush
tail, and **Iron Radiance** (future, Fire/Psychic), a robot Ho-Oh with glowing wings; Celebi gets **Tangled Time**
(ancient, Grass/Dragon), with mismatched eyes and wings (all three after **@goldmills_**'s art). Names from the art are
kept. The beasts, Lugias and Ho-Ohs are legendary paradoxes, Tangled Time a mythical one (genderless, catch rate 3),
all very rare: Iron Thunder on plains and savannas in thunderstorms, Iron Caldera at night in volcanic biomes, deserts
and badlands, Iron Current at night by rivers and lakes, Proto Lugia at night over deep oceans, Iron Storm over oceans
in thunderstorms, Shimmer Wing by day in cherry groves and flower forests, Iron Radiance by day on peaks, and Tangled
Time in mangrove swamps and dark forests. Types where the art gave none, stats, moves and Pokédex entries are ours.

![The Gen 2 paradox legends](docs/paradox_gen2.png)

**The Gen 3 paradox legends** (1.12.0, the user's request): #3203-3210 (the Regis already have theirs, #3179-3184).
The Eon duo get **Iron Eon** (future, Steel/Psychic), a jet of a Latios, and **Eternal Wings** (ancient, Fairy/Psychic),
a feathered Latias, after **Glowing_Shark**'s art. Kyogre gets **Pristine Aqua** (ancient, Water/Rock), clawed and
red-marked, after **sub_arashii**'s art (@MadZygardeCore), and **Iron Deluge** (future, Water/Electric), a navy robot
with pink circuits, a bubble belly and a mechanical neck (signed art, artist not named; our name). Groudon gets
**Smoldering Crust** (ancient, Ground/Dragon), crawling and spiked with heat pouring from its back (our name), and
**Iron Magma** (future, Steel/Fire), veined with glowing magma, after **Cupnoodlez**'s art. Rayquaza gets **Ancient
Rogue** (ancient, Fire/Dragon), a sage serpent with plumes of fire (sub_arashii), and **Iron Ascent** (future,
Dragon/Steel), a white robot serpent coiled in a ring, after **@pokefeast**'s art. Names from the art are kept; all are
legendary paradoxes (genderless, catch rate 3), very rare: Iron Eon by day on mountains, Eternal Wings at night on
tropical islands and meadows, Pristine Aqua in deep oceans in the rain, Iron Deluge at night in warm oceans, Smoldering
Crust by day in dry badlands and deserts, Iron Magma in the Nether, Ancient Rogue high on peaks (above y 140) and Iron
Ascent on the End's outer islands. Types where the art gave none, stats, moves and Pokédex entries are ours (Iron
Eon's and Eternal Wings' follow their art's entries).

![The Gen 3 paradox legends](docs/paradox_gen3.png)

**The Gen 4 paradox legends** (1.13.0, the user's request): #3211-3231 (Regigigas already has Iron Titan; no art for
Phione yet). The lake trio get ancient forms after **@Alex_LR04**'s art: **Scaled Acuity** (Dragon/Psychic), an Uxie in
a coiled shell of golden scales; **Sparkling Verity** (Fairy/Psychic), a Mesprit with long drooping ears; **Sunken
Valor** (Ghost/Psychic), an Azelf with a long curling hood. Dialga gets **Proto-Dialga** (ancient, Rock/Dragon), living
blue crystal with crystal-blade wings, and **Iron Epoch** (future, Steel/Electric), rose and white before a great
clock dial crackling with lightning. Palkia gets **Proto-Palkia** (ancient, Water/Psychic), rose crystal with jagged
crystal wings, and **Iron Expanse** (future, Water/Steel), white and violet under a floating starry halo. Giratina gets
**Exiled Shade** (ancient, Ghost/Rock), a six-legged stone beast under a mound of living shadow, after
**@ArtWithAlfred**'s art, and **Iron Renegade** (future, Ghost/Steel), a violet robot before a burst of pink energy.
Heatran gets **Burning Verdure** (ancient, Fire/Grass), its legs charred tree stumps under moss and bare branches,
after **sub_arashii**'s art (@MadZygardeCore), and **Iron Forge** (future, Fire/Dark), a magma-cracked crimson robot.
Cresselia gets **Crescent Dream** (ancient, Psychic/Fairy), a pterosaur with crescent wings (@Alex_LR04), and **Iron
Crescent** (future, Psychic/Steel), a swan-necked robot in three orbit rings. The mythicals: Manaphy gets **Gleaming
Tide** (ancient, Water/Rock), with stained-glass fins and heart-tipped antennae, and **Iron Abyss** (future,
Fairy/Water), glassy cyan jelly, after **@pokefeast**'s art; Darkrai gets **Gnashing Night** (ancient, Dark/Dragon), a
gaping shadow beast (@ArtWithAlfred), and **Iron Nightmare** (future, Dark/Electric), a black robot wreathed in
lightning; Shaymin gets **Bristle Horn** (ancient, Rock), a horned hedgehog whose **Sky Forme** (Rock/Flying, its own
model) comes from **Pink Petals** in its cosmetic slot (sub_arashii), and **Iron Grace** (future, Grass/Fairy), a
Shaymin sealed in a glass dome, after **elite.4**'s art; Arceus gets **Hallowed Wings** (ancient, Normal/Flying), a
feathered Arceus, and **Iron Deity** (future, Normal/Steel), a robot before a golden halo. Names from the art are kept
(Proto-Dialga and Proto-Palkia too); the rest are ours. All are paradoxes (genderless, catch rate 3; the four mythicals'
forms are labelled mythical), very rare in places that suit them: the lake trio by frozen rivers, rivers and swamps;
Proto-Dialga and Proto-Palkia on peaks at dawn and dusk; Iron Epoch, Iron Expanse and Iron Deity in the End; Exiled
Shade in the deep dark; Iron Renegade and Iron Forge in the Nether; Burning Verdure in wooded badlands; Crescent Dream
and Iron Crescent in groves and on snowy peaks at night; Gleaming Tide and Iron Abyss at sea by day; Gnashing Night and
Iron Nightmare in dark forests; Bristle Horn in hills and meadows; Iron Grace in flower forests; Hallowed Wings high on
peaks at noon. Types where the art gave none, stats, moves and Pokédex entries are ours.

![The Gen 4 paradox legends](docs/paradox_gen4.png)

**The Gen 5 paradox legends** (1.14.0, the user's request): #3232-3248. Victini gets **Lagging Luck** (ancient,
Psychic/Poison), a sulky, lopsided Victini (its art's rude gesture is a smug point here), and **Iron Triumph** (future,
Fire/Steel), a white robot on blade legs of flame, after **@poketrainervb**'s art. Tornadus gets **Galloping Gale**
(ancient, Flying/Ghost), a horse of storm cloud; Thundurus gets **Typhortra** (ancient, Dragon/Poison), a charcoal
dragon under a purple thundercloud, after **@artworks218_**'s art; Landorus gets **Soaring Bounty** (ancient,
Flying/Dragon), a winged Landorus. Reshiram gets **Eternal Overheating** (ancient, Fire/Flying), feathered with burning
wings, after **@amalryart**'s art (Brasto region), and **Iron Engine** (future, Fire/Fairy), white armour with a turbine
tail, after **@Je_Fakemon_San**'s; Zekrom gets **Unstoppable Storm** (ancient, Electric/Flying), four storm wings banded
in cyan (@amalryart), and **Iron Boom** (future, Electric/Dark), a hulking robot with drum turbines, after the "Unovan
paradoxes" art. Kyurem gets three: **Whole Kyurem** (ancient, Ice/Dragon), the original dragon under jagged ice, with
its art's own stats and ability **Sheer Frost** (its moves ignore abilities; contact either way may freeze), **False
Deity** (ancient, Ice/Dark), shaggy and crowned with ice blades, and **Iron Utopia** (future, Ice/Psychic), a sleek robot
with pink crystals, both after **@goldmills_**'s commissions. Keldeo gets **Iron Resolve** (future, Water/Steel), a
little robot pony with a sword-horn and feathered helm. Meloetta gets **Stone Refrain** (ancient, Rock/Fighting), a
spear-waving stone-age singer with a koi tail, and **Iron Idol** (future, Steel/Fairy), a robot pop idol, after **Void
Arkana**'s art. Genesect gets **Hewing Horn** (ancient, Bug/Rock), a living beetle **revived from the Axe Fossil** (found,
rarely, round petrified spire stumps), and **Iron Pilot** (future, Steel/Electric), a little robot under a flying wing,
after **@gooompy**'s art; its **Drives** are its cosmetic slot: a Blaze Rod, Prismarine Shard or Blue Ice make it
Steel/Fire, Steel/Water or Steel/Ice with red, blue or icy engine glow. Names from the art are kept; the rest are ours.
All are paradoxes (genderless, catch rate 3; Victini's, Keldeo's, Meloetta's and Genesect's are labelled mythical), very
rare in places that suit them (storms for the Forces of Nature and Zekroms, deserts and volcanoes for the Reshirams,
glaciers, snowy taigas and tundras for the Kyurems, the Nether for Iron Triumph, lush caves for Stone Refrain...).
Types where the art gave none, stats, moves and Pokédex entries are ours.

![The Gen 5 paradox legends](docs/paradox_gen5.png)

**The pure Galar fossils** (the art the user shared, names kept): Dracozolt, Arctozolt, Dracovish and Arctovish are two
fossils stitched together; CobbleEffort: Distortion 0.13.0's **DNA Analyzer** and **DNA Purifier**, placed beside its
DNA machine, pull them apart. Put a mixed fossil in the tank, pick one of its halves at the Purifier, and a minute later
it comes out as that pure Pokémon (same level, nature, IVs and moves): **Dracomizer** (#3155, Dragon: a heavy plated
dragon), **Velozolt** (#3156, Electric: a yellow raptor with an electric crest and a lightning-bolt tail), **Arctosaur**
(#3157, Ice/Water: a shark-headed plesiosaur with icy shell plates) and **Dunclovish** (#3158, Water/Steel: an
armoured placoderm fish). They are found nowhere else.

**The Shadow and Crystal types** (CobbleEffort: Distortion 0.14.0): every Pokémon has a **Shadow** counterpart (Pokémon
XD's: dark violet with a dark aura, Shadow moves that hit every non-Shadow Pokémon super effectively) and a **Crystal**
counterpart (like the Crystal Onix: a see-through glass body that refracts special attacks). A counterpart keeps its
first type and takes the new one as its second. Use a **Shadow Heart** or a **Prism Crystal** on your Pokémon, or meet
them rarely in the wild (Shadow at night, Crystal deep underground); the DNA Purifier turns them back.

**Chawp, Kiq and the Gi forms** (after @magikdex's Cornera region art; Chawp and Kiq keep their names): **Chawp**
(#3146, Fighting), a scrappy little fighter with a huge round head, a brow plate, a cheek bandage and barrel shorts, is
the new pre-evolution of Sawk and Throh. Like Tyrogue it branches at level 20: into **Sawk** when its Attack is higher,
**Throh** when its Defence is, and **Kiq** (#3147, Fighting, the kickboxer: quilted segments, big shoulder pads, an
X-shaped mask) when they're equal, completing the Sawk/Throh/Kiq trinity. Each of the three has a **Gi form**, a
special evolution unlocked by a rare item, the **Master's Gi** (crafted from six White Wool, a Gold Ingot, a Cobblemon
Black Belt and a Diamond, or found in the chests of **dojos**, small training halls in plains, meadows, cherry groves,
taigas, savannas, hills, bamboo jungles and snowy plains). Use it on the Pokémon to unlock the Evolve button:
- **Sawk's Gi** (Fighting/Electric): a great mane of jagged electric spikes, lightning-bolt belt tails; learns
  **Thunder Chop** (Electric, 90, high critical-hit ratio, 20% paralysis). Sturdy / Motor Drive / Mold Breaker.
- **Throh's Gi** (Fighting/Fire): a blazing mane and fire at its hips and shoulders; learns **Inferno Toss** (Fire, 80,
  forces a switch like Circle Throw, 30% burn). Guts / Flash Fire / Mold Breaker.
- **Kiq's Gi** (Fighting/Ice): frost fur, icicles, a black star mask and icy belt streamers; learns **Frost Roundhouse**
  (Ice, 85, high critical-hit ratio, 10% freeze). Limber / Slush Rush / Mold Breaker.
Chawp is uncommon in hills, mountains and plains and common around dojos; Kiq is rare in hills and mountains.

**Sunflare** (Grass/Fire), Sunflora's evolution, after art the user shared (artist not named; the name, sunflower +
solar flare, is ours): a great sunflower whose petals have caught fire, a dark seed-head face with closed happy eyes in
a ring of seeds, a hooked green stem and ember-tipped leaves. **Use a Fire Stone on a Sunflora** (it learns Heat Wave).
Solar Power or Chlorophyll, hidden Drought; Ember, Mega Drain, Flame Charge, Razor Leaf, Sunny Day, Giga Drain,
Flamethrower, Petal Dance, Synthesis, Heat Wave, Solar Beam, Leaf Storm and Overheat. Shiny: blue flames round a pale
ring on a lime stem.

<!-- newmons:start -->
| # | Pokémon | Types | Abilities | HP / Atk / Def / SpA / SpD / Spe | Height / Weight | How to get it | Pokédex |
|---|---|---|---|---|---|---|---|
| 3001 | **Cavitot** | Dark | Strong Jaw / Stench / Stakeout (hidden) | 50 / 65 / 60 / 30 / 45 / 50 | 2'4" (0.7 m) / 18.5 kg | Wild: common near sugar cane (sugar rots teeth) and in Dripstone Caves, uncommon underground and in villages at night. Evolves into Amalgum at level 24. | It started out as a baby tooth that was never brushed. The cavity in its crown aches all the time, which is why it always looks so grumpy. It can't resist sweets, even though they make the ache worse. |
| 3002 | **Amalgum** | Dark / Steel | Strong Jaw / Sturdy / Stakeout (hidden) | 65 / 85 / 95 / 40 / 60 / 55 | 3'7" (1.1 m) / 72.4 kg | Evolve Cavitot at level 24. Wild: uncommon in Dripstone Caves, rare in the Deep Dark. | Three Cavitot that had their cavities filled and fused into one. The metal in their fillings makes it tough to crack, but all three of its faces still frown. It gnaws on iron ore to keep its caps shiny. |
| 3003 | **Orthodread** | Dark / Steel | Strong Jaw / Iron Barbs / Stakeout (hidden) | 85 / 120 / 120 / 50 / 80 / 70 | 5'11" (1.8 m) / 205 kg | Evolve Amalgum at level 42. Wild: very rare in the Deep Dark and Dripstone Caves. | Eight teeth held together by braces it can never take off. It scuttles through dark caves on its steel legs and its bite can crunch through iron. The braces put it in a foul mood, and it takes that out on anyone it meets. |
| 3004 | **Coalarva** | Fire / Bug | Blaze / Skill Link (hidden) | 45 / 55 / 50 / 49 / 50 / 60 | 1'4" (0.4 m) / 12 kg | The CobbleEffort starter: pick it at the starter screen (its own CobbleEffort page, after Cobblemon's regions). Wild: very rare underground next to coal ore. Evolves into Cinderoon at level 16. | It lives in caves deep underground where coal seams run thick, and it eats nothing but coal. A special organ in its abdomen turns the minerals it swallows into heat, which is why its tail end always glows. |
| 3005 | **Cinderoon** | Fire / Bug | Blaze / Skill Link (hidden) | 60 / 45 / 95 / 60 / 85 / 60 | 3'3" (1 m) / 38.5 kg | Evolve Coalarva at level 16. | Once it has eaten enough coal, it wraps its soft body in a cocoon of cinders. The ash is thin enough to see the Coalarva curled up inside, and it can burn some of it away to hurl a blast of fire at anything that disturbs it. |
| 3006 | **Gatterfly** | Fire / Bug | Blaze / Skill Link (hidden) | 78 / 115 / 80 / 104 / 75 / 82 | 5'7" (1.7 m) / 125 kg | Evolve Cinderoon at level 36. Learns its own move, Machine Gun Stinger, when it evolves. | Its arms have become guns that spray stingers so fast and so hot they glow, and its wings are made of fire. Besides fighting with them, it melts stone with its flames to build its nest. |
| 3007 | **Prayling** | Grass / Bug | Blindsight (its own: every move it uses hits) / Sniper (hidden) | 45 / 60 / 40 / 35 / 40 / 55 | 1'4" (0.4 m) / 2.2 kg | Wild: common in jungles, uncommon in flower forests, meadows and forests. Evolves into Mawntis at level 22. | It is born without eyes, yet it never misses. It feels the faintest stir of air through its leafy feelers and knows exactly where its prey is, then holds its little forelegs together and waits. |
| 3008 | **Mawntis** | Grass / Bug | Blindsight (its own: every move it uses hits) / Sniper (hidden) | 65 / 95 / 65 / 45 / 60 / 80 | 3'7" (1.1 m) / 38 kg | Evolve Prayling at level 22. Wild: rare in jungles. | Its head has split into a maw full of fangs, and a second set of legs lets it run down prey in the undergrowth. It still has no eyes, but its scythes find their mark every time. |
| 3009 | **Mantasma** | Grass / Ghost | Blindsight (its own: every move it uses hits) / Sniper (hidden) | 90 / 130 / 90 / 70 / 85 / 75 | 11'6" (3.5 m) / 210 kg | Evolve Mawntis at level 40 or higher at night. Wild: very rare in dark forests and jungles at night. | A Mawntis that hunted on a moonless night and came back as something else. It towers over the trees, its grin glows in the dark, and its ghostly scythes cut through anything without ever missing. Even so, it still clasps its forelegs together the way it did as a Prayling. |
| 3010 | **Mumpillar** | Water / Bug | Pharaoh's Curse (its own: once per battle, survives a knockout at half health with +2 Attack and Sp. Atk) / Torrent (hidden) | 50 / 52 / 48 / 52 / 57 / 50 | 1'4" (0.4 m) / 9.5 kg | A CobbleEffort starter: pick it at the starter screen (the CobbleEffort page, with Coalarva). Wild: very rare in deserts next to water (an oasis). Evolves into Sarcoon at level 16. | It wraps itself in strips of silk soaked in river water and never takes them off. Old tales say anyone who unwraps one is cursed, and that it cannot be finished off: struck down, it rises again angrier than before. |
| 3011 | **Sarcoon** | Water / Bug | Pharaoh's Curse (its own: once per battle, survives a knockout at half health with +2 Attack and Sp. Atk) / Torrent (hidden) | 65 / 55 / 100 / 55 / 90 / 40 | 3'3" (1 m) / 41 kg | Evolve Mumpillar at level 16. | Its silk hardens into a coffin painted like a pharaoh's. It lies still for weeks, but anything foolish enough to pry at the lid wakes the curse, and the case's eyes light up. |
| 3012 | **Pharantis** | Water / Bug | Pharaoh's Curse (its own: once per battle, survives a knockout at half health with +2 Attack and Sp. Atk) / Torrent (hidden) | 75 / 110 / 70 / 100 / 74 / 105 | 5'3" (1.6 m) / 62 kg | Evolve Sarcoon at level 36. Learns Liquidation when it evolves. | It rules the river valleys with a crook of gold at the end of each scythe, and moves so fast its foes never see it strike. Those who think they have defeated it soon learn about the pharaoh's curse. |
| 3013 | **Pipider** | Bug / Grass | Shell Armor / Swarm / Seed Sower (hidden) | 40 / 40 / 50 / 25 / 35 / 30 | 0'4" (0.1 m) / 0.2 kg | Wild: common in plains, grasslands and forests. Evolves into Blanketula at level 14. | One of the smallest Pokémon there is: it fits on a fingertip. It hides under a seed it found and carries it everywhere like a shell, and when it is frightened it tucks its legs in and pretends to be an ordinary seed. |
| 3014 | **Blanketula** | Bug / Grass | Shell Armor / Swarm / Seed Sower (hidden) | 65 / 80 / 75 / 45 / 70 / 55 | 1'8" (0.5 m) / 8.5 kg | Evolve Pipider at level 14. Wild: uncommon in forests. | When it outgrows its seed it picks out a big leaf and never lets go of it again. It sleeps wrapped up in it, hides under it when anything startles it, and grows very upset if the leaf is taken away. |
| 3015 | **Shivnymph** | Bug / Steel | Sharpness / Swarm / Speed Boost (hidden) | 40 / 50 / 40 / 20 / 30 / 45 | 1'0" (0.3 m) / 3 kg | Wild: common by rivers and in plains. Evolves into Sheathalis at level 7. | It hatches near water with a tiny blade already at the end of its tail. It keeps the edge sharp by scraping it on river stones, and flicks it at anything that comes too close. |
| 3016 | **Sheathalis** | Bug / Steel | Sharpness / Swarm / Speed Boost (hidden) | 45 / 35 / 85 / 25 / 50 / 25 | 2'0" (0.6 m) / 20 kg | Evolve Shivnymph at level 7. Wild: uncommon by rivers and in plains. | Its cocoon hardens into something like a block of wood with knife handles sticking out of it. The blades inside are its new wings growing, and it peeks out of the front to keep watch. |
| 3017 | **Cutlassfly** | Bug / Steel | Sharpness / Swarm / Speed Boost (hidden) | 70 / 110 / 80 / 40 / 60 / 115 | 5'3" (1.6 m) / 48 kg | Evolve Sheathalis at level 10. Wild: rare by rivers and in swamps. | Its wings are blades sharp enough to slice falling leaves in two. It hovers perfectly still over rivers, then darts away faster than the eye can follow, leaving cut reeds behind it. |
| 3018 | **Cardling** | Fairy / Flying | Keen Eye / Cute Charm / Pixilate (hidden) | 40 / 40 / 40 / 45 / 50 / 60 | 1'0" (0.3 m) / 1.8 kg | Wild: common in forests, plains and grasslands. Evolves into Rubraptor at level 22. | It sings sweetly from the branches at dawn, and its song is said to bring good luck to anyone who hears it first thing in the morning. It is tiny, round and fearless. |
| 3019 | **Rubraptor** | Fairy / Flying | Keen Eye / Cute Charm / Pixilate (hidden) | 70 / 80 / 65 / 85 / 70 / 95 | 3'7" (1.1 m) / 26 kg | Evolve Cardling at level 22. Wild: rare in forests and hills. | A proud hawk that guards its territory from the treetops. Its red wings flash like a warning as it dives, yet it is gentle with Pokémon smaller than itself and shares its catch with them. |
| 3020 | **Squeakling** | Water / Flying | Water Veil / Own Tempo / Unaware (hidden) | 45 / 35 / 45 / 40 / 45 / 45 | 0'8" (0.2 m) / 1.5 kg | Wild: common floating on rivers, ponds and swamps. Evolves into Elastigoose at level 25. | It bobs along on rivers and ponds without a care, and squeaks whenever it is squeezed. Its body is light and springy, so it never sinks, however rough the water. |
| 3021 | **Elastigoose** | Water / Flying | Water Veil / Own Tempo / Unaware (hidden) | 80 / 70 / 70 / 80 / 70 / 75 | 4'11" (1.5 m) / 22 kg | Evolve Squeakling at level 25. Wild: uncommon on rivers, ponds and swamps. | Its neck stretches like rubber, letting it snatch food from the riverbed or honk right in a foe's face from far away. Its honk is so loud it can be heard three valleys over. |
| 3022 | **Raddent** | Grass / Normal | Run Away / Harvest / Guts (hidden) | 35 / 56 / 35 / 25 / 35 / 72 | 1'0" (0.3 m) / 4 kg | Wild: common in plains, grasslands, forests and villages. Evolves into Rattlebunch at level 20. | It plants itself in a vegetable patch and pretends to be a radish until the farmer goes home, then nibbles everything in sight. Pull on its leaves and it squeaks and bolts. |
| 3023 | **Rattlebunch** | Grass / Normal | Run Away / Harvest / Guts (hidden) | 75 / 88 / 70 / 50 / 70 / 97 | 2'7" (0.8 m) / 18 kg | Evolve Raddent at level 20. Wild: rare in plains and grasslands. | Several Raddent whose leaves grew tangled together in the same patch, tied fast with a farmer's twine. They argue constantly about which way to run, but when they agree, nothing can catch them. |
| 3024 | **Petroleodd** | Rock | Gooey / Sticky Hold / Rock Head (hidden) | 70 / 60 / 80 / 55 / 65 / 30 | 2'0" (0.6 m) / 41 kg | Revive a Bucket of Tar at a Fossil Analyzer (needs CobbleEffort: Kanto). Tar is a sticky black fluid that pools in tar lakes on the surface of badlands, deserts, savannas and swamps, underground, and in tar pits deep underground (around y -30): scoop it up with an empty bucket. Evolves into Petroleossil at level 45 while holding a King's Rock. | A pile of tar from the bottom of an ancient tar pit, brought back to life with the bones of old Pokémon still inside it. It is sleepy and slow, and anything that touches it comes away stuck. |
| 3025 | **Petroleossil** | Rock / Dragon | Gooey / Sticky Hold / Rock Head (hidden) | 110 / 115 / 110 / 75 / 90 / 40 | 13'1" (4 m) / 420 kg | Evolve Petroleodd at level 45 while it holds a King's Rock (the King's Rock is used up). | Holding a King's Rock, Petroleodd swallows tar and sludge until it becomes a mountain of it, with the fossil skull of an ancient tyrant floating up through the middle. It roars through its jaws. |
| 3026 | **Mycolith** | Rock / Poison | Paleomycelium (its own: Grass moves get STAB; immune to Leech Seed, powder and spore moves) / Effect Spore (hidden) | 80 / 50 / 90 / 65 / 60 / 20 | 3'7" (1.1 m) / 83.9 kg | Revive a Spire Fossil at a Restoration Tank. Spire Fossils are found by brushing the suspicious gravel round petrified spire stumps in forests and swamps. Evolves into Taxitower at level 38. | Revived from the Spire Fossil. Over 400 million years ago, fields of Mycolith dominated the barren land before true trees ever took root. Researchers originally mistook its fossilized remains for ancient timber. |
| 3027 | **Taxitower** | Rock / Poison | Paleomycelium (its own: Grass moves get STAB; immune to Leech Seed, powder and spore moves) / Effect Spore (hidden) | 115 / 70 / 125 / 95 / 85 / 25 | 26'3" (8 m) / 644.1 kg | Evolve Mycolith at level 38. | Towering over ancient swamps, Taxitower absorbed nutrients from the surrounding soil through miles of underground threads. When threatened, it releases blinding clouds of prehistoric spores that haven't been breathed in eons. |
| 3028 | **Jerbolt** | Electric / Psychic | Static / Synchronize / Levitate (hidden) | 40 / 45 / 35 / 60 / 45 / 85 | 1'0" (0.3 m) / 2.5 kg | Wild: uncommon in deserts, badlands and savannas at night. Evolves into Mesmerboa when a Thunder Stone is used on it. | It floats over desert dunes at night with its tail curled round it in a ring. Anything that stares at the turning ring for long falls into a daze, and Jerbolt hops off with its food. |
| 3029 | **Mesmerboa** | Electric / Psychic | Static / Synchronize / Levitate (hidden) | 60 / 65 / 55 / 105 / 85 / 125 | 2'4" (0.7 m) / 14 kg | Use a Thunder Stone on Jerbolt. It learns Psychic Noise when it evolves. Wild: rare in deserts at night. | Its tail is so long it never touches the ground: it hangs round Mesmerboa in a great ring that crackles with electricity. Spun fast, the ring can put a whole herd of Pokémon to sleep at once. |
| 3030 | **Sharkindle** | Steel / Fire | Rough Skin / Flash Fire / Tough Claws (hidden) | 55 / 70 / 55 / 40 / 45 / 35 | 2'4" (0.7 m) / 30 kg | Wild: very rare in volcanic biomes and badlands, and underground near lava. Evolves into Forgnash at level 40. | It swims through the ground near lava as easily as a shark through water, its orange fins glowing where they cut through the hot rock. Its bite can dent iron. |
| 3031 | **Forgnash** | Steel / Fire | Rough Skin / Flash Fire / Tough Claws (hidden) | 70 / 100 / 80 / 55 / 60 / 55 | 4'7" (1.4 m) / 120 kg | Evolve Sharkindle at level 40. Wild: extremely rare in volcanic biomes. | Once it stands on two legs, the fire inside it bursts out through its back. It hammers metal ore with its claws to sharpen them, and the sparks fly like a forge. |
| 3032 | **Magmalodon** | Steel / Fire | Rough Skin / Flash Fire / Tough Claws (hidden) | 108 / 135 / 105 / 80 / 85 / 87 | 7'10" (2.4 m) / 350 kg | Evolve Forgnash at level 60. | Its body burns hotter than a smelter, and the smoke pouring off its head hangs down its back like dreadlocks. A single bite from its huge jaws can tear through a steel girder. |
| 3033 | **Jormbuoy** | Water | Swift Swim / Shell Armor / Cursed Body (hidden) | 60 / 50 / 65 / 60 / 60 / 45 | 2'4" (0.7 m) / 22 kg | Wild: uncommon floating on oceans, especially cold ones. Evolves into Jorminous when a Dusk Stone is used on it at level 45 or higher. | It bobs along on cold seas under a hull of old ship's timbers, shields lined up along its sides. Sailors used to tie their boats to it, mistaking it for a buoy, until it swam away with them. |
| 3034 | **Jorminous** | Water / Ghost | Swift Swim / Shell Armor / Cursed Body (hidden) | 95 / 90 / 95 / 100 / 90 / 70 | 23'0" (7 m) / 300 kg | Use a Dusk Stone on Jormbuoy at level 45 or higher. It learns Hex when it evolves. Wild: very rare on deep oceans at night. | The ghost of a sunken raiding ship that has become a great sea serpent. When it rises out of the fog with its shields gleaming and its oars beating, whole fleets turn back to shore. |
| 3035 | **Type: Error** | Normal | System Error (its own: makes it Error type in battle) | 80 / 130 / 60 / 90 / 60 / 114 | 6'3" (1.9 m) / 120.5 kg | Wild: extremely rare in the Deep Dark (level 50-60). Genderless; it cannot breed. | A failed experiment built to be faster and deadlier than any other. The mask clamped over its head keeps its corrupted power in check. Its type cannot be read: every attack hits it the same, except the most ordinary ones. |
| 3036 | **Tanhyll** | Normal / Fighting | Insectivore (its own: its attacks are 4x super effective on Bug types) / Scrappy (hidden) | 90 / 115 / 75 / 55 / 70 / 85 | 5'3" (1.6 m) / 70 kg | Wild: uncommon in savannas and jungles, rare in forests and badlands. | It stands up on its hind legs to tear open Bug Pokémon nests with its huge claws, then slurps up everything inside with its long hooked tongue. Bug Pokémon flee at its very scent. |
| 3037 | **Tikimp** | Normal / Fighting | Iron Fist / Reckless / Scrappy (hidden) | 55 / 75 / 45 / 35 / 45 / 70 | 2'0" (0.6 m) / 16 kg | Wild: uncommon in jungles, bamboo jungles, beaches and tropical islands. Evolves into Tikilla at level 32. | It paints its face like a skull to scare off bigger Pokémon, then kickboxes anything that isn't scared. It practises its kicks on bamboo all day long and never seems to tire. |
| 3038 | **Tikilla** | Normal / Fighting | Iron Fist / Reckless / Scrappy (hidden) | 85 / 125 / 80 / 50 / 70 / 95 | 6'7" (2 m) / 145 kg | Evolve Tikimp at level 32. It learns High Jump Kick when it evolves. Wild: rare in jungles and on tropical islands. | Its fists have grown as big as tiki masks, and it carves faces into them to look fiercer. It leads its troop with thundering kicks and shakes its great white mane to warn rivals away. |
| 3039 | **Mousense** | Normal | Frisk / Anticipation / Hustle (hidden) | 40 / 50 / 35 / 35 / 40 / 75 | 1'0" (0.3 m) / 2.5 kg | Wild: common in plains, grasslands, forests and hills. Evolves into Sensarat at level 22. | Its eyes stay shut from the day it hatches. It feels its way about with its long whiskers, which can pick up the flutter of a moth's wings across a meadow, so sneaking up on it is near impossible. |
| 3040 | **Sensarat** | Normal | Frisk / Anticipation / Hustle (hidden) | 70 / 85 / 65 / 50 / 70 / 105 | 2'0" (0.6 m) / 14 kg | Evolve Mousense at level 22. It learns Sucker Punch when it evolves. Wild: uncommon in plains and forests. | It sweeps its long whiskers through the dark like feelers and senses an attack before it comes, striking first. It never opens its eyes; those who have seen them say they are as bright as stars. |
| 3041 | **Gigantler** | Normal | Intimidate / Sap Sipper / Sheer Force (hidden) | 105 / 120 / 100 / 50 / 80 / 70 | 7'10" (2.4 m) / 620 kg | Wild: rare in taigas and snowy forests, rarer in swamps and tundra. | The antlers on its head grow back bigger every year, and an old bull's three crowns can span wider than a cabin. Packs of predators turn back the moment it lowers its head, and travellers in the northern woods take a glimpse of one as a sign of good fortune. |
| 3042 | **Assoulsect** | Bug / Ghost | Hive Mind (its own: a Bug-type foe's moves never harm it and strike the foe's side instead) / Effect Spore (hidden) | 90 / 125 / 95 / 85 / 95 / 70 | 7'3" (2.2 m) / 166.6 kg | Wild: very rare at night in dark forests, jungles, swamps and mushroom fields, and in lush caves and the deep dark. | When thousands of Bug Pokémon perished, a fungus took root in what was left of them and wove their souls into one mind. Their old heads and blades still twitch in its fog; any Bug Pokémon that challenges it is pulled into the hive and turns on its own allies. |
| 3043 | **Capybrute** | Ground / Fighting | Guts / Thick Fat / Unaware (hidden) | 110 / 120 / 105 / 40 / 75 / 50 | 4'11" (1.5 m) / 152 kg | Wild: uncommon by rivers, in swamps and savannas, and in hills, mountains and highlands. | It lounges by rivers as calmly as a boulder and lets other Pokémon nap on its back, but it digs burrows through solid rock with those claws. Rile it and it charges with its head down, shrugging off blows that would flatten a house. |
| 3044 | **Writhing Rot** | Bug / Dragon | Protosynthesis | 95 / 135 / 105 / 70 / 75 / 90 | 7'10" (2.4 m) / 182 kg | Wild: very rare in old-growth forests and taigas, dark forests and jungles. | An ancient Pokémon said to be the distant past of Sudowoodo, described in an old expedition journal. Its log body is only a shell: the real Pokémon is the pale, writhing thing that lives inside it, and it lunges out on a long neck to snatch prey. |
| 3045 | **Wrapiglet** | Normal | Thick Fat / Gluttony / Cheek Pouch (hidden) | 60 / 55 / 65 / 35 / 45 / 40 | 2'0" (0.6 m) / 10.5 kg | Wild: common in plains and grasslands, uncommon in villages. Evolves into Croissoar at level 26. | It wraps itself in a soft blanket of dough as soon as it hatches and naps in it the whole day long. The dough bakes golden in the sun, and it smells so good that Pokémon follow it around. |
| 3046 | **Croissoar** | Normal / Flying | Thick Fat / Gluttony / Cheek Pouch (hidden) | 90 / 90 / 80 / 60 / 70 / 95 | 4'3" (1.3 m) / 38 kg | Evolve Wrapiglet at level 26. It learns Gust when it evolves. Wild: uncommon in hills, plains and highlands. | Its blanket of dough rises and bakes into a great flaky paraglider. It leaps off hilltops and rides the warm air for miles, steering with its ears, and leaves a trail of buttery crumbs behind it. |
| 3047 | **Minnolith** | Rock / Water | Swift Swim / Shell Armor / Rattled (hidden) | 45 / 50 / 70 / 35 / 45 / 55 | 1'4" (0.4 m) / 7.5 kg | Revive a Minnow Fossil at a Restoration Tank. Minnow Fossils are found by brushing the suspicious gravel of fossil beds on the bottoms of rivers and swamps. Evolves into Placofin at level 38. | A tiny fish that swam in rivers long before any other Pokémon. Its round body is wrapped in thin plates of armour, and schools of them darted through the shallows like scattered pebbles. |
| 3048 | **Placofin** | Rock / Water | Swift Swim / Shell Armor / Rattled (hidden) | 70 / 105 / 115 / 55 / 70 / 80 | 4'7" (1.4 m) / 64 kg | Evolve Minnolith at level 38. It learns Head Smash when it evolves. | Its bullet-shaped head is armoured like a battering ram. It crept along ancient riverbeds on its little legs, and when it charged, the force of it could crack the stones of the riverbank. |
| 3049 | **Scorpaddle** | Bug / Water | Swift Swim / Battle Armor / Tough Claws (hidden) | 50 / 80 / 70 / 40 / 45 / 70 | 1'4" (0.4 m) / 6.2 kg | Revive a Telson Fossil at a Restoration Tank. Telson Fossils are found by brushing the suspicious gravel of fossil beds on the sea floor. Evolves into Pterygant at level 40. | A sea scorpion from the oldest oceans. It rows along the sea floor with its paddles and holds its tail spike up like a warning, though the spike was only ever for show. |
| 3050 | **Pterygant** | Bug / Water | Swift Swim / Battle Armor / Tough Claws (hidden) | 75 / 120 / 100 / 55 / 70 / 75 | 6'3" (1.9 m) / 145 kg | Evolve Scorpaddle at level 40. It learns Crabhammer when it evolves. | The largest sea scorpion that ever lived. It swept its great paddles to chase down prey in the ancient seas, and nothing that swam could outlast it. |
| 3051 | **Obubby** | Normal | Pickup / Cute Charm / Friend Guard (hidden) | 55 / 40 / 45 / 35 / 45 / 35 | 1'4" (0.4 m) / 3.2 kg | Wild: common in forests and plains at night. Evolves into Mumossum at level 30, and learns Joey Slingshot when it does. | It clings to its mother's back for weeks after it is born, hugging its own long tail when it gets scared. When something startles it, it flops over and plays dead, curl of hair and all. |
| 3052 | **Mumossum** | Normal / Fairy | Cute Charm / Healer / Friend Guard (hidden) | 105 / 70 / 80 / 75 / 95 / 50 | 4'3" (1.3 m) / 41 kg | Evolve Obubby at level 30. It learns Joey Slingshot when it evolves. Wild: uncommon in forests and plains at night. | It carries a half dozen of its babies wherever it goes. When something threatens them it plucks the bravest ones off its back and slings them at the enemy with its tail; they come straight back to it, very pleased with themselves. |
| 3053 | **Aetherim** | Normal | Adaptability / Levitate (hidden) | 70 / 80 / 80 / 80 / 80 / 80 | 1'8" (0.5 m) / 12 kg | Wild: rare in hills, mountains and highlands. Give it an elemental Tuft (or the matching wool, or a feather for Flying) in its cosmetic slot and it becomes that type. | A little golem of pure energy that shapes a body around a pearl. Give it a tuft of hair charged with a type's energy and it soaks it up, glowing that type's colour and becoming that type. |
| 3054 | **Incl** | Water / Steel | Liquid Ooze / Sticky Hold / Clear Body (hidden) | 40 / 45 / 55 / 50 / 45 / 35 | 1'4" (0.4 m) / 3 kg | Wild: rare at night in villages, and in deep-dark and dripstone caves. Evolves into Incwell at level 30. | A drop of ink that came to life on the page of an old letter. The silver pen nib it wears as a face is sharp, and it scribbles angry lines on anything that bothers it. |
| 3055 | **Incwell** | Dark / Steel | Liquid Ooze / Sticky Hold / Clear Body (hidden) | 60 / 75 / 80 / 70 / 65 / 50 | 4'3" (1.3 m) / 29 kg | Evolve Incl at level 30. It learns Dark Pulse when it evolves. Evolves into Calligrimm at level 50. | It lives in an inkwell it found in an abandoned study and never leaves it. At night it rises out of the well and writes threats on the walls with the tip of its nib. |
| 3056 | **Calligrimm** | Dark / Steel | Liquid Ooze / Sticky Hold / Clear Body (hidden) | 100 / 125 / 110 / 90 / 85 / 50 | 23'0" (7 m) / 999 kg | Evolve Incwell at level 50. It learns Crunch when it evolves. | A titan of living ink, tall as a castle tower. The shards of its shattered inkwell became its fangs, and old tales say whatever it writes with its claws comes true, so kingdoms once begged it never to write their names. |
| 3057 | **Ignitemare** | Dark / Fire | Moody / Flame Body / Intimidate (hidden) | 85 / 120 / 80 / 85 / 75 / 80 | 7'3" (2.2 m) / 145 kg | Evolve the CobbleEffort Mudbray at level 30. It learns Flame Charge when it evolves. | When the CobbleEffort Mudbray's sulking turns to rage, its body burns away to a shadow round its bones. It gallops through badlands at night, snorting fire, and its hollow skull glows red with the grudges it refuses to let go. |
| 3058 | **Regideity** | Normal | Pressure / Sheer Force (hidden) | 120 / 180 / 130 / 95 / 130 / 105 | 68'11" (21 m) / 999.9 kg | Use a Nether Star on a Regigigas. It learns Meteor Mash when it evolves. | Legends say it towed the continents into place with its six arms and stood astride the seas while it worked. When it walks, mountains shake as if in an earthquake, and the halos round its ring shine brighter the longer it has been awake. |
| 3059 | **Pinlet** | Normal / Flying | Keen Eye / Big Pecks / Cheek Pouch (hidden) | 45 / 50 / 40 / 30 / 35 / 60 | 1'4" (0.4 m) / 2 kg | Wild: common at pinbird nests (rocky crags topped with a great hay nest, in plains, meadows, savannas and windswept hills). Evolves into Pinnant at level 16. | Pinlet chicks wait in the nest with their beaks wide open, shrieking until a Pinnant drops a berry in. The star-shaped glints in their eyes fade as they grow up. |
| 3060 | **Pinnant** | Normal / Flying | Keen Eye / Big Pecks / Cheek Pouch (hidden) | 65 / 75 / 60 / 45 / 50 / 85 | 2'11" (0.9 m) / 23 kg | Evolve Pinlet at level 16. Wild: uncommon at pinbird nests (rocky crags topped with a great hay nest, in plains, meadows, savannas and windswept hills). Evolves into Pennacrest at level 36. | It trails its two long streamers like pennants as it flies between the crag and the berry bushes, bringing food back for the chicks. Flocks tell each other apart by the bands on their streamers. |
| 3061 | **Pennacrest** | Normal / Flying | Keen Eye / Big Pecks / Cheek Pouch (hidden) | 90 / 110 / 80 / 60 / 75 / 100 | 6'3" (1.9 m) / 60 kg | Evolve Pinnant at level 36. It learns Brave Bird when it evolves. Wild: rare at pinbird nests (rocky crags topped with a great hay nest, in plains, meadows, savannas and windswept hills). | The matriarch of a crag-top nest. It broods over the chicks with its broad crest spread like a parasol to shade them, and drives off any intruder with a storm of beating wings and lashing streamers. |
| 3062 | **Lesbeon** | Fairy / Fighting | Friend Guard / Competitive (hidden) | 75 / 105 / 65 / 100 / 95 / 85 | 2'11" (0.9 m) / 26 kg | Put two female Eevee in your party: both get the chance to evolve into Lesbeon (accept it with the Evolve button; the second can still evolve after the first, with a Lesbeon in the party). It learns Double Kick when it evolves. | Two Eevee that love each other evolve together into Lesbeon. It stays fiercely loyal to its partner and protects her from anything, and the Venus marks that hang from its ears glow when the two are close. |
| 3063 | **Ibuprofeon** | Poison / Normal | Sturdy / Regenerator (hidden) | 110 / 65 / 110 / 60 / 120 / 60 | 2'11" (0.9 m) / 27 kg | An Eevee that ends a battle on exactly 1 HP gets the chance to evolve into Ibuprofeon (accept it with the Evolve button). It learns Life Dew when it evolves. | An Eevee that hung on at the very edge of fainting evolved into Ibuprofeon. It is never without its bandages, and the pills on its tail ease the pain of any Pokémon that curls up beside it. |
| 3064 | **Tyrucrab** | Bug / Rock | Strong Jaw / Shell Armor / Intimidate (hidden) | 50 / 75 / 70 / 30 / 40 / 45 | 1'8" (0.5 m) / 12 kg | Wild: uncommon on beaches, stony shores, mangrove swamps and in badlands. Evolves into Crabgron at level 32. | To scare off predators it holds up its right claw, which has grown into the shape of a fearsome tyrannosaur's head. The jaw snaps like a pincer, and a Tyrucrab that fools a foe once never stops boasting about it. |
| 3065 | **Crabgron** | Bug / Steel | Strong Jaw / Shell Armor / Intimidate (hidden) | 65 / 100 / 100 / 40 / 55 / 55 | 3'3" (1 m) / 86 kg | Evolve Tyrucrab at level 32. It learns Metal Claw when it evolves. Wild: rare on beaches, stony shores, mangrove swamps and in badlands. Evolves into Primaclaw at level 50. | As it grows, its claw takes on the look of an iron-armoured beast, horns and all. Crabgron bang their helmet-claws on rocks at night so that anything listening believes a whole herd is near. |
| 3066 | **Primaclaw** | Bug / Ground | Primal Mimicry (its own: its Water-type moves get the same-type bonus too) / Strong Jaw / Intimidate (hidden) | 85 / 130 / 115 / 65 / 75 / 65 | 5'3" (1.6 m) / 180 kg | Evolve Crabgron at level 50. It learns Headlong Rush when it evolves. | Its two claws imitate the ancient titans of land and sea so perfectly that the sight of a Primaclaw on the shore once sent whole villages fleeing inland. The crab itself is tiny, hiding between the two great heads. |
| 3067 | **Larvorub** | Bug | Swarm / Shed Skin / Strong Jaw (hidden) | 50 / 60 / 55 / 30 / 35 / 30 | 1'8" (0.5 m) / 6.2 kg | Wild: common in jungles and savannas. Evolves into Ovarupa at level 20. | It tunnels through rotting logs on the jungle floor and eats anything softer than its horns. When something startles it, it rears up and points those horns, though they are still too soft to hurt. |
| 3068 | **Ovarupa** | Bug / Dragon | Swarm / Shed Skin / Strong Jaw (hidden) | 65 / 70 / 115 / 45 / 75 / 30 | 3'3" (1 m) / 48 kg | Evolve Larvorub at level 20. It learns Harden when it evolves. Wild: uncommon in jungles and savannas. Evolves into Dracarabo at level 42. | Inside its hard orange casing its whole body is being rebuilt. The horn grows out through the top first, and anything that pokes the casing gets jabbed with it. |
| 3069 | **Dracarabo** | Bug / Dragon | Swarm / Shed Skin / Strong Jaw (hidden) | 90 / 135 / 105 / 65 / 80 / 70 | 5'11" (1.8 m) / 125 kg | Evolve Ovarupa at level 42. It learns Dragon Rush when it evolves. Wild: rare in jungles. | The horn on its head grows into the shape of a dragon's skull, jaws and all. It charges with the jaws wide open, and the snap when they close can be heard right across the savanna. |
| 3070 | **Whippersnap** | Bug | Long Reach / Keen Eye / Sniper (hidden) | 45 / 65 / 55 / 30 / 40 / 65 | 1'4" (0.4 m) / 3.8 kg | Wild: uncommon in swamps, jungles and on beaches. Evolves into Karkuttle at level 30. | It looks half asleep, but its whip antennae never stop feeling around it. The moment one brushes prey, its little claws snap shut faster than the eye can follow. |
| 3071 | **Karkuttle** | Bug | Long Reach / Keen Eye / Sniper (hidden) | 70 / 115 / 85 / 45 / 65 / 105 | 4'11" (1.5 m) / 52 kg | Evolve Whippersnap at level 30. It learns Lunge when it evolves. Wild: rare in swamps, jungles and on beaches. | Its legs are so long it can step over a fallen log without slowing down. It waits with its eyes half shut and its antennae spread wide, then lashes out with its claws from three body lengths away. |
| 3072 | **Wigwoof** | Grass | Overgrow / Scrappy (hidden) | 50 / 62 / 45 / 42 / 45 / 65 | 1'8" (0.5 m) / 12.3 kg | One of the A. Fakemon starters: pick it at the starter screen (its own A. Fakemon page). Wild: very rare in forests and plains. Evolves into Wolfevel at level 16. | The blond tuft on its head is a clump of dry grass it never stops growing. It hides its eyes under it when it is shy, and fluffs it up to look bigger when it wants to look tough. |
| 3073 | **Wolfevel** | Grass | Overgrow / Scrappy (hidden) | 65 / 82 / 60 / 52 / 58 / 88 | 4'3" (1.3 m) / 17 kg | Evolve Wigwoof at level 16. It learns Double Kick when it evolves. Evolves into Lycanmoon at level 36. | It has started walking on two legs and picks fights with anything bigger than itself, just to prove it can. Its tail turns redder the angrier it gets. |
| 3074 | **Lycanmoon** | Grass / Fighting | Overgrow / Scrappy (hidden) | 85 / 125 / 80 / 65 / 70 / 105 | 5'7" (1.7 m) / 150 kg | Evolve Wolfevel at level 36. It learns Drain Punch when it evolves. | It ropes its opponents with a vine lasso and pulls them into the reach of its fists. Under a full moon it howls so loudly that every Wigwoof for miles answers. |
| 3075 | **Sounflame** | Fire / Flying | Blaze / Infiltrator (hidden) | 45 / 50 / 40 / 60 / 45 / 69 | 1'0" (0.3 m) / 7.5 kg | One of the A. Fakemon starters: pick it at the starter screen (its own A. Fakemon page). Wild: very rare in badlands, savannas and deserts. Evolves into Operbat at level 16. | Its huge ears hear the crackle of a campfire from a mile away. It sneaks up to warm its wings by the flames and steals the sparks to feed its own. |
| 3076 | **Operbat** | Fire / Flying | Blaze / Infiltrator (hidden) | 60 / 64 / 55 / 82 / 60 / 84 | 2'11" (0.9 m) / 10 kg | Evolve Sounflame at level 16. It learns Confuse Ray when it evolves. Evolves into Nosfiretu at level 36. | It hides its face behind a golden mask and performs for anyone who will listen, singing in a voice so high that windows crack. It never takes the mask off. |
| 3077 | **Nosfiretu** | Fire / Flying | Blaze / Infiltrator (hidden) | 78 / 80 / 70 / 115 / 82 / 105 | 5'11" (1.8 m) / 80 kg | Evolve Operbat at level 36. It learns Bitter Blade when it evolves. | It wraps itself in its wings like a cape and stands perfectly still in the dark, until something warm passes by. Then it drinks the heat from its prey, leaving it shivering. |
| 3078 | **Fangfosh** | Water | Torrent / Protean (hidden) | 50 / 58 / 50 / 45 / 46 / 60 | 0'8" (0.2 m) / 2.3 kg | One of the A. Fakemon starters: pick it at the starter screen (its own A. Fakemon page). Wild: very rare by rivers and in swamps. Evolves into Fishugly at level 16. | It is always grinning like that, even when it is scared, which makes it very hard to tell what it is feeling. It hops out of the water on its little legs to bite at ankles. |
| 3079 | **Fishugly** | Water / Ground | Torrent / Protean (hidden) | 68 / 80 / 72 / 55 / 60 / 70 | 2'7" (0.8 m) / 6 kg | Evolve Fangfosh at level 16. It learns Mud Shot when it evolves. Evolves into Creepish at level 36. | It wanders the riverbanks on its long fin-legs, staring at everything with its unblinking eyes. It buries itself in the mud to sleep, with only its grin showing. |
| 3080 | **Creepish** | Water / Dark | Torrent / Protean (hidden) | 88 / 115 / 85 / 70 / 75 / 97 | 4'11" (1.5 m) / 90 kg | Evolve Fishugly at level 36. It learns Throat Chop when it evolves. | It lurks in dark lagoons with only its frill above the water. When it spreads the frill and raises its arms, even large Pokémon back away. |
| 3081 | **Phanturn** | Ghost / Electric | Volt Absorb / Cursed Body / Illuminate (hidden) | 135 / 60 / 70 / 115 / 90 / 70 | 5'3" (1.6 m) / 30 kg | Use a Reaper Cloth on a Lanturn. It learns Hex when it evolves. | It drifts up out of the deep at night, trailing glowing pearls. Lost sailors follow the light of its little golden lure, thinking it is a lantern on the shore, and are never seen again. |
| 3082 | **Boracle** | Psychic | Forewarn / Thick Fat / Own Tempo (hidden) | 100 / 50 / 80 / 125 / 130 / 65 | 4'11" (1.5 m) / 145 kg | Level up a Grumpig at level 45 or higher while it holds a Twisted Spoon (the spoon is used up). It learns Future Sight when it evolves. | It gazes into its crystal ball and tells the fortunes of anyone who brings it food. Its predictions are always right, though it is careful to say only the good ones out loud. |
| 3083 | **Sunflare** | Grass / Fire | Solar Power / Chlorophyll / Drought (hidden) | 85 / 80 / 70 / 130 / 95 / 65 | 4'11" (1.5 m) / 22 kg | Use a Fire Stone on a Sunflora. It learns Heat Wave when it evolves. | On the hottest days of summer its petals burst into flame. It turns its burning face to follow the sun across the sky and stores so much heat that it glows all through the night. |
| 3084 | **Brenkey** | Water | Torrent / Iron Fist (hidden) | 48 / 60 / 45 / 45 / 45 / 66 | 1'8" (0.5 m) / 9.8 kg | One of the second A. Fakemon trio's starters: pick it at the starter screen (its A. Fakemon II page). Wild: very rare in jungles and on beaches. Evolves into Splakey at level 16. | It sips water up through its bamboo straw and squirts it at anyone who bothers it. It acts tough, but it would much rather be napping. |
| 3085 | **Splakey** | Water | Torrent / Iron Fist (hidden) | 64 / 82 / 58 / 55 / 58 / 88 | 3'7" (1.1 m) / 29 kg | Evolve Brenkey at level 16. It learns Mach Punch when it evolves. Evolves into Slackey at level 36. | It strikes a pose after every splash, dripping and proud. It practises its moves in rivers and waterfalls for hours, then sleeps for the rest of the day. |
| 3086 | **Slackey** | Water / Fighting | Torrent / Iron Fist (hidden) | 100 / 125 / 90 / 60 / 75 / 80 | 5'7" (1.7 m) / 160 kg | Evolve Splakey at level 36. It learns Slack Off when it evolves. | It spends its days floating in its swim ring and only moves when something gets close enough to punch. One lazy swipe of its arm sends a wave over the whole lake. |
| 3087 | **Whissant** | Grass | Overgrow / Punk Rock (hidden) | 45 / 45 / 50 / 64 / 55 / 50 | 1'4" (0.4 m) / 3 kg | One of the second A. Fakemon trio's starters: pick it at the starter screen (its A. Fakemon II page). Wild: very rare in forests and plains. Evolves into Arpsant at level 16. | It whistles through its leafy wing all day long. It never plays the same tune twice, and it gets very smug when other Pokémon stop to listen. |
| 3088 | **Arpsant** | Grass / Psychic | Overgrow / Punk Rock (hidden) | 60 / 55 / 60 / 90 / 75 / 65 | 3'3" (1 m) / 14 kg | Evolve Whissant at level 16. It learns Confusion when it evolves. Evolves into Violinisant at level 36. | It strings a curved twig with leaves to make a harp. Its music calms angry Pokémon, and the leaves it plays on glow faintly when it is in a good mood. |
| 3089 | **Violinisant** | Grass / Psychic | Overgrow / Punk Rock (hidden) | 76 / 60 / 75 / 125 / 94 / 100 | 5'3" (1.6 m) / 38 kg | Evolve Arpsant at level 36. It learns Psychic Noise when it evolves. | It plays its long beak like a violin, drawing a twig across it as a bow. Its performances move listeners to tears, and those who heckle it find themselves unable to stop dancing. |
| 3090 | **Flachiko** | Fire | Blaze / Strong Jaw (hidden) | 50 / 64 / 50 / 40 / 45 / 60 | 1'4" (0.4 m) / 7.2 kg | One of the second A. Fakemon trio's starters: pick it at the starter screen (its A. Fakemon II page). Wild: very rare in plains and savannas. Evolves into Blaxer at level 16. | It scowls at everyone it meets, but its flame tail wags uncontrollably when it is happy. Its fur is warm enough to sleep against on cold nights. |
| 3091 | **Blaxer** | Fire | Blaze / Strong Jaw (hidden) | 64 / 92 / 62 / 48 / 55 / 84 | 3'3" (1 m) / 30 kg | Evolve Flachiko at level 16. It learns Fire Fang when it evolves. Evolves into Cerbego at level 36. | It bounds into battle and boxes with its front paws, faster than the eye can follow. The spiked collar round its neck grows from its own fur. |
| 3092 | **Cerbego** | Fire / Ghost | Blaze / Strong Jaw (hidden) | 90 / 120 / 85 / 85 / 70 / 80 | 5'11" (1.8 m) / 180 kg | Evolve Blaxer at level 36. It learns Infernal Parade when it evolves. | It guards the way to the land of the dead. The souls it has turned back burn beside it as purple ghost-fire, and in battle they flare up as two more heads. |
| 3093 | **Magnalien** | Electric / Psychic | Levitate / Analytic / Telepathy (hidden) | 75 / 60 / 105 / 135 / 100 / 60 | 7'3" (2.2 m) / 190 kg | Evolve a CobbleEffortian Magneton at level 45. It learns Psychic when it evolves. | A mothership that carries the little saucers it was formed from docked round its rim. It hovers silently over fields at night, and whatever its rainbow beam touches is never quite where it was left in the morning. |
| 3094 | **Tearion** | Grass | Stench / Harvest / Aftermath (hidden) | 40 / 35 / 45 / 45 / 40 / 30 | 1'4" (0.4 m) / 2.5 kg | Wild: common in plains, grasslands and forests. Evolves into Shallorn at level 18. | It cries all the time, and so does everyone standing near it. It buries itself up to its leaves in garden soil and sobs quietly when it is pulled up. |
| 3095 | **Shallorn** | Grass / Poison | Stench / Harvest / Aftermath (hidden) | 60 / 50 / 70 / 70 / 65 / 40 | 2'11" (0.9 m) / 21 kg | Evolve Tearion at level 18. It learns Sludge when it evolves. Wild: uncommon in plains, grasslands, forests and swamps. Evolves into Pungallium at level 34. | It has stopped crying and grown gloomy instead, drooping its leaves over its face and sighing into its moustache. The faint stink around it keeps everyone at a polite distance. |
| 3096 | **Pungallium** | Grass / Poison | Stench / Harvest / Aftermath (hidden) | 85 / 65 / 90 / 110 / 95 / 45 | 3'11" (1.2 m) / 48 kg | Evolve Shallorn at level 34. It learns Petal Dance when it evolves. Wild: rare in swamps and forests. | Its great flower-head smells so strongly that its own eyes stream with tears and its tongue hangs out in disgust. Bug Pokémon that come to feed on its nectar fall from the air in a faint. |
| 3097 | **Nicotiny** | Grass | Pest Deterrent / Chlorophyll / Effect Spore (hidden) | 45 / 35 / 45 / 60 / 60 / 55 | 1'0" (0.3 m) / 0.8 kg | Wild: common in the Ashtray Wastes (an overworld biome added by CobbleEffort: Kanto). Its ability Pest Deterrent lowers the Attack of Bug-type foes when it switches in. Evolves into Curedrake at level 22 in the sun (by day, while it isn't raining). | Farmers once planted Nicotiny around their gardens to keep Caterpie away, though touching its leaves gives trainers a sudden dizzy spell. |
| 3098 | **Emberbutt** | Fire | Flame Body / Flash Fire / White Smoke (hidden) | 40 / 55 / 40 / 50 / 40 / 75 | 1'0" (0.3 m) / 0.4 kg | Wild: common in the Ashtray Wastes (an overworld biome added by CobbleEffort: Kanto). It learns Cherry Flick at level 9. Evolves into Smolderstump at level 20. | It feeds on dry paper and dry leaves to keep the tip of its snout glowing. If extinguished, it falls into a deep, sluggish sleep. |
| 3099 | **Bongwater** | Water / Poison | Water Veil / Liquid Ooze / Stench (hidden) | 50 / 35 / 55 / 60 / 60 / 40 | 2'0" (0.6 m) / 4 kg | Wild: common in the Ashtray Wastes (an overworld biome added by CobbleEffort: Kanto). It learns Bubble Filter at level 25. Evolves into Hookahdra at level 36. | Its belly gurgles with every breath it draws through its glass neck. The water inside slowly turns brown, and it has to swim in clean rivers to rinse itself out. |
| 3100 | **Hookahdra** | Water / Poison | Water Veil / Liquid Ooze / Stench (hidden) | 95 / 70 / 95 / 110 / 95 / 60 | 7'7" (2.3 m) / 165 kg | Evolve Bongwater at level 36. It learns Dragon Pulse when it evolves. Wild: rare in the Ashtray Wastes (an overworld biome added by CobbleEffort: Kanto). | By drawing air through its water-filled belly, Hookahdra cools down its internal furnace, releasing sweet-smelling clouds from its many snouts. |
| 3101 | **Vapulon** | Electric / Flying | Cloud Chaser / Motor Drive / Gale Wings (hidden) | 45 / 40 / 45 / 75 / 55 / 90 | 1'4" (0.4 m) / 1.5 kg | Wild: common in the Ashtray Wastes (an overworld biome added by CobbleEffort: Kanto). Its ability Cloud Chaser fills the field with fog for 5 turns: Electric moves get stronger and non-Electric Pokémon miss more. Evolves into Modwing at level 25. | Popular among younger trainers in bustling cities, Vapulon charges itself at wall outlets and exhales massive plumes that smell faintly of artificial berries. |
| 3102 | **Mentholynx** | Ice / Dark | Ice Body / Infiltrator / Snow Cloak (hidden) | 70 / 105 / 65 / 60 / 70 / 110 | 2'11" (0.9 m) / 31 kg | Wild: uncommon in the Ashtray Wastes (an overworld biome added by CobbleEffort: Kanto). It learns Frostbite Drag at level 21. | Its icy breath masks the harshness of winter air, lulling lost travelers into staying out in the cold far longer than they should. |
| 3103 | **Chawchamp** | Fighting | Guts / Thick Fat / Iron Fist (hidden) | 95 / 115 / 85 / 45 / 70 / 55 | 2'7" (0.8 m) / 64 kg | Wild: uncommon in the Ashtray Wastes (an overworld biome added by CobbleEffort: Kanto). It learns Spittoon Slug at level 17. | Chawchamp constantly chews on bitter herbs to stay focused during sparring matches. Its jaw strength can crush a Geodude. |
| 3104 | **Tarragon** | Poison / Dragon | Resin Coat / Sticky Hold / Liquid Ooze (hidden) | 100 / 95 / 110 / 85 / 85 / 40 | 4'11" (1.5 m) / 180 kg | Wild: rare in the Ashtray Wastes (an overworld biome added by CobbleEffort: Kanto). Its ability Resin Coat halves damage from contact moves and slows the attacker. | Born from the accumulated grime of industrial chimneys, Tarragon's heavy, tar-soaked wings make flight difficult, forcing it to crawl along cavern walls. |
| 3105 | **Ashtraylor** | Ground / Rock | Sturdy / Flash Fire / Shell Armor (hidden) | 100 / 80 / 130 / 50 / 90 / 25 | 3'3" (1 m) / 260 kg | Wild: common in the Ashtray Wastes (an overworld biome added by CobbleEffort: Kanto). It learns Smother at level 17. | Travelers use Ashtraylor's basin-like back to safely extinguish campfires. It absorbs the leftover cinders to harden its stony shell. |
| 3106 | **Wispuff** | Flying / Ghost | Lingering Scent / Levitate / White Smoke (hidden) | 60 / 45 / 55 / 95 / 80 / 95 | 2'0" (0.6 m) / 0.1 kg | Wild: common in the Ashtray Wastes (an overworld biome added by CobbleEffort: Kanto). Its ability Lingering Scent leaves a haze for 3 turns after it faints that hurts non-Ghost Pokémon. | It clings to curtains and clothing long after leaving a room. You can always tell when a Wispuff has passed through by the stale chill in the air. |
| 3107 | **Hypnodose** | Psychic | Steady Release / Healer / Inner Focus (hidden) | 80 / 40 / 75 / 85 / 105 / 65 | 1'4" (0.4 m) / 0.2 kg | Wild: uncommon in the Ashtray Wastes (an overworld biome added by CobbleEffort: Kanto). Its ability Steady Release cures confusion and restores PP on its side every turn. | Hypnodose latches onto stressed Pokémon, releasing a calm, rhythmic psychic pulse that eases agitation—though removing it causes sudden irritability. |
| 3108 | **Hornworm** | Bug | Toxin Gourmet / Shield Dust / Gluttony (hidden) | 85 / 80 / 75 / 40 / 70 / 50 | 1'8" (0.5 m) / 6 kg | Wild: common in the Ashtray Wastes (an overworld biome added by CobbleEffort: Kanto). Its ability Toxin Gourmet heals it instead of hurting it when it is hit by a Poison- or Grass-type move. | While most Bug-types avoid Nicotiny, Hornworm devours entire fields of them, storing the bitter alkaloids in its body to deter predators. |
| 3109 | **Meerschaum** | Rock / Fairy | Patina Polish / Sturdy / Magic Guard (hidden) | 80 / 70 / 110 / 85 / 110 / 45 | 2'11" (0.9 m) / 95 kg | Wild: rare in the Ashtray Wastes (an overworld biome added by CobbleEffort: Kanto). Its ability Patina Polish raises its Defense and Sp. Def whenever a Fire- or Poison-type move hits it. | Artisans carve Meerschaum into intricate shapes. The darker and richer its golden-brown coloration, the older and more powerful the Pokémon is. |
| 3110 | **Cigarghast** | Fire / Ghost | Lingering Ember / Flash Fire / Infiltrator (hidden) | 70 / 65 / 75 / 120 / 105 / 80 | 2'7" (0.8 m) / 3 kg | Use a Dusk Stone on Smolderstump. Wild: rare, at night, in the Ashtray Wastes (an overworld biome added by CobbleEffort: Kanto). It learns Smoke Ring at level 21. | Said to haunt old study rooms and velvet lounges, Cigarghast's glowing ember eye is often the only thing visible in the dark. |
| 3111 | **Zynx** | Fairy / Ice | Refrigerate / Pixilate / Cute Charm (hidden) | 55 / 45 / 60 / 90 / 70 / 110 | 0'8" (0.2 m) / 0.2 kg | Wild: uncommon in the Ashtray Wastes (an overworld biome added by CobbleEffort: Kanto). It learns Lip Tingle at level 17. | Compact and discreet, Zynx hides inside trainers' pockets. A single touch gives an instant jolt of icy clarity and focus. |
| 3112 | **Zippolt** | Steel / Electric | Flash Fire / Static / Lightning Rod (hidden) | 60 / 95 / 95 / 70 / 70 / 90 | 1'4" (0.4 m) / 7 kg | Wild: uncommon in the Ashtray Wastes (an overworld biome added by CobbleEffort: Kanto). It learns Flint Snap at level 17. | Celebrated for its signature metallic clink, Zippolt can keep its tiny flame alive even in the middle of a fierce gale. |
| 3113 | **Snuffel** | Normal | Pickup / Run Away / Aroma Veil (hidden) | 70 / 60 / 55 / 60 / 55 / 80 | 1'0" (0.3 m) / 2.5 kg | Wild: common in the Ashtray Wastes (an overworld biome added by CobbleEffort: Kanto). It learns Sneeze Fit at level 17. | Snuffel stores pulverized herbs in tiny pouches near its snout. A single pinch wakes it up instantly from hibernation. |
| 3114 | **Cartelord** | Grass / Dark | Hooked / Intimidate / Prankster (hidden) | 95 / 115 / 90 / 85 / 80 / 65 | 5'11" (1.8 m) / 52 kg | Evolve Curedrake at level 38 while it holds a King's Rock or a Relic Coin (the item is used up). Wild: rare in the Ashtray Wastes (an overworld biome added by CobbleEffort: Kanto). Its ability Hooked keeps any Pokémon that touches it from switching out on the next turn. | Cartelord controls vast swaths of farmland. Once a Pokémon gets a taste of the sweet nectar it produces, it refuses to eat anything else. |
| 3115 | **Nicodrake** | Dragon / Poison | Pressure / Aroma Veil (hidden) | 100 / 100 / 90 / 130 / 90 / 90 | 8'6" (2.6 m) / 90 kg | Wild: ultra-rare in the Ashtray Wastes (an overworld biome added by CobbleEffort: Kanto), level 60-70. It learns Alkaloid Roar at level 40. | Ancient murals depict shamans summoning Nicodrake through ceremonial braziers to commune with spirits and sharpen their minds. |
| 3116 | **Hopsprout** | Grass | Aromatic Harvest / Chlorophyll / Sweet Veil (hidden) | 45 / 40 / 50 / 60 / 60 / 50 | 1'4" (0.4 m) / 0.9 kg | Wild: common in the Liquor Meadows (an overworld biome added by CobbleEffort: Kanto 0.8.0). Its ability Aromatic Harvest heals it and its allies a little every turn in sun or rain. Evolves into Maltwort at level 18. | Brewers prize Hopsprout for the bitter, floral oils on its petals. When frightened, it releases a musky scent that puts predators to sleep. |
| 3117 | **Flambéer** | Fire / Water | Flash Fire / Water Absorb / Levitate (hidden) | 70 / 50 / 70 / 115 / 90 / 85 | 2'0" (0.6 m) / 4 kg | Wild: uncommon in the Liquor Meadows (an overworld biome added by CobbleEffort: Kanto 0.8.0). It learns Blue Ignition at level 20. | Its liquid body is so pure and volatile that a single spark sets its surface ablaze with a cool, ghost-blue flame. |
| 3118 | **Sakekoi** | Water | Warm Infusion / Swift Swim / Serene Grace (hidden) | 80 / 60 / 75 / 95 / 105 / 75 | 2'0" (0.6 m) / 11 kg | Wild: uncommon, swimming in its whisky-coloured ponds and lakes, in the Liquor Meadows (an overworld biome added by CobbleEffort: Kanto 0.8.0). Its ability Warm Infusion raises its Sp. Atk when a Fire-type move hits it and thaws its frozen party. | Sakekoi thrives in steaming mountain springs. Locals believe a visit from one brings prosperity, harmony, and a bountiful rice harvest. |
| 3119 | **Joltini** | Electric / Fairy | Motor Drive / Static / Prankster (hidden) | 60 / 50 / 60 / 105 / 80 / 120 | 2'0" (0.6 m) / 0.8 kg | Wild: uncommon in the Liquor Meadows (an overworld biome added by CobbleEffort: Kanto 0.8.0). It learns Zest Shock at level 17. | Joltini vibrates at high frequencies, creating static sparks along its rim. One sip of its electrified nectar can keep a trainer awake for three days. |
| 3120 | **Ontherox** | Ice / Rock | Slow Melt / Sturdy / Ice Body (hidden) | 95 / 110 / 130 / 45 / 80 / 30 | 4'3" (1.3 m) / 320 kg | Wild: rare in the Liquor Meadows (an overworld biome added by CobbleEffort: Kanto 0.8.0). Its ability Slow Melt halves super-effective Fire damage, and a Fire hit slicks the ground, lowering its foes' Speed. | Unlike normal ice, Ontherox is forged under immense pressure, making it so dense that it clinks like solid stone and takes weeks to thaw. |
| 3121 | **Brawlerry** | Grass / Fighting | Frothy Guard / Guts / Iron Fist (hidden) | 110 / 120 / 95 / 65 / 80 / 65 | 4'7" (1.4 m) / 135 kg | Evolve Maltwort at level 36 while it knows Barroom Blitz. Wild: rare in the Liquor Meadows (an overworld biome added by CobbleEffort: Kanto 0.8.0). It learns Barroom Blitz at level 17. | Brawlerry loves noisy taverns and friendly sparring. Though it stumbles unpredictably when dizzy, its wild haymakers hit with devastating force. |
| 3122 | **Absinthia** | Poison / Psychic | Corrosion / Synchronize / Magic Bounce (hidden) | 70 / 50 / 65 / 115 / 95 / 100 | 2'7" (0.8 m) / 3 kg | Wild: uncommon, at night, in the Liquor Meadows (an overworld biome added by CobbleEffort: Kanto 0.8.0). It learns Green Muse at level 17. | Artists in ancient cities sought out Absinthia for inspiration, though staring too long into its swirling emerald eyes causes vivid hallucinations. |
| 3123 | **Agavolem** | Ground / Grass | Rough Skin / Sand Veil / Sap Sipper (hidden) | 100 / 115 / 110 / 55 / 75 / 40 | 5'11" (1.8 m) / 290 kg | Wild: uncommon in the Liquor Meadows (an overworld biome added by CobbleEffort: Kanto 0.8.0). It learns Roast & Press at level 17. | Agavolem spends decades absorbing desert sunlight into its spiky core. When baked by volcanic heat, its sap turns into a sweet, fiery nectar. |
| 3124 | **Corkscrew** | Flying / Steel | Super Luck / Skill Link / Technician (hidden) | 60 / 100 / 80 / 45 / 60 / 120 | 1'8" (0.5 m) / 2.2 kg | Wild: uncommon in the Liquor Meadows (an overworld biome added by CobbleEffort: Kanto 0.8.0). It learns Pop Off at level 17. | Corkscrew spins rapidly to bore through wooden casks and dense tree bark. The sound of it taking flight echoes like a popping bottle. |
| 3125 | **Sommelgeist** | Psychic / Ghost | Aged Vintage / Cursed Body / Magic Bounce (hidden) | 65 / 45 / 65 / 95 / 95 / 75 | 4'7" (1.4 m) / 0.1 kg | Wild: rare, at night, in the Liquor Meadows (an overworld biome added by CobbleEffort: Kanto 0.8.0). Its ability Aged Vintage raises a random stat at the end of every turn it stays in battle. | Sommelgeist haunts centuries-old underground cellars, judging the quality of buried casks and guarding rare vintages from thieves. |
| 3126 | **Meadbee** | Bug / Fairy | Honey Gather / Sweet Veil / Friend Guard (hidden) | 75 / 80 / 65 / 60 / 80 / 90 | 1'4" (0.4 m) / 1.2 kg | Wild: common, by day, in the Liquor Meadows (an overworld biome added by CobbleEffort: Kanto 0.8.0). It learns Nectar Toast at level 21. | Ancient warriors celebrated victories alongside swarms of Meadbee, whose fermented honey was said to grant courage and song. |
| 3127 | **Peatling** | Rock / Fire | Smoky Cask / Flame Body / White Smoke (hidden) | 75 / 85 / 105 / 80 / 70 / 40 | 1'4" (0.4 m) / 26 kg | Wild: common in the Liquor Meadows (an overworld biome added by CobbleEffort: Kanto 0.8.0). Its ability Smoky Cask powers up its Fire and Poison moves and fills the field with smoke that stops stats being lowered. | Dug up from ancient coastal bogs, Peatling burns slowly for centuries, infusing nearby water springs with its distinct smoky flavor. |
| 3128 | **Spiritskull** | Ghost / Poison | Cursed Body / Levitate / Infiltrator (hidden) | 65 / 55 / 75 / 110 / 95 / 90 | 1'4" (0.4 m) / 3 kg | Wild: rare, at night, in the Liquor Meadows (an overworld biome added by CobbleEffort: Kanto 0.8.0). It learns Hangover at level 21. | Legend says Spiritskull forms inside abandoned bottles left on sunken ships. Those who drink from it experience vivid memories that aren't their own. |
| 3129 | **Caskade** | Water / Grass | Oak Maturation / Shell Armor / Harvest (hidden) | 105 / 75 / 120 / 65 / 95 / 30 | 3'3" (1 m) / 240 kg | Wild: common in the Liquor Meadows (an overworld biome added by CobbleEffort: Kanto 0.8.0). Its ability Oak Maturation doubles the effect of the Berry it holds and grows a new one two turns after it eats it. | Caskade wanders mountain trails for decades, allowing rainwater and wild berries to ferment inside its oaken shell into a prized elixir. |
| 3130 | **Stillforge** | Steel / Fire | High Proof / Heatproof / Steam Engine (hidden) | 90 / 75 / 115 / 130 / 90 / 40 | 8'6" (2.6 m) / 580 kg | Evolve Alembix at level 42 with a Fire-type Pokémon in the party. Wild: rare in the Liquor Meadows (an overworld biome added by CobbleEffort: Kanto 0.8.0). It learns Distill at level 17. | Engineered by master craftsmen, Stillforge boils impure water inside its copper belly and condenses it into pure, elemental energy. |
| 3131 | **Stumblepup** | Normal | Liquid Courage / Friend Guard / Tangled Feet (hidden) | 60 / 65 / 55 / 35 / 50 / 45 | 1'4" (0.4 m) / 7 kg | Wild: common in the Liquor Meadows (an overworld biome added by CobbleEffort: Kanto 0.8.0). Evolves into Kegguard at level 24. | Trained to rescue lost hikers in snowy passes, Stumblepup carries a warming tonic in its neck barrel—though it often spills half of it tripping over its own paws. |
| 3132 | **Kegguard** | Normal / Ice | Liquid Courage / Thick Fat / Tangled Feet (hidden) | 80 / 85 / 75 / 45 / 65 / 50 | 3'3" (1 m) / 64 kg | Evolve Stumblepup at level 24. It learns Warming Draught when it evolves. Wild: uncommon in the Liquor Meadows (an overworld biome added by CobbleEffort: Kanto 0.8.0). Evolves into Avalanche Hound at level 40 in a snowy area. | A sturdy, thick-furred mountain dog carrying a reinforced iron-banded cask under its chin. It braves blizzards to locate stranded travelers, sharing warming sips of its herbal tonic to thaw frozen limbs. |
| 3133 | **Bootlegger** | Dark | Pickpocket / Quick Feet / Prankster (hidden) | 50 / 60 / 45 / 45 / 45 / 75 | 1'4" (0.4 m) / 6 kg | Wild: common, at night, in the Liquor Meadows (an overworld biome added by CobbleEffort: Kanto 0.8.0). It learns Contraband Swap at level 22. Evolves into Moonshiner at level 34 at night. | A little smuggler that hauls a stolen jug through the woods at dusk. If it is caught, it plays dead until whoever caught it looks away, then bolts with whatever it can carry. |
| 3134 | **Moonshiner** | Dark | Pickpocket / Quick Feet / Prankster (hidden) | 75 / 105 / 70 / 80 / 70 / 105 | 4'3" (1.3 m) / 38 kg | Evolve Bootlegger at level 34 at night. It learns Knock Off when it evolves. Wild: rare, at night, in the Liquor Meadows (an overworld biome added by CobbleEffort: Kanto 0.8.0). | Moonshiner builds hidden stills deep in mountain forests, using reflective mirrors to hide its campfire smoke from patrolling Ranger Pokémon. |
| 3135 | **Bacchudrake** | Dragon / Fairy | Serene Grace / Sweet Veil (hidden) | 100 / 90 / 90 / 130 / 100 / 90 | 9'2" (2.8 m) / 110 kg | Wild: ultra-rare in the Liquor Meadows (an overworld biome added by CobbleEffort: Kanto 0.8.0), level 60-70. It learns Effervescent Roar at level 40. | Said to appear only once a century during the grandest autumn harvest, Bacchudrake's joyous roar turns ordinary river water into sparkling nectar. |
| 3136 | **Curedrake** | Grass / Poison | Alkaloid Sap / Chlorophyll / Stench (hidden) | 65 / 70 / 65 / 80 / 70 / 60 | 2'11" (0.9 m) / 14 kg | Evolve Nicotiny at level 22 in the sun (by day, while it isn't raining). It learns Golden Leaf Storm when it evolves. Wild: uncommon, by day, in the Ashtray Wastes (an overworld biome added by CobbleEffort: Kanto). Evolves into Cartelord at level 38 while it holds a King's Rock or a Relic Coin (the item is used up). | As its leaves mature, they turn a rich, golden-amber hue and curl inward like drying tobacco bundles. It hangs upside down from sturdy branches, slowly fermenting its internal sap into a potent, dizzying toxin. |
| 3137 | **Smolderstump** | Fire / Poison | Secondhand Haze / White Smoke / Stench (hidden) | 65 / 70 / 70 / 85 / 80 / 60 | 2'0" (0.6 m) / 12 kg | Evolve Emberbutt at level 20. It learns Ash Choke when it evolves. Wild: uncommon in the Ashtray Wastes (an overworld biome added by CobbleEffort: Kanto). Evolves into Cigarghast when a Dusk Stone is used on it. | Its papery armor has burned away almost entirely, leaving a jagged, ash-crusted torso and a thick collar of acrid gray smoke. It becomes grumpy and sluggish when wet, coughing out choking clouds of soot. |
| 3138 | **Modwing** | Electric / Flying | Cloud Chaser / Motor Drive / Gale Wings (hidden) | 60 / 50 / 65 / 90 / 65 / 100 | 2'4" (0.7 m) / 4.5 kg | Evolve Vapulon at level 25. It learns Twin-Coil Surge when it evolves. Wild: uncommon in the Ashtray Wastes (an overworld biome added by CobbleEffort: Kanto). Evolves into Subohmega when a Thunder Stone is used on it. | Bulkier and boxier than Vapulon, Modwing sports dual battery cells on its flanks and an adjustable airflow ring around its neck that whistles when it dives. |
| 3139 | **Subohmega** | Electric / Steel | Overclocked Coil / Lightning Rod / Steelworker (hidden) | 85 / 70 / 95 / 125 / 80 / 70 | 5'3" (1.6 m) / 145 kg | Use a Thunder Stone on Modwing. It learns Flash Cannon when it evolves. Wild: rare in the Ashtray Wastes (an overworld biome added by CobbleEffort: Kanto). | A heavy, industrial-grade mechanical falcon constructed from brushed stainless steel and glowing resistance coils. Its chest glows cherry-red before it unleashes colossal, storm-sized plumes of electrified vapor. |
| 3140 | **Maltwort** | Grass / Fairy | Fermentation / Sweet Veil / Aroma Veil (hidden) | 70 / 65 / 70 / 75 / 75 / 50 | 2'7" (0.8 m) / 32 kg | Evolve Hopsprout at level 18. It learns Yeast Bubble when it evolves. Wild: uncommon in the Liquor Meadows (an overworld biome added by CobbleEffort: Kanto 0.8.0). It learns Barroom Blitz at level 30, and evolves into Brawlerry at level 36 once it knows it. | A bubbling, copper-kettle-shaped creature with sprouting barley ears for arms and a crown of frothy white foam. It hums softly as it warms its internal sugars, attracting sweet-toothed Pokémon from miles around. |
| 3141 | **Avalanche Hound** | Normal / Fighting | Alpine Spirit / Thick Fat / Liquid Courage (hidden) | 105 / 115 / 90 / 60 / 80 / 70 | 5'11" (1.8 m) / 160 kg | Evolve Kegguard at level 40 in a snowy area. It learns Close Combat when it evolves. Wild: rare in the Liquor Meadows (an overworld biome added by CobbleEffort: Kanto 0.8.0). | A massive, heroic canine wearing two heavy oak barrels strapped across its broad shoulders like cannon pods. It charges through ten-foot snowdrifts effortlessly, launching pressurized blasts of warming tonic to shatter ice walls. |
| 3142 | **Copperpot** | Steel | Heatproof / Light Metal / Water Absorb (hidden) | 55 / 45 / 70 / 60 / 50 / 30 | 1'4" (0.4 m) / 18 kg | Wild: common in the Liquor Meadows (an overworld biome added by CobbleEffort: Kanto 0.8.0). Evolves into Alembix at level 26. | A small, round, riveted copper kettle with stubby legs and a whistling lid. It collects morning dew and rainwater inside its hollow body, keeping it remarkably pure. |
| 3143 | **Alembix** | Steel / Water | Condenser / Heatproof / Water Absorb (hidden) | 70 / 55 / 90 / 90 / 75 / 35 | 3'3" (1 m) / 82 kg | Evolve Copperpot at level 26. It learns Condense when it evolves. Wild: uncommon in the Liquor Meadows (an overworld biome added by CobbleEffort: Kanto 0.8.0). Evolves into Stillforge at level 42 with a Fire-type Pokémon in the party. | It grows a long, gracefully curved swan-neck pipe from its head that coils into a cooling tank on its back. It constantly drips crystal-clear distilled water from its spout, purifying polluted ponds wherever it walks. |
| 3144 | **Hopple** | Normal | Run Away / Pickup / Friend Guard (hidden) | 45 / 50 / 40 / 30 / 40 / 75 | 1'4" (0.4 m) / 3 kg | Wild: common in plains, grasslands and forests. Family form: with three or more Hopples in your party, open the interaction wheel on a Hopple that knows Call of the Den and choose Call of the Den. Every Hopple in the party fuses into one Rabbrute (needs CobbleEffort: Kanto 0.10.0 or later). | A timid little rabbit that is never far from its den. When one is in danger it thumps the ground, and its whole family comes running. |
| 3145 | **Rabbrute** | Normal / Fighting | Guts / Iron Fist / Scrappy (hidden) | 125 / 150 / 110 / 40 / 85 / 90 | 262'6" (80 m) / 999.9 kg | Hopple's family form: with three or more Hopples in your party, use Call of the Den from the interaction wheel of a Hopple that knows it (CobbleEffort: Kanto 0.10.0+). All the party's Hopples fuse into one Rabbrute, permanently. It isn't found in the wild. | The family form of Hopple. When a den is threatened, its Hopples pile into one another and fuse into a titan as tall as a mountain; every white tuft on it is a little face, and every red speck an eye watching over the family. |
| 3146 | **Chawp** | Fighting | Inner Focus / Guts / Scrappy (hidden) | 40 / 50 / 45 / 25 / 45 / 45 | 2'0" (0.6 m) / 18 kg | Wild: uncommon in hills, mountains and plains; common around dojos. Evolves at level 20: into Sawk if its Attack is higher than its Defence, into Throh if its Defence is higher, and into Kiq if they're equal (like Tyrogue). | It picks fights with anything bigger than itself just to prove how tough it is, and it never stays down. Whether it trains its strikes, its throws or its kicks decides what it becomes. |
| 3147 | **Kiq** | Fighting | Limber / Inner Focus / Mold Breaker (hidden) | 75 / 115 / 75 / 30 / 75 / 95 | 4'7" (1.4 m) / 52 kg | Evolve Chawp at level 20 when its Attack and Defence are equal. Wild: rare in hills and mountains, uncommon around dojos. Gi form (Fighting/Ice): use a Master's Gi on it. | The kickboxer of the trinity it forms with Sawk and Throh. It keeps its guard up at all times and fights only with its legs; one of its kicks can snap a tree trunk clean through. |
| 3148 | **Tardigrub** | Water / Bug | Cryptobiosis (its own: once per battle, a hit that would knock it out leaves it at 1 HP) / Water Veil / Shell Armor (hidden) | 60 / 45 / 70 / 30 / 50 / 25 | 1'4" (0.4 m) / 12 kg | Wild: common in swamps, rivers and lakes, and in lush caves. Evolves into Aristograd at level 35, learning Grub Volley. | It lives in damp moss and puddles. When the water dries up it curls into a husk and waits, for years if it must; a single drop of rain brings it back to life. |
| 3149 | **Aristograd** | Water / Bug | Cryptobiosis (its own: once per battle, a hit that would knock it out leaves it at 1 HP) / Water Veil / Shell Armor (hidden) | 105 / 95 / 115 / 55 / 95 / 50 | 5'3" (1.6 m) / 265 kg | Evolve Tardigrub at level 35. It learns Grub Volley when it evolves. Wild: rare in swamps and rivers. | It carries its young in four pods in its back. In battle it fires them at its foes two at a time; the little ones bounce off, scurry back and climb in again, thrilled. |
| 3150 | **Sparkling** | Electric / Flying | Murmuration (its own: from level 20, while above a quarter of its HP, it calls its flock and fights in its Swarm Form) | 45 / 25 / 20 / 30 / 25 / 45 | 1'0" (0.3 m) / 3 kg | Wild: common in plains, grasslands and forests, and everywhere during thunderstorms. Swarm Form: in battle, from level 20, while its HP is above a quarter, its ability Murmuration calls its flock and it becomes a ~20-block-tall bird made of thousands of Sparklings (like Wishiwashi). | Alone it is a timid little bird that sparks when startled. When danger comes it calls, and thousands of Sparklings pour out of the sky and fly as one giant bird, crackling with their combined charge. |
| 3159 | **Ufly** | Bug / Psychic | Neon Swarm (its own: from level 20, while above a quarter of its HP, it calls its swarm and fights in its Swarm Form) | 40 / 25 / 35 / 45 / 35 / 50 | 1'4" (0.4 m) / 2 kg | Wild: common at night in plains, grasslands, swamps and forests, and everywhere on new-moon nights. Swarm Form: in battle, from level 20, while its HP is above a quarter, its ability Neon Swarm calls its swarm and it becomes a ~10-block flying saucer made of thousands of Uflys (like Wishiwashi). | On moonless nights strange lights hover over the fields and vanish: a single Ufly's glow is faint, but when it calls, its swarm gathers into a great humming saucer of neon light. |
| 3160 | **Stackid** | Rock | Sturdy / Rock Head / Stamina (hidden) | 50 / 55 / 85 / 25 / 40 / 20 | 2'0" (0.6 m) / 40 kg | Wild: common on mountains, hills, highlands and stony shores. Evolves into Stackoulder at level 20. | Every stone in its stack has a face and a mood of its own, and they squabble constantly. Travellers who find one standing by a mountain path add a pebble to the top for luck; it pretends not to notice. |
| 3161 | **Stackoulder** | Rock | Sturdy / Rock Head / Stamina (hidden) | 70 / 80 / 110 / 35 / 60 / 30 | 3'7" (1.1 m) / 145 kg | Evolve Stackid at level 20. Wild: uncommon on mountains, hills and highlands. Evolves into Piloulder at level 40. | It never drops the stones it balances, not even in battle. Its sense of balance is so fine that it can feel an earthquake coming a whole day before it strikes. |
| 3162 | **Piloulder** | Rock | Sturdy / Rock Head / Stamina (hidden) | 95 / 125 / 140 / 45 / 80 / 30 | 8'2" (2.5 m) / 410 kg | Evolve Stackoulder at level 40. Wild: rare on mountains and highlands. | It stands for years on high ridges, so still that it is mistaken for a stone marker. Lost travellers who follow the way its arms point always find their path home. |
| 3163 | **Fridgimp** | Ice / Dark | Prankster / Snow Cloak / Slush Rush (hidden) | 50 / 65 / 45 / 55 / 45 / 75 | 2'0" (0.6 m) / 9 kg | Wild: uncommon in snowy biomes at night, and on mountain peaks. Evolves into Freelzebub at level 45 while it's snowing (rain in a freezing biome). | Its nose is red from frostbite, and it is very proud of it. It creeps into houses on snowy nights to put out the fires and pinch the warm socks drying by the hearth. |
| 3164 | **Freelzebub** | Ice / Dark | Prankster / Snow Cloak / Slush Rush (hidden) | 80 / 115 / 75 / 95 / 75 / 105 | 7'10" (2.4 m) / 78 kg | Evolve Fridgimp at level 45 while it's snowing. Wild: rare on peaks and glaciers at night. | A frost devil said to ride the first blizzard of winter down from the mountains. Its grin is the last warmth a lost traveller sees; where it walks, ponds freeze solid in a single night. |
| 3165 | **Awkwaddle** | Ice / Water | Swift Swim / Slush Rush / Water Veil (hidden) | 55 / 45 / 50 / 50 / 50 / 35 | 1'8" (0.5 m) / 12 kg | Wild: common on snowy beaches, frozen rivers and oceans, and in snowy biomes. Evolves into Waddical at level 33, learning Wave Crash. | It can't swim yet, so it never takes off its swim ring and goggles. It slips over on the ice all the time, and sweats with nerves even in a blizzard. |
| 3166 | **Waddical** | Ice / Water | Swift Swim / Slush Rush / Water Veil (hidden) | 85 / 95 / 70 / 80 / 70 / 100 | 5'11" (1.8 m) / 52 kg | Evolve Awkwaddle at level 33. Wild: rare on snowy beaches and frozen oceans. | It rides the freezing waves on a board of clear ice it carves itself, faster than any boat. The more dangerous the swell, the louder it whoops. |
| 3167 | **Fluffear** | Normal | Fluffy / Cute Charm / Fur Coat (hidden) | 60 / 40 / 50 / 50 / 60 / 40 | 2'0" (0.6 m) / 4 kg | Wild: common in snowy biomes. Evolves into Coateary at level 20, learning Psybeam. | The fluffy puffs on its ears keep out the cold and the noise alike. It burrows into snowdrifts to nap, and only its ear puffs poke out. |
| 3168 | **Coateary** | Normal / Psychic | Fluffy / Cute Charm / Fur Coat (hidden) | 95 / 55 / 90 / 80 / 100 / 50 | 6'7" (2 m) / 30 kg | Evolve Fluffear at level 20. Wild: uncommon in snowy biomes. | Its fur grows so long that it wraps it round itself like a great coat. It reads the thoughts of those lost in the cold and leads them home, wrapping the smallest in a loop of its fur. |
| 3169 | **Squirmlet** | Bug | Swarm / Hydration / Sticky Hold (hidden) | 45 / 40 / 45 / 45 / 40 / 35 | 1'0" (0.3 m) / 2.5 kg | Wild: common in jungles, swamps and bamboo forests, and in forests while it rains. Evolves into Nozzlurm at level 18, learning Water Pulse. | It hides in damp leaf litter and only comes out after the rain. When it is startled, it squirts a thread of sticky goo from its little hose of a snout, then scurries away while its attacker struggles. |
| 3170 | **Nozzlurm** | Bug / Water | Swarm / Hydration / Sticky Hold (hidden) | 65 / 60 / 65 / 80 / 60 / 55 | 2'11" (0.9 m) / 21 kg | Evolve Squirmlet at level 18. Wild: uncommon in jungles, swamps and bamboo forests. Evolves into Onychydra at level 40, learning Dragon Pulse. | It aims its long nozzle like a hose and sprays jets of water or glue with pinpoint accuracy. A whole swarm can glue a tree's worth of Bug Pokémon in place before they know they have been seen. |
| 3171 | **Onychydra** | Bug / Dragon | Hydrostatic (its own: its Water-type moves get the same-type bonus too) / Sticky Hold / Swarm (hidden) | 95 / 80 / 95 / 115 / 85 / 65 | 7'10" (2.4 m) / 165 kg | Evolve Nozzlurm at level 40, learning Dragon Pulse. Wild: rare in jungles and swamps while it rains. | Its body has no bones: the great water sacs along its neck and legs hold it up, and it fills them at rivers before a fight. One blast from its beak can knock a boulder off a cliff, or glue a flock of Flying Pokémon to the sky. |
| 3179 | **Iron Freeze** | Ice / Electric | Quark Drive | 80 / 60 / 95 / 125 / 160 / 70 | 5'11" (1.8 m) / 199 kg | Wild: very rare in frozen biomes (ice spikes, frozen peaks, snowy slopes). | A Pokémon resembling Regice, sketched in an expedition report about a glacier that hummed with current. Its crystal body is chilled close to absolute zero by the power racing through it, and the lights on its visor flash in a code no one has deciphered. |
| 3180 | **Iron Sentry** | Steel / Electric | Quark Drive | 80 / 95 / 135 / 95 / 135 / 50 | 6'3" (1.9 m) / 241 kg | Wild: very rare inside trial chambers. | A Pokémon resembling Registeel, said to be the guardian described in a report on a sealed vault. Its long red fingers can reach through steel walls, and it patrols the same corridors without rest, as if still following orders given by someone long gone. |
| 3181 | **Iron Tower** | Rock / Electric | Quark Drive | 80 / 135 / 160 / 55 / 90 / 70 | 5'7" (1.7 m) / 265 kg | Wild: very rare in badlands and on mountain peaks. | A Pokémon resembling Regirock, recorded in an old journal about a canyon that crackled with lightning. The pillars on its back store the charge for its huge fists, and one blow is said to shatter a boulder into glowing sand. |
| 3182 | **Iron Duality** | Dragon / Electric | Quark Drive | 110 / 100 / 70 / 120 / 70 / 120 | 6'11" (2.1 m) / 224 kg | Wild: very rare anywhere outdoors during a thunderstorm. | A Pokémon that seems to be Regieleki and Regidrago fused into one, described in a strange article about storm clouds that roared like dragons. The core does the thinking; the two heads at its sides do the biting, and they never stop crackling. |
| 3183 | **Iron Titan** | Normal / Fighting | Quark Drive | 110 / 150 / 110 / 70 / 100 / 110 | 12'2" (3.7 m) / 480 kg | Wild: very rare in ancient cities, deep underground. | A Pokémon resembling Regigigas, described in a report about a titan that woke in a city deep under the earth. It needs no warming up: the orb in its hand charges in an instant, and the rings on its chest light up one by one before it throws a punch. |
| 3184 | **Iron Dynamo** | Electric / Ground | Quark Drive | 70 / 115 / 75 / 115 / 65 / 150 | 5'3" (1.6 m) / 172 kg | Wild: very rare in dripstone caves. | A Pokémon resembling Regieleki, pictured in a dubious magazine story about a machine that drilled for lightning. Its drills bore through rock as it charges, and its hands and its little drone fly off on their own to fetch what it digs up. |
| 3185 | **Frigid Crest** | Ice / Fairy | Protosynthesis | 85 / 120 / 85 / 95 / 100 / 105 | 6'7" (2 m) / 54 kg | Wild: very rare in snowy forests and snowy taigas. | A Pokémon resembling Articuno, described in an old field journal about a frozen valley where a feathered beast stalked the snowdrifts. It fans its great plume to frighten rivals, and the air round its crest glitters with frost. |
| 3186 | **Shock Spine** | Electric / Fighting | Protosynthesis | 95 / 125 / 90 / 85 / 80 / 115 | 8'6" (2.6 m) / 230 kg | Wild: very rare in savannas and badlands while it rains. | A Pokémon resembling Zapdos, said to be the beast in a tale of lightning that walked on four legs. When it bristles, its fur and sail crackle with static, and its jaws snap shut with a thunderclap. |
| 3187 | **Molten Frill** | Fire / Dark | Protosynthesis | 95 / 85 / 85 / 125 / 105 / 95 | 7'3" (2.2 m) / 62 kg | Wild: very rare in volcanic biomes and badlands, and in the Nether's basalt deltas. | A Pokémon resembling Moltres, pictured in an occult magazine's story of a lizard that hunted on the slopes of a volcano. It flares its frill to blaze like a bonfire, dazzling prey before it strikes. |
| 3188 | **Iron Aurora** | Ice / Psychic | Quark Drive | 90 / 80 / 95 / 130 / 110 / 85 | 5'7" (1.7 m) / 64 kg | Wild: very rare at night on frozen peaks and glaciers. | A Pokémon resembling Articuno, sketched in a report about lights that danced over a frozen sea on a starless night. A galaxy swirls behind the glass of its belly, and its wings scatter frost that glows like an aurora. |
| 3189 | **Iron Tempest** | Electric / Steel | Quark Drive | 85 / 100 / 90 / 120 / 85 / 110 | 7'10" (2.4 m) / 82 kg | Wild: very rare on mountains and hills during thunderstorms. | A Pokémon resembling Zapdos, described in an expedition log about a storm that came down to fight. It folds its blazing wings round its prey like a cage, and its spear of a beak can pierce a steel plate. |
| 3190 | **Iron Pyre** | Fire / Electric | Quark Drive | 90 / 120 / 90 / 100 / 85 / 105 | 9'2" (2.8 m) / 76 kg | Wild: very rare in the Nether. | A Pokémon resembling Moltres, pictured in a dubious science magazine beside a story of a furnace that learned to fly. Its wings are hung with sheets of living flame, and its visor glows red as it hunts by heat. |
| 3191 | **Iron Sequencer** | Steel / Psychic | Quark Drive | 100 / 90 / 110 / 120 / 100 / 80 | 2'11" (0.9 m) / 82 kg | Wild: very rare inside strongholds. | A Pokémon resembling Mew, described in a lab notebook about a machine that read the genes of every Pokémon it met. It keeps samples in its chest and fires its sequencer to copy any move it has seen. |
| 3192 | **Genesis One** | Psychic / Normal | Protosynthesis | 110 / 100 / 100 / 100 / 100 / 90 | 2'0" (0.6 m) / 6 kg | Wild: very rare in lush caves. | A Pokémon resembling Mew, described in an expedition report about a cave where life itself was said to begin. The strands that spiral from its ring are said to hold the code of every Pokémon that has ever lived. |
| 3193 | **Iron Blast** | Psychic / Dark | Quark Drive | 96 / 110 / 90 / 150 / 100 / 134 | 5'7" (1.7 m) / 108 kg | Wild: very rare in End cities. | A Pokémon resembling Mewtwo, recorded in a classified report about a weapon built to surpass it. The plasma that drips from its armour is pure psychic power, and the orb on its fist can level a mountain. |
| 3194 | **Feral Mind** | Psychic / Rock | Protosynthesis | 116 / 140 / 100 / 110 / 94 / 120 | 7'3" (2.2 m) / 136 kg | Wild: very rare deep underground (below y -10). | A Pokémon resembling Mewtwo, described in an old journal about a wild beast that ruled a crystal cavern long before people came. Crystals grow from its fists wherever its power gathers, and its mane bristles when it is angry. |
| 3195 | **Iron Thunder** | Electric / Steel | Quark Drive | 90 / 105 / 85 / 125 / 80 / 105 | 7'3" (2.2 m) / 240 kg | Wild: very rare on plains and savannas during thunderstorms. | A Pokémon resembling Raikou, recorded in a report about a storm that marched across the plains on four legs. The pods on its back fire bolts of lightning that it steers with a twitch of its shoulders. |
| 3196 | **Iron Caldera** | Fire / Ground | Quark Drive | 115 / 125 / 95 / 90 / 70 / 95 | 8'6" (2.6 m) / 290 kg | Wild: very rare at night in volcanic biomes, deserts and badlands. | A Pokémon resembling Entei, described in an expedition log about a volcano that walked away from its crater. Lava pools wherever it stands, and the beams that lance from its mane can melt rock. |
| 3197 | **Iron Current** | Water / Fairy | Quark Drive | 100 / 75 / 120 / 100 / 115 / 80 | 7'3" (2.2 m) / 210 kg | Wild: very rare at night by rivers, lakes and beaches. | A Pokémon resembling Suicune, sketched in a report about a light that ran along a river at night and left the water crystal clear. Its tendrils of light purify anything they touch. |
| 3198 | **Proto Lugia** | Water / Dragon | Protosynthesis | 106 / 130 / 110 / 110 / 104 / 120 | 14'5" (4.4 m) / 220 kg | Wild: very rare at night over deep oceans. | A Pokémon resembling Lugia, described in an old sailor's log about a spined dragon that rose from the deep before a storm. Its claws are said to be able to tear a ship's hull in two. |
| 3199 | **Iron Storm** | Electric / Psychic | Quark Drive | 96 / 110 / 120 / 130 / 110 / 114 | 14'5" (4.4 m) / 330 kg | Wild: very rare over oceans during thunderstorms. | A Pokémon resembling Lugia, recorded in a report about a lighthouse that went dark when a machine flew out of a storm. The glowing panels on its armour store lightning for its wings. |
| 3200 | **Shimmer Wing** | Fire / Fairy | Protosynthesis | 116 / 140 / 90 / 100 / 124 / 110 | 10'6" (3.2 m) / 190 kg | Wild: very rare by day in cherry groves, flower forests and sunflower plains. | A Pokémon resembling Ho-Oh, described in an old book of legends about a rainbow-feathered beast that strutted through blossoming groves. Its plumage shimmers in seven colours in the sun. |
| 3201 | **Iron Radiance** | Fire / Psychic | Quark Drive | 96 / 110 / 90 / 150 / 110 / 124 | 11'2" (3.4 m) / 220 kg | Wild: very rare by day on mountain peaks and highlands. | A Pokémon resembling Ho-Oh, pictured in a dubious magazine story about a satellite that came down to roost on a mountain. The light from its wings is said to be bright enough to see from space. |
| 3202 | **Tangled Time** | Grass / Dragon | Protosynthesis | 110 / 110 / 90 / 110 / 90 / 90 | 3'3" (1 m) / 6 kg | Wild: very rare in mangrove swamps and dark forests. | A Pokémon resembling Celebi, described in an expedition journal about a forest where the trees grew in every direction at once. Lost in time, its eyes see two different ages of the world. |
| 3203 | **Iron Eon** | Steel / Psychic | Quark Drive | 80 / 90 / 95 / 130 / 90 / 125 | 6'7" (2 m) / 90 kg | Wild: very rare by day on mountains and peaks. | It flies at speeds almost too fast for the eye to follow, and the sonic boom of its passing clears the clouds from the sky. A report about it says its body makes all the energy it needs. |
| 3204 | **Eternal Wings** | Fairy / Psychic | Protosynthesis | 90 / 70 / 95 / 120 / 130 / 105 | 8'6" (2.6 m) / 52 kg | Wild: very rare at night on tropical islands and in meadows. | It flies through the sky surrounded by a powerful aura. Its presence is said to draw out good feelings in everyone nearby, and to make people believe whatever they wish to. |
| 3205 | **Pristine Aqua** | Water / Rock | Protosynthesis | 110 / 140 / 110 / 120 / 100 / 100 | 13'1" (4 m) / 380 kg | Wild: very rare in deep oceans while it rains. | A Pokémon resembling Kyogre, described in a sailor's tale of a clawed beast that churned the primeval seas. Its claws can rake the seabed into new trenches. |
| 3206 | **Iron Deluge** | Water / Electric | Quark Drive | 100 / 100 / 100 / 150 / 120 / 110 | 13'1" (4 m) / 420 kg | Wild: very rare at night in warm and lukewarm oceans. | A Pokémon resembling Kyogre, recorded in a report about a machine that surfaced in a warm sea and raised a thunderstorm out of a clear sky. Its glowing circuits draw power from the ocean itself. |
| 3207 | **Smoldering Crust** | Ground / Dragon | Protosynthesis | 110 / 150 / 140 / 90 / 90 / 100 | 9'10" (3 m) / 950 kg | Wild: very rare by day in badlands and deserts when it isn't raining. | A Pokémon resembling Groudon, described in an old explorer's journal about a crawling beast that left scorched furrows across the land. Heat pours from its back in shimmering waves. |
| 3208 | **Iron Magma** | Steel / Fire | Quark Drive | 100 / 140 / 130 / 120 / 90 / 100 | 11'2" (3.4 m) / 990 kg | Wild: very rare in the Nether's crimson forests and wastes. | A Pokémon resembling Groudon, recorded in a report about a furnace that walked out of the Nether. Magma flows through the seams of its armour, and its crystal claws never melt. |
| 3209 | **Ancient Rogue** | Fire / Dragon | Protosynthesis | 105 / 150 / 90 / 150 / 90 / 105 | 16'5" (5 m) / 200 kg | Wild: very rare high on mountain peaks (above y 140). | A Pokémon resembling Rayquaza, described in an old book of legends about a serpent of fire that ruled the sky before the ozone. Its fiery plumes leave trails of embers across the clouds. |
| 3210 | **Iron Ascent** | Dragon / Steel | Quark Drive | 105 / 140 / 110 / 140 / 90 / 105 | 15'9" (4.8 m) / 310 kg | Wild: very rare on the End's outer islands. | A Pokémon resembling Rayquaza, recorded in a report about a satellite that coiled itself into a ring above the world's edge. Its glass fins drink starlight to power its endless flight. |
| 3211 | **Scaled Acuity** | Dragon / Psychic | Protosynthesis | 85 / 85 / 120 / 105 / 120 / 75 | 2'4" (0.7 m) / 8 kg | Wild: very rare at night by frozen rivers, among ice spikes and on frozen peaks. | A Pokémon resembling Uxie, described in a scholar's notes about a being of coiled scales that slept beneath a frozen lake. Its eyes never open, yet it knows everything that happens around it. |
| 3212 | **Sparkling Verity** | Fairy / Psychic | Protosynthesis | 85 / 95 / 95 / 115 / 95 / 105 | 2'4" (0.7 m) / 7 kg | Wild: very rare by day along rivers. | A Pokémon resembling Mesprit, described in a traveller's diary about a grinning spirit that danced over a lake at dawn. Those it touched could not stop laughing, or weeping, for a whole day. |
| 3213 | **Sunken Valor** | Ghost / Psychic | Protosynthesis | 75 / 125 / 75 / 125 / 75 / 115 | 3'3" (1 m) / 6 kg | Wild: very rare at night in swamps. | A Pokémon resembling Azelf, described in a fisher's tale of a drowned spirit that rose from a still swamp. It is said to lend its courage to the lost, and to drag the cowardly down. |
| 3214 | **Proto-Dialga** | Rock / Dragon | Protosynthesis | 100 / 120 / 130 / 140 / 110 / 90 | 19'8" (6 m) / 750 kg | Wild: very rare at dawn on mountain peaks. | A Pokémon resembling Dialga, described in an ancient star chart as a dragon of living crystal that walked the mountaintops when time was young. The night sky moves within its body. |
| 3215 | **Iron Epoch** | Steel / Electric | Quark Drive | 100 / 110 / 120 / 150 / 110 / 100 | 19'0" (5.8 m) / 880 kg | Wild: very rare in the End's barrens. | A Pokémon resembling Dialga, recorded in a report about a machine that ticked like a clock at the end of the world. Lightning flies from its dial each time it counts another moment. |
| 3216 | **Proto-Palkia** | Water / Psychic | Protosynthesis | 90 / 120 / 100 / 150 / 120 / 110 | 15'9" (4.8 m) / 380 kg | Wild: very rare at dusk on mountain peaks. | A Pokémon resembling Palkia, described in an ancient star chart as a giant of rose crystal whose wings tore the sky open. Shards of other places drift around it wherever it stands. |
| 3217 | **Iron Expanse** | Water / Steel | Quark Drive | 90 / 130 / 110 / 140 / 100 / 120 | 15'1" (4.6 m) / 360 kg | Wild: very rare on the End's small islands. | A Pokémon resembling Palkia, recorded in a report about a machine that folded space around itself. The halo above it is a window onto a sky no one has ever seen. |
| 3218 | **Exiled Shade** | Ghost / Rock | Protosynthesis | 150 / 110 / 130 / 90 / 120 / 90 | 16'5" (5 m) / 900 kg | Wild: very rare in the deep dark. | A Pokémon resembling Giratina, described in an explorer's journal about a beast that crawled in the deepest caves under a mound of living shadow. Light dies wherever it passes. |
| 3219 | **Iron Renegade** | Ghost / Steel | Quark Drive | 140 / 120 / 120 / 120 / 100 / 90 | 17'1" (5.2 m) / 820 kg | Wild: very rare in the Nether's warped forests. | A Pokémon resembling Giratina, recorded in a report about a machine that broke out of a dimension where it had been sealed away. Wild energy bursts from its back when it is angered. |
| 3220 | **Burning Verdure** | Fire / Grass | Protosynthesis | 100 / 100 / 110 / 130 / 110 / 60 | 6'7" (2 m) / 480 kg | Wild: very rare in wooded badlands and windswept savannas. | A Pokémon resembling Heatran, described in an old forester's book about a burning beast whose legs were the stumps of a forest it had set alight. Moss and saplings regrow on its back. |
| 3221 | **Iron Forge** | Fire / Dark | Quark Drive | 90 / 130 / 110 / 120 / 90 / 70 | 6'7" (2 m) / 560 kg | Wild: very rare in the Nether's soul sand valleys. | A Pokémon resembling Heatran, recorded in a report about a furnace that walked out of a valley of souls. Its magma never cools, and its visor glows brighter the longer it fights. |
| 3222 | **Crescent Dream** | Psychic / Fairy | Protosynthesis | 100 / 80 / 110 / 100 / 120 / 80 | 9'2" (2.8 m) / 90 kg | Wild: very rare at night in cherry groves and groves. | A Pokémon resembling Cresselia, described in a cave painting of a great winged reptile that soared under the crescent moon. Sleepers it flew over were said to dream of flight. |
| 3223 | **Iron Crescent** | Psychic / Steel | Quark Drive | 110 / 70 / 130 / 90 / 130 / 60 | 8'6" (2.6 m) / 100 kg | Wild: very rare at midnight on snowy slopes and jagged peaks. | A Pokémon resembling Cresselia, recorded in a report about a satellite that circled a snowy summit at midnight. Its orbiting rings hum a tune that brings peaceful sleep. |
| 3224 | **Gleaming Tide** | Water / Rock | Protosynthesis | 100 / 100 / 110 / 100 / 100 / 100 | 2'0" (0.6 m) / 4 kg | Wild: very rare by day in warm oceans. | A Pokémon resembling Manaphy, described in a mariner's legend of a sea spirit with fins of coloured glass that guided ships home through the reefs. Its antennae glow with a warm pink light. |
| 3225 | **Iron Abyss** | Fairy / Water | Quark Drive | 100 / 80 / 100 / 120 / 110 / 100 | 2'0" (0.6 m) / 3 kg | Wild: very rare by day in deep oceans. | A Pokémon resembling Manaphy, recorded in a report about a jelly-like probe that drifted up from the deepest trench. Anyone it meets feels as though they have known it all their life. |
| 3226 | **Gnashing Night** | Dark / Dragon | Protosynthesis | 80 / 135 / 90 / 120 / 80 / 105 | 9'2" (2.8 m) / 120 kg | Wild: very rare at night in dark forests. | A Pokémon resembling Darkrai, described in a village elder's warning about a beast of shadow that prowled the forest on moonless nights. Its jaws were said to swallow dreams whole. |
| 3227 | **Iron Nightmare** | Dark / Electric | Quark Drive | 70 / 100 / 90 / 140 / 90 / 120 | 8'2" (2.5 m) / 110 kg | Wild: very rare in dark forests and old-growth pine taigas during thunderstorms. | A Pokémon resembling Darkrai, recorded in a report about a machine that appeared in a thunderstorm and left every sleeper nearby dreaming of static. Lightning arcs between its claws. |
| 3228 | **Bristle Horn** | Rock | Protosynthesis | 100 / 110 / 120 / 80 / 100 / 100 | 1'4" (0.4 m) / 8 kg | Wild: very rare by day in hills and meadows. Sky Forme: put Pink Petals in its cosmetic slot (Rock/Flying, faster; take them out to return). | A Pokémon resembling Shaymin, described in a herbalist's notes about a little horned creature whose bristles turned flowers to stone. Given a sprig of petals, it rose into the sky. |
| 3229 | **Iron Grace** | Grass / Fairy | Quark Drive | 100 / 80 / 110 / 120 / 110 / 90 | 1'8" (0.5 m) / 12 kg | Wild: very rare at night in flower forests. | A Pokémon resembling Shaymin, recorded in a report about a sealed garden that walked out of a flower field at night. Inside its dome, the air is always that of a spring morning. |
| 3230 | **Hallowed Wings** | Normal / Flying | Protosynthesis | 120 / 125 / 110 / 115 / 110 / 140 | 11'10" (3.6 m) / 380 kg | Wild: very rare at noon high on mountain peaks (above y 140). | A Pokémon resembling Arceus, described in the oldest of myths as the first being to take wing over the newborn world. Its golden wheel shines like the sun at noon. |
| 3231 | **Iron Deity** | Normal / Steel | Quark Drive | 120 / 120 / 130 / 120 / 130 / 100 | 15'1" (4.6 m) / 420 kg | Wild: very rare on the End's main island. | A Pokémon resembling Arceus, recorded in a report about a machine that stood at the heart of the End and claimed to have built the world. Its halo turns slowly, keeping the cosmos in order. |
| 3232 | **Lagging Luck** | Psychic / Poison | Protosynthesis | 100 / 90 / 100 / 120 / 100 / 90 | 2'0" (0.6 m) / 5 kg | Wild: very rare at night in mangrove swamps. | A Pokémon resembling Victini, described in an old book of superstitions as a sulking imp that brought losing streaks to anyone who annoyed it. It can't be bothered to grant anyone victory. |
| 3233 | **Iron Triumph** | Fire / Steel | Quark Drive | 90 / 120 / 100 / 100 / 90 / 100 | 2'11" (0.9 m) / 12 kg | Wild: very rare in the Nether's basalt deltas. | A Pokémon resembling Victini, recorded in a report about a machine that streaked across the Nether on legs of flame. Whoever it fights beside is said never to lose. |
| 3234 | **Galloping Gale** | Flying / Ghost | Protosynthesis | 80 / 100 / 80 / 125 / 90 / 105 | 7'3" (2.2 m) / 90 kg | Wild: very rare in windswept hills while it rains. | A Pokémon resembling Tornadus, described in herders' tales as a ghostly horse of storm cloud that galloped across the hills ahead of every gale. |
| 3235 | **Typhortra** | Dragon / Poison | Protosynthesis | 85 / 120 / 80 / 115 / 80 / 100 | 9'10" (3 m) / 160 kg | Wild: very rare in savannas during thunderstorms. | A Pokémon resembling Thundurus, described in an ancient chronicle as a dragon that crawled under a poisonous thundercloud. Its storms left whole valleys withered. |
| 3236 | **Eternal Overheating** | Fire / Flying | Protosynthesis | 100 / 120 / 100 / 150 / 120 / 90 | 11'2" (3.4 m) / 330 kg | Wild: very rare at noon in deserts. | A Pokémon resembling Reshiram, described in a desert people's legend as a feathered dragon whose wings burned for ever without being consumed. |
| 3237 | **Iron Engine** | Fire / Fairy | Quark Drive | 100 / 110 / 100 / 150 / 110 / 110 | 10'6" (3.2 m) / 360 kg | Wild: very rare in volcanic biomes. | A Pokémon resembling Reshiram, recorded in a report about a machine whose turbine tail roared over a volcano. The fire it breathes is said to purify whatever it touches. |
| 3238 | **Unstoppable Storm** | Electric / Flying | Protosynthesis | 100 / 150 / 120 / 100 / 100 / 110 | 10'6" (3.2 m) / 350 kg | Wild: very rare on mountains during thunderstorms. | A Pokémon resembling Zekrom, described in a mountain shrine's records as a dragon of thunderclouds that no wall, army or wind could ever stop. |
| 3239 | **Iron Boom** | Electric / Dark | Quark Drive | 110 / 150 / 120 / 100 / 100 / 100 | 9'10" (3 m) / 410 kg | Wild: very rare in badlands during thunderstorms. | A Pokémon resembling Zekrom, recorded in a report about a machine whose drum turbines spun up a storm over the badlands. Each step it takes thunders like a cannon. |
| 3240 | **Soaring Bounty** | Flying / Dragon | Protosynthesis | 89 / 125 / 90 / 115 / 80 / 101 | 7'3" (2.2 m) / 90 kg | Wild: very rare by day on stony peaks. | A Pokémon resembling Landorus, described in farmers' songs as a winged giant that soared over the peaks and scattered rich harvests wherever its shadow fell. |
| 3241 | **Whole Kyurem** | Ice / Dragon | Sheer Frost (its own: its moves ignore the target's ability, and making contact either way has a 30% chance to freeze the other Pokémon) | 120 / 150 / 90 / 150 / 100 / 90 | 11'10" (3.6 m) / 325 kg | Wild: very rare at night in glacial biomes. | The original dragon Pokémon, described in the oldest Unovan legend as a single great dragon of ice before it was ever split in three. Its frost freezes even the power of other Pokémon. |
| 3242 | **False Deity** | Ice / Dark | Protosynthesis | 125 / 130 / 90 / 130 / 90 / 95 | 11'2" (3.4 m) / 300 kg | Wild: very rare at night in snowy taigas. | A Pokémon resembling Kyurem, described in a frozen village's warnings as a shaggy beast that demanded worship as a god and froze those who refused. |
| 3243 | **Iron Utopia** | Ice / Psychic | Quark Drive | 110 / 100 / 110 / 140 / 110 / 90 | 9'10" (3 m) / 320 kg | Wild: very rare by day in tundras. | A Pokémon resembling Kyurem, recorded in a report about a machine that walked out of a blizzard promising a perfect, frozen world. Pink crystals drift around it wherever it goes. |
| 3244 | **Iron Resolve** | Water / Steel | Quark Drive | 90 / 110 / 100 / 110 / 80 / 90 | 4'7" (1.4 m) / 60 kg | Wild: very rare at night along rivers. | A Pokémon resembling Keldeo, recorded in a report about a small machine that patrolled a river at night, sword raised. Nothing could make it break its oath to protect the weak. |
| 3245 | **Stone Refrain** | Rock / Fighting | Protosynthesis | 100 / 128 / 90 / 77 / 77 / 128 | 2'0" (0.6 m) / 7 kg | Wild: very rare in lush caves. | A Pokémon resembling Meloetta, painted on cave walls dancing with a spear among hunters. Its booming chants were said to make the whole cave ring for days. |
| 3246 | **Iron Idol** | Steel / Fairy | Quark Drive | 100 / 77 / 77 / 128 / 128 / 90 | 2'0" (0.6 m) / 8 kg | Wild: very rare by day in cherry groves. | A Pokémon resembling Meloetta, recorded in a report about a machine that sang to crowds in a blossoming grove. Its songs are made of sounds no voice could ever reach. |
| 3247 | **Hewing Horn** | Bug / Rock | Protosynthesis | 75 / 130 / 110 / 85 / 90 / 110 | 4'11" (1.5 m) / 82 kg | Revive it from an Axe Fossil (found, rarely, by brushing the suspicious gravel round petrified spire stumps in forests and swamps) at a Restoration Tank. | A Pokémon resembling Genesect, revived from a fossil found in a petrified stump. Long before anyone rebuilt it, it was a living beetle that hewed down trees with its horn. |
| 3248 | **Iron Pilot** | Steel / Electric | Quark Drive | 80 / 110 / 90 / 130 / 90 / 100 | 5'11" (1.8 m) / 70 kg | Wild: very rare by day on jagged peaks. Drives (its cosmetic slot): a Blaze Rod makes it Steel/Fire, a Prismarine Shard Steel/Water and Blue Ice Steel/Ice, each with its own engine glow. | A Pokémon resembling Genesect, recorded in a report about a little robot that glided over the peaks under a great wing. Fitted with a different drive, its engines burn a different colour. |
| 3151 | **Kidlope** | Grass / Dark | Overgrow / Pickpocket (hidden) | 52 / 60 / 45 / 40 / 48 / 64 | 1'8" (0.5 m) / 8.5 kg | Wild: uncommon in forests at night (dark forests especially). Evolves into Shadelope at level 16. | A playful kid of the deep woods. It nibbles leaves until they grow into a ruff round its neck, and loves to steal shiny things from travellers, then bound away laughing. |
| 3152 | **Shadelope** | Grass / Dark | Overgrow / Pickpocket (hidden) | 67 / 80 / 60 / 52 / 60 / 86 | 3'7" (1.1 m) / 24 kg | Evolve Kidlope at level 16. Wild: rare in forests at night. Evolves into Ghillope at level 36, learning Bramble Ambush. | It hides its face behind its fur and keeps to the shadows, sulking. It only shows its single glaring eye when it springs out of the undergrowth to catch someone off guard. |
| 3153 | **Ghillope** | Grass / Dark | Overgrow / Pickpocket (hidden) | 86 / 118 / 82 / 66 / 78 / 100 | 5'11" (1.8 m) / 92 kg | Evolve Shadelope at level 36. It learns Bramble Ambush when it evolves. | It wraps itself in a cloak of leaves bound with vines and waits, perfectly still, in the deepest part of the woods. Poachers who enter its forest find their traps sprung and their packs empty. |
| 3154 | **Petroil** | Poison / Fire | Stench / Flame Body / Liquid Ooze (hidden) | 85 / 60 / 110 / 105 / 95 / 30 | 3'11" (1.2 m) / 180 kg | Use a Garbage Bag (a rare drop from Garbodor) on a CobbleEffortian Slugma. Wild: rarely, leading a band of Trubbish, at tar pits (CobbleEffort: Kanto) and near lava in badlands. | It hauls an old barrel on its back like a shell, and a band of Trubbish rides along with it wherever it goes. The oil it leaks catches fire at the slightest spark. |
| 3155 | **Dracomizer** | Dragon | Hustle / Rough Skin / Sand Rush (hidden) | 90 / 105 / 105 / 70 / 65 / 70 | 5'11" (1.8 m) / 190 kg | Put a Dracozolt or Dracovish in a CobbleEffort: Distortion DNA machine with a DNA Analyzer and a DNA Purifier beside it, pick Dracomizer at the Purifier and purify it (it keeps its level, nature and moves). | The Fossilized Drake's true owner. Its back is armoured with rows of plates, and it could knock over trees with its tail. Scientists stitched its lower half to other fossils for years. |
| 3156 | **Velozolt** | Electric | Volt Absorb / Static / Motor Drive (hidden) | 70 / 100 / 60 / 90 / 65 / 120 | 5'3" (1.6 m) / 31 kg | Put a Dracozolt or Arctozolt in a CobbleEffort: Distortion DNA machine with a DNA Analyzer and a DNA Purifier beside it, pick Velozolt at the Purifier and purify it (it keeps its level, nature and moves). | The Fossilized Bird's true owner: a swift raptor whose feathers stored static electricity. It ran down its prey across open plains, its crest crackling like a thundercloud. |
| 3157 | **Arctosaur** | Ice / Water | Water Absorb / Ice Body / Slush Rush (hidden) | 90 / 100 / 95 / 80 / 70 / 70 | 7'3" (2.2 m) / 210 kg | Put a Arctozolt or Arctovish in a CobbleEffort: Distortion DNA machine with a DNA Analyzer and a DNA Purifier beside it, pick Arctosaur at the Purifier and purify it (it keeps its level, nature and moves). | The Fossilized Dino's true owner: a long-necked sea reptile with a shark's head. It hunted beneath the ice of ancient seas and could freeze the water round its prey solid. |
| 3158 | **Dunclovish** | Water / Steel | Strong Jaw / Water Absorb / Swift Swim (hidden) | 90 / 110 / 115 / 60 / 70 / 60 | 6'7" (2 m) / 260 kg | Put a Dracovish or Arctovish in a CobbleEffort: Distortion DNA machine with a DNA Analyzer and a DNA Purifier beside it, pick Dunclovish at the Purifier and purify it (it keeps its level, nature and moves). | The Fossilized Fish's true owner: an armoured fish whose head is one great plate of steel. Its bite could shear through the shells of anything that lived in the ancient seas. |
<!-- newmons:end -->

![CobbleEffort's own Pokémon: the dentistry, coal butterfly, mantis and mummy lines, with shinies](docs/newmons_preview.png)

![The route-one Pokémon, regular and shiny](docs/newmons_route_one.png)

![The fossil Pokémon, regular and shiny](docs/newmons_fossils.png)

![Jerbolt and Mesmerboa, regular and shiny](docs/newmons_jerboa.png)

![Sharkindle, Forgnash and Magmalodon, regular and shiny](docs/newmons_landshark.png)

![Jormbuoy and Jorminous, regular and shiny](docs/newmons_jorm.png)

![Type: Error, regular and shiny](docs/newmons_typeerror.png)

![Tanhyll, regular and shiny](docs/newmons_tanhyll.png)

![Tikimp and Tikilla, regular and shiny](docs/newmons_tiki.png)

![Mousense and Sensarat, regular and shiny](docs/newmons_sense.png)

![Gigantler, regular and shiny](docs/newmons_gigantler.png)

![Assoulsect, regular and shiny](docs/newmons_assoulsect.png)

![Capybrute, regular and shiny](docs/newmons_capybrute.png)

![Writhing Rot, regular and shiny](docs/newmons_writhingrot.png)

![Wrapiglet and Croissoar, regular and shiny](docs/newmons_blanket.png)

![Minnolith and Placofin, regular and shiny](docs/newmons_minnow.png)

![Scorpaddle and Pterygant, regular and shiny](docs/newmons_eurypterid.png)

![Obubby and Mumossum, regular and shiny](docs/newmons_possum.png)

![Aetherim: normal, shiny and eight of its type forms](docs/newmons_aetherim.png)

![Incl, Incwell and Calligrimm: front, side and shiny](docs/newmons_ink.png)

![Ignitemare: front, side and shiny](docs/newmons_steed.png)

![Regideity: front, side and shiny](docs/newmons_regideity.png)

![Pinlet, Pinnant and Pennacrest: front, back and shiny](docs/newmons_pinbird.png)

![A pinbird nest: a rocky crag with a hay nest on top](docs/nest_pinbird.png)

![Lesbeon: front, side and shiny](docs/newmons_lesbeon.png)

![Ibuprofeon: front, side and shiny](docs/newmons_ibuprofeon.png)

![Tyrucrab, Crabgron and Primaclaw: front, back and shiny](docs/newmons_mimic_crab.png)

## CobbleEffort regional forms

Existing Pokémon lines with a form of their own, like Cobblemon's Alolan or Galarian forms: the aspect
`cobbleeffortian` (e.g. `/pokespawn caterpie cobbleeffortian`), the form "CobbleEffort", on Cobblemon's own models with
new textures, types, abilities, moves and Pokédex entries. Each evolves into the next CobbleEffort form, or (like
Sirfetch'd) into a Pokémon of its own.

**The Caterpie line** (Bug/Poison), after the CobbleEffort Caterpie art by **@MerphISC**: inspired by toxic wild
caterpillars that wear vibrant colours to warn predators away. Caterpie is purple with a pink forked feeler, a cream
belly and a curled yellow tail tip (Poison Point / Run Away; learns Poison Sting); Metapod's purple shell is studded with
bright yellow warning spots (Poison Point / Shed Skin; Acid Armor); Butterfree has violet wings with dark veins and
yellow warning spots, a plum body and yellow eyes (Poison Touch / Tinted Lens; Acid Spray, Venoshock, Sludge Bomb,
Toxic, Toxic Spikes and Quiver Dance). Caterpie is common in jungles, swamps, flower forests and dark forests, Metapod
uncommon and Butterfree rare there. Shiny: electric blue with orange.

![The CobbleEffort Caterpie line: Cobblemon's original, the CobbleEffort form and its shiny](docs/regional_caterpie.png)

**Mudbray** (Dark), after the art by **@wescos_region**: an emo Mudbray. Near-black with white skeleton markings (ribs,
spine, breastbone and leg bones), a white skull face with red eyes, a black side-swept fringe with a purple streak,
purple inner ears and a black tail with red X marks. Moody / Stamina, hidden Inner Focus; Bite, Fake Tears, Assurance,
Night Slash, Sucker Punch, Dark Pulse and Foul Play in place of its Ground moves. Uncommon in dark forests, badlands and
spooky biomes. At level 30 it evolves into **Ignitemare** (Dark/Fire, #3057, above). Shiny: crimson-black with blue
marks.

![The CobbleEffort Mudbray: Cobblemon's original, the CobbleEffort form (front and side) and its shiny](docs/regional_mudbray.png)

**The Tentacool line** (Water/Dark), deep-sea squids after the art the user shared, on squid models of their own (the
first CobbleEffort forms that replace Cobblemon's model). Tentacool is a little squid with a purple mantle dotted with
glowing blue ring photophores and a spiky tip, a yellow head speckled blue with big slit-pupilled eyes, short arms and two
long tentacles ending in hooked ring clubs; Tentacruel is a big squid with a long finned mantle, great eyes under heavy
brows, eight arms whose blue tips glow like a firefly squid's and two long tentacles with hook-lined clubs. Illuminate or
Suction Cups, hidden Sniper; their poison moves become Bite, Snarl, Sucker Punch, Night Slash, Dark Pulse, Confuse Ray and
Octazooka (plus Crunch, Foul Play, Taunt and Nasty Plot by TM). They live in the dark depths of deep oceans (underwater,
mostly where little light reaches): Tentacool uncommon, Tentacruel rare. Tentacool evolves at level 30. Shiny: a crimson
mantle with a pale peach head and arms.

![The CobbleEffort Tentacool line: Cobblemon's Tentacool, the squid forms (front and back) and their shinies](docs/regional_tentacool.png)

**The Foongus line** (Grass/Steel), screw mushrooms after the art the user shared, on models of their own. Foongus has
a steel dome cap like a Phillips head screw (a cross slot on top, notched sides and a ring of rivets), a round white body
with swirly eyes and a cheery open mouth, two threaded screw shafts for arms and little copper feet; Amoonguss is a big
one with a broad screw-head cap over a hex nut collar and two long screw arms. Effect Spore or Iron Barbs, hidden
Regenerator; Toxic and Clear Smog become Gyro Ball and Mirror Shot (plus Metal Claw, Flash Cannon, Iron Defense, Iron
Head, Drill Run, Metal Sound, Smart Strike and Steel Roller by TM). They live underground: Foongus uncommon in deep
caves and common in abandoned mineshafts, Amoonguss rarer. Foongus evolves at level 39. Shiny: a brass screw.

![The CobbleEffort Foongus line: Cobblemon's Foongus, the screw forms (front and back) and their shinies](docs/regional_foongus.png)

**Kyogre, Groudon and Rayquaza**, the weather trio's CobbleEffort forms, on models of their own (no Primal Reversion or
Mega Evolution in these forms):

* **Kyogre** (Ground), the user's idea of Kyogre as a giant **mud fish**: a broad mud-brown whale body with a khaki
  belly, its back caked in dried mud cracked into plates and Kyogre's markings glowing ochre along its flanks and fins; a
  flat catfish head with long drooping barbels, mudskipper eyes bulging on top, four tail flukes, and great pectoral fins
  it drags itself over land on (it walks, unlike Kyogre). Drizzle, hidden Earth Eater; Origin Pulse becomes Thousand
  Waves, Aqua Ring Shore Up, Hydro Pump Earth Power, Water Spout Earthquake (plus Mud Shot, High Horsepower, Stealth
  Rock, Spikes and more). Ultra-rare in swamps and mangroves, only while it rains. Shiny: grey clay with teal veins.
* **Groudon** (Steel/Fire), after the regional Groudon art by **Hoops and Hiphop**: a hunched titan in white steel
  armour joined by glowing red seams, a slatted steel visor over its red face, black cheek guards, a slate-blue chest,
  white gauntlets with black claws and a bolted bronze tail curling up to a crescent blade. Drought, hidden Steelworker;
  Precipice Blades becomes Gigaton Hammer, Earthquake Heavy Slam, Earth Power Flash Cannon, Fissure Steel Beam, Mud Shot
  Metal Claw (plus Iron Head, Iron Defense, Heat Crash and more), and it keeps Eruption and its fire moves. Ultra-rare in
  badlands by day and in the Nether. Shiny: gunmetal plates with blue-hot seams and a gold tail.
* **Rayquaza** (Flying), after **Pigeon Chop**'s art and the user's idea: far longer than Rayquaza and wound in coils.
  Its white front half is traced with glowing red hexagon chains, with a fiery crack across its chest, white blades fanning
  back from its shoulders and two red ribbons of hexagonal links streaming from its head; its black rear half, ringed with
  glowing yellow circles and red-rimmed hexagonal fins, coils two turns and more beneath it. Air Lock, hidden Gale Wings;
  Dragon Pulse becomes Sky Attack, Outrage Brave Bird, Dragon Dance Tailwind, Twister Gust (it keeps Dragon Ascent,
  Extreme Speed and Hurricane; plus Roost, Acrobatics and U-turn by TM). Ultra-rare on mountain peaks above y 150 and in
  the sky. Shiny: the halves swap (a black front with gold chains, white coils with red rings).

All three need Mega Showdown (in the mod stack), which adds Kyogre and Groudon to Cobblemon.

![The CobbleEffort Kyogre, Groudon and Rayquaza, and their shinies](docs/regional_hoenn.png)

**The Nidoran♂ line** (Fire/Dragon), after the user's "Kiruvian" regional Nidoran♂, Nidorino and Nidoking art (artist
not named), on models of their own: charcoal-black hides with glowing magma patches, white claws and orange-gold eyes.
Nidoran♂ has spiky fur, big ears edged in red, a glowing red mark over its eye, little fangs, red dorsal spines and a
big round magma-red rump; Nidorino a big round peach-lined ear, a translucent quartz horn, an open mouth of white fangs
and a dark-red chest plate; Nidoking is a huge hunched brute on massive forearms armoured in pale hexagonal stone at the
shoulders and elbows (and knees), with a row of translucent quartz crystals down its back, cream crescent ears, a
grimace of cream teeth and a long thick tail curving up. Flame Body / Rivalry, hidden Hustle (Nidoking: Sheer Force);
their poison moves become fire and dragon ones (Poison Sting Ember, Toxic Spikes Fire Spin, Toxic Will-O-Wisp, Poison
Jab Fire Fang, Poison Tail Dragon Tail, Sludge Bomb Flamethrower, Venoshock Dragon Breath), plus Dragon Breath, Flame
Charge, Dragon Claw and Dragon Rush by level and Fire Blast, Outrage, Dragon Pulse, Scale Shot and more by TM. Nidoran♂
is uncommon in badlands, savannas and volcanic biomes, Nidorino rare and Nidoking ultra-rare there. Nidoran♂ evolves at
level 16, Nidorino with a Moon Stone. Shiny: midnight blue with azure plates and cyan-glowing patches.

![The CobbleEffort Nidoran♂, Nidorino and Nidoking (top) and their shinies](docs/regional_nidoran.png)

### CobbleEffort Bulbasaur, Ivysaur and Venusaur (Grass/Psychic mushroom frogs)

After the art the user shared (artist not named): **Bulbasaur** is a squat teal mushroom frog with orange joint pads,
red-orange toes and gilled cream mushroom cones on its back; **Ivysaur** has grown cream, gilled mushroom flesh, a tall
speckled red cap and red cheek rings round its eyes; **Venusaur** is a massive mushroom beast under a cluster of
strawberry-red caps whose sparkles glow, with horn-cones, leaf sprigs and glowing red eyes. All three have their own
models. Grass/Psychic: their poison moves become psychic ones (Poison Powder Hypnosis, Sludge Bomb Psychic, Venoshock
Psybeam...), plus Confusion, Spore (egg) and Psychic/Psyshock/Dream Eater/Calm Mind by TM. Overgrow (hidden Effect
Spore); Venusaur's ability is **Slumbering Aura**: after it is sent out, every other Pokémon on the field falls asleep
at the end of that turn. Evolves at 16 and 32 like the originals. **Pick the CobbleEffort Bulbasaur as your starter**
on the new **CobbleEffort Regional** page of the starter screen; wild, they are rare in mushroom fields and dark
forests. Shiny: moonlit blue (aqua skin, violet pads, cobalt caps).

![The CobbleEffort Bulbasaur, Ivysaur and Venusaur: front, back and shiny](docs/regional_bulbasaur.png)

## CobbleEffort: Pokeizer (your own 3D models as Pokémon)

**CobbleEffort: Pokeizer** (`pokeizer/`, its own zip; needs Cobblemon 1.8.4 + Architectury API, not CobbleEffort)
adds the **Pokeizer** block. Right-click it, pick a model file from your game folder's `pokeizer_models` folder
(**.glb/.gltf** with colours and textures, **.obj** with its .mtl and textures, **.stl**, **.ply**; Blender's .blend and
.fbx must be exported as glTF or OBJ first), set which way is up, turn it to face you, choose the detail and number of
colours, and watch it turn in the preview (or coloured by bone). Your game voxelises it; the server's rule-based
rigger finds legs, head, arms, wings, tail and other parts, picks a **prefab** (biped, quadruped, floater, serpent:
each with idle, walk, battle, sleep, cry, move and faint animations, the same rig as our hand-built Pokémon) and
covers each part with Cobblemon-style boxes and shaded box-UV textures, plus a hue-turned shiny. The **builder**
suggests types (from its colours and shape), base stats (from its size and build), abilities, level-up/TM moves,
catch rate, growth, egg groups, spawns and a Pokédex entry; change any of it, set what it evolves into or from (any
species, or another creation), press **Create!**. The server checks everything against Cobblemon's registries and
saves the creation in the world: a data pack (species, spawns, evolutions, the Pokeizer Pokédex) and a resource pack
every player downloads when they join. Cobblemon loads species once per server, so a creation joins the game after
the world restarts (single player: Save and Quit and reopen). `/pokeizer list|info|delete`, operators'
`/pokeizer import <file>` (builds from `<world>/pokeizer/import/`), game rules `pokeizerOpsOnly`,
`pokeizerMaxPerPlayer`, `pokeizerMaxDetail`.

![Pokeizer test creations: biped, quadruped, winged floater, serpent and a Tripo export, normal / by bone / shiny](docs/pokeizer.png)

## CobbleEffort: Encore (singers and music discs)

**CobbleEffort: Encore** (`encore/`, its own zip; needs CobbleEffort: Distortion 0.17.0+, which adds the **Music** type
and listens to jukeboxes) adds **Melodroid** (#3249, Music), a plain grey singing robot born when Meloetta's song
echoed through a paradox rift into a scrapped machine. Send it out within **20 blocks of a jukebox playing an Encore
disc** and it resonates with the song; on its evolution song, Cobblemon offers the evolution. It has one evolution
per type, Music + that type, each inspired by a singing-synthesizer voice, with a signature move named after that
voice's song (Vocal Synth: its sound moves take its other type; or a type ability; hidden Punk Rock):

| # | Singer | Types | Inspired by | Evolution song / signature move |
|---|---|---|---|---|
| 3250 | Mikumarine | Music/Water | Hatsune Miku | World is Mine |
| 3251 | Tetoblaze | Music/Fire | Kasane Teto | Birdbrain |
| 3252 | Neruvolt | Music/Electric | Akita Neru | Gocha Gocha Urusee! |
| 3253 | Kaitofrost | Music/Ice | KAITO | Snowman |
| 3254 | Rintanium | Music/Steel | Kagamine Rin | Meltdown |
| 3255 | Lensect | Music/Bug | Kagamine Len | Paradichlorobenzene |
| 3256 | Lukariat | Music/Fighting | Megurine Luka | Double Lariat |
| 3257 | Meitoxin | Music/Poison | MEIKO | Evil Food Eater Conchita |
| 3258 | Vflorette | Music/Grass | v flower | Goodbye Declaration |
| 3259 | Gumiquake | Music/Ground | GUMI | Echo |
| 3260 | Akarigust | Music/Flying | Kizuna Akari | Kyofuu All Back |
| 3261 | Yukarimoon | Music/Psychic | Yuzuki Yukari | Tsukitabi |
| 3262 | Spectria | Music/Ghost | IA | Kagerou Days |
| 3263 | Gakudrake | Music/Dragon | Kamui Gakupo | Dancing Samurai |
| 3264 | Mayumare | Music/Dark | MAYU | Lies and Plushies |
| 3265 | Zunkotune | Music/Normal | Tohoku Zunko | Ai no Princess |
| 3266 | Lilyrock | Music/Rock | Lily | Collapsing Dystopia |
| 3267 | Kafairy | Music/Fairy | KAFU | Kyu-kurarin |
| 3268 | Fukashade | Music/Shadow | Fukase | Dead End Street |
| 3269 | Seeuprism | Music/Crystal | SeeU | I=Fantasy |
| 3270 | ??? | ??? | a secret | a secret disc |

**61 music discs**: three songs per voice (the first is its evolution song) and one secret disc. A stonecutter turns
any music disc into any Encore disc; singers drop their own discs; Melodroid very rarely drops the secret one. The
discs play **original stand-in tunes** composed by a program in each song's style (no real recordings are included);
the README explains how to put songs you own in with a resource pack. Music moves: Hum, Vocal Burst, Crescendo,
Beat Drop, Harmonize, Autotune. Music hits Ghost, Psychic, Dragon and Crystal for 2x and Steel, Rock and Music for
0.5x; Music Pokémon are weak to Dark, Ground and Steel and resist Normal, Fairy, Fighting and Music.

**Recording Studio (Encore 0.2.0): burn your own songs.** Encore is now a code add-on (Architectury, like
Distortion). Put MP3 or OGG files in `.minecraft/encore_music`, hold a **Blank Disc** (four coal round an amethyst shard
makes two, or any music disc in a stonecutter) and use the **Recording Studio** (amethyst, note block, amethyst /
planks, jukebox, planks / planks). Pick a song, give it a title and artist, and press Burn. The song uploads to the
server (stored with the world, named by its SHA-1) and the disc becomes a **Burned Disc** that plays it in any jukebox,
positioned at the jukebox, for everyone nearby; other players' games download it the first time they hear it, and the
jukebox stops when the song ends. Game rules `encoreUploads` and `encoreMaxUploadMb`; ops: `/encore import|tracks|disc|delete`.
MP3s are decoded by JLayer 1.0.1 (LGPL 2.1, bundled unmodified as a nested jar).

![The Encore singers](docs/encore.png)

## Digimon crossover (with CobbleEffort: Digital)

**Since CobbleEffort 0.97.0 the Digimon live in the CobbleEffort: Digital add-on** (same ids, so caught Digimon are
kept); CobbleEffort itself no longer ships them. Batch 2 (Digital 0.2.0) starts the new detail standard (the user's
call: much more detailed models): denser hand-built models (up to ~230 boxes, 4 texels a unit) on a shared body
(`_digibody.py`: separate pectorals, abs, deltoids, biceps, forearms, jointed fingers, knees, talons) and a detail
shader library (`_digidetail.py`: muscle masses, raised veins, smooth gold-trimmed plate armour, braided vines,
feathers, scales, riveted bronze, flames): Aircraft Carrier Whamon, Airdramon, Ajatarmon, Akatorimon, Albatusmon and
Aldamon. Models stay within the official designs.

![Digimon batch 2: Aircraft Carrier Whamon, Airdramon, Ajatarmon, Akatorimon, Albatusmon, Aldamon](docs/digimon_a2.png)

**The whole A section (CobbleEffort 0.98.0 / Digital 0.3.0)**: the other 73 Digimon wikimon lists under A, from
Algomon (Baby I) to Azhdarmon, at the same detail standard: every Algomon and Arkadimon stage, the X-Antibody
forms, the ten Ancient warriors, the Apollomon modes, all three Arresterdramon and the rest. New shared builders:
`_digibeast.py` (dinosaurs, quadrupeds, round bodies, feathered and membrane wings, hinged jaws with teeth) and a
tattered `cape()`. Their evolutions follow wikimon between the Digimon now in the game (e.g. Agumon can now become
Angemon or Ankylomon, Armadimon becomes Angemon, Ankylomon, Aquilamon, Arbormon or Archelomon). AnheiNüwashou is
known only from a silhouette, so it is modelled as a shadow. Legendary ones (Royal Knights, the Ancient warriors,
Apocalymon, Armagemon, the Olympus gods) don't spawn wild; they come by evolution.

![Digimon A section, Algomon (Baby I) to Azhdarmon](docs/digimon_a3.png)

**The whole B section (CobbleEffort 0.99.0 / Digital 0.4.0)**: all 117 Digimon wikimon lists under B, from Baalmon
to Butterflamon, at the same detail standard. That covers the Seven Great Demon Lords' Baalmon/Barbamon/Beelzebumon/
Belphemon forms, the Bancho gang, the Bio Hybrids, every Black recolour (Black War Greymon and its "G" Erosion Mode,
Black Galgomon line, Black Gaogamon line, Black Guilmon line, Black Tailmon), the babies (Botamon, Bubbmon, Bombmon,
Bommon...) and giants like Breakdramon and Bryweludramon. Five entries were left out (the user's call): Beelzebumon
(2010 Anime Version), Beelzebumon + Revolmon, Beelzebumon + Starmons, Black Seraphimon (DW3) and Bun. Blitz Greymon was
already in the Agumon line. Evolutions again follow wikimon: Botamon can now become Koromon or Budmon, Black Tailmon
becomes Bastemon or Betsumon, and Bulkmon becomes Boutmon.

![Digimon B section, Baalmon to Butterflamon](docs/digimon_b1.png)

**The whole C section (CobbleEffort 1.0.0 / Digital 0.5.0)**: 95 Digimon from wikimon's C list, Calamaramon to
Cyclomon, at the same detail standard. That covers the eight Cardmon, Craniummon and Chaos Dukemon (with its Core),
the Cherubimon forms of the Three Great Angels, both Chronomon modes, Chaosmon and its Valdur Arm, Ceresmon and
Ceresmon Medium, the Cerberumon forms, and babies like Chibickmon, Chicomon, Cocomon and Curimon. The standing skip
rule (the user's) drops anime-version and "+" combo entries: Cyberdramon (2010 Anime Version) and Craniummon +
Enbarrmon. Cheer Galmon is also missing because wikimon has no picture of it. Chibi Kamemon is wikimon's Japanese-name
entry for Kamemon, so it uses Kamemon's page and evolutions (K's Kamemon will be skipped as the same Digimon).
Evolutions again follow wikimon: Chicomon becomes Chibimon, Coronamon becomes Agnimon, Baohuckmon, Birdramon or
Coredramon (Green), and Commandramon becomes Clockmon or Greymon.

![Digimon C section, Calamaramon to Cyclomon](docs/digimon_c1.png)

**The whole D section (CobbleEffort 1.1.0 / Digital 0.6.0)**: 111 Digimon from wikimon's D list, Dagomon to Dynasmon
(X-Antibody), at the same detail standard. That covers the Royal Knights Duftmon (with its X-Antibody form and Leopard
Mode), Dukemon (X-Antibody and Crimson Mode) and Dynasmon (and X-Antibody); Demon, the Demon Lord of Wrath, in all
three forms; the whole DORU line with its Death-X counterparts; Dorbickmon and its three Darkness Modes (two of them
riding golden dragons); the Dot series (pixel sprites turned into block figures, from Dot Agumon to a 35-block Dot
Shine Greymon); and the shapes Deathmon steals in the C'mon Digimon manga (Death Airdramon, Death Devimon, Death
Tyranomon, Death Metal Greymon, Death Meramon), which are kept because they are manga forms, not anime versions.
Danmon is known only from a silhouette, so it is a shadow like Anheinuwashou. Digimon Slingshot is filed on wikimon as
"Pickmons Slingshot" and reads that page. The standing skip rule (the user's) drops the two "+" combos, Dorulumon +
Starmons and Dracomon + Cyberdramon. Evolutions again follow wikimon: Dracomon becomes Coredramon (Blue or Green) or
Dark Tyranomon, DORUmon becomes DORUgamon, Death-X-DORUgamon or any of a dozen other Adults, and Duramon becomes Durandamon,
Dukemon or Ancient Garurumon.

![Digimon D section, Dagomon to Dynasmon (X-Antibody)](docs/digimon_d1.png)

**The whole E section (CobbleEffort 1.2.0 / Digital 0.7.0)**: 30 Digimon from wikimon's E list, EBEmon to Eyesmon:
Scatter Mode, at the same detail standard. That covers the Royal Knight Examon (the great crimson dragon, and its
X-Antibody dragon-knight form), the three Eosmon of Digimon Adventure: Last Evolution Kizuna (crystal cluster, vast
hexagon-paned wings, rainbow blades), Erlangmon and its Blast Mode, Enmamon judging from its floating throne, El
Doradimon carrying a city of gold on its shell, Etemon and Etemon Chaos (a sphere of tangled network cables), EBEmon
and its X-Antibody form, Elecmon and Elecmon (Violet), and the rest from Ebi Burgamon to Ex-Tyranomon. Earthdramon is
left out because wikimon has no picture of it. Evolutions again follow wikimon: Elecmon can become Angemon or
Aegiomon, Ebi Burgamon becomes Ebidramon or Burgamon Adult, the Eosmon evolve into each other in turn, and Erlangmon
becomes Erlangmon: Blast Mode.

![Digimon E section, EBEmon to Eyesmon: Scatter Mode](docs/digimon_e1.png)

**The whole F section (CobbleEffort 1.3.0 / Digital 0.8.0)**: 34 Digimon from wikimon's F list, Fairimon to Fuxishou,
at the same detail standard. That covers Fenriloogamon (a colossal wolf of blue spirit fire) and Fenriloogamon:
Takemikazuchi (with thrusters and a thunder sword in its jaws), the frost bird Fros Velgrmon and its glowing tail of
ice plumes, Fujinmon with its wind-gatling, the Legendary Warriors' Flamon and Fairimon, Fladramon, Flaremon and
Firamon, Fantomon the reaper, Fumamon the cyborg ninja, Footmon, Frozomon the snowplough beast, the bees Flybeemon,
Funbeemon and Forgebeemon, and the babies from Fufumon to Fusamon. Falcomon (2006 Anime Version) is left out under the
anime-version rule. Evolutions follow wikimon: Flamon can become Agnimon or Flare Lizamon, Funbeemon becomes Flymon or
Forgebeemon, Firamon becomes Flaremon, and Fairimon becomes Ancient Irismon.

![Digimon F section, Fairimon to Fuxishou](docs/digimon_f1.png)

**The whole G section (CobbleEffort 1.4.0 / Digital 0.9.0)**: 125 Digimon from wikimon's G list, G-Cutemon to
Gyukimon, at the same detail standard. It brings in the Gabumon line (Gabumon and its Black, X-Antibody and
"Yujo no Kizuna" forms, Garurumon in three looks, Gururumon), the Gaomon line, the Guilmon line (Guilmon and Growmon
with their Orange and X-Antibody looks), Gammamon, Gurimon and Gulus Gammamon, the Royal Knight Gankoomon (with his
golden spirit) and its X-Antibody form, Goddramon, Gaioumon and its Itto Mode, Grace Novamon, Grand Dracumon on his
beast, the Grandis and Gran Kuwagamon, Gravimon and its Darkness Mode, the Ginkakumon pair, the Gizmon war machines,
Gold Numemon on golden wings, and Greymon in five more colours plus its "G" Erosion Mode (built on the Agumon line's
own Greymon body). Greymon itself was already in (the Agumon line). Left out: Greymon (2010 Anime Version) and
Greymon + Skull Knightmon (the anime/combo rule) and Gaiamon (no picture on wikimon). Evolutions follow wikimon:
Gammamon becomes Gulus Gammamon, Grottomon becomes Gigasmon, Gaomon becomes Gaogamon, and the Greymon colours lead on
to MetalGreymon.

![Digimon G section, part 1: G-Cutemon to Gold Numemon](docs/digimon_g1.png)
![Digimon G section, part 2: Gold Numemon (Ultimate) to Gyukimon](docs/digimon_g2.png)

**The H, I and J sections (CobbleEffort 1.5.0 / Digital 0.10.0)**: 97 Digimon from wikimon's H to J lists,
Habakirimon to Jyureimon (Christmas Tree), at the same detail standard. They include the sword god Habakirimon,
Huckmon, the Holydramon and Herakle Kabuterimon pairs, Hououmon and its X-Antibody form, Huanglongmon and its
three-headed Ruin Mode, all five Imperialdramon modes (Dragon and Fighter Mode, their Black forms, Paladin Mode),
Impmon and its X-Antibody form, the JESmon trio, Jet Mervamon and Jet Silphymon, the Olympos gods Junomon, Jupitermon
and Jougamon (each with its other mode where there is one), Justimon's three arms plus its X-Antibody form, Ice
Devimon and its absorbent forms, and Jyureimon with its Christmas Tree. Left out: Huntermon and Jiko Tyumon (no
picture on wikimon). Evolutions follow wikimon.

![Digimon H to J, part 1](docs/digimon_h1.png)
![Digimon H to J, part 2](docs/digimon_h2.png)

**The K and L sections (CobbleEffort 1.6.0 / Digital 0.11.0)**: 108 Digimon from wikimon's K and L lists, Kabukimon
to Lynxmon, at the same detail standard. They include the chess knights and Knightmon with its Wise form, the Kuwagamon
and Kabuterimon kin with their X-Antibody forms, Kuzuhamon and its Miko Mode, Kyubimon and its Silver form, the
Leomon family (Leomon, its X-Antibody form and more), the Demon Lords Leviamon, Lilithmon and Lucemon in all its
forms (Lucemon and its X-Antibody form, Larva, Falldown Mode, Satan Mode), Lilimon, Lopmon, Lord Knightmon and its X-Antibody form, Lady
Devimon and the Lavo line. Revealing official art is built covered (tunics, robes, armour). Left out: Kamemon (already
in as Chibi Kamemon), Kandoushichaundamon and Kyukanchoumon (no picture on wikimon). Evolutions follow wikimon.

![Digimon K and L, part 1: Kabukimon to Kuwagamon (X-Antibody)](docs/digimon_k1.png)
![Digimon K and L, part 2: Kuzuhamon to Lucemon: Larva](docs/digimon_k2.png)
![Digimon K and L, part 3: Lucemon: Satan Mode to Lynxmon](docs/digimon_k3.png)

**The M to Z sections (CobbleEffort 1.7.0 / Digital 0.12.0): the A–Z roster is complete.** 748 more Digimon from
wikimon's M to Z lists, Mach Gaogamon to Zurumon, at the same detail standard, bring the crossover to 1,563 Digimon:
every Digimon on wikimon's alphabetical list except the anime versions, the "+" combinations, duplicates and the
pages with no picture. Evolutions follow wikimon, and entries with no level get one by analogy.

- **M** (138): Mach Gaogamon, the Mamemon and Monzaemon families, Mastemon, Megidramon, Mercurymon, Mervamon, Metal
  Garurumon, Metal Seadramon, Millenniumon, Minervamon, the Mugendramon pair, Murmukusmon, Musyamon and more.
- **N and O** (68): Neptunemon, Neo Vamdemon and its Darkness Modes, the Numemon kin, Ogudomon, Olegmon, Omegamon in
  its many forms, Omega Shoutmon, Ofanimon in all its forms, Orochimon, Owlmon and more.
- **P and Q** (107): Paildramon, Pharaohmon, Piemon, the Piccolomon and Pico Devimon lines, Pinochimon, Plesiomon,
  Plutomon and its Fusion, Pteranomon, Pucchiemon, Pyramidimon, Qinglongmon, Quartzmon,
  Queenbeemon and more.
- **R** (55): Rafflesimon, Raguelmon, Rapidmon Perfect and Armor, Ravmon and its Burst Mode, Red V-dramon, Regulumon and Regulusmon,
  Renamon and its X-Antibody form, Rhinomon, Rosemon and its Burst Mode, Ryugumon and more.
- **S** (165): Sakuyamon in all its forms, Seadramon and Seraphimon, Sethmon, Shine Greymon and its modes, the whole
  Shoutmon family (its colours, King Ver., every Xros form from X2 to X7 Superior Mode, DX and EX6), the Sistermon,
  Skull Greymon, the eight Skull Knightmon, Skull Mammon, Slayerdramon, Sleipmon, Splashmon, Starmon and the
  Starmons, Stingmon, Susanoomon and more.
- **T and U** (94): Tailmon and its X-Antibody form, Taomon, Takutoumon and its Wrath Mode, the Terriermon trio,
  Tentomon, the Togemon pair, Toy Agumon, eleven Trailmon (living trains), the Triceramon and Tylomon pairs, Tyranomon
  and its X-Antibody form, Tuwarmon, Ulforce V-dramon and its forms, Ultimate Brachimon, Ultimate Chaosmon, Unimon,
  Upamon and more.
- **V and W** (61): V-mon, V-dramon, Vademon, Vajramon, Valdurmon, Valkyrimon, Vamdemon, Venom Vamdemon and its Undead
  form, Venusmon, Victory Greymon, Vikemon, Volcanicdramon, Vritramon, Vulcanusmon, War Greymon in three forms, the
  four Were Garurumon, Whamon, Wisemon, Wizarmon, Wormmon and more.
- **X, Y and Z** (60): Xiangpengmon, Xingtianmon, nineteen Xros Up forms (Arresterdramon, Astamon, Ballistamon,
  Dorulumon, Gumdramon, Mervamon, Omega Shoutmon, Shoutmon, Submarimon and Tuwarmon wearing their partners' parts),
  Xuanwumon, XV-mon, Yatagaramon, Yihumon, Yukinamon, Z'd Garurumon, Zanbamon, Zeed Millenniumon, Zhuqiaomon,
  Zombie Plutomon, Zudomon and Zurumon.

Revealing official art (Venusmon, Tinkermon, Witchmon...) is built covered. Left out in K to Z: Nüwashou (only a
silhouette on wikimon) and Xros Up Opossummon (Candmon) (only a wide anime still where the Digimon can't be made out).

![Digimon M, part 1: Mach Gaogamon to Mega Gran Kuwagamon](docs/digimon_m1.png)
![Digimon M, part 2: Megalo Growmon to Minidekachimon](docs/digimon_m2.png)
![Digimon M, part 3: Minomon to Musyamon](docs/digimon_m3.png)
![Digimon N and O, part 1: Namakemon to Omegamon (X-Antibody)](docs/digimon_n1.png)
![Digimon N and O, part 2: Omegamon Zwart to Owlmon](docs/digimon_n2.png)
![Digimon P and Q, part 1: Pafumon to Pistmon](docs/digimon_p1.png)
![Digimon P and Q, part 2: Pitchmon to Pyonmon](docs/digimon_p2.png)
![Digimon P and Q, part 3: Pyontomon to Queenbeemon](docs/digimon_p3.png)
![Digimon R, part 1: Rafflesimon to Rukamon](docs/digimon_r1.png)
![Digimon R, part 2: Runnermon to Ryugumon](docs/digimon_r2.png)
![Digimon S, part 1: Saberdramon to Shima Unimon](docs/digimon_s1.png)
![Digimon S, part 2: Shin Monzaemon to Sistermon Ciel (Awakened)](docs/digimon_s2.png)
![Digimon S, part 3: Sistermon Noir to Styracomon](docs/digimon_s3.png)
![Digimon S, part 4: Suannishou to Symbare Angoramon](docs/digimon_s4.png)
![Digimon T and U, part 1: Tactimon to Trailmon Angler](docs/digimon_t1.png)
![Digimon T and U, part 2: Trailmon Ball to Upamon](docs/digimon_t2.png)
![Digimon V and W, part 1: V-dramon to Whamon Perfect](docs/digimon_v1.png)
![Digimon V and W, part 2: White Lopmon to Wormmon](docs/digimon_v2.png)
![Digimon X, Y and Z, part 1: Xiangpengmon to Zephagamon](docs/digimon_x1.png)
![Digimon X, Y and Z, part 2: Zerimon to Zurumon](docs/digimon_x2.png)

Digimon in Cobblemon, the user's request: they spawn, battle, level up and evolve exactly like Pokémon (species in
the `cobbleeffort` namespace with the label `digimon`, dex #3172 on), on hand-built models after the official art.
The first run is the Agumon line. Every Digimon stands its **lore size** (one block = one metre; see below):

| # | Digimon | Type | Evolves | Height |
|---|---|---|---|---|
| 3172 | Koromon | Normal | Agumon at level 10 | 0.3 blocks |
| 3173 | Agumon | Fire | Greymon at 20 | 1 block |
| 3174 | Greymon | Fire/Dragon | MetalGreymon at 35 | 6 blocks |
| 3175 | MetalGreymon | Steel/Dragon | BlitzGreymon at 45 | 9 blocks |
| 3176 | BlitzGreymon | Steel/Fire | Omegamon Alter-S at 55 | 8 blocks |
| 3177 | Omegamon Alter-S | Steel/Fighting | Omegamon Alter-B at 70 | 4 blocks |
| 3178 | Omegamon Alter-B | Dark/Steel, legendary | | 4.5 blocks |

Their signature moves: Pepper Breath (Fire, 50), Mega Flame (Fire, 100), Giga Destroyer (Steel, 110), Grey Sword
(Steel, 120, high critical-hit ratio) and Garuru Cannon (Ice, 120). Koromon is common in plains and forests, Agumon
uncommon, Greymon rare in badlands, savannas and hills, MetalGreymon ultra-rare on mountains; the rest only by
evolving. Shiny: the "Black" colours (charcoal with crimson stripes; the Omegamon swap white and black).

The add-on **CobbleEffort: Digital** (`digital/`, its own zip) adds the **Digiball**, a real Cobblemon Poké Ball
three times as good on Digimon, and **Digitama** (Digi-Eggs) that warm up in your inventory for 5 minutes and then
hatch a baby Digimon (a Koromon for now) into your party; they turn up in dungeon, temple, mineshaft and village
chests, and wild Digimon drop one 5% of the times you defeat them.

![The Agumon line: Koromon, Agumon, Greymon, MetalGreymon, BlitzGreymon, Omegamon Alter-S and Alter-B](docs/digimon_agumon.png)

**The full roster, alphabetically** (the user's plan): Digimon are added in wikimon.net's A-Z order, a batch at a
time, and wikimon decides who evolves into whom: every Evolves From/To link between two Digimon in the mod becomes an
evolution (not card-game-only links, DNA evolutions or Warp Evolutions), at the target's stage level (Child 10, Adult
20, Perfect 35, Ultimate 50, Super Ultimate 70). When several are possible at once, Cobblemon offers them all and
you pick. Their dex numbers start at #3301.

**Lore sizes** (Digital 0.18.0, the user's call; they replace the old "Greymon 15 blocks, +10 per stage" rule): one
block is one metre. Digimon have no official height chart (wikimon states a body size for only one, Valdurmon's 30 m
wingspan), so `tools/digimon/sizes.py` sizes them as they're drawn next to people and each other in the anime, manga
and games: hand-picked heights for the well-known ones (Agumon 1 m, Patamon 0.4, Tailmon 0.5, Renamon 1.8, Greymon
6, Garurumon 2.5, WarGreymon 3, Omegamon and the Royal Knights 3-4, Machinedramon 30, VenomVamdemon 50) and lengths
for long bodies (Whamon 40 m, Leviamon 60, Examon 40); variants share their base's size; everyone else gets their
wikimon type's body plan at their level (a Holy Knight stays man-sized, a Dinosaur grows into a giant; upright
dragon-men like V-dramon count as humanoid). The result is `tools/digimon/data/sizes.json`.

Batch 1 (0.96.0, Abbadomon to Agumon Hakase, 19 Digimon): Abbadomon and Abbadomon Core (legendary), Achillesmon,
Aegiomon and the five Aegiochusmon (plain, Blue, Dark, Green, Holy), Aegisdramon, Aequcedramon, Aero V-dramon,
Agnimon, Agumon (X-Antibody), Agumon (Black), Agumon (Black) (X-Antibody), Agumon -Yuki no Kizuna-, Agumon: Burst
Mode and Agumon Hakase. Koromon now evolves into any of four Agumon at level 10, Agumon into Agnimon at 20 or
Agumon -Yuki no Kizuna- at 50, and Greymon into Aero V-dramon at 35.

![Digimon batch 1: Abbadomon to Agumon Hakase](docs/digimon_a1.png)

## Paradox Mega Evolutions (with Mega Showdown)

Every Paradox Pokémon (the 22 the Pokémon Fandom wiki lists: 11 Ancient including Koraidon, 11 Future including
Miraidon) gets a Mega Evolution through **Mega Showdown**, with a mega stone you can craft in survival. Each model is
hand-built from boxes in Cobblemon's style (bones and boxes placed by hand, clean painted textures with soft shading,
a glow layer where it glows) and has animations for idle, walking (or floating), battle stance, sleep, cry,
physical/special/status moves and fainting. Each mega adds 100 base stats and keeps its types; Ancient megas' stats
stay odd and Future megas' even, like the Paradox Pokémon's own. Shinies have their own colours.

<!-- megas:start -->
| Mega | Era | Types | Ability | HP / Atk / Def / SpA / SpD / Spe | Stone | Look |
|---|---|---|---|---|---|---|
| Mega Great Tusk | Ancient | Ground / Fighting | Tough Claws | 115 / 171 / 171 / 53 / 53 / 107 | Great Tuskite | heavy navy armour with glowing crimson seams over shaggy pale-blue fur, crimson crystals from head to tail, red fur cuffs, ivory claws and great double-curled tusks |
| Mega Scream Tail | Ancient | Fairy / Psychic | Punk Rock | 115 / 65 / 129 / 95 / 135 / 131 | Scream Tailite | punk rock: a tall swooshing crest streaked with magenta, star cheek marks, big yellow eyes and a fang, a fluffy collar and a long tail ending in a big curl |
| Mega Brute Bonnet | Ancient | Grass / Dark | Grassy Surge | 121 / 167 / 129 / 79 / 129 / 45 | Brute Bonnetite | a towering prototaxite: a pale ringed trunk with glowing shelf fungi, stubby root legs and arms gripping mushroom-cap shields, two glaring eyes and a fanged mouth, under a huge brown cap with red and grey spiked panels and long hanging moss |
| Mega Flutter Mane | Ancient | Ghost / Fairy | Levitate | 75 / 55 / 75 / 175 / 155 / 135 | Flutter Manite | two tiers of feathered mane-wings with glowing pink tips, a crown of red spikes, glaring red-and-yellow eyes, a glowing bead necklace and a long tattered skirt |
| Mega Slither Wing | Ancient | Bug / Fighting | Moxie | 85 / 175 / 109 / 85 / 115 / 101 | Slither Wingite | six blazing flame wings with glowing yellow tips and glowing green diamonds, a big white fluffy collar, a red horned head with one yellow eye, a teal tail and little dark legs |
| Mega Sandy Shocks | Ancient | Electric / Ground | Magnet Pull | 85 / 81 / 127 / 161 / 105 / 111 | Sandy Shockite | three grey Magneton spheres with yellow eyes and screws, great magnet arches with red and blue tips crackling with glowing yellow arcs, black iron-sand spikes everywhere and a spiked iron-sand crown |
| Mega Roaring Moon | Ancient | Dragon / Dark | Intimidate | 105 / 179 / 91 / 55 / 121 / 139 | Roaring Moonite | a lean blue dragon with a swept white crest and yellow chest mark, its crimson wings swept round into a blood-moon crescent edged with light-blue spikes and a glowing rim, black wingtips and red claws |
| Mega Koraidon | Ancient | Fighting / Dragon | Tough Claws | 100 / 175 / 135 / 85 / 120 / 155 | Koraidonite | a red bipedal dragon whose feather crest flares into a blazing crown with glowing orange tips, a black chest plate glowing like molten orichalcum, white feather fans at its sides, long white antennae and a feathered tail |
| Mega Walking Wake | Ancient | Water / Dragon | Drizzle | 99 / 83 / 111 / 165 / 103 / 129 | Walking Wakite | a teal four-legged dragon with a purple mane surging up like a breaking wave, glowing red and orange flame streaks, a tall teal crest fin, white muzzle, whiskers and claws, and a long white tail streaming in two ribbons |
| Mega Gouging Fire | Ancient | Fire / Dragon | Drought | 105 / 155 / 141 / 65 / 113 / 111 | Gouging Firite | a stocky brown beast with glowing magma cracks in its fur, black anklets, a red face mask with white fangs, a billowing grey smoke mane and a huge golden crest of curved spikes with glowing fiery tips |
| Mega Raging Bolt | Ancient | Electric / Dragon | Electric Surge | 125 / 73 / 111 / 177 / 109 / 95 | Raging Boltite | a long-necked yellow dragon striped black with a white neck and belly, red-and-blue feet, a towering purple thunderhead crackling with glowing lightning on its head, and a big glowing crystal ball on its teal tail |
| Mega Iron Treads | Future | Ground / Steel | Steelworker | 90 / 142 / 150 / 72 / 90 / 126 | Iron Treadite | a grey robot Donphan under two black tread wheels with glowing red panels, long black tusk-blades and a glowing red visor |
| Mega Iron Bundle | Future | Ice / Water | Snow Warning | 56 / 80 / 114 / 164 / 90 / 166 | Iron Bundlite | a robot Delibird with a tall spiky white crest, glowing blue goggle eyes, a red body with a white zigzag collar, red flippers and a great glowing blue ice-cannon ring on its back |
| Mega Iron Hands | Future | Fighting / Electric | Iron Fist | 154 / 180 / 138 / 50 / 98 / 50 | Iron Handite | a round grey robot with a navy belly and legs, a small helmeted head with a glowing visor, shoulder pylons and colossal piston hands with glowing yellow fingers |
| Mega Iron Jugulis | Future | Dark / Flying | Levitate | 94 / 80 / 106 / 162 / 100 / 128 | Iron Jugulite | a black robot Hydreigon with a glowing blue visor, glowing pink spike rings round its arm-heads, long black blade wings and a pink-and-blue segmented tail |
| Mega Iron Moth | Future | Fire / Poison | Corrosion | 80 / 70 / 80 / 180 / 130 / 130 | Iron Mothite | a robot Volcarona in a halo of eight glowing orange wing panels with dark triangle marks, a white mask face with black markings, a crest of red horns and a pale body with a black shell |
| Mega Iron Thorns | Future | Rock / Electric | Sand Stream | 100 / 174 / 140 / 70 / 104 / 82 | Iron Thornite | a lime-green robot Tyranitar with glowing teal windows, a black belly, a tall spiked crest and a fortress of spikes down its back and tail |
| Mega Iron Valiant | Future | Fairy / Fighting | Justified | 74 / 160 / 100 / 150 / 70 / 136 | Iron Valiantite | a white and green robot knight with a tall glowing green crest-blade, a red eye, long white arm-blades edged in glowing pink and a flowing cape of green blades |
| Mega Miraidon | Future | Electric / Dragon | Transistor | 100 / 85 / 120 / 175 / 135 / 155 | Miraidonite | a dark purple robot dragon traced with glowing yellow and cyan lines, wings of light flaring from its back, crackling lightning antennae and a long tail with a lightning tip |
| Mega Iron Leaves | Future | Grass / Psychic | Sharpness | 90 / 170 / 108 / 70 / 128 / 124 | Iron Leafite | a green robot Virizion with pink accents, a crest of glowing sword-horns, long leaf-blades at its shoulders, grey joints and four long legs with pink-edged hooves |
| Mega Iron Boulder | Future | Rock / Psychic | Solid Rock | 90 / 160 / 100 / 68 / 128 / 144 | Iron Boulderite | a sturdy robot Terrakion: a round dark torso ringed with glowing orange armour, a helmeted head with cat-ear points, a long white-hot blade-horn and grey legs with glowing orange rings |
| Mega Iron Crown | Future | Steel / Psychic | Psychic Surge | 90 / 72 / 120 / 162 / 128 / 118 | Iron Crownite | a teal robot Cobalion with grey joints and white tufts, its crest-blades spread into a crown of floating glowing golden swords round its head |
<!-- megas:end -->

**Getting a stone:** craft it: a Mega Showdown Mega Stone in the middle, a Diamond below, and themed items around
it (the recipes are in the zip's README). The stones are also in the CobbleEffort creative tab. Then do it the Mega
Showdown way: the Pokémon holds the stone, you wear a Mega Bracelet, and you press Mega Evolve in battle.

![The Paradox megas, normal and shiny](docs/paradox_megas_preview.png)

How it works without code: Mega Showdown reads megas from data (`data/<ns>/mega_showdown/mega/*.json`), Showdown
items from `data/<ns>/mega_showdown/showdown/held_items/*.js`, and treats any item stack carrying its components
`mega_showdown:registry_type_component: "mega"` and `mega_showdown:registry_location_component: <mega id>` as that
mega's stone. So each stone is an amethyst shard with those components (plus a name, lore and `custom_model_data`
for its own icon), made by a crafting recipe. The "Mega" forms are added with `species_additions`. Built by
`tools/megas/build.py` from the models in `tools/megas/models/`.

## Compatibility

CobbleEffort is built to be used alongside this mod stack, and every update is generated against it:

| Mod | What CobbleEffort does with it |
|-----|--------------------------------|
| **Mega Showdown** | Every mega, Gigantamax, Eternamax and mode form (e.g. Mega Charizard X/Y, Gmax Snorlax, Xerneas' active mode) of a Pokémon in a collection gets its own cosmetic texture, adapted from Mega Showdown's (CC BY-NC-SA 4.0). Where Mega Showdown replaces a Cobblemon model or texture (Audino, Latias, Xerneas…), the cosmetic follows its version |
| **Mega Showdown: Extra Megas** | Its megas (Torterra, Luxray, Gogoat, Annihilape…) get cosmetic textures too |
| **Mega Showdown Ores** | Nothing to change (no Pokémon visuals) |
| **AllTheMons x Mega Showdown** | It replaces some Cobblemon models (Absol, Typhlosion, Rolycoly line, Bounsweet line, Frosmoth, Runerigus, Incineroar…). A cosmetic texture is painted for Cobblemon's model, so CobbleEffort ships Cobblemon's model, poser and animations for those Pokémon under its own name and the cosmetic uses them. ATM's own forms show unchanged under the cosmetic (its licence doesn't allow recoloured copies). Also provides Xurkitree's model for the Sasuke cosmetic |
| **Cobblemon Baby Legends** | Its babies join their legendary's evolutionary line: Xerfawn (→ Xerneas) is in Backrooms, Latot (→ Latias / Latios) in Easter. Its art is All Rights Reserved, so their cosmetic textures are painted from scratch on the model's UV layout, in the evolved form's colours |
| **Cobblemon Lost Lore** | Its forms on collection Pokémon (snowman Snorlax/Munchlax, crystal Onix/Steelix, clone Charmander/Squirtle lines, coloured Kecleon) show unchanged under the cosmetic, since its licence doesn't allow modified copies |
| **Legendary Monuments** | Nothing to change: it adds structures, items and NPCs but no Pokémon models or forms (checked against 8.2) |
| **Fully Hisuian Starters** (resource pack) | Its Hisui-bias Cyndaquil/Quilava, Oshawott/Dewott and Rowlet/Dartrix (`region-bias-hisui`) show unchanged under the cosmetic (no licence is given, so its art isn't adapted). Cyndaquil, Quilava, Rowlet and Dartrix are in collections |
| **Poke Costumes** (data pack) | Its costume forms (Rowlet, Magneton, Krookodile, Gengar…) show unchanged under the cosmetic. Its cosmetic items don't clash with ours. It replaces Cobblemon's Black Glasses item list, which the generator follows |
| **Planeta Cobblemon free pack** (resource pack) | Used through a bridge (below). Its models of Trubbish, Audino and Dedenne replace Cobblemon's, so their cosmetics (Christmas, FNAF, Ice Sculpture) ship Cobblemon's / Mega Showdown's model, poser and animations under CobbleEffort's name and keep their look. Its Iron Boulder is the Iron Boulder Mega Iron Boulder evolves from |

How it works: a resolver may only name models that exist whatever is installed, either Cobblemon's own or copies
shipped in CobbleEffort. Cobblemon loads every named model at startup, and a missing one stops the game on the
loading screen (v0.10.0 and v0.10.1 had this bug). Where a mod whose art can't be adapted would put a different model
under a cosmetic texture, that species' cosmetic variations pin their model (shipping a copy when needed). Elsewhere
the cosmetic only swaps textures. Forms added by those mods get a "passthrough" entry (texture and layers only) that
restores what the game shows without the cosmetic. On the few pinned species the cosmetic shows on its own model
instead.

Base-form layers also merge into every form by name, so each Paradox mega switches off the glow, sleep and
alpha-eye layers Cobblemon or ATM give its base form (painted for the base mesh; up to 0.23.0 they showed on 12 megas).

![Mega Showdown forms and Baby Legends babies, original vs. cosmetic](docs/compat_forms_preview.png)

### Planeta Cobblemon free pack: the bridge

The pack (16 Pokémon: Electrike, Heatran, Audino, Trubbish, Terrakion, Virizion, Dedenne, Celesteela, Iron Treads,
Iron Hands, Iron Jugulis, Wo-Chien, Ting-Lu, Roaring Moon, Iron Boulder, Iron Crown) uses Cobblemon's old folder
layout (`bedrock/models`, `bedrock/posers`, `bedrock/animations`, `bedrock/species`). Cobblemon 1.8 still reads it,
but loads it **before** `bedrock/pokemon/...`, into the same names (model file name, poser id, animation group), and
the later load wins. So for the 14 of them that Cobblemon, Mega Showdown or ATM x MSD also ship, the pack's mesh,
poser and animations are thrown away whatever the pack order, while its textures (same paths) still win: Planeta's
texture on another mod's mesh, scrambled. Base glow and alpha-eye layers made for the other mesh stay on as well.
Celesteela and Iron Boulder were fine (nothing else ships them).

`tools/bridge.py` rebuilds the pack from your own copy in the current layout so it wins as a whole: every model,
poser and animation at the path each competing file uses, its resolver first (a lower order than any other for that
species), and the other resolvers for those species cut down to the forms with their own mesh (Mega Audino stays).
Planeta's art is never committed or shipped in CobbleEffort: the bridge is built locally into `build/bridge/`
(`generate.py build` does it when the pack is in `tools/compat/jars/`), for your own use. Install it **instead of**
the original pack, above the other resource packs.

```
python3 tools/bridge.py --cobblemon cobblemon/common/src/main/resources   # -> build/bridge/<pack>-CobbleEffort-bridge.zip
```

## Requirements & versions

| | |
|---|---|
| Loader | Fabric **or** NeoForge. It's a single jar for both: all data and assets, plus one small class per loader for the creative tab |
| Cobblemon | 1.7.0+ (built against **1.8.4**) |
| Minecraft | **1.21.1** (whatever version Cobblemon supports) |

> **About "Minecraft 1.26.1":** Minecraft moved to year-based version numbers in 2026 (26.1, 26.2, 26.3 …),
> and Cobblemon (latest 1.8.4) still only supports **1.21.1**. There is no Cobblemon build for the 26.x line yet,
> so this release targets 1.21.1. The mod is pure data, and its metadata only asks for "Minecraft ≥ 1.21.1 +
> Cobblemon ≥ 1.7.0". When Cobblemon ships for 26.x, the same content should load. At most it may need its
> metadata and `pack.mcmeta` bumped.

## Building

```
./gradlew build        # -> build/libs/cobbleeffort-<version>+1.21.1.zip  (the .jar + README.txt; also runs validateData)
```

The zip's `README.txt` is a player guide listing every collection, its cosmetic item, its command and its Pokémon.
It is generated (`dist/README.txt`, by `tools/make_readme.py`) from the collection configs' `readme` blocks.

`validateData` checks that every JSON file parses, that every texture a resolver points to exists, and that every
pinned `cobbleeffort:` model, poser and animation group exists.

### Regenerating / adding collections

Each collection is a config in `tools/collections/<name>.json` (aspect, cosmetic item, `lines`, optional
`line_styles` to give one line its own look) plus a texture style in `tools/styles/<style>.py`. A style can set
`FRAMES`/`FPS` to make every texture an animation (Halloween does), and `EXTRA_LAYERS` + `extra_layer()` to add
its own layers on top of the body, such as Christmas's glowing, twinkling fairy lights. A style that sets
`WANTS_HINTS` is told where the model's head front/top and torso front faces are in the texture (read from the
`.geo.json`). FNAF uses this to put Freddy's hat on top of his head and Chica's bib on her chest. A style that sets
`WANTS_HEIGHTS` gets the height on the model of every texture pixel, which Trans Pride uses to run the flag's stripes
across the whole body. Everything under `assets/cobbleeffort` and `data/cobbleeffort` is generated:

The generator reads the mod stack from `tools/compat/mods.json`. Put each mod's jar (or a directory of its
resources) in `tools/compat/jars/`, which is gitignored: other mods' files are never committed. Pass `--no-compat`
to build against Cobblemon alone. Resource packs in Cobblemon's old layout are marked `"bridge": true` and seen as
their bridge (see [the bridge](#planeta-cobblemon-free-pack-the-bridge)). The Paradox megas are built by
`python3 tools/megas/build.py --cobblemon cobblemon/common/src/main/resources`.

```
pip install pillow
git clone --depth 1 --branch 1.8.4 https://gitlab.com/cable-mc/cobblemon.git
python3 tools/generate.py --cobblemon cobblemon/common/src/main/resources build              # every collection
python3 tools/generate.py --cobblemon cobblemon/common/src/main/resources build thanksgiving # just one
python3 tools/generate.py --cobblemon cobblemon/common/src/main/resources pick --count 18 --seed <text>
```

`pick` randomly chooses new evolutionary lines that are fully modelled and not used by any collection yet. Put
its first column into a new config's `lines`. Each species has a fixed seed per collection, so reruns give
byte-identical output, and each collection's generated folders are wiped and rebuilt on every run.
`tools/preview/` renders original vs. retextured models in headless Chromium (three.js) for a quick look.

### Addon lines (Pokémon modelled by another mod)

A collection can list `addon_lines` for Pokémon Cobblemon doesn't model but another mod does (Xurkitree, from
Cobblemon Ultra-Beasts). The model's UV layout, with no art, is extracted with
`python3 -I tools/addons/extract_layout.py <their .geo.json> tools/addons/<name>_layout.json`. A builder in
`tools/addons/` then paints an original texture onto it. The resolver only swaps textures and layers, so the
cosmetic is active only when that mod is installed. To preview it, pass the other mod's model folder with
`EXTRA_MODEL_ROOTS=...`.

### Collection rules

These hold for every collection, now and in future:

1. **Whole evolutionary lines only.** Configs list lines, never single stages. The generator works out each family
   (pre-evolutions, evolutions, branches, forms' evolution links) from Cobblemon's `data/cobblemon/species`, and
   **stops with an error** if any member of a line has no Cobblemon model to retexture. Evolutions Cobblemon's data
   doesn't link can be joined with `extra_links`.
2. **Every vanilla variation is mirrored.** For each species, every variation in Cobblemon's resolver
   (shiny, gender, regional forms, model swaps, animated textures, extra layers) is copied with the cosmetic aspect
   added and its textures retextured. So the form keeps working through evolution, gender, regional and shiny changes.
3. **No overlap.** A species belongs to at most one collection, and each collection has its own cosmetic item.
   The generator refuses to build otherwise.
4. **Releases are zips.** `./gradlew build` puts the jar inside `build/libs/<name>.zip`.
5. **Built for the mod stack.** Families include other mods' pre-evolutions and evolutions. Other mods' forms are
   retextured where their licence allows, and passed through otherwise. Models are pinned (and vendored when a mod
   overwrites one). See [Compatibility](#compatibility).

## How it works (for future collections)

Per collection (`<aspect>` = `backrooms`, `thanksgiving`, …):

| File | Purpose |
|------|---------|
| `data/cobbleeffort/cosmetic_items/<aspect>.json` | the collection's item in the cosmetic slot → aspect `<aspect>` |
| `data/cobbleeffort/species_features/<feature>.json` | flag feature (for `/pokegive … <aspect>`) |
| `data/cobbleeffort/species_feature_assignments/<feature>.json` | which species get the flag |
| `data/cobbleeffort/tags/item/<aspect>_cosmetics.json` | items accepted for the cosmetic |
| `assets/cobbleeffort/bedrock/pokemon/resolvers/<aspect>/<species>/9000_*.json` | `order: 9000` copies of every vanilla variation with the aspect added |
| `assets/cobbleeffort/textures/pokemon/<aspect>/<species>/` | the retextured textures |

**The creative tab** is the mod's only code (`src/main/java`). Minecraft has no data-driven creative tabs, so
`CreativeTab.java` builds one by reflection: Fabric runs on intermediary names and NeoForge on Mojang's, and every
name is given in both (checked against the 1.21.1 mappings), so the same class works in one jar on both loaders.
`fabric/CobbleEffortFabric` (the `main` entrypoint in `fabric.mod.json`) and `neoforge/CobbleEffortNeoForge`
(`@Mod`, `javafml`) start it. They compile against the JDK plus stand-ins for four loader types (`src/stubs/java`,
never packaged). Its items come from `cobbleeffort_creative_tab.json`, written by `tools/make_creative_tab.py`
(run by `generate.py build` and `tools/megas/build.py`). Any failure only logs a `[CobbleEffort]` line and leaves the tab out.

Cobblemon merges every resolver file for a species, sorted by `order`, and the **last** matching variation wins.
So the high order, combined with mirroring the vanilla variations in order, puts the right texture on top in every
combination (base, shiny, female, regional…) without touching Cobblemon's files.

## Credits & licence

See [CREDITS.md](CREDITS.md). In short: the code and data are MPL-2.0. The textures are **modified Cobblemon
assets** (CC BY-NC 3.0 where Cobblemon marks them so), so this mod is **non-commercial**. Pokémon belongs to
Nintendo / Game Freak / The Pokémon Company. *The Backrooms* Still Life concept belongs to Kane Parsons (Kane Pixels).
This project is not affiliated with any of them.
