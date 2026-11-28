package io.github.cobbleeffort.pokeizer.pipeline;

import java.util.ArrayList;
import java.util.List;

/** What the builder decides about a creation: everything its species data needs. Sent as JSON between the screen
 *  and the server, which checks every field against Cobblemon's registries before writing anything. */
public final class Design {
    public String id = "";
    public String name = "";
    public String entry = "";
    public List<String> types = new ArrayList<>();
    public List<String> abilities = new ArrayList<>();
    public String hidden = "";
    /** hp, attack, defence, special attack, special defence, speed. */
    public int[] stats = {50, 50, 50, 50, 50, 50};
    /** How big it is in game: its longest side (height, or length for long bodies), in blocks (= metres). */
    public float height = 1;
    public float weight = 20;
    public int catchRate = 120;
    /** Share of males, -1 = genderless. */
    public float maleRatio = 0.5f;
    public String growth = "medium_fast";
    public List<String> eggGroups = new ArrayList<>();
    public int baseExp = 100;
    /** "level:move" entries. */
    public List<String> levelMoves = new ArrayList<>();
    public List<String> tmMoves = new ArrayList<>();
    public List<String> eggMoves = new ArrayList<>();
    /** The animation prefab: biped, quadruped, floater, serpent ("" = what the rigger found). */
    public String kind = "";
    public boolean legendary;
    /** What it evolves into, or null. */
    public Evo evolution;
    /** What evolves into it, or null. */
    public Evo preEvolution;
    public Spawn spawn = new Spawn();

    public static final class Evo {
        /** A species id, e.g. "cobblemon:pikachu" or "pokeizer:mything". */
        public String species = "";
        /** level, item (used on it) or friendship. */
        public String method = "level";
        public int level = 20;
        public String item = "";
    }

    public static final class Spawn {
        public boolean enabled = true;
        public List<String> biomes = new ArrayList<>();
        /** common, uncommon, rare, ultra-rare. */
        public String bucket = "common";
        public String levels = "5-20";
        /** any, day, night. */
        public String time = "any";
        public float weight = 2;
    }

    public int total() {
        int t = 0;
        for (int s : stats) t += s;
        return t;
    }
}
