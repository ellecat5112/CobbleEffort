package io.github.cobbleeffort.pokeizer.pipeline;

import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Set;
import java.util.function.Predicate;

/**
 * The builder's suggestions for a new creation, read from its model: types from its colours (weighted by how much of
 * the surface each covers and how vivid it is) and shape (wings: Flying, a legless floater: Ghost/Psychic, many legs:
 * Bug), base stats from its size and build (bulky: HP/Defence, long legs: Speed, arms: Attack, floating: Special),
 * abilities and moves usual for its types, catch rate/growth/egg groups from its strength, spawns by type, a
 * Pokédex entry. Rule-based (no neural network): everything is a suggestion the player can change.
 */
public final class Designer {
    public static final List<String> TYPES = List.of("normal", "fire", "water", "grass", "electric", "ice", "fighting", "poison",
            "ground", "flying", "psychic", "bug", "rock", "ghost", "dragon", "dark", "steel", "fairy");
    public static final List<String> EGG_GROUPS = List.of("monster", "water_1", "bug", "flying", "field", "fairy", "grass",
            "human_like", "water_3", "mineral", "amorphous", "water_2", "dragon", "undiscovered");
    public static final List<String> GROWTH = List.of("erratic", "fast", "medium_fast", "medium_slow", "slow", "fluctuating");
    public static final List<String> BUCKETS = List.of("common", "uncommon", "rare", "ultra-rare");

    /** What the server knows (Cobblemon's registries), so suggestions only name moves/abilities that exist. */
    public interface Known {
        boolean move(String id);

        boolean ability(String id);

        /** Base stat total of a species, or -1. */
        int bst(String species);
    }

    static final Map<String, String[]> MOVES = new LinkedHashMap<>();
    static final Map<String, String[]> TMS = new LinkedHashMap<>();
    static final Map<String, String[]> ABILITIES = new LinkedHashMap<>();
    static final Map<String, String[]> BIOMES = new LinkedHashMap<>();
    static final Map<String, String> ENTRY = new LinkedHashMap<>();

