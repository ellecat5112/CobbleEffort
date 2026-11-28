package io.github.cobbleeffort.pokeizer.pipeline;

import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.function.Function;

/** Wavefront OBJ: v (with optional vertex colours), vt, f (polygons fanned into triangles, negative indices),
 *  usemtl, mtllib (Kd colour + map_Kd texture). */
final class Obj {
    private Obj() {
    }

    static Mesh load(String text, Function<String, byte[]> sib) {
        Mesh m = new Mesh();
        List<float[]> v = new ArrayList<>(), vt = new ArrayList<>();
        List<Integer> vc = new ArrayList<>();
        Map<String, float[]> kd = new HashMap<>();
        Map<String, String> mapKd = new HashMap<>();
        int cur = m.material("default");
        boolean anyColour = false;
        for (String raw : text.split("\n")) {
            String line = raw.trim();
            if (line.isEmpty() || line.charAt(0) == '#') continue;
            String[] t = line.split("\\s+");
            switch (t[0]) {
                case "v" -> {
                    v.add(new float[]{f(t, 1), f(t, 2), f(t, 3)});
                    if (t.length >= 7) {
                        float r = f(t, 4), g = f(t, 5), b = f(t, 6);
                        if (r > 1 || g > 1 || b > 1) {
                            r /= 255;
                            g /= 255;
                            b /= 255;
                        }
                        vc.add(ModelFile.rgb(r, g, b, 1));
                        anyColour = true;
                    } else vc.add(0xFFFFFFFF);
                }
                case "vt" -> vt.add(new float[]{f(t, 1), t.length > 2 ? f(t, 2) : 0});
                case "usemtl" -> cur = m.material(line.substring(6).trim());
                case "mtllib" -> {
                    byte[] d = ModelFile.sibling(sib, line.substring(6).trim());
                    if (d != null) mtl(new String(d, StandardCharsets.UTF_8), kd, mapKd);
                }
                case "f" -> {
                    int n = t.length - 1;
                    if (n < 3) continue;
                    int[] vi = new int[n], ti = new int[n];
                    for (int i = 0; i < n; i++) {
                        String[] p = t[i + 1].split("/");
                        vi[i] = index(p[0], v.size());
                        ti[i] = p.length > 1 && !p[1].isEmpty() ? index(p[1], vt.size()) : -1;
                    }
                    for (int i = 1; i + 1 < n; i++) {
                        int a = vi[0], b = vi[i], c = vi[i + 1];
                        if (a < 0 || b < 0 || c < 0 || a >= v.size() || b >= v.size() || c >= v.size()) continue;
                        m.add(v.get(a), v.get(b), v.get(c), uv(vt, ti[0]), uv(vt, ti[i]), uv(vt, ti[i + 1]),
                                vc.get(a), vc.get(b), vc.get(c), cur);
                    }
                }
                default -> {
                }
            }
        }
        for (Mesh.Material mat : m.materials) {
            float[] c = kd.get(mat.name);
            if (c != null) mat.colour = ModelFile.rgb(c[0], c[1], c[2], 1);
            String tex = mapKd.get(mat.name);
            if (tex != null) {
                mat.texture = ModelFile.image(ModelFile.sibling(sib, tex));
                if (mat.texture != null && c != null && c[0] + c[1] + c[2] < 0.05f) mat.colour = 0xFFFFFFFF;   // Kd 0 0 0 with a texture: use the texture
            }
            if (c == null && mat.texture == null && !anyColour) mat.colour = 0xFFB4B4BC;   // no colour at all: light grey
        }
        return m;
    }

    private static void mtl(String text, Map<String, float[]> kd, Map<String, String> mapKd) {
        String name = null;
        for (String raw : text.split("\n")) {
            String line = raw.trim();
            String[] t = line.split("\\s+");
            if (t.length < 2) continue;
            switch (t[0]) {
                case "newmtl" -> name = line.substring(6).trim();
                case "Kd" -> {
                    if (name != null && t.length >= 4) kd.put(name, new float[]{f(t, 1), f(t, 2), f(t, 3)});
                }
                case "map_Kd" -> {
                    if (name == null) continue;
                    // options (-s 1 1 1, -bm 0.5 ...) come first: the file is what follows the last option
                    int i = 1;
                    while (i < t.length - 1 && t[i].startsWith("-")) {
                        i++;
                        while (i < t.length - 1 && t[i].matches("-?[0-9.]+")) i++;
                    }
                    StringBuilder file = new StringBuilder(t[i]);
                    for (int k = i + 1; k < t.length; k++) file.append(' ').append(t[k]);
                    mapKd.put(name, file.toString());
                }
                default -> {
                }
            }
        }
    }

    private static int index(String s, int size) {
        try {
            int i = Integer.parseInt(s);
            return i < 0 ? size + i : i - 1;
        } catch (NumberFormatException e) {
            return -1;
        }
    }

    private static float[] uv(List<float[]> vt, int i) {
        return i >= 0 && i < vt.size() ? vt.get(i) : null;
    }

    private static float f(String[] t, int i) {
        try {
            return i < t.length ? Float.parseFloat(t[i]) : 0;
        } catch (NumberFormatException e) {
            return 0;
        }
    }
}
