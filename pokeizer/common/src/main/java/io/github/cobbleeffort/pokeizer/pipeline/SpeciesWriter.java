package io.github.cobbleeffort.pokeizer.pipeline;

import com.google.gson.JsonArray;
import com.google.gson.JsonObject;

import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

/** A design -> Cobblemon data for the world's data pack: the species, the evolution added to its pre-evolution,
 *  its spawns and its Pokédex entry. Lang lines go into the creations' shared resource pack. */
public final class SpeciesWriter {
    public static final String NS = ModelBuilder.NS;
    static final Map<String, String> DROPS = Map.ofEntries(
            Map.entry("fire", "minecraft:blaze_powder"), Map.entry("water", "minecraft:prismarine_shard"),
            Map.entry("grass", "minecraft:wheat_seeds"), Map.entry("electric", "minecraft:redstone"),
            Map.entry("ice", "minecraft:snowball"), Map.entry("fighting", "minecraft:leather"),
            Map.entry("poison", "minecraft:spider_eye"), Map.entry("ground", "minecraft:clay_ball"),
            Map.entry("flying", "minecraft:feather"), Map.entry("psychic", "minecraft:amethyst_shard"),
            Map.entry("bug", "minecraft:string"), Map.entry("rock", "minecraft:flint"),
            Map.entry("ghost", "minecraft:phantom_membrane"), Map.entry("dragon", "minecraft:bone"),
            Map.entry("dark", "minecraft:ink_sac"), Map.entry("steel", "minecraft:iron_nugget"),
            Map.entry("fairy", "minecraft:glowstone_dust"), Map.entry("normal", "minecraft:leather"));

    private SpeciesWriter() {
    }

    /** The data files for a design (paths under data/). modelHeight/modelWidth in model units. */
    public static Map<String, byte[]> data(Design d, int dex, float modelHeight, float modelWidth, Rig.Kind kind, boolean wings) {
        Map<String, byte[]> out = new LinkedHashMap<>();
        out.put("data/" + NS + "/species/custom/" + d.id + ".json", ModelBuilder.json(species(d, dex, modelHeight, modelWidth, kind, wings)));
        if (d.preEvolution != null) {
            JsonObject add = new JsonObject();
            add.addProperty("target", d.preEvolution.species);
            JsonArray evos = new JsonArray();
            evos.add(evolution(d.preEvolution.species.substring(d.preEvolution.species.indexOf(':') + 1) + "_" + d.id,
                    d.preEvolution, NS + ":" + d.id));
            add.add("evolutions", evos);
            out.put("data/" + NS + "/species_additions/" + d.id + "_from.json", ModelBuilder.json(add));
        }
        if (d.spawn != null && d.spawn.enabled) out.put("data/" + NS + "/spawn_pool_world/" + d.id + ".json", ModelBuilder.json(spawns(d)));
        JsonObject entry = new JsonObject();
        entry.addProperty("id", NS + ":" + d.id);
        entry.addProperty("speciesId", NS + ":" + d.id);
        entry.add("displayAspects", new JsonArray());
        entry.add("conditionAspects", new JsonArray());
        JsonArray forms = new JsonArray();
        JsonObject f = new JsonObject();
        f.addProperty("displayForm", "Normal");
        JsonArray uf = new JsonArray();
        uf.add("Normal");
        f.add("unlockForms", uf);
        forms.add(f);
        entry.add("forms", forms);
        entry.add("variations", new JsonArray());
        out.put("data/" + NS + "/dex_entries/pokemon/" + d.id + ".json", ModelBuilder.json(entry));
        return out;
    }

    /** baseScale: the model's longest side (in units at scale 1) scaled to the design's size in blocks. */
    public static double scale(Design d, float longest) {
        return Math.round(d.height * 16.0 / Math.max(1, longest) * 1000) / 1000.0;
    }