    static {
        MOVES.put("normal", new String[]{"tackle", "quickattack", "headbutt", "slam", "bodyslam", "doubleedge", "hypervoice", "gigaimpact"});
        MOVES.put("fire", new String[]{"ember", "flamecharge", "firefang", "incinerate", "flamethrower", "lavaplume", "fireblast", "overheat"});
        MOVES.put("water", new String[]{"watergun", "aquajet", "waterpulse", "bubblebeam", "aquatail", "surf", "liquidation", "hydropump"});
        MOVES.put("grass", new String[]{"vinewhip", "razorleaf", "bulletseed", "gigadrain", "seedbomb", "energyball", "powerwhip", "leafstorm"});
        MOVES.put("electric", new String[]{"thundershock", "spark", "shockwave", "thunderfang", "discharge", "thunderbolt", "wildcharge", "thunder"});
        MOVES.put("ice", new String[]{"powdersnow", "iceshard", "icywind", "icefang", "aurorabeam", "icebeam", "iciclecrash", "blizzard"});
        MOVES.put("fighting", new String[]{"lowkick", "karatechop", "machpunch", "brickbreak", "drainpunch", "aurasphere", "closecombat", "focusblast"});
        MOVES.put("poison", new String[]{"poisonsting", "acid", "poisonfang", "venoshock", "poisonjab", "sludgebomb", "gunkshot", "sludgewave"});
        MOVES.put("ground", new String[]{"mudslap", "mudshot", "bulldoze", "dig", "drillrun", "earthpower", "earthquake", "highhorsepower"});
        MOVES.put("flying", new String[]{"gust", "wingattack", "aerialace", "aircutter", "airslash", "drillpeck", "bravebird", "hurricane"});
        MOVES.put("psychic", new String[]{"confusion", "psybeam", "zenheadbutt", "psyshock", "psychocut", "psychic", "futuresight", "expandingforce"});
        MOVES.put("bug", new String[]{"bugbite", "strugglebug", "furycutter", "signalbeam", "xscissor", "bugbuzz", "lunge", "megahorn"});
        MOVES.put("rock", new String[]{"rockthrow", "rocktomb", "ancientpower", "rockslide", "powergem", "stoneedge", "headsmash", "rockwrecker"});
        MOVES.put("ghost", new String[]{"astonish", "shadowsneak", "hex", "shadowclaw", "shadowpunch", "shadowball", "phantomforce", "poltergeist"});
        MOVES.put("dragon", new String[]{"dragonbreath", "dragontail", "dragonclaw", "breakingswipe", "dragonpulse", "dragonrush", "outrage", "dracometeor"});
        MOVES.put("dark", new String[]{"bite", "pursuit", "assurance", "nightslash", "crunch", "darkpulse", "knockoff", "foulplay"});
        MOVES.put("steel", new String[]{"metalclaw", "mirrorshot", "ironhead", "flashcannon", "smartstrike", "meteormash", "heavyslam", "steelbeam"});
        MOVES.put("fairy", new String[]{"fairywind", "disarmingvoice", "drainingkiss", "dazzlinggleam", "playrough", "moonblast", "spiritbreak", "fleurcannon"});

        TMS.put("normal", new String[]{"bodyslam", "hypervoice", "swordsdance", "facade"});
        TMS.put("fire", new String[]{"flamethrower", "fireblast", "willowisp", "sunnyday"});
        TMS.put("water", new String[]{"surf", "hydropump", "raindance", "liquidation"});
        TMS.put("grass", new String[]{"energyball", "gigadrain", "leafstorm", "grassknot"});
        TMS.put("electric", new String[]{"thunderbolt", "thunder", "voltswitch", "thunderwave"});
        TMS.put("ice", new String[]{"icebeam", "blizzard", "snowscape"});
        TMS.put("fighting", new String[]{"closecombat", "aurasphere", "bulkup", "brickbreak"});
        TMS.put("poison", new String[]{"sludgebomb", "toxic", "poisonjab"});
        TMS.put("ground", new String[]{"earthquake", "earthpower", "stealthrock"});
        TMS.put("flying", new String[]{"airslash", "bravebird", "roost", "tailwind"});
        TMS.put("psychic", new String[]{"psychic", "calmmind", "lightscreen", "reflect"});
        TMS.put("bug", new String[]{"xscissor", "bugbuzz", "uturn"});
        TMS.put("rock", new String[]{"stoneedge", "rockslide", "stealthrock"});
        TMS.put("ghost", new String[]{"shadowball", "shadowclaw", "hex"});
        TMS.put("dragon", new String[]{"dragonpulse", "dragonclaw", "outrage", "dragondance"});
        TMS.put("dark", new String[]{"darkpulse", "crunch", "nastyplot", "taunt"});
        TMS.put("steel", new String[]{"flashcannon", "ironhead", "irondefense", "steelbeam"});
        TMS.put("fairy", new String[]{"moonblast", "dazzlinggleam", "playrough"});

        // two abilities and a hidden one per type
        ABILITIES.put("normal", new String[]{"runaway", "keeneye", "adaptability"});
        ABILITIES.put("fire", new String[]{"blaze", "flashfire", "solarpower"});
        ABILITIES.put("water", new String[]{"torrent", "swiftswim", "waterabsorb"});
        ABILITIES.put("grass", new String[]{"overgrow", "chlorophyll", "leafguard"});
        ABILITIES.put("electric", new String[]{"static", "voltabsorb", "motordrive"});
        ABILITIES.put("ice", new String[]{"icebody", "snowcloak", "slushrush"});
        ABILITIES.put("fighting", new String[]{"guts", "innerfocus", "ironfist"});
        ABILITIES.put("poison", new String[]{"poisonpoint", "stench", "corrosion"});
        ABILITIES.put("ground", new String[]{"sandveil", "sandrush", "sandforce"});
        ABILITIES.put("flying", new String[]{"keeneye", "bigpecks", "windrider"});
        ABILITIES.put("psychic", new String[]{"synchronize", "forewarn", "telepathy"});
        ABILITIES.put("bug", new String[]{"swarm", "shielddust", "compoundeyes"});
        ABILITIES.put("rock", new String[]{"sturdy", "rockhead", "solidrock"});
        ABILITIES.put("ghost", new String[]{"cursedbody", "infiltrator", "frisk"});
        ABILITIES.put("dragon", new String[]{"roughskin", "intimidate", "multiscale"});
        ABILITIES.put("dark", new String[]{"intimidate", "pickpocket", "moxie"});
        ABILITIES.put("steel", new String[]{"clearbody", "heavymetal", "lightmetal"});
        ABILITIES.put("fairy", new String[]{"cutecharm", "flowerveil", "pixilate"});

        BIOMES.put("normal", new String[]{"#cobblemon:is_plains"});
        BIOMES.put("fire", new String[]{"#cobblemon:is_badlands", "#cobblemon:is_volcanic", "#cobblemon:is_savanna"});
        BIOMES.put("water", new String[]{"#cobblemon:is_beach", "#cobblemon:is_river", "#cobblemon:is_swamp"});
        BIOMES.put("grass", new String[]{"#cobblemon:is_forest", "#cobblemon:is_jungle"});
        BIOMES.put("electric", new String[]{"#cobblemon:is_hills", "#cobblemon:is_plains"});
        BIOMES.put("ice", new String[]{"#cobblemon:is_snowy", "#cobblemon:is_tundra", "#cobblemon:is_glacial"});
        BIOMES.put("fighting", new String[]{"#cobblemon:is_mountain", "#cobblemon:is_hills"});
        BIOMES.put("poison", new String[]{"#cobblemon:is_swamp"});
        BIOMES.put("ground", new String[]{"#cobblemon:is_desert", "#cobblemon:is_badlands"});
        BIOMES.put("flying", new String[]{"#cobblemon:is_mountain", "#cobblemon:is_hills"});
        BIOMES.put("psychic", new String[]{"#cobblemon:is_plains", "#cobblemon:is_forest"});
        BIOMES.put("bug", new String[]{"#cobblemon:is_jungle", "#cobblemon:is_forest"});
        BIOMES.put("rock", new String[]{"#cobblemon:is_mountain", "#cobblemon:is_badlands"});
        BIOMES.put("ghost", new String[]{"#cobblemon:is_spooky"});
        BIOMES.put("dragon", new String[]{"#cobblemon:is_mountain", "#cobblemon:is_peak"});
        BIOMES.put("dark", new String[]{"#cobblemon:is_spooky", "#cobblemon:is_forest"});
        BIOMES.put("steel", new String[]{"#cobblemon:is_mountain", "#cobblemon:is_badlands"});
        BIOMES.put("fairy", new String[]{"#cobblemon:is_plains", "#cobblemon:is_forest"});

        ENTRY.put("normal", "It gets along with everyone it meets and follows travellers for days.");
        ENTRY.put("fire", "Its body stays warm enough to light a campfire, so travellers welcome it on cold nights.");
        ENTRY.put("water", "It soaks up rain and can go for weeks without visiting a river.");
        ENTRY.put("grass", "It basks in the sun for hours, and flowers bloom wherever it naps.");
        ENTRY.put("electric", "Static crackles around it on dry days, and it recharges during thunderstorms.");
        ENTRY.put("ice", "It keeps its body chilled to the core and dislikes warm weather.");
        ENTRY.put("fighting", "It trains from dawn to dusk and never turns down a challenge.");
        ENTRY.put("poison", "It oozes a bitter fluid when threatened, so predators keep their distance.");
        ENTRY.put("ground", "It burrows into warm soil to sleep and can sense footsteps from far away.");
        ENTRY.put("flying", "It rides the wind for hours without flapping and lands without a sound.");
        ENTRY.put("psychic", "It seems to know what others are thinking before they act.");
        ENTRY.put("bug", "It gathers with others of its kind at dusk and hums a quiet tune.");
        ENTRY.put("rock", "Its body is as hard as stone, and it can sit still for days.");
        ENTRY.put("ghost", "It drifts through old buildings at night, and its giggle can be heard in the dark.");
        ENTRY.put("dragon", "Few have seen it up close. It is said to be proud and fiercely loyal.");
        ENTRY.put("dark", "It moves only at night and steals shiny things from careless travellers.");
        ENTRY.put("steel", "Its body never rusts, and it polishes itself with sand.");
        ENTRY.put("fairy", "It gives off a sweet scent that calms anyone nearby.");
    }

