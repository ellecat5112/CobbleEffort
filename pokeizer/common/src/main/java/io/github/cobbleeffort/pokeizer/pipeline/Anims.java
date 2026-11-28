package io.github.cobbleeffort.pokeizer.pipeline;

import com.google.gson.JsonArray;
import com.google.gson.JsonObject;
import com.google.gson.JsonPrimitive;

import java.util.ArrayList;
import java.util.Collections;
import java.util.HashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;

/**
 * The prefab animations and poser, a port of tools/megas/_rig.py (the rig our hand-built Pokémon use): idle, walk,
 * battle idle, sleep, cry, physical/special/status moves and faint, made from the bone names (body, head, jaw, tail,
 * wings, arms, legs; anything else sways). Kinds: quadruped, biped, floater.
 */
public final class Anims {
    private Anims() {
    }

    interface Fn {
        double[] at(double t);
    }

    private static double sin(double t, double cycles, double phase) {
        return Math.sin(2 * Math.PI * (cycles * t + phase));
    }

    private static double sin(double t) {
        return sin(t, 1, 0);
    }

    private static String time(double t) {
        double r = Math.round(t * 10000) / 10000.0;
        String s = Double.toString(r);
        return s.contains("E") ? String.format(java.util.Locale.ROOT, "%.4f", r) : s;
    }

    private static JsonArray vec(double[] v) {
        JsonArray a = new JsonArray();
        for (double d : v) {
            double r = Math.round(d * 1000) / 1000.0;
            a.add(new JsonPrimitive(r == 0 ? 0.0 : r));
        }
        return a;
    }

    static JsonObject track(double length, Fn fn, int steps) {
        if (steps <= 0) steps = Math.max(4, (int) Math.round(length * 8));
        JsonObject o = new JsonObject();
        for (int s = 0; s <= steps; s++) {
            double t = (double) s / steps;
            o.add(time(t * length), vec(fn.at(t)));
        }
        return o;
    }

    static JsonObject track(double length, Fn fn) {
        return track(length, fn, 0);
    }

    static JsonObject keys(double[][] pts) {
        JsonObject o = new JsonObject();
        for (double[] p : pts) o.add(time(p[0]), vec(new double[]{p[1], p[2], p[3]}));
        return o;
    }

    private static JsonObject rot(JsonObject track) {
        JsonObject o = new JsonObject();
        o.add("rotation", track);
        return o;
    }

    private static JsonObject pos(JsonObject track) {
        JsonObject o = new JsonObject();
        o.add("position", track);
        return o;
    }

    private static JsonObject both(JsonObject position, JsonObject rotation) {
        JsonObject o = new JsonObject();
        o.add("position", position);
        o.add("rotation", rotation);
        return o;
    }

    private static JsonObject anim(boolean loop, double length, JsonObject bones) {
        JsonObject o = new JsonObject();
        if (loop) o.addProperty("loop", true);
        o.addProperty("animation_length", length);
        o.add("bones", bones);
        return o;
    }