    static JsonObject species(Design d, int dex, float modelHeight, float modelWidth, Rig.Kind kind, boolean wings) {
        JsonObject o = new JsonObject();
        o.addProperty("implemented", true);
        o.addProperty("nationalPokedexNumber", dex);
        o.addProperty("name", d.name.replaceAll("[^\\x20-\\x7E]", ""));
        o.addProperty("primaryType", d.types.get(0));
        if (d.types.size() > 1) o.addProperty("secondaryType", d.types.get(1));
        o.addProperty("maleRatio", d.maleRatio);
        float longest = Math.max(modelHeight, modelWidth);
        o.addProperty("height", Math.max(1, Math.round(d.height * modelHeight / longest * 10)));   // Pokédex: metres x 10
        o.addProperty("weight", Math.max(1, Math.round(d.weight * 10)));
        JsonArray dexText = new JsonArray();
        dexText.add(NS + ".species." + d.id + ".desc");
        o.add("pokedex", dexText);
        JsonArray labels = new JsonArray();
        labels.add("pokeizer");
        labels.add("custom");
        if (d.legendary) labels.add("legendary");
        o.add("labels", labels);
        o.add("aspects", new JsonArray());
        JsonArray ab = new JsonArray();
        for (String a : d.abilities) ab.add(a);
        if (d.hidden != null && !d.hidden.isBlank()) ab.add("h:" + d.hidden);
        o.add("abilities", ab);
        JsonArray eg = new JsonArray();
        for (String g : d.legendary ? List.of("undiscovered") : d.eggGroups) eg.add(g);
        o.add("eggGroups", eg);
        String[] keys = {"hp", "attack", "defence", "special_attack", "special_defence", "speed"};
        JsonObject bs = new JsonObject(), ev = new JsonObject();
        int top = 0;
        for (int i = 1; i < 6; i++) if (d.stats[i] > d.stats[top]) top = i;
        int pts = d.total() < 350 ? 1 : d.total() < 500 ? 2 : 3;
        for (int i = 0; i < 6; i++) {
            bs.addProperty(keys[i], d.stats[i]);
            ev.addProperty(keys[i], i == top ? pts : 0);
        }
        o.add("baseStats", bs);
        o.add("evYield", ev);
        o.addProperty("baseExperienceYield", d.baseExp);
        o.addProperty("experienceGroup", d.growth);
        o.addProperty("catchRate", d.catchRate);
        o.addProperty("eggCycles", d.legendary ? 120 : 20);
        o.addProperty("baseFriendship", 50);
        o.addProperty("shoulderMountable", d.height <= 0.7f);
        double scale = scale(d, longest);
        o.addProperty("baseScale", scale);
        // Cobblemon multiplies the hitbox by baseScale: it is in blocks at scale 1 (model units / 16)
        JsonObject hb = new JsonObject();
        hb.addProperty("width", Math.round(Math.max(0.2, Math.min(modelWidth, modelHeight * 1.5) / 16.0 * 0.75) * 100) / 100.0);
        hb.addProperty("height", Math.round(modelHeight / 16.0 * 100) / 100.0);
        hb.addProperty("fixed", false);
        o.add("hitbox", hb);
        JsonObject beh = new JsonObject();
        JsonObject rest = new JsonObject();
        rest.addProperty("canSleep", true);
        rest.addProperty("willSleepOnBed", true);
        JsonArray times = new JsonArray();
        times.add(d.types.contains("dark") || d.types.contains("ghost") ? "day" : "night");
        rest.add("times", times);
        rest.addProperty("drowsyChance", 0.0014);
        rest.addProperty("rouseChance", 0.0042);
        beh.add("resting", rest);
        JsonObject moving = new JsonObject();
        JsonObject walk = new JsonObject();
        walk.addProperty("walkSpeed", kind == Rig.Kind.QUADRUPED ? 0.3 : 0.22);
        moving.add("walk", walk);
        JsonObject swim = new JsonObject();
        boolean water = d.types.contains("water");
        swim.addProperty("avoidsWater", !water);
        swim.addProperty("canSwimInWater", water);
        if (water) {
            swim.addProperty("swimSpeed", 0.35);
            swim.addProperty("canBreatheUnderwater", kind == Rig.Kind.SERPENT || kind == Rig.Kind.FLOATER);
        }
        moving.add("swim", swim);
        if (wings || kind == Rig.Kind.FLOATER) {
            JsonObject fly = new JsonObject();
            fly.addProperty("canFly", true);
            fly.addProperty("flySpeedHorizontal", "0.4");
            moving.add("fly", fly);
        }
        beh.add("moving", moving);
        JsonObject combat = new JsonObject();
        combat.addProperty("willDefendOwner", true);
        combat.addProperty("willDefendSelf", true);
        beh.add("combat", combat);
        o.add("behaviour", beh);
        JsonObject drops = new JsonObject();
        drops.addProperty("amount", 2);
        JsonArray de = new JsonArray();
        for (String t : d.types) {
            JsonObject e = new JsonObject();
            e.addProperty("item", DROPS.getOrDefault(t, "minecraft:leather"));
            e.addProperty("quantityRange", "0-2");
            de.add(e);
        }
        drops.add("entries", de);
        o.add("drops", drops);
        JsonArray mv = new JsonArray();
        for (String m : d.levelMoves) mv.add(m);
        for (String m : d.eggMoves) mv.add("egg:" + m);
        for (String m : d.tmMoves) mv.add("tm:" + m);
        o.add("moves", mv);
        if (d.evolution != null) {
            JsonArray evos = new JsonArray();
            String target = d.evolution.species;
            evos.add(evolution(d.id + "_" + target.substring(target.indexOf(':') + 1), d.evolution, target));
            o.add("evolutions", evos);
        }
        if (d.preEvolution != null) o.addProperty("preEvolution", d.preEvolution.species);
        return o;
    }