    private Designer() {
    }

    /** Suggestions for a rigged model. heightBlocks: how tall it should stand (0 = guess from the voxels). */
    public static Design suggest(Rig rig, String fileName, float heightBlocks, Known known) {
        Voxels v = rig.v;
        Design d = new Design();
        d.kind = rig.kind.name().toLowerCase(Locale.ROOT);
        d.types = types(rig);
        d.name = name(fileName, d.types);
        if (d.name == null) d.name = invent(rig.kind, d.types, fileName == null ? 0 : fileName.hashCode());
        d.id = slug(d.name);
        d.height = heightBlocks > 0 ? heightBlocks : rig.kind == Rig.Kind.SERPENT ? 2.0f : rig.kind == Rig.Kind.QUADRUPED ? 1.4f : 1.0f;
        // weight: its volume at that size, a little lighter than water
        float m = d.height / Math.max(v.ny + rig.lift, Math.max(v.nx, v.nz));
        d.weight = Math.max(0.1f, Math.round(v.count() * m * m * m * 450f * 10) / 10f);
        int bst = bst(d.height * (v.ny + rig.lift) / Math.max(v.ny + rig.lift, Math.max(v.nx, v.nz)), false);
        d.stats = stats(rig, d.types, bst);
        List<String> abil = new ArrayList<>();
        String[] a1 = ABILITIES.get(d.types.get(0));
        abil.add(a1[0]);
        String second = d.types.size() > 1 ? ABILITIES.get(d.types.get(1))[0] : a1[1];
        if (rig.kind == Rig.Kind.FLOATER && !names(rig).contains("wing_left") && !d.types.contains("flying")) second = "levitate";
        if (!second.equals(abil.get(0))) abil.add(second);
        abil.removeIf(x -> !known.ability(x));
        if (abil.isEmpty()) abil.add("runaway");
        d.abilities = abil;
        d.hidden = known.ability(a1[2]) ? a1[2] : "";
        d.legendary = false;
        d.entry = entry(d, rig);
        refresh(d, known);
        d.eggGroups = eggGroups(rig, d.types);
        return d;
    }

