package io.github.cobbleeffort.pokeizer.pipeline;

import com.google.gson.Gson;
import com.google.gson.GsonBuilder;
import com.google.gson.JsonArray;
import com.google.gson.JsonObject;

import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.HashMap;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

/**
 * A rigged voxel model -> Cobblemon assets: each bone's voxels covered by as few boxes as it takes (greedy, the
 * biggest box first), box-UV laid out on one texture (Cobblemon only supports box UV), painted from the voxel colours
 * with soft Cobblemon-style shading (lit tops, a gentle gradient down the sides by height, darker undersides, darker
 * creases), plus the shiny texture, geo, animations, poser and resolver.
 */
public final class ModelBuilder {
    public static final Gson GSON = new GsonBuilder().setPrettyPrinting().disableHtmlEscaping().create();
    public static final String NS = "pokeizer";

    public record Box(int bone, int x0, int y0, int z0, int w, int h, int d, int[] uv) {
    }

    public static final class Result {
        public final Map<String, byte[]> files = new LinkedHashMap<>();
        public int boxes, texW, texH, k;
        /** Model height in units (with a floater's lift) and footprint width in units. */
        public float height, width;
    }

    private ModelBuilder() {
    }

    /** Builds every asset of species `sp` (lower-case id) under assets/pokeizer/. scale = baseScale. */
    public static Result build(Rig rig, String sp, double scale, float shinyTurn) {
        Voxels v = rig.v;
        List<Box> boxes = new ArrayList<>();
        for (int b = 1; b < rig.bones.size(); b++) boxes.addAll(fit(v, rig.owner, b));
        Result res = new Result();
        res.boxes = boxes.size();
        int[] tex = layout(boxes);
        int tw = tex[0], th = tex[1];
        int k = tw <= 256 ? 4 : tw <= 512 ? 2 : 1;             // texels per unit: sharp shading on small models
        res.texW = tw;
        res.texH = th;
        res.k = k;
        res.height = v.ny + rig.lift;
        res.width = Math.max(v.nx, v.nz);
        int[] pal = v.palette;
        int[] shinyPal = new int[pal.length];
        for (int i = 0; i < pal.length; i++) shinyPal[i] = Colour.shiny(pal[i], shinyTurn);
        String folder = sp;
        String base = "assets/" + NS + "/";
        res.files.put(base + "textures/pokemon/" + folder + "/" + sp + ".png", Png.encode(paint(v, boxes, tw, th, k, pal), tw * k, th * k));
        res.files.put(base + "textures/pokemon/" + folder + "/" + sp + "_shiny.png", Png.encode(paint(v, boxes, tw, th, k, shinyPal), tw * k, th * k));
        res.files.put(base + "bedrock/pokemon/models/" + folder + "/" + sp + ".geo.json", json(geo(rig, sp, boxes, tw, th)));
        List<String> names = rig.names();
        Map<String, float[]> piv = new HashMap<>();
        for (Rig.Bone b : rig.bones) piv.put(b.name, lifted(b.pivot, rig.lift));
        String group = NS + "_" + sp;
        res.files.put(base + "bedrock/pokemon/animations/" + folder + "/" + group + ".animation.json",
                json(Anims.animations(group, rig.kind.anim(), names, piv)));
        res.files.put(base + "bedrock/pokemon/posers/" + folder + "/" + sp + ".json", json(Anims.poser(group, sp, res.height, scale, names)));
        res.files.put(base + "bedrock/pokemon/resolvers/" + folder + "/0_" + sp + "_base.json", json(resolver(sp)));
        return res;
    }

    static byte[] json(Object o) {
        return (GSON.toJson(o) + "\n").getBytes(StandardCharsets.UTF_8);
    }

    private static float[] lifted(float[] p, float lift) {
        return new float[]{p[0], p[1] + lift, p[2]};
    }

    static JsonObject resolver(String sp) {
        String tex = NS + ":textures/pokemon/" + sp + "/" + sp;
        JsonObject r = new JsonObject();
        r.addProperty("species", NS + ":" + sp);
        r.addProperty("order", 0);
        JsonArray vars = new JsonArray();
        JsonObject a = new JsonObject();
        a.add("aspects", new JsonArray());
        a.addProperty("poser", NS + ":" + sp);
        a.addProperty("model", NS + ":" + sp + ".geo");
        a.addProperty("texture", tex + ".png");
        a.add("layers", new JsonArray());
        vars.add(a);
        JsonObject s = new JsonObject();
        JsonArray sa = new JsonArray();
        sa.add("shiny");
        s.add("aspects", sa);
        s.addProperty("texture", tex + "_shiny.png");
        vars.add(s);
        r.add("variations", vars);
        return r;
    }