    static JsonObject evolution(String id, Design.Evo e, String result) {
        JsonObject o = new JsonObject();
        o.addProperty("id", id);
        o.addProperty("variant", e.method.equals("item") ? "item_interact" : "level_up");
        o.addProperty("result", result);
        o.addProperty("consumeHeldItem", false);
        o.add("learnableMoves", new JsonArray());
        JsonArray req = new JsonArray();
        if (e.method.equals("level")) {
            JsonObject r = new JsonObject();
            r.addProperty("variant", "level");
            r.addProperty("minLevel", e.level);
            req.add(r);
        } else if (e.method.equals("friendship")) {
            JsonObject r = new JsonObject();
            r.addProperty("variant", "friendship");
            r.addProperty("amount", 160);
            req.add(r);
        } else {
            o.addProperty("requiredContext", e.item);
        }
        o.add("requirements", req);
        return o;
    }

    static JsonObject spawns(Design d) {
        JsonObject o = new JsonObject();
        o.addProperty("enabled", true);
        o.add("neededInstalledMods", new JsonArray());
        o.add("neededUninstalledMods", new JsonArray());
        JsonArray list = new JsonArray();
        JsonObject s = new JsonObject();
        s.addProperty("id", d.id + "-wild");
        s.addProperty("pokemon", NS + ":" + d.id);
        JsonArray presets = new JsonArray();
        presets.add("natural");
        s.add("presets", presets);
        s.addProperty("type", "pokemon");
        s.addProperty("spawnablePositionType", "grounded");
        s.addProperty("bucket", d.spawn.bucket);
        s.addProperty("level", d.spawn.levels);
        s.addProperty("weight", d.spawn.weight);
        JsonObject cond = new JsonObject();
        cond.addProperty("canSeeSky", true);
        JsonArray biomes = new JsonArray();
        for (String b : d.spawn.biomes) biomes.add(b);
        cond.add("biomes", biomes);
        if (!d.spawn.time.equals("any")) cond.addProperty("timeRange", d.spawn.time);
        s.add("condition", cond);
        list.add(s);
        o.add("spawns", list);
        return o;
    }

    /** Lang lines for the creations' resource pack. */
    public static Map<String, String> lang(Design d) {
        Map<String, String> m = new LinkedHashMap<>();
        m.put(NS + ".species." + d.id + ".name", d.name);
        m.put(NS + ".species." + d.id + ".desc", d.entry == null ? "" : d.entry);
        return m;
    }
}