    /** Everything that follows from the stats and types (moves, catch rate, growth, spawns): run again whenever the
     *  player changes them. */
    public static void refresh(Design d, Known known) {
        int total = d.total();
        d.catchRate = d.legendary ? 3 : total < 330 ? 190 : total < 420 ? 120 : total < 500 ? 60 : total < 560 ? 45 : 15;
        d.growth = d.legendary ? "slow" : total < 330 ? "medium_fast" : total < 520 ? "medium_slow" : "slow";
        d.baseExp = Math.round(total * 0.36f);
        if (d.legendary) d.maleRatio = -1;
        d.levelMoves = learnset(d.types, total, known);
        d.tmMoves = tms(d.types, known);
        d.eggMoves = new ArrayList<>();
        Design.Spawn s = d.spawn;
        s.biomes = new ArrayList<>();
        for (String t : d.types) for (String b : BIOMES.getOrDefault(t, new String[0])) if (!s.biomes.contains(b)) s.biomes.add(b);
        s.bucket = d.legendary ? "ultra-rare" : total < 330 ? "common" : total < 450 ? "uncommon" : total < 540 ? "rare" : "ultra-rare";
        s.weight = d.legendary ? 0.2f : total < 330 ? 3f : total < 450 ? 1.5f : 0.6f;
        s.levels = d.preEvolution != null && d.preEvolution.method.equals("level")
                ? Math.max(1, d.preEvolution.level) + "-" + Math.min(100, d.preEvolution.level + 15)
                : d.evolution != null && d.evolution.method.equals("level")
                ? Math.max(1, d.evolution.level - 15) + "-" + Math.max(1, d.evolution.level - 1)
                : total < 350 ? "5-20" : total < 450 ? "15-35" : total < 520 ? "25-45" : "40-60";
        s.time = d.types.isEmpty() ? "any" : d.types.get(0).equals("dark") || d.types.get(0).equals("ghost") ? "night" : "any";
    }

    static Set<String> names(Rig rig) {
        return new LinkedHashSet<>(rig.names());
    }

    // --- types ------------------------------------------------------------------------------------------------------

    /** The type a colour suggests. */
    public static String typeOf(int argb) {
        float[] h = Colour.hsv(argb);
        float hue = h[0] * 360, s = h[1], v = h[2];
        if (v < 0.2f) return "dark";
        if (s < 0.16f) return v > 0.82f ? "normal" : v > 0.45f ? "steel" : v > 0.28f ? "rock" : "dark";
        if (hue < 15 || hue >= 345) return v > 0.45f ? "fire" : "fighting";
        if (hue < 42) return s > 0.55f && v > 0.65f ? "fire" : "ground";
        if (hue < 70) return s > 0.45f && v > 0.6f ? "electric" : "ground";
        if (hue < 100) return "bug";
        if (hue < 165) return "grass";
        if (hue < 200) return v > 0.7f && s < 0.55f ? "ice" : "water";
        if (hue < 250) return v > 0.75f && s < 0.35f ? "ice" : "water";
        if (hue < 275) return "dragon";
        if (hue < 300) return v < 0.5f ? "ghost" : "poison";
        return v > 0.7f ? "fairy" : "psychic";
    }