    /** The animation file for `group`. names = bones below the root; piv = their pivots. */
    public static JsonObject animations(String group, String kind, List<String> names, Map<String, float[]> piv) {
        Set<String> has = new HashSet<>(names);
        boolean floater = kind.equals("floater"), quad = kind.equals("quadruped");
        double bob = floater ? 1.0 : 0.3;
        List<String> legs = new ArrayList<>();
        for (String n : names) if (n.startsWith("leg")) legs.add(n);
        Collections.sort(legs);
        Set<String> known = Set.of("body", "head", "tail", "cap", "mane", "skirt", "wing_left", "wing_right", "arm_left", "arm_right", "jaw");
        List<String> extras = new ArrayList<>();
        for (String n : names) if (!known.contains(n) && !n.startsWith("leg") && !n.startsWith("spin") && !n.startsWith("ring")) extras.add(n);
        JsonObject A = new JsonObject();

        // idle
        JsonObject idle = new JsonObject();
        idle.add("body", pos(track(3, t -> new double[]{0, floater ? bob * sin(t) : -bob * (1 - Math.cos(2 * Math.PI * t)) / 2, 0})));
        if (has.contains("head")) idle.add("head", rot(track(3, t -> new double[]{2 * sin(t, 1, 0.2), 4 * sin(t, 0.5, 0), 0})));
        if (has.contains("tail")) idle.add("tail", rot(track(3, t -> new double[]{0, 8 * sin(t), 0})));
        if (has.contains("wing_left")) {
            idle.add("wing_left", rot(track(3, t -> new double[]{0, 6 * sin(t), 4 * sin(t)})));
            idle.add("wing_right", rot(track(3, t -> new double[]{0, -6 * sin(t), -4 * sin(t)})));
        }
        for (String arm : new String[]{"arm_left", "arm_right"}) {
            int sg = arm.endsWith("left") ? 1 : -1;
            if (has.contains(arm)) idle.add(arm, rot(track(3, t -> new double[]{4 * sin(t, 1, 0.25), 0, sg * 3 * sin(t)})));
        }
        for (int k = 0; k < extras.size(); k++) {
            String nm = extras.get(k);
            int sg = nm.endsWith("left") ? 1 : -1;
            double ph = k * 0.2;
            idle.add(nm, rot(track(3, t -> new double[]{2 * sin(t, 1, ph), 0, 3 * sg * sin(t, 1, ph)})));
        }
        A.add("ground_idle", anim(true, 3.0, idle));

        // walk
        JsonObject walk = new JsonObject();
        double walkLen = floater ? 1.5 : 1.0;
        if (floater) walk.add("body", both(track(1.5, t -> new double[]{0, 0.8 * sin(t, 2, 0), 0}), track(1.5, t -> new double[]{12, 0, 2 * sin(t)})));
        else walk.add("body", both(track(1, t -> new double[]{0, -0.4 * Math.abs(sin(t)), 0}), track(1, t -> new double[]{0, 0, 1.5 * sin(t)})));
        if (has.contains("head")) walk.add("head", rot(track(1, t -> new double[]{3 * sin(t, 2, 0.25), 0, 0})));
        if (has.contains("tail")) walk.add("tail", rot(track(1, t -> new double[]{0, 12 * sin(t), 0})));
        if (has.contains("wing_left")) {
            walk.add("wing_left", rot(track(1, t -> new double[]{0, 10 * sin(t, 2, 0), 14 * sin(t, 2, 0)})));
            walk.add("wing_right", rot(track(1, t -> new double[]{0, -10 * sin(t, 2, 0), -14 * sin(t, 2, 0)})));
        }
        for (String arm : new String[]{"arm_left", "arm_right"}) {
            double ph = arm.endsWith("left") ? 0.5 : 0.0;
            if (has.contains(arm)) walk.add(arm, rot(track(1, t -> new double[]{18 * sin(t, 1, ph), 0, 0})));
        }
        for (int k = 0; k < extras.size(); k++) {
            double ph = k * 0.5;
            walk.add(extras.get(k), rot(track(1, t -> new double[]{6 * sin(t, 1, ph), 0, 0})));
        }
        double legAmp = 22;
        for (int k = 0; k < legs.size(); k++) {
            String leg = legs.get(k);
            int bit = (k % 2) ^ ((leg.contains("back") && quad) ? 1 : 0);
            double ph = 0.5 * bit;
            walk.add(leg, rot(track(1, t -> new double[]{legAmp * sin(t, 1, ph), 0, 0})));
        }
        A.add("ground_walk", anim(true, walkLen, walk));

        // battle idle
        JsonObject battle = new JsonObject();
        battle.add("body", pos(track(2, t -> new double[]{0, floater ? 0.8 * sin(t) : -0.5 - 0.3 * sin(t), 0})));
        if (has.contains("head")) battle.add("head", rot(track(2, t -> new double[]{8 + 2 * sin(t), 3 * sin(t, 0.5, 0), 0})));
        if (has.contains("tail")) battle.add("tail", rot(track(2, t -> new double[]{-10, 14 * sin(t), 0})));
        if (has.contains("wing_left")) {
            battle.add("wing_left", rot(track(2, t -> new double[]{0, 18 + 8 * sin(t, 2, 0), 10})));
            battle.add("wing_right", rot(track(2, t -> new double[]{0, -18 - 8 * sin(t, 2, 0), -10})));
        }
        for (String arm : new String[]{"arm_left", "arm_right"}) {
            int sg = arm.endsWith("left") ? 1 : -1;
            if (has.contains(arm)) battle.add(arm, rot(track(2, t -> new double[]{-25 + 5 * sin(t), 0, sg * (8 + 3 * sin(t, 1, 0.3))})));
        }
        for (String nm : extras) {
            int sg = nm.endsWith("left") ? 1 : -1;
            battle.add(nm, rot(track(2, t -> new double[]{-6 + 3 * sin(t), 0, sg * (4 + 3 * sin(t, 1, 0.3))})));
        }
        A.add("battle_idle", anim(true, 2.0, battle));

        // sleep
        double legTop = 0;
        for (String l : legs) legTop = Math.max(legTop, piv.get(l)[1]);
        double drop = !legs.isEmpty() ? -(legTop - 1) : floater ? -4 : -2;
        JsonObject sleep = new JsonObject();
        sleep.add("body", pos(track(4, t -> new double[]{0, drop - 0.3 * (1 - Math.cos(2 * Math.PI * t)) / 2, 0})));
        for (String leg : legs) {
            double a = leg.contains("front") ? -75 : 60;
            sleep.add(leg, both(track(4, t -> new double[]{0, drop, 0}), track(4, t -> new double[]{a, 0, 0})));
        }
        if (has.contains("head")) sleep.add("head", rot(track(4, t -> new double[]{16 + 1.5 * sin(t), 0, 0})));
        if (has.contains("tail")) sleep.add("tail", rot(track(4, t -> new double[]{0, 35, 0})));
        if (has.contains("wing_left")) {
            sleep.add("wing_left", rot(track(4, t -> new double[]{0, -30, -8})));
            sleep.add("wing_right", rot(track(4, t -> new double[]{0, 30, 8})));
        }
        for (String arm : new String[]{"arm_left", "arm_right"}) {
            int sg = arm.endsWith("left") ? 1 : -1;
            if (has.contains(arm)) sleep.add(arm, rot(track(4, t -> new double[]{10, 0, -sg * 6})));
        }
        A.add("sleep", anim(true, 4.0, sleep));

        // cry
        JsonObject cry = new JsonObject();
        cry.add("body", pos(keys(new double[][]{{0, 0, 0, 0}, {0.35, 0, 1, 0}, {1.1, 0, 0.8, 0}, {1.5, 0, 0, 0}})));
        if (has.contains("head")) cry.add("head", rot(keys(new double[][]{{0, 0, 0, 0}, {0.35, -25, 0, 0}, {0.55, -22, -8, 0},
                {0.75, -22, 8, 0}, {1.1, -15, 0, 0}, {1.5, 0, 0, 0}})));
        if (has.contains("wing_left")) {
            cry.add("wing_left", rot(keys(new double[][]{{0, 0, 0, 0}, {0.35, 0, 25, 15}, {1.1, 0, 20, 12}, {1.5, 0, 0, 0}})));
            cry.add("wing_right", rot(keys(new double[][]{{0, 0, 0, 0}, {0.35, 0, -25, -15}, {1.1, 0, -20, -12}, {1.5, 0, 0, 0}})));
        }
        for (String arm : new String[]{"arm_left", "arm_right"}) {
            int sg = arm.endsWith("left") ? 1 : -1;
            if (has.contains(arm)) cry.add(arm, rot(keys(new double[][]{{0, 0, 0, 0}, {0.35, -40, 0, sg * 20}, {1.1, -35, 0, sg * 18}, {1.5, 0, 0, 0}})));
        }
        A.add("cry", anim(false, 1.5, cry));

        // physical
        JsonObject phys = new JsonObject();
        phys.add("body", both(keys(new double[][]{{0, 0, 0, 0}, {0.25, 0, 0.4, 2}, {0.45, 0, -0.6, -5}, {0.8, 0, 0, 0}}),
                keys(new double[][]{{0, 0, 0, 0}, {0.25, -6, 0, 0}, {0.45, 10, 0, 0}, {0.8, 0, 0, 0}})));
        if (has.contains("head")) phys.add("head", rot(keys(new double[][]{{0, 0, 0, 0}, {0.25, -20, 0, 0}, {0.45, 30, 0, 0}, {0.8, 0, 0, 0}})));
        if (has.contains("tail")) phys.add("tail", rot(keys(new double[][]{{0, 0, 0, 0}, {0.25, 0, -30, 0}, {0.45, 0, 40, 0}, {0.8, 0, 0, 0}})));
        if (has.contains("wing_left")) {
            phys.add("wing_left", rot(keys(new double[][]{{0, 0, 0, 0}, {0.25, 0, 30, 20}, {0.45, 0, -10, -10}, {0.8, 0, 0, 0}})));
            phys.add("wing_right", rot(keys(new double[][]{{0, 0, 0, 0}, {0.25, 0, -30, -20}, {0.45, 0, 10, 10}, {0.8, 0, 0, 0}})));
        }
        for (String arm : new String[]{"arm_left", "arm_right"})
            if (has.contains(arm)) phys.add(arm, rot(keys(new double[][]{{0, 0, 0, 0}, {0.25, -70, 0, 0}, {0.45, 30, 0, 0}, {0.8, 0, 0, 0}})));
        for (String nm : extras) phys.add(nm, rot(keys(new double[][]{{0, 0, 0, 0}, {0.25, -20, 0, 0}, {0.45, 15, 0, 0}, {0.8, 0, 0, 0}})));
        A.add("physical", anim(false, 0.8, phys));

        // special
        JsonObject spec = new JsonObject();
        spec.add("body", pos(keys(new double[][]{{0, 0, 0, 0}, {0.3, 0, 0.8, 0}, {0.6, 0, 0.8, 0}, {1.0, 0, 0, 0}})));
        if (has.contains("head")) spec.add("head", rot(keys(new double[][]{{0, 0, 0, 0}, {0.3, -18, 0, 0}, {0.6, -18, 0, 0}, {1.0, 0, 0, 0}})));
        for (String w : new String[]{"wing_left", "wing_right"}) {
            int sg = w.endsWith("left") ? 1 : -1;
            if (has.contains(w)) spec.add(w, rot(keys(new double[][]{{0, 0, 0, 0}, {0.3, 0, 20 * sg, 20 * sg}, {0.6, 0, 20 * sg, 20 * sg}, {1.0, 0, 0, 0}})));
        }
        for (String arm : new String[]{"arm_left", "arm_right"}) {
            int sg = arm.endsWith("left") ? 1 : -1;
            if (has.contains(arm)) spec.add(arm, rot(keys(new double[][]{{0, 0, 0, 0}, {0.3, -60, 0, sg * 25}, {0.6, -60, 0, sg * 25}, {1.0, 0, 0, 0}})));
        }
        A.add("special", anim(false, 1.0, spec));

        // status
        JsonObject status = new JsonObject();
        status.add("body", pos(keys(new double[][]{{0, 0, 0, 0}, {0.5, 0, 0.6, 0}, {1.0, 0, 0, 0}})));
        if (has.contains("head")) status.add("head", rot(keys(new double[][]{{0, 0, 0, 0}, {0.25, 0, -14, 0}, {0.5, 0, 14, 0}, {0.75, 0, -6, 0}, {1.0, 0, 0, 0}})));
        A.add("status", anim(false, 1.0, status));

        // faint
        JsonObject faint = new JsonObject();
        faint.add("body", both(keys(new double[][]{{0, 0, 0, 0}, {2.0, 0, drop, 0}}), keys(new double[][]{{0, 0, 0, 0}, {2.0, 8, 0, 10}})));
        for (String leg : legs) {
            double a = leg.contains("front") ? -75 : 60;
            faint.add(leg, both(keys(new double[][]{{0, 0, 0, 0}, {2.0, 0, drop, 0}}), keys(new double[][]{{0, 0, 0, 0}, {2.0, a, 0, 0}})));
        }
        if (has.contains("head")) faint.add("head", rot(keys(new double[][]{{0, 0, 0, 0}, {2.0, 28, 0, 0}})));
        JsonObject fa = anim(false, 2.0, faint);
        fa.addProperty("loop", "hold_on_last_frame");
        A.add("faint", fa);

        JsonObject out = new JsonObject();
        out.addProperty("format_version", "1.8.0");
        JsonObject anims = new JsonObject();
        for (String k : A.keySet()) anims.add("animation." + group + "." + k, A.get(k));
        out.add("animations", anims);
        return out;
    }