    // --- boxes ----------------------------------------------------------------------------------------------------

    /** Covers bone b's voxels with boxes: each new box is the biggest (counting voxels not yet covered) of six ways
     *  to grow from the first uncovered voxel. Boxes may overlap inside the bone: overlapping faces carry the same
     *  colours, so it never shows. */
    static List<Box> fit(Voxels v, int[] owner, int b) {
        int nx = v.nx, ny = v.ny, nz = v.nz;
        boolean[] cov = new boolean[owner.length];
        List<Box> out = new ArrayList<>();
        int[][] orders = {{0, 1, 2}, {0, 2, 1}, {1, 0, 2}, {1, 2, 0}, {2, 0, 1}, {2, 1, 0}};
        for (int y = 0; y < ny; y++)
            for (int z = 0; z < nz; z++)
                for (int x = 0; x < nx; x++) {
                    int i = v.idx(x, y, z);
                    if (owner[i] != b || cov[i]) continue;
                    int[] best = null;
                    long bestScore = -1, bestVol = -1;
                    for (int[] ord : orders) {
                        int[] box = {x, y, z, x + 1, y + 1, z + 1};
                        for (int a : ord) {
                            while (canGrow(v, owner, b, box, a, true)) box[a + 3]++;
                            while (canGrow(v, owner, b, box, a, false)) box[a]--;
                        }
                        long score = 0, vol = (long) (box[3] - box[0]) * (box[4] - box[1]) * (box[5] - box[2]);
                        for (int yy = box[1]; yy < box[4]; yy++)
                            for (int zz = box[2]; zz < box[5]; zz++)
                                for (int xx = box[0]; xx < box[3]; xx++) if (!cov[v.idx(xx, yy, zz)]) score++;
                        if (score > bestScore || score == bestScore && vol > bestVol) {
                            bestScore = score;
                            bestVol = vol;
                            best = box;
                        }
                    }
                    for (int yy = best[1]; yy < best[4]; yy++)
                        for (int zz = best[2]; zz < best[5]; zz++)
                            for (int xx = best[0]; xx < best[3]; xx++) cov[v.idx(xx, yy, zz)] = true;
                    out.add(new Box(b, best[0], best[1], best[2], best[3] - best[0], best[4] - best[1], best[5] - best[2], new int[2]));
                }
        return out;
    }

    private static boolean canGrow(Voxels v, int[] owner, int b, int[] box, int axis, boolean up) {
        int lo = up ? box[axis + 3] : box[axis] - 1;
        int[] dim = {v.nx, v.ny, v.nz};
        if (lo < 0 || lo >= dim[axis]) return false;
        int[] a = box.clone();
        a[axis] = lo;
        a[axis + 3] = lo + 1;
        for (int y = a[1]; y < a[4]; y++)
            for (int z = a[2]; z < a[5]; z++)
                for (int x = a[0]; x < a[3]; x++) if (owner[v.idx(x, y, z)] != b) return false;
        return true;
    }

    /** Shelf-packs the box-UV nets on the smallest square power-of-two texture. Returns {w, h}. */
    static int[] layout(List<Box> boxes) {
        int[][] nets = new int[boxes.size()][];
        int widest = 0;
        for (int i = 0; i < nets.length; i++) {
            Box b = boxes.get(i);
            nets[i] = new int[]{2 * (b.w() + b.d()), b.d() + b.h()};
            widest = Math.max(widest, nets[i][0]);
        }
        Integer[] order = new Integer[nets.length];
        for (int i = 0; i < order.length; i++) order[i] = i;
        Arrays.sort(order, (p, q) -> nets[p][1] != nets[q][1] ? nets[q][1] - nets[p][1] : nets[q][0] - nets[p][0]);
        int tw = 16;
        while (tw < widest) tw *= 2;
        while (true) {
            int x = 0, y = 0, shelf = 0;
            for (int r : order) {
                int w = nets[r][0], h = nets[r][1];
                if (x + w > tw) {
                    x = 0;
                    y += shelf;
                    shelf = 0;
                }
                boxes.get(r).uv()[0] = x;
                boxes.get(r).uv()[1] = y;
                x += w;
                shelf = Math.max(shelf, h);
            }
            if (y + shelf <= tw) return new int[]{tw, tw};
            tw *= 2;
        }
    }