    static List<String> types(Rig rig) {
        Voxels v = rig.v;
        // how much visible surface each palette colour covers
        long[] area = new long[v.palette.length];
        for (int y = 0; y < v.ny; y++)
            for (int z = 0; z < v.nz; z++)
                for (int x = 0; x < v.nx; x++) {
                    int c = v.cell[v.idx(x, y, z)] & 0xFF;
                    if (c == 0) continue;
                    for (int k = 0; k < 6; k++) if (!v.solid(x + Voxels.DX[k], y + Voxels.DY[k], z + Voxels.DZ[k])) area[c - 1]++;
                }
        Map<String, Double> score = new LinkedHashMap<>();
        for (int i = 0; i < area.length; i++) {
            float[] h = Colour.hsv(v.palette[i]);
            score.merge(typeOf(v.palette[i]), area[i] * (0.35 + h[1]), Double::sum);
        }
        List<Map.Entry<String, Double>> ranked = new ArrayList<>(score.entrySet());
        ranked.sort((a, b) -> Double.compare(b.getValue(), a.getValue()));
        String first = ranked.isEmpty() ? "normal" : ranked.get(0).getKey();
        String second = null;
        Set<String> bones = names(rig);
        int legs = 0;
        for (String b : bones) if (b.startsWith("leg")) legs++;
        if (bones.contains("wing_left")) second = "flying";
        else if (legs >= 6) second = "bug";
        else if (rig.kind == Rig.Kind.FLOATER) second = first.equals("ghost") || first.equals("dark") || first.equals("poison") ? "ghost" : "psychic";
        else if (rig.kind == Rig.Kind.SERPENT) second = "dragon";
        if (second == null && ranked.size() > 1 && ranked.get(1).getValue() >= ranked.get(0).getValue() * 0.35) second = ranked.get(1).getKey();
        List<String> out = new ArrayList<>();
        out.add(first);
        if (second != null && !second.equals(first)) out.add(second);
        // a plain grey Normal model with wings is a Normal/Flying bird; Flying alone first only when nothing else fits
        return out;
    }

    // --- stats ------------------------------------------------------------------------------------------------------

    /** Base stat total from its height in blocks. */
    public static int bst(float height, boolean legendary) {
        if (legendary) return 600;
        return height < 0.6f ? 300 : height < 1.2f ? 380 : height < 2.5f ? 460 : height < 4f ? 520 : 560;
    }

    /** Spreads a base stat total by build and types. */
    public static int[] stats(Rig rig, List<String> types, int total) {
        double[] w = {1, 1, 1, 1, 1, 1};                  // hp atk def spa spd spe
        Voxels v = rig.v;
        double fill = v.count() / (double) (v.nx * v.ny * v.nz);
        Set<String> b = names(rig);
        if (fill > 0.45) {
            w[0] += 0.25;
            w[2] += 0.3;
            w[5] -= 0.25;
        } else if (fill < 0.2) {
            w[5] += 0.2;
            w[2] -= 0.1;
        }
        float legTop = 0;
        for (Rig.Bone bn : rig.bones) if (bn.name.startsWith("leg")) legTop = Math.max(legTop, bn.pivot[1]);
        if (legTop > v.ny * 0.35f) w[5] += 0.3;
        if (b.contains("arm_left")) w[1] += 0.25;
        if (b.contains("wing_left")) {
            w[5] += 0.2;
            w[3] += 0.1;
        }
        if (b.contains("tail")) w[1] += 0.05;
        switch (rig.kind) {
            case FLOATER -> {
                w[3] += 0.25;
                w[4] += 0.15;
                w[2] -= 0.1;
            }
            case QUADRUPED -> {
                w[1] += 0.15;
                w[5] += 0.15;
            }
            case SERPENT -> {
                w[0] += 0.1;
                w[1] += 0.1;
                w[5] += 0.1;
            }
            default -> {
            }
        }
        for (String t : types) {
            switch (t) {
                case "fire", "electric", "psychic", "ghost", "fairy" -> w[3] += 0.15;
                case "fighting", "ground", "dragon", "dark", "bug" -> w[1] += 0.15;
                case "rock", "steel" -> w[2] += 0.2;
                case "water", "ice", "grass", "poison" -> w[4] += 0.12;
                case "flying" -> w[5] += 0.15;
                default -> w[0] += 0.1;
            }
        }
        double sum = 0;
        for (double x : w) sum += Math.max(0.4, x);
        int[] s = new int[6];
        int got = 0;
        for (int i = 0; i < 6; i++) {
            s[i] = Math.max(10, (int) Math.round(total * Math.max(0.4, w[i]) / sum / 5) * 5);
            got += s[i];
        }
        s[0] += total - got;
        return s;
    }

