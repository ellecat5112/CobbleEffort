package io.github.cobbleeffort.pokeizer.pipeline;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

/**
 * A triangle soup read from a model file: per triangle its three corners (position, texture coordinate, colour) and
 * a material. Texture coordinates follow the OBJ convention (v = 0 at the bottom of the image); NaN = none.
 */
public final class Mesh {
    /** The most triangles a model may have (a ~20k-face export is plenty for a voxel model). */
    public static final int MAX_TRIANGLES = 3_000_000;

    public float[] pos = new float[9 * 256];
    public float[] uv = new float[6 * 256];
    public int[] col = new int[3 * 256];
    public int[] mat = new int[256];
    public int count;
    public final List<Material> materials = new ArrayList<>();

    public static final class Material {
        public final String name;
        /** sRGB ARGB tint (texture colour is multiplied by it). */
        public int colour = 0xFFFFFFFF;
        public Texture texture;

        public Material(String name) {
            this.name = name;
        }
    }

    /** A decoded image, ARGB rows top to bottom. */
    public static final class Texture {
        public final int w, h;
        public final int[] argb;

        public Texture(int w, int h, int[] argb) {
            this.w = w;
            this.h = h;
            this.argb = argb;
        }

        /** The texel at (u, v), OBJ convention (v up), repeating. */
        public int sample(float u, float v) {
            float fu = u - (float) Math.floor(u), fv = v - (float) Math.floor(v);
            int x = Math.min(w - 1, (int) (fu * w));
            int y = Math.min(h - 1, (int) ((1 - fv) * h));
            return argb[y * w + x];
        }
    }

    public int material(String name) {
        for (int i = 0; i < materials.size(); i++) if (materials.get(i).name.equals(name)) return i;
        materials.add(new Material(name));
        return materials.size() - 1;
    }

    public void add(float[] a, float[] b, float[] c, float[] ta, float[] tb, float[] tc, int ca, int cb, int cc, int m) {
        if (count >= MAX_TRIANGLES) throw new IllegalArgumentException("The model has more than " + MAX_TRIANGLES + " triangles: reduce it first.");
        if (count == mat.length) {
            int n = mat.length * 2;
            pos = Arrays.copyOf(pos, 9 * n);
            uv = Arrays.copyOf(uv, 6 * n);
            col = Arrays.copyOf(col, 3 * n);
            mat = Arrays.copyOf(mat, n);
        }
        int p = count * 9, q = count * 6, r = count * 3;
        System.arraycopy(a, 0, pos, p, 3);
        System.arraycopy(b, 0, pos, p + 3, 3);
        System.arraycopy(c, 0, pos, p + 6, 3);
        float[][] t = {ta, tb, tc};
        for (int i = 0; i < 3; i++) {
            uv[q + 2 * i] = t[i] == null ? Float.NaN : t[i][0];
            uv[q + 2 * i + 1] = t[i] == null ? Float.NaN : t[i][1];
        }
        col[r] = ca;
        col[r + 1] = cb;
        col[r + 2] = cc;
        mat[count] = m;
        count++;
    }

    /** The colour of a point on triangle t at barycentric (w0, w1, w2): texture x material tint x vertex colour. */
    public int colourAt(int t, float w0, float w1, float w2) {
        Material m = mat[t] < materials.size() ? materials.get(mat[t]) : null;
        int c = m == null ? 0xFFFFFFFF : m.colour;
        if (m != null && m.texture != null) {
            int q = t * 6;
            float u = uv[q] * w0 + uv[q + 2] * w1 + uv[q + 4] * w2;
            float v = uv[q + 1] * w0 + uv[q + 3] * w1 + uv[q + 5] * w2;
            if (!Float.isNaN(u) && !Float.isNaN(v)) c = mul(c, m.texture.sample(u, v));
        }
        int r = t * 3;
        int vc = lerp3(col[r], col[r + 1], col[r + 2], w0, w1, w2);
        return mul(c, vc);
    }

    static int mul(int a, int b) {
        int al = ((a >>> 24) * (b >>> 24) + 127) / 255;
        int r = (((a >> 16) & 255) * ((b >> 16) & 255) + 127) / 255;
        int g = (((a >> 8) & 255) * ((b >> 8) & 255) + 127) / 255;
        int bl = ((a & 255) * (b & 255) + 127) / 255;
        return al << 24 | r << 16 | g << 8 | bl;
    }

    private static int lerp3(int a, int b, int c, float w0, float w1, float w2) {
        if (a == b && b == c) return a;
        int out = 0;
        for (int s = 0; s < 32; s += 8) {
            float v = ((a >>> s) & 255) * w0 + ((b >>> s) & 255) * w1 + ((c >>> s) & 255) * w2;
            out |= Math.max(0, Math.min(255, Math.round(v))) << s;
        }
        return out;
    }

    /** Bounds: {minX, minY, minZ, maxX, maxY, maxZ}. */
    public float[] bounds() {
        float[] b = {Float.MAX_VALUE, Float.MAX_VALUE, Float.MAX_VALUE, -Float.MAX_VALUE, -Float.MAX_VALUE, -Float.MAX_VALUE};
        for (int i = 0; i < count * 9; i += 3) {
            for (int a = 0; a < 3; a++) {
                float v = pos[i + a];
                if (!Float.isFinite(v)) continue;
                b[a] = Math.min(b[a], v);
                b[a + 3] = Math.max(b[a + 3], v);
            }
        }
        return b;
    }

    /** Turns the model so its up axis is +y and its front +z (glTF's frame), then `turns` quarter turns round y
     *  (seen from above, clockwise), then mirrors left and right if asked. up: y, -y, z, -z, x, -x. */
    public void orient(String up, int turns, boolean mirror) {
        for (int i = 0; i < count * 9; i += 3) {
            float x = pos[i], y = pos[i + 1], z = pos[i + 2], nx, ny, nz;
            switch (up) {
                case "z" -> { nx = x; ny = z; nz = -y; }        // CAD / STL: z up, the front faces -y
                case "-z" -> { nx = x; ny = -z; nz = y; }
                case "x" -> { nx = -y; ny = x; nz = z; }
                case "-x" -> { nx = y; ny = -x; nz = z; }
                case "-y" -> { nx = x; ny = -y; nz = -z; }
                default -> { nx = x; ny = y; nz = z; }
            }
            for (int t = 0; t < (turns & 3); t++) {
                float ox = nx;
                nx = nz;
                nz = -ox;
            }
            if (mirror) nx = -nx;
            pos[i] = nx;
            pos[i + 1] = ny;
            pos[i + 2] = nz;
        }
    }
}