    /** The poser: standing/battle/walking/sleeping poses and the move animations. height in model units. */
    public static JsonObject poser(String group, String root, double height, double scale, List<String> names) {
        String g = group;
        double h = height * scale / 16;
        JsonObject o = new JsonObject();
        o.addProperty("portraitScale", Math.round(1.6 / Math.max(1.0, h) * 100) / 100.0);
        o.add("portraitTranslation", arr(0, Math.round(h * 0.55 * 100) / 100.0, 0));
        o.addProperty("profileScale", Math.round(0.95 / Math.max(1.0, h) * 100) / 100.0);
        o.add("profileTranslation", arr(0, Math.round(h * 0.25 * 100) / 100.0, 0));
        o.addProperty("rootBone", root);
        JsonObject an = new JsonObject();
        an.addProperty("cry", "q.bedrock_stateful('" + g + "', 'cry')");
        for (String m : new String[]{"physical", "special", "status"})
            an.addProperty(m, "q.bedrock_primary('" + g + "', '" + m + "', q.curve('symmetrical_wide'))");
        an.addProperty("faint", "q.bedrock_primary('" + g + "', 'faint', q.curve('one'))");
        o.add("animations", an);
        boolean head = names.contains("head");
        JsonObject poses = new JsonObject();
        poses.add("battle_standing", pose(new String[]{"STAND", "FLOAT", "HOVER"}, true, 10, head, "q.bedrock('" + g + "', 'battle_idle')"));
        poses.add("standing", pose(new String[]{"STAND", "NONE", "FLOAT", "HOVER", "PORTRAIT", "PROFILE"}, false, 10, head, "q.bedrock('" + g + "', 'ground_idle')"));
        poses.add("walking", pose(new String[]{"WALK", "SWIM", "FLY"}, null, 10, head, "q.bedrock('" + g + "', 'ground_walk')"));
        poses.add("sleeping", pose(new String[]{"SLEEP"}, null, 20, false, "q.bedrock('" + g + "', 'sleep')"));
        o.add("poses", poses);
        return o;
    }

    private static JsonObject pose(String[] types, Boolean battle, int ticks, boolean look, String anim) {
        JsonObject p = new JsonObject();
        JsonArray t = new JsonArray();
        for (String s : types) t.add(s);
        p.add("poseTypes", t);
        if (battle != null) p.addProperty("isBattle", battle);
        p.addProperty("transformTicks", ticks);
        JsonArray a = new JsonArray();
        if (look) a.add("q.look('head')");
        a.add(anim);
        p.add("animations", a);
        return p;
    }

    private static JsonArray arr(double... v) {
        JsonArray a = new JsonArray();
        for (double d : v) a.add(d);
        return a;
    }
}