    // --- moves ------------------------------------------------------------------------------------------------------

    static List<String> learnset(List<String> types, int total, Known known) {
        List<String> out = new ArrayList<>();
        int[] lv1 = {1, 5, 11, 17, 24, 32, 40, 50};
        int[] lv2 = {8, 14, 21, 28, 36, 46};
        add(out, "1:tackle", known);
        add(out, "1:growl", known);
        String[] p = MOVES.get(types.get(0));
        int cap = total < 350 ? 6 : total < 450 ? 7 : 8;            // weaker creatures stop sooner (they evolve)
        for (int i = 0; i < Math.min(cap, p.length); i++) add(out, lv1[i] + ":" + p[i], known);
        if (types.size() > 1) {
            String[] q = MOVES.get(types.get(1));
            for (int i = 0; i < Math.min(cap - 2, lv2.length); i++) add(out, lv2[i] + ":" + q[i], known);
        }
        add(out, "20:protect", known);
        add(out, "30:rest", known);
        out.sort((a, b) -> Integer.parseInt(a.split(":")[0]) - Integer.parseInt(b.split(":")[0]));
        return out;
    }

    static List<String> tms(List<String> types, Known known) {
        LinkedHashSet<String> s = new LinkedHashSet<>(List.of("protect", "rest", "substitute", "facade", "sleeptalk", "endure",
                "terablast", "helpinghand", "takedown", "gigaimpact", "hyperbeam"));
        for (String t : types) {
            for (String m : TMS.getOrDefault(t, new String[0])) s.add(m);
            String[] lv = MOVES.getOrDefault(t, new String[0]);
            for (int i = 3; i < lv.length; i++) s.add(lv[i]);
        }
        List<String> out = new ArrayList<>();
        for (String m : s) if (known.move(m)) out.add(m);
        return out;
    }

    private static void add(List<String> out, String entry, Known known) {
        String move = entry.substring(entry.indexOf(':') + 1);
        if (!known.move(move)) return;
        for (String e : out) if (e.endsWith(":" + move)) return;
        out.add(entry);
    }

    // --- the rest ---------------------------------------------------------------------------------------------------

    static List<String> eggGroups(Rig rig, List<String> types) {
        LinkedHashSet<String> g = new LinkedHashSet<>();
        Set<String> b = names(rig);
        for (String t : types) {
            switch (t) {
                case "bug" -> g.add("bug");
                case "water" -> g.add("water_1");
                case "grass" -> g.add("grass");
                case "fairy" -> g.add("fairy");
                case "dragon" -> g.add("dragon");
                case "rock", "steel" -> g.add("mineral");
                default -> {
                }
            }
        }
        if (b.contains("wing_left")) g.add("flying");
        if (rig.kind == Rig.Kind.FLOATER && !b.contains("wing_left")) g.add("amorphous");
        if (rig.kind == Rig.Kind.QUADRUPED) g.add("field");
        if (rig.kind == Rig.Kind.BIPED) g.add(b.contains("arm_left") && !b.contains("tail") ? "human_like" : "monster");
        if (g.isEmpty()) g.add("field");
        List<String> out = new ArrayList<>(g);
        return out.size() > 2 ? out.subList(0, 2) : out;
    }

    static String entry(Design d, Rig rig) {
        String shape = switch (rig.kind) {
            case QUADRUPED -> "It roams on all fours";
            case FLOATER -> names(rig).contains("wing_left") ? "It glides on its wings" : "It floats a little above the ground";
            case SERPENT -> "It slithers through the grass";
            default -> "It walks upright";
        };
        String where = d.types.isEmpty() ? "" : " and is rarely seen far from its favourite places";
        return shape + where + ". " + ENTRY.getOrDefault(d.types.isEmpty() ? "normal" : d.types.get(0), "");
    }