    // --- texture --------------------------------------------------------------------------------------------------

    /** The six faces of a box: UV origin, columns x rows, and for texel (r, c) the voxel just inside and the
     *  outward normal. Layout as vanilla ModelPart / Cobblemon (tools/megas/_boxmodel.py). */
    static int[] paint(Voxels v, List<Box> boxes, int tw, int th, int k, int[] pal) {
        int W = tw * k;
        int[] img = new int[W * th * k];
        for (Box b : boxes) {
            int u = b.uv()[0], vv = b.uv()[1], w = b.w(), h = b.h(), d = b.d();
            int x0 = b.x0(), y0 = b.y0(), z0 = b.z0(), x1 = x0 + w, y1 = y0 + h, z1 = z0 + d;
            for (int f = 0; f < 6; f++) {
                int fu, fv, cols, rows;
                switch (f) {
                    case 0 -> { fu = u + d; fv = vv; cols = w; rows = d; }                 // up
                    case 1 -> { fu = u + d + w; fv = vv; cols = w; rows = d; }             // down
                    case 2 -> { fu = u; fv = vv + d; cols = d; rows = h; }                 // east (-x side)
                    case 3 -> { fu = u + d + w; fv = vv + d; cols = d; rows = h; }         // west (+x side)
                    case 4 -> { fu = u + d; fv = vv + d; cols = w; rows = h; }             // north (front, -z)
                    default -> { fu = u + 2 * d + w; fv = vv + d; cols = w; rows = h; }    // south (back, +z)
                }
                for (int r = 0; r < rows; r++)
                    for (int c = 0; c < cols; c++) {
                        int vx, vy, vz, nxx = 0, nyy = 0, nzz = 0;
                        switch (f) {
                            case 0 -> { vx = x0 + c; vy = y1 - 1; vz = z1 - 1 - r; nyy = 1; }
                            case 1 -> { vx = x0 + c; vy = y0; vz = z1 - 1 - r; nyy = -1; }
                            case 2 -> { vx = x0; vy = y1 - 1 - r; vz = z1 - 1 - c; nxx = -1; }
                            case 3 -> { vx = x1 - 1; vy = y1 - 1 - r; vz = z0 + c; nxx = 1; }
                            case 4 -> { vx = x0 + c; vy = y1 - 1 - r; vz = z0; nzz = -1; }
                            default -> { vx = x1 - 1 - c; vy = y1 - 1 - r; vz = z1 - 1; nzz = 1; }
                        }
                        int col = v.cell[v.idx(vx, vy, vz)] == 0 ? 0xFF808080 : pal[(v.cell[v.idx(vx, vy, vz)] & 0xFF) - 1];
                        boolean open = !v.solid(vx + nxx, vy + nyy, vz + nzz);
                        // in-plane axes of the face as (right, down) in texel space: which neighbour each texel side faces
                        int[] right = texRight(f), down = texDown(f);
                        float light = f == 0 ? 1.07f : f == 1 ? 0.78f : 1.04f - 0.14f * (1 - (vy + 0.5f) / v.ny);
                        for (int sr = 0; sr < k; sr++)
                            for (int sc = 0; sc < k; sc++) {
                                float m = light;
                                if (open) {
                                    float fx = (sc + 0.5f) / k, fy = (sr + 0.5f) / k;     // where in the texel
                                    int ox = vx + nxx, oy = vy + nyy, oz = vz + nzz;
                                    // crease shading: solid voxels beside the cell in front of the face darken that side
                                    float occ = 0;
                                    if (fx > 0.5f && v.solid(ox + right[0], oy + right[1], oz + right[2])) occ += fx - 0.5f;
                                    if (fx < 0.5f && v.solid(ox - right[0], oy - right[1], oz - right[2])) occ += 0.5f - fx;
                                    if (fy > 0.5f && v.solid(ox + down[0], oy + down[1], oz + down[2])) occ += fy - 0.5f;
                                    if (fy < 0.5f && v.solid(ox - down[0], oy - down[1], oz - down[2])) occ += 0.5f - fy;
                                    m *= 1 - 0.32f * Math.min(1, occ * (k > 1 ? 1.4f : 0.6f));
                                    // the outer rim of a silhouette edge a touch darker (only with sub-texels)
                                    if (k > 1) {
                                        boolean rim = sc == k - 1 && edge(v, vx, vy, vz, right, nxx, nyy, nzz, 1)
                                                || sc == 0 && edge(v, vx, vy, vz, right, nxx, nyy, nzz, -1)
                                                || sr == k - 1 && edge(v, vx, vy, vz, down, nxx, nyy, nzz, 1)
                                                || sr == 0 && edge(v, vx, vy, vz, down, nxx, nyy, nzz, -1);
                                        if (rim) m *= 0.9f;
                                    }
                                }
                                img[((fv + r) * k + sr) * W + (fu + c) * k + sc] = Colour.scale(col, m);
                            }
                    }
            }
        }
        return img;
    }

