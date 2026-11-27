CobbleEffort: Encore 0.2.0
========================================

A singing robot, 61 music discs and a Recording Studio for your own songs, for Cobblemon 1.8.4
(Minecraft 1.21.1, Fabric or NeoForge; put ONE jar in your mods folder: -fabric or -neoforge).
Needs CobbleEffort: Distortion 0.17.0 or later (it adds the Music type and listens to jukeboxes) and
Architectury API.

RECORDING STUDIO: BURN YOUR OWN SONGS (0.2.0)
Put MP3 or OGG files in the encore_music folder inside your Minecraft folder (.minecraft/encore_music; the
Studio's Open folder button opens it). Craft a Recording Studio (amethyst shard, note block, amethyst shard /
planks, jukebox, planks / three planks) and Blank Discs (four coal or charcoal round an amethyst shard makes two;
or any music disc in a stonecutter). Hold a Blank Disc, use the Studio, pick a song, set its title and artist
(read from the MP3's tags when it has them) and press Burn: the song uploads to the server and the disc in your
hand becomes a Burned Disc. Play it in any jukebox: everyone nearby hears it, positioned at the jukebox like
any record, and the jukebox stops when the song ends. Other players' games download the song the first time
they hear it (it's cached in .minecraft/cobbleeffort_encore/cache). Burn over a Burned Disc to change its song.
Songs are stored with the world (<world>/cobbleeffort_encore/tracks); a song burned twice is kept once.
Server owners: game rules encoreUploads (true) and encoreMaxUploadMb (24); ops can also drop files into
<world>/cobbleeffort_encore/import and use /encore import <file> [title], /encore tracks, /encore disc <id>
[player] and /encore delete <id>. Only burn music you have the right to use (your own, or with permission).
MP3 decoding: JLayer 1.0.1 (LGPL 2.1), bundled unmodified; see LICENSE-JLayer-LGPL.txt.

MELODROID
Melodroid (#3249, Music type) is a plain grey robot that sings. It was born when Meloetta's song echoed
through a paradox rift into a scrapped machine, and it copies any voice it hears. Find it (rare) in
meadows, cherry groves, flower forests and plains by day, and in ancient cities.

HOW IT EVOLVES
Send Melodroid out of its ball and play its evolution song on a jukebox within 20 blocks. It resonates
with the song (a chat message and music notes), then Cobblemon offers the evolution (the Evolve button).
Each singer is Music + one type, inspired by one singing-synthesizer voice, and knows a signature move
named after that voice's song. The disc's tooltip says which singer it makes.

Song (evolution disc)                      Evolves into
  Hatsune Miku - World is Mine             Mikumarine (Water), signature move World is Mine
  Kasane Teto - Birdbrain                  Tetoblaze (Fire), signature move Birdbrain
  Akita Neru - Gocha Gocha Urusee!         Neruvolt (Electric), signature move Gocha Gocha Urusee!
  KAITO - Snowman                          Kaitofrost (Ice), signature move Snowman
  Kagamine Rin - Meltdown                  Rintanium (Steel), signature move Meltdown
  Kagamine Len - Paradichlorobenzene       Lensect (Bug), signature move Paradichlorobenzene
  Megurine Luka - Double Lariat            Lukariat (Fighting), signature move Double Lariat
  MEIKO - Evil Food Eater Conchita         Meitoxin (Poison), signature move Evil Food Eater Conchita
  v flower - Goodbye Declaration           Vflorette (Grass), signature move Goodbye Declaration
  GUMI - Echo                              Gumiquake (Ground), signature move Echo
  Kizuna Akari - Kyofuu All Back           Akarigust (Flying), signature move Kyofuu All Back
  Yuzuki Yukari - Tsukitabi                Yukarimoon (Psychic), signature move Tsukitabi
  IA - Kagerou Days                        Spectria (Ghost), signature move Kagerou Days
  Kamui Gakupo - Dancing Samurai           Gakudrake (Dragon), signature move Dancing Samurai
  MAYU - Lies and Plushies                 Mayumare (Dark), signature move Lies and Plushies
  Tohoku Zunko - Ai no Princess            Zunkotune (Normal), signature move Ai no Princess
  Lily - Collapsing Dystopia               Lilyrock (Rock), signature move Collapsing Dystopia
  KAFU - Kyu-kurarin                       Kafairy (Fairy), signature move Kyu-kurarin
  Fukase - Dead End Street                 Fukashade (Shadow), signature move Dead End Street
  SeeU - I=Fantasy                         Seeuprism (Crystal), signature move I=Fantasy
  ??? (a secret disc)                      ??? (a secret singer)

THE DISCS
Put any music disc (one a creeper drops) in a stonecutter to get any Encore disc. Each voice has three
discs; the first is its evolution song. Every singer also drops its own discs now and then. The secret
disc is never crafted: Melodroid drops it, very rarely.

The discs play ORIGINAL stand-in tunes, composed for this mod in each song's style (tempo, mode, groove,
a synthesized la-la voice). No real recordings are included: they belong to their producers. To hear a
real song you own, make a resource pack with your own Ogg Vorbis file (mono, so it fades with distance)
at the disc's path below; a data pack can set the song's length in
data/cobbleeffort_encore/jukebox_song/<voice>/<song>.json (length_in_seconds; the jukebox stops there).

  Hatsune Miku - World is Mine                         assets/cobbleeffort_encore/sounds/music/miku/world_is_mine.ogg
  Hatsune Miku - Senbonzakura                          assets/cobbleeffort_encore/sounds/music/miku/senbonzakura.ogg
  Hatsune Miku - Melt                                  assets/cobbleeffort_encore/sounds/music/miku/melt.ogg
  Kasane Teto - Birdbrain                              assets/cobbleeffort_encore/sounds/music/teto/birdbrain.ogg
  Kasane Teto - Machine Love                           assets/cobbleeffort_encore/sounds/music/teto/machine_love.ogg
  Kasane Teto - Spoken For                             assets/cobbleeffort_encore/sounds/music/teto/spoken_for.ogg
  Akita Neru - Gocha Gocha Urusee!                     assets/cobbleeffort_encore/sounds/music/neru/gocha_gocha_urusee.ogg
  Akita Neru - Tsumanne?                               assets/cobbleeffort_encore/sounds/music/neru/tsumanne.ogg
  Akita Neru - Okay, Green Is the Enemy                assets/cobbleeffort_encore/sounds/music/neru/ok_green_is_the_enemy.ogg
  KAITO - Snowman                                      assets/cobbleeffort_encore/sounds/music/kaito/snowman.ogg
  KAITO - Thousand Year Solo                           assets/cobbleeffort_encore/sounds/music/kaito/thousand_year_solo.ogg
  KAITO - Cantarella                                   assets/cobbleeffort_encore/sounds/music/kaito/cantarella.ogg
  Kagamine Rin - Meltdown                              assets/cobbleeffort_encore/sounds/music/rin/meltdown.ogg
  Kagamine Rin - Kokoro                                assets/cobbleeffort_encore/sounds/music/rin/kokoro.ogg
  Kagamine Rin - Daughter of Evil                      assets/cobbleeffort_encore/sounds/music/rin/daughter_of_evil.ogg
  Kagamine Len - Paradichlorobenzene                   assets/cobbleeffort_encore/sounds/music/len/paradichlorobenzene.ogg
  Kagamine Len - Butterfly on Your Right Shoulder      assets/cobbleeffort_encore/sounds/music/len/butterfly_on_your_right_shoulder.ogg
  Kagamine Len - Servant of Evil                       assets/cobbleeffort_encore/sounds/music/len/servant_of_evil.ogg
  Megurine Luka - Double Lariat                        assets/cobbleeffort_encore/sounds/music/luka/double_lariat.ogg
  Megurine Luka - Just Be Friends                      assets/cobbleeffort_encore/sounds/music/luka/just_be_friends.ogg
  Megurine Luka - Luka Luka Night Fever                assets/cobbleeffort_encore/sounds/music/luka/luka_luka_night_fever.ogg
  MEIKO - Evil Food Eater Conchita                     assets/cobbleeffort_encore/sounds/music/meiko/evil_food_eater_conchita.ogg
  MEIKO - Jitterbug                                    assets/cobbleeffort_encore/sounds/music/meiko/jitterbug.ogg
  MEIKO - Moonlight Children                           assets/cobbleeffort_encore/sounds/music/meiko/moonlight_children.ogg
  v flower - Goodbye Declaration                       assets/cobbleeffort_encore/sounds/music/flower/goodbye_declaration.ogg
  v flower - It's Just Life                            assets/cobbleeffort_encore/sounds/music/flower/its_just_life.ogg
  v flower - Baba Yaga                                 assets/cobbleeffort_encore/sounds/music/flower/baba_yaga.ogg
  GUMI - Echo                                          assets/cobbleeffort_encore/sounds/music/gumi/echo.ogg
  GUMI - Mozaik Role                                   assets/cobbleeffort_encore/sounds/music/gumi/mozaik_role.ogg
  GUMI - Matryoshka                                    assets/cobbleeffort_encore/sounds/music/gumi/matryoshka.ogg
  Kizuna Akari - Kyofuu All Back                       assets/cobbleeffort_encore/sounds/music/akari/kyofuu_all_back.ogg
  Kizuna Akari - Lollipop to Yobanaide                 assets/cobbleeffort_encore/sounds/music/akari/lollipop_to_yobanaide.ogg
  Kizuna Akari - quiet room                            assets/cobbleeffort_encore/sounds/music/akari/quiet_room.ogg
  Yuzuki Yukari - Tsukitabi                            assets/cobbleeffort_encore/sounds/music/yukari/tsukitabi.ogg
  Yuzuki Yukari - Getsudatsu Sensation                 assets/cobbleeffort_encore/sounds/music/yukari/getsudatsu_sensation.ogg
  Yuzuki Yukari - Datura and Apple                     assets/cobbleeffort_encore/sounds/music/yukari/datura_and_apple.ogg
  IA - Kagerou Days                                    assets/cobbleeffort_encore/sounds/music/ia/kagerou_days.ogg
  IA - Lost Time Memory                                assets/cobbleeffort_encore/sounds/music/ia/lost_time_memory.ogg
  IA - Outer Science                                   assets/cobbleeffort_encore/sounds/music/ia/outer_science.ogg
  Kamui Gakupo - Dancing Samurai                       assets/cobbleeffort_encore/sounds/music/gakupo/dancing_samurai.ogg
  Kamui Gakupo - Bushido Romantika                     assets/cobbleeffort_encore/sounds/music/gakupo/bushido_romantika.ogg
  Kamui Gakupo - Episode 0                             assets/cobbleeffort_encore/sounds/music/gakupo/episode_0.ogg
  MAYU - Lies and Plushies                             assets/cobbleeffort_encore/sounds/music/mayu/lies_and_plushies.ogg
  MAYU - I Just Love You                               assets/cobbleeffort_encore/sounds/music/mayu/i_just_love_you.ogg
  MAYU - Escape from Dystopia                          assets/cobbleeffort_encore/sounds/music/mayu/escape_from_dystopia.ogg
  Tohoku Zunko - Ai no Princess                        assets/cobbleeffort_encore/sounds/music/zunko/ai_no_princess.ogg
  Tohoku Zunko - Green White                           assets/cobbleeffort_encore/sounds/music/zunko/green_white.ogg
  Tohoku Zunko - Zoom Down Cafe                        assets/cobbleeffort_encore/sounds/music/zunko/zoom_down_cafe.ogg
  Lily - Collapsing Dystopia                           assets/cobbleeffort_encore/sounds/music/lily/collapsing_dystopia.ogg
  Lily - Lying and Lying                               assets/cobbleeffort_encore/sounds/music/lily/lying_and_lying.ogg
  Lily - feel                                          assets/cobbleeffort_encore/sounds/music/lily/feel.ogg
  KAFU - Kyu-kurarin                                   assets/cobbleeffort_encore/sounds/music/kafu/kyu_kurarin.ogg
  KAFU - Night Rule                                    assets/cobbleeffort_encore/sounds/music/kafu/night_rule.ogg
  KAFU - Social Distance                               assets/cobbleeffort_encore/sounds/music/kafu/social_distance.ogg
  Fukase - Dead End Street                             assets/cobbleeffort_encore/sounds/music/fukase/dead_end_street.ogg
  Fukase - Hold Fire                                   assets/cobbleeffort_encore/sounds/music/fukase/hold_fire.ogg
  Fukase - A Happy Ending Nobody Knows                 assets/cobbleeffort_encore/sounds/music/fukase/a_happy_ending_nobody_knows.ogg
  SeeU - I=Fantasy                                     assets/cobbleeffort_encore/sounds/music/seeu/i_fantasy.ogg
  SeeU - I=Nightmare                                   assets/cobbleeffort_encore/sounds/music/seeu/i_nightmare.ogg
  SeeU - ASTEROiD                                      assets/cobbleeffort_encore/sounds/music/seeu/asteroid.ogg
  ??? - ???                                            assets/cobbleeffort_encore/sounds/music/secret/inner_peace.ogg

Give one: /give @s minecraft:music_disc_13[minecraft:jukebox_playable={song:"cobbleeffort_encore:miku/world_is_mine"},minecraft:custom_model_data=794901]

THE MUSIC TYPE (from CobbleEffort: Distortion)
Music attacks hit Ghost, Psychic, Dragon and Crystal for 2x and Steel, Rock and Music for 0.5x.
Music Pokémon are weak to Dark, Ground and Steel, and resist Normal, Fairy, Fighting and Music.

-- Encore Pokémon (generated) --
#3249 Melodroid (Music): Punk Rock / Soundproof / Quark Drive; 55/50/55/65/60/55
    A plain grey robot with a round head, two round white lights for eyes, a little singing mouth and a grey headset.
    Wild: rare by day in meadows, cherry groves, flower forests and plains; uncommon in ancient cities.
    Evolves into a singer of every type: send it out within 20 blocks of a jukebox playing that singer's Encore disc (needs CobbleEffort: Distortion).
#3250 Mikumarine (Music / Water): Vocal Synth / Swift Swim / Punk Rock; 90/60/70/110/105/90
    A robot idol with long teal twin tails ending in fin crests, a teal tie on a grey top, a black teal-trimmed skirt and sleeves, glowing teal LED eyes, a black headset and a leek in its hand.
    Evolve Melodroid: send it out within 20 blocks of a jukebox playing the Encore disc "Hatsune Miku - World is Mine" (any music disc becomes it in a stonecutter).
#3251 Tetoblaze (Music / Fire): Vocal Synth / Flash Fire / Punk Rock; 80/100/70/105/70/100
    A robot idol with two great red drill-curls tipped with flame, a grey red-trimmed uniform, red LED eyes and a baguette.
    Evolve Melodroid: send it out within 20 blocks of a jukebox playing the Encore disc "Kasane Teto - Birdbrain" (any music disc becomes it in a stonecutter).
#3252 Neruvolt (Music / Electric): Vocal Synth / Motor Drive / Punk Rock; 65/60/65/120/85/130
    A robot idol with one long golden side ponytail clipped with a glowing lightning bolt, a yellow tie, a black yellow-trimmed skirt, amber LED eyes and a glowing flip phone.
    Evolve Melodroid: send it out within 20 blocks of a jukebox playing the Encore disc "Akita Neru - Gocha Gocha Urusee!" (any music disc becomes it in a stonecutter).
#3253 Kaitofrost (Music / Ice): Vocal Synth / Ice Body / Punk Rock; 100/75/90/105/100/55
    A robot singer with short blue hair, a long white blue-trimmed coat, a long blue scarf, frost crystals on its shoulders, ice-blue LED eyes and an ice-cream cone.
    Evolve Melodroid: send it out within 20 blocks of a jukebox playing the Encore disc "KAITO - Snowman" (any music disc becomes it in a stonecutter).
#3254 Rintanium (Music / Steel): Vocal Synth / Steelworker / Punk Rock; 75/95/115/95/90/55
    A robot idol with short golden hair under a huge white bow, a white sailor top with a yellow tie, black shorts, steel shoulder plates, blue LED eyes and an orange.
    Evolve Melodroid: send it out within 20 blocks of a jukebox playing the Encore disc "Kagamine Rin - Meltdown" (any music disc becomes it in a stonecutter).
#3255 Lensect (Music / Bug): Vocal Synth / Swarm / Punk Rock; 70/105/80/95/75/100
    A robot idol with short golden hair in a little ponytail, antennae, translucent green insect wings, a white sailor top with a yellow tie, black shorts, blue LED eyes and a banana.
    Evolve Melodroid: send it out within 20 blocks of a jukebox playing the Encore disc "Kagamine Len - Paradichlorobenzene" (any music disc becomes it in a stonecutter).
#3256 Lukariat (Music / Fighting): Vocal Synth / Iron Fist / Punk Rock; 85/125/90/75/80/70
    A robot singer with long rose-pink hair, a black gold-trimmed top and skirt, a gold champion's belt, red padded gloves and blue LED eyes.
    Evolve Melodroid: send it out within 20 blocks of a jukebox playing the Encore disc "Megurine Luka - Double Lariat" (any music disc becomes it in a stonecutter).
#3257 Meitoxin (Music / Poison): Vocal Synth / Poison Touch / Punk Rock; 100/110/85/85/80/65
    A robot singer with short brown hair, a red top and skirt dripping glowing purple venom, coral LED eyes and a big silver fork.
    Evolve Melodroid: send it out within 20 blocks of a jukebox playing the Encore disc "MEIKO - Evil Food Eater Conchita" (any music disc becomes it in a stonecutter).
#3258 Vflorette (Music / Grass): Vocal Synth / Leaf Guard / Punk Rock; 70/70/85/110/90/100
    A robot singer with long violet hair, a big pale-pink flower over one ear, a black violet-trimmed outfit, vines winding up its arms and violet LED eyes.
    Evolve Melodroid: send it out within 20 blocks of a jukebox playing the Encore disc "v flower - Goodbye Declaration" (any music disc becomes it in a stonecutter).
#3259 Gumiquake (Music / Ground): Vocal Synth / Sand Force / Punk Rock; 95/100/90/90/80/70
    A robot singer with short green hair, red goggles on its forehead, an orange white-trimmed outfit, stone shoulder slabs and boots, green LED eyes and a carrot.
    Evolve Melodroid: send it out within 20 blocks of a jukebox playing the Encore disc "GUMI - Echo" (any music disc becomes it in a stonecutter).
#3260 Akarigust (Music / Flying): Vocal Synth / Big Pecks / Punk Rock; 70/80/70/105/80/120
    A robot singer with long honey-blonde hair tied with pink ribbons, a white pink-trimmed outfit, white feathered wings tipped in pink and rose LED eyes.
    Evolve Melodroid: send it out within 20 blocks of a jukebox playing the Encore disc "Kizuna Akari - Kyofuu All Back" (any music disc becomes it in a stonecutter).
#3261 Yukarimoon (Music / Psychic): Vocal Synth / Synchronize / Punk Rock; 70/55/75/125/105/95
    A robot singer with long lavender hair under a violet rabbit-eared hood, a violet parka over a white skirt, a glowing crescent moon and violet LED eyes.
    Evolve Melodroid: send it out within 20 blocks of a jukebox playing the Encore disc "Yuzuki Yukari - Tsukitabi" (any music disc becomes it in a stonecutter).
#3262 Spectria (Music / Ghost): Vocal Synth / Cursed Body / Punk Rock; 65/60/80/120/100/100
    A floating robot singer with very long pale pink hair and braids, a black pink-trimmed outfit and a translucent violet ghost-wisp instead of legs.
    Evolve Melodroid: send it out within 20 blocks of a jukebox playing the Encore disc "IA - Kagerou Days" (any music disc becomes it in a stonecutter).
#3263 Gakudrake (Music / Dragon): Vocal Synth / Rough Skin / Punk Rock; 80/120/85/90/70/80
    A robot singer with a long violet ponytail, swept-back dragon horns, a white violet-trimmed samurai coat, a scaled dragon tail and a katana.
    Evolve Melodroid: send it out within 20 blocks of a jukebox playing the Encore disc "Kamui Gakupo - Dancing Samurai" (any music disc becomes it in a stonecutter).
#3264 Mayumare (Music / Dark): Vocal Synth / Moxie / Punk Rock; 70/110/70/100/70/105
    A robot singer with long blonde hair fading to pastel blue, a black bow headdress with rabbit-ear loops, a black frilled gothic dress, a little axe and a stitched rabbit plush.
    Evolve Melodroid: send it out within 20 blocks of a jukebox playing the Encore disc "MAYU - Lies and Plushies" (any music disc becomes it in a stonecutter).
#3265 Zunkotune (Music / Normal): Vocal Synth / Scrappy / Punk Rock; 110/85/85/85/85/75
    A robot singer with long green hair and an edamame hairpin, a white kimono-style top with wide sleeves, a pleated green skirt and a skewer of green dumplings.
    Evolve Melodroid: send it out within 20 blocks of a jukebox playing the Encore disc "Tohoku Zunko - Ai no Princess" (any music disc becomes it in a stonecutter).
#3266 Lilyrock (Music / Rock): Vocal Synth / Solid Rock / Punk Rock; 85/115/115/70/70/70
    A robot singer with long golden hair, a black gold-trimmed jacket and shorts, stone shoulder slabs, tall boots and a red electric guitar.
    Evolve Melodroid: send it out within 20 blocks of a jukebox playing the Encore disc "Lily - Collapsing Dystopia" (any music disc becomes it in a stonecutter).
#3267 Kafairy (Music / Fairy): Vocal Synth / Cute Charm / Punk Rock; 75/55/85/115/115/80
    A robot singer with long silver hair fading to sky blue, an oversized white hoodie, translucent pink fairy wings and blue LED eyes.
    Evolve Melodroid: send it out within 20 blocks of a jukebox playing the Encore disc "KAFU - Kyu-kurarin" (any music disc becomes it in a stonecutter).
#3268 Fukashade (Music / Shadow): Vocal Synth / Pressure / Punk Rock; 80/100/75/105/75/90
    A robot singer with short white hair streaked red, a black red-trimmed long coat, a microphone and dark violet flames of shadow aura.
    Evolve Melodroid: send it out within 20 blocks of a jukebox playing the Encore disc "Fukase - Dead End Street" (any music disc becomes it in a stonecutter).
#3269 Seeuprism (Music / Crystal): Vocal Synth / Prism Armor / Punk Rock; 80/60/110/105/110/60
    A robot singer with long golden hair, a cat-eared headset, a white top and blue skirt and clear cyan crystal prisms on its shoulders and in its hair.
    Evolve Melodroid: send it out within 20 blocks of a jukebox playing the Encore disc "SeeU - I=Fantasy" (any music disc becomes it in a stonecutter).
#3270 ???: a secret singer, for those who find the secret disc.
-- end --

Licence: CC BY-NC 4.0 (see LICENSE.txt). The singers are original Pokémon inspired by the voices' colours
and looks; the voices, their characters and the songs named here belong to their respective owners.
CobbleEffort: Encore is a non-commercial fan work, not affiliated with any of them.