    static final Map<String, String[]> PREFIX = new LinkedHashMap<>();
    static final String[] SUFFIX_BIPED = {"on", "ix", "ard", "ling", "or"}, SUFFIX_QUAD = {"hound", "maw", "pup", "fang", "horn"},
            SUFFIX_FLOAT = {"wisp", "loon", "ette", "puff", "glide"}, SUFFIX_SERPENT = {"coil", "ra", "ent", "wyrm", "lash"};

    static {
        PREFIX.put("normal", new String[]{"Patch", "Mott", "Bun"});
        PREFIX.put("fire", new String[]{"Cinder", "Pyr", "Ember"});
        PREFIX.put("water", new String[]{"Tide", "Aqua", "Brook"});
        PREFIX.put("grass", new String[]{"Fern", "Sprout", "Moss"});
        PREFIX.put("electric", new String[]{"Volt", "Zap", "Spark"});
        PREFIX.put("ice", new String[]{"Frost", "Glaci", "Rime"});
        PREFIX.put("fighting", new String[]{"Brawl", "Jab", "Dojo"});
        PREFIX.put("poison", new String[]{"Toxi", "Venom", "Sludg"});
        PREFIX.put("ground", new String[]{"Dune", "Clod", "Terra"});
        PREFIX.put("flying", new String[]{"Gale", "Aero", "Skye"});
        PREFIX.put("psychic", new String[]{"Psy", "Mindo", "Aura"});
        PREFIX.put("bug", new String[]{"Buzz", "Chitin", "Mandi"});
        PREFIX.put("rock", new String[]{"Pebbl", "Crag", "Bould"});
        PREFIX.put("ghost", new String[]{"Spook", "Gloom", "Phanto"});
        PREFIX.put("dragon", new String[]{"Drac", "Wyv", "Scal"});
        PREFIX.put("dark", new String[]{"Umbr", "Nox", "Shade"});
        PREFIX.put("steel", new String[]{"Ferro", "Rivet", "Chrom"});
        PREFIX.put("fairy", new String[]{"Pixi", "Glimm", "Lumi"});
    }

    /** A name from the file name, or null when the file name says nothing (then {@link #invent} makes one). */
    public static String name(String fileName, List<String> types) {
        String base = fileName == null ? "" : fileName.replaceAll("\\.[^.]+$", "");
        base = base.replaceAll("(?i)\\b(3d|model|mesh|final|export|untitled|copy|tripo|v\\d+)\\b", " ")
                .replaceAll("[^A-Za-z]+", " ").trim();
        if (base.length() >= 3 && !base.matches("(?i)(scene|object|untitled|new|default|cube|body)")) {
            StringBuilder sb = new StringBuilder();
            for (String w : base.split(" ")) {
                if (w.isEmpty()) continue;
                if (sb.length() > 0) sb.append(' ');
                sb.append(Character.toUpperCase(w.charAt(0))).append(w.substring(1).toLowerCase(Locale.ROOT));
            }
            String s = sb.toString();
            return s.length() > 24 ? s.substring(0, 24).trim() : s;
        }
        return null;
    }

    public static String invent(Rig.Kind kind, List<String> types, int seed) {
        String t = types.isEmpty() ? "normal" : types.get(0);
        String[] p = PREFIX.getOrDefault(t, new String[]{"Nova"});
        String[] s = switch (kind) {
            case QUADRUPED -> SUFFIX_QUAD;
            case FLOATER -> SUFFIX_FLOAT;
            case SERPENT -> SUFFIX_SERPENT;
            default -> SUFFIX_BIPED;
        };
        int r = Math.abs(seed);
        String n = p[r % p.length] + s[(r / 7) % s.length];
        return n.charAt(0) + n.substring(1).toLowerCase(Locale.ROOT);
    }

    /** The species id for a name: lower-case letters and digits. */
    public static String slug(String name) {
        String s = java.text.Normalizer.normalize(name == null ? "" : name, java.text.Normalizer.Form.NFKD)
                .replaceAll("[^A-Za-z0-9]", "").toLowerCase(Locale.ROOT);
        if (s.isEmpty()) s = "creation";
        if (Character.isDigit(s.charAt(0))) s = "p" + s;
        return s.length() > 32 ? s.substring(0, 32) : s;
    }