    /** A convex edge: nothing beside the voxel on that side, nor in front of it. */
    private static boolean edge(Voxels v, int x, int y, int z, int[] dir, int nx, int ny, int nz, int s) {
        int ax = x + s * dir[0], ay = y + s * dir[1], az = z + s * dir[2];
        return !v.solid(ax, ay, az) && !v.solid(ax + nx, ay + ny, az + nz);
    }

    /** The voxel step for moving one texel right (columns) on each face. */
    private static int[] texRight(int f) {
        return switch (f) {
            case 0, 1, 4 -> new int[]{1, 0, 0};
            case 2 -> new int[]{0, 0, -1};
            case 3 -> new int[]{0, 0, 1};
            default -> new int[]{-1, 0, 0};
        };
    }

    /** The voxel step for moving one texel down (rows) on each face. */
    private static int[] texDown(int f) {
        return f <= 1 ? new int[]{0, 0, -1} : new int[]{0, -1, 0};
    }

    // --- geometry -------------------------------------------------------------------------------------------------

    static JsonObject geo(Rig rig, String sp, List<Box> boxes, int tw, int th) {
        Voxels v = rig.v;
        float ox = -v.nx / 2f, oz = -v.nz / 2f, oy = rig.lift;
        JsonArray bones = new JsonArray();
        Map<Integer, JsonArray> cubes = new HashMap<>();
        for (Box b : boxes) {
            JsonObject c = new JsonObject();
            c.add("origin", nums(b.x0() + ox, b.y0() + oy, b.z0() + oz));
            c.add("size", nums(b.w(), b.h(), b.d()));
            JsonArray uv = new JsonArray();
            uv.add(b.uv()[0]);
            uv.add(b.uv()[1]);
            c.add("uv", uv);
            cubes.computeIfAbsent(b.bone(), q -> new JsonArray()).add(c);
        }
        for (int i = 0; i < rig.bones.size(); i++) {
            Rig.Bone b = rig.bones.get(i);
            JsonObject o = new JsonObject();
            o.addProperty("name", b.name);
            if (b.parent != null) o.addProperty("parent", b.parent);
            o.add("pivot", nums(b.pivot[0], b.pivot[1] + (i == 0 ? 0 : oy), b.pivot[2]));
            if (cubes.containsKey(i)) o.add("cubes", cubes.get(i));
            bones.add(o);
        }
        bones.add(locator("locator_root", sp, 0));
        bones.add(locator("locator_top", sp, v.ny + oy));
        JsonObject desc = new JsonObject();
        desc.addProperty("identifier", "geometry." + sp);
        desc.addProperty("texture_width", tw);
        desc.addProperty("texture_height", th);
        desc.addProperty("visible_bounds_width", 8);
        desc.addProperty("visible_bounds_height", 8);
        desc.add("visible_bounds_offset", nums(0, 3, 0));
        JsonObject g = new JsonObject();
        g.add("description", desc);
        g.add("bones", bones);
        JsonArray geos = new JsonArray();
        geos.add(g);
        JsonObject out = new JsonObject();
        out.addProperty("format_version", "1.12.0");
        out.add("minecraft:geometry", geos);
        return out;
    }

    private static JsonObject locator(String name, String parent, float y) {
        JsonObject o = new JsonObject();
        o.addProperty("name", name);
        o.addProperty("parent", parent);
        o.add("pivot", nums(0, y, 0));
        return o;
    }

    private static JsonArray nums(float... v) {
        JsonArray a = new JsonArray();
        for (float f : v) a.add(Math.round(f * 1000) / 1000.0);
        return a;
    }
}