    /** Every problem with a design, or an empty list. `species` tells whether a species id exists (or is being made). */
    public static List<String> check(Design d, Known known, Predicate<String> species, Predicate<String> item) {
        List<String> err = new ArrayList<>();
        if (d.name == null || d.name.isBlank() || d.name.length() > 32) err.add("Give it a name (up to 32 letters).");
        if (d.id == null || !d.id.matches("[a-z][a-z0-9]{1,31}")) err.add("Bad id (lower-case letters and digits).");
        if (d.types == null || d.types.isEmpty() || d.types.size() > 2) err.add("Pick one or two types.");
        else for (String t : d.types) if (!TYPES.contains(t) && !t.matches("[a-z_]{2,20}")) err.add("Unknown type " + t + ".");
        if (d.types != null && d.types.size() == 2 && d.types.get(0).equals(d.types.get(1))) err.add("The two types are the same.");
        if (d.stats == null || d.stats.length != 6) err.add("Six base stats are needed.");
        else for (int s : d.stats) if (s < 1 || s > 255) err.add("Base stats go from 1 to 255.");
        if (d.abilities == null || d.abilities.isEmpty() || d.abilities.size() > 2) err.add("Pick one or two abilities.");
        else for (String a : d.abilities) if (!known.ability(a)) err.add("Unknown ability " + a + ".");
        if (d.hidden != null && !d.hidden.isBlank() && !known.ability(d.hidden)) err.add("Unknown hidden ability " + d.hidden + ".");
        if (!(d.height > 0.05f && d.height <= 64)) err.add("Size goes from 0.1 to 64 blocks.");
        if (!(d.weight > 0 && d.weight <= 9999)) err.add("Weight goes from 0.1 to 9999 kg.");
        if (d.catchRate < 1 || d.catchRate > 255) err.add("Catch rate goes from 1 to 255.");
        if (!(d.maleRatio == -1 || d.maleRatio >= 0 && d.maleRatio <= 1)) err.add("Male ratio goes from 0 to 1 (-1 = genderless).");
        if (!GROWTH.contains(d.growth)) err.add("Unknown growth rate " + d.growth + ".");
        if (d.eggGroups == null || d.eggGroups.isEmpty()) err.add("Pick an egg group.");
        else for (String g : d.eggGroups) if (!EGG_GROUPS.contains(g)) err.add("Unknown egg group " + g + ".");
        for (String e : d.levelMoves == null ? List.<String>of() : d.levelMoves) {
            String[] p = e.split(":");
            if (p.length != 2 || !p[0].matches("\\d{1,3}") || Integer.parseInt(p[0]) > 100) err.add("Bad level move " + e + " (level:move).");
            else if (!known.move(p[1])) err.add("Unknown move " + p[1] + ".");
        }
        for (String m : d.tmMoves == null ? List.<String>of() : d.tmMoves) if (!known.move(m)) err.add("Unknown move " + m + ".");
        for (String m : d.eggMoves == null ? List.<String>of() : d.eggMoves) if (!known.move(m)) err.add("Unknown move " + m + ".");
        if (d.levelMoves == null || d.levelMoves.isEmpty()) err.add("It needs at least one move.");
        for (Design.Evo e : new Design.Evo[]{d.evolution, d.preEvolution}) {
            if (e == null) continue;
            String which = e == d.evolution ? "Evolution" : "Pre-evolution";
            if (!species.test(e.species)) err.add(which + ": no species " + e.species + ".");
            if (!List.of("level", "item", "friendship").contains(e.method)) err.add(which + ": method is level, item or friendship.");
            if (e.method.equals("level") && (e.level < 1 || e.level > 100)) err.add(which + ": level 1-100.");
            if (e.method.equals("item") && !item.test(e.item)) err.add(which + ": no item " + e.item + ".");
        }
        if (d.spawn != null && d.spawn.enabled) {
            if (!BUCKETS.contains(d.spawn.bucket)) err.add("Spawn rarity is common, uncommon, rare or ultra-rare.");
            if (d.spawn.levels == null || !d.spawn.levels.matches("\\d{1,3}-\\d{1,3}")) err.add("Spawn levels look like 5-20.");
            if (d.spawn.biomes == null || d.spawn.biomes.isEmpty()) err.add("Pick at least one spawn biome (or turn spawning off).");
            else for (String b : d.spawn.biomes) if (!b.matches("#?[a-z0-9_.-]+:[a-z0-9_/.-]+")) err.add("Bad biome " + b + ".");
            if (!List.of("any", "day", "night").contains(d.spawn.time)) err.add("Spawn time is any, day or night.");
        }
        if (d.entry != null && d.entry.length() > 400) err.add("The Pokédex entry is too long (400 letters).");
        return err;
    }
}
