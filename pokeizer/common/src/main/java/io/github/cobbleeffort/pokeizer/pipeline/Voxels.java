package io.github.cobbleeffort.pokeizer.pipeline;

import java.io.ByteArrayInputStream;
import java.io.ByteArrayOutputStream;
import java.io.DataInputStream;
import java.io.DataOutputStream;
import java.io.IOException;
import java.util.Arrays;
import java.util.Random;
import java.util.zip.DeflaterOutputStream;
import java.util.zip.InflaterInputStream;

/**
 * A coloured voxel grid: one voxel = one model unit (1/16 block at scale 1). x runs to the creature's left, y up
 * (the model stands on y = 0), z to the back (the front faces -z), as Cobblemon's models are laid out. Each cell holds
 * 0 (empty) or a palette index + 1; the palette is the model's few flat colours (k-means of the surface colours).
 */
public final class Voxels {
    public static final int MAX_DIM = 128;
    public final int nx, ny, nz;
    public final byte[] cell;
    public final int[] palette;

    public Voxels(int nx, int ny, int nz, byte[] cell, int[] palette) {
        this.nx = nx;
        this.ny = ny;
        this.nz = nz;
        this.cell = cell;
        this.palette = palette;
    }

    public int idx(int x, int y, int z) {
        return (y * nz + z) * nx + x;
    }

    public boolean in(int x, int y, int z) {
        return x >= 0 && y >= 0 && z >= 0 && x < nx && y < ny && z < nz;
    }

    public boolean solid(int x, int y, int z) {
        return in(x, y, z) && cell[idx(x, y, z)] != 0;
    }

    /** ARGB of a solid voxel. */
    public int colour(int x, int y, int z) {
        int c = cell[idx(x, y, z)] & 0xFF;
        return c == 0 ? 0 : palette[c - 1];
    }

    public int count() {
        int n = 0;
        for (byte b : cell) if (b != 0) n++;
        return n;
    }

    // --- from a mesh ------------------------------------------------------------------------------------------------

    /** Voxelises a mesh so its longest side is `res` voxels, fills the inside, drops loose specks and reduces the
     *  colours to `colours` flat ones. */
    public static Voxels of(Mesh m, int res, int colours) {
        res = Math.max(8, Math.min(MAX_DIM, res));
        float[] b = m.bounds();
        float ext = Math.max(b[3] - b[0], Math.max(b[4] - b[1], b[5] - b[2]));
        if (!(ext > 0) || !Float.isFinite(ext)) throw new IllegalArgumentException("The model has no size.");
        float s = res / ext;
        int nx = dim(b[3] - b[0], s, res), ny = dim(b[4] - b[1], s, res), nz = dim(b[5] - b[2], s, res);
        int n = nx * ny * nz;
        int[] best = new int[n];                                     // the sample nearest each voxel's centre wins
        float[] bestD = new float[n];
        Arrays.fill(bestD, Float.MAX_VALUE);
        float[] p = m.pos;
        for (int t = 0; t < m.count; t++) {
            int o = t * 9;
            float ax = (p[o] - b[0]) * s, ay = (p[o + 1] - b[1]) * s, az = (p[o + 2] - b[2]) * s;
            float bx = (p[o + 3] - b[0]) * s, by = (p[o + 4] - b[1]) * s, bz = (p[o + 5] - b[2]) * s;
            float cx = (p[o + 6] - b[0]) * s, cy = (p[o + 7] - b[1]) * s, cz = (p[o + 8] - b[2]) * s;
            if (!Float.isFinite(ax + ay + az + bx + by + bz + cx + cy + cz)) continue;
            float e = Math.max(len(ax - bx, ay - by, az - bz), Math.max(len(bx - cx, by - cy, bz - cz), len(cx - ax, cy - ay, cz - az)));
            int k = Math.max(1, Math.min(600, (int) Math.ceil(e / 0.35f)));
            for (int i = 0; i <= k; i++) {
                for (int j = 0; j <= k - i; j++) {
                    float w1 = (float) i / k, w2 = (float) j / k, w0 = 1 - w1 - w2;
                    sample(m, t, w0, w1, w2, ax * w0 + bx * w1 + cx * w2, ay * w0 + by * w1 + cy * w2, az * w0 + bz * w1 + cz * w2,
                            nx, ny, nz, best, bestD);
                }
            }
            if (k <= 2) sample(m, t, 1 / 3f, 1 / 3f, 1 / 3f, (ax + bx + cx) / 3, (ay + by + cy) / 3, (az + bz + cz) / 3, nx, ny, nz, best, bestD);
        }
        int[] col = new int[n];
        boolean[] solid = new boolean[n];
        for (int i = 0; i < n; i++) {
            if (bestD[i] == Float.MAX_VALUE) continue;
            solid[i] = true;
            col[i] = 0xFF000000 | best[i];
        }
        // glTF/our frame (front +z) -> Cobblemon's (front -z): mirror z (Bedrock models are mirrored on x when drawn,
        // so this keeps the creature's left on its left)
        boolean[] fs = new boolean[n];
        int[] fc = new int[n];
        for (int y = 0; y < ny; y++)
            for (int z = 0; z < nz; z++)
                for (int x = 0; x < nx; x++) {
                    int a = (y * nz + z) * nx + x, c = (y * nz + (nz - 1 - z)) * nx + x;
                    fs[c] = solid[a];
                    fc[c] = col[a];
                }
        fill(nx, ny, nz, fs, fc);
        return reduce(crop(nx, ny, nz, keepBig(nx, ny, nz, fs), fc), colours);
    }

    private static int dim(float extent, float s, int res) {
        return Math.max(1, Math.min(res, (int) Math.ceil(extent * s - 1e-4)));
    }

    private static float len(float x, float y, float z) {
        return (float) Math.sqrt(x * x + y * y + z * z);
    }

    private static void sample(Mesh m, int t, float w0, float w1, float w2, float x, float y, float z, int nx, int ny, int nz,
                               int[] best, float[] bestD) {
        int ix = Math.min(nx - 1, Math.max(0, (int) x)), iy = Math.min(ny - 1, Math.max(0, (int) y)), iz = Math.min(nz - 1, Math.max(0, (int) z));
        int i = (iy * nz + iz) * nx + ix;
        float dx = x - ix - 0.5f, dy = y - iy - 0.5f, dz = z - iz - 0.5f, d = dx * dx + dy * dy + dz * dz;
        if (d >= bestD[i]) return;
        int c = m.colourAt(t, w0, w1, w2);
        if ((c >>> 24) < 100) return;                                // cut-out texels (leaves, hair cards) leave holes
        bestD[i] = d;
        best[i] = c & 0xFFFFFF;
    }

    /** Solid inside: every empty cell the outside can't reach (6-connected) is filled, coloured from the shell. */
    private static void fill(int nx, int ny, int nz, boolean[] solid, int[] col) {
        int n = nx * ny * nz;
        boolean[] out = new boolean[n];
        int[] q = new int[n];
        int head = 0, tail = 0;
        for (int y = 0; y < ny; y++)
            for (int z = 0; z < nz; z++)
                for (int x = 0; x < nx; x++) {
                    if (x == 0 || y == 0 || z == 0 || x == nx - 1 || y == ny - 1 || z == nz - 1) {
                        int i = (y * nz + z) * nx + x;
                        if (!solid[i] && !out[i]) {
                            out[i] = true;
                            q[tail++] = i;
                        }
                    }
                }
        while (head < tail) {
            int i = q[head++];
            int x = i % nx, z = (i / nx) % nz, y = i / (nx * nz);
            for (int d = 0; d < 6; d++) {
                int ax = x + DX[d], ay = y + DY[d], az = z + DZ[d];
                if (ax < 0 || ay < 0 || az < 0 || ax >= nx || ay >= ny || az >= nz) continue;
                int j = (ay * nz + az) * nx + ax;
                if (!solid[j] && !out[j]) {
                    out[j] = true;
                    q[tail++] = j;
                }
            }
        }
        // colour the filled inside from the nearest shell voxel (breadth first from the shell)
        boolean[] done = new boolean[n];
        head = tail = 0;
        for (int i = 0; i < n; i++)
            if (solid[i]) {
                done[i] = true;
                q[tail++] = i;
            }
        while (head < tail) {
            int i = q[head++];
            int x = i % nx, z = (i / nx) % nz, y = i / (nx * nz);
            for (int d = 0; d < 6; d++) {
                int ax = x + DX[d], ay = y + DY[d], az = z + DZ[d];
                if (ax < 0 || ay < 0 || az < 0 || ax >= nx || ay >= ny || az >= nz) continue;
                int j = (ay * nz + az) * nx + ax;
                if (!done[j] && !out[j]) {
                    done[j] = true;
                    col[j] = col[i];
                    q[tail++] = j;
                }
            }
        }
        for (int i = 0; i < n; i++) if (!out[i]) solid[i] = true;
    }

    static final int[] DX = {1, -1, 0, 0, 0, 0}, DY = {0, 0, 1, -1, 0, 0}, DZ = {0, 0, 0, 0, 1, -1};

    /** Drops loose specks (scan debris, stray vertices): pieces under 2% of the biggest one (26-connected). */
    private static boolean[] keepBig(int nx, int ny, int nz, boolean[] solid) {
        int n = nx * ny * nz;
        int[] comp = new int[n];
        Arrays.fill(comp, -1);
        int[] q = new int[n];
        int[] sizes = new int[16];
        int comps = 0;
        for (int s = 0; s < n; s++) {
            if (!solid[s] || comp[s] >= 0) continue;
            if (comps == sizes.length) sizes = Arrays.copyOf(sizes, comps * 2);
            int head = 0, tail = 0;
            q[tail++] = s;
            comp[s] = comps;
            while (head < tail) {
                int i = q[head++];
                int x = i % nx, z = (i / nx) % nz, y = i / (nx * nz);
                for (int dy = -1; dy <= 1; dy++)
                    for (int dz = -1; dz <= 1; dz++)
                        for (int dx = -1; dx <= 1; dx++) {
                            int ax = x + dx, ay = y + dy, az = z + dz;
                            if (ax < 0 || ay < 0 || az < 0 || ax >= nx || ay >= ny || az >= nz) continue;
                            int j = (ay * nz + az) * nx + ax;
                            if (solid[j] && comp[j] < 0) {
                                comp[j] = comps;
                                q[tail++] = j;
                            }
                        }
            }
            sizes[comps++] = tail;
        }
        int big = 0;
        for (int c = 0; c < comps; c++) big = Math.max(big, sizes[c]);
        int min = Math.max(4, big / 50);
        boolean[] keep = new boolean[n];
        for (int i = 0; i < n; i++) keep[i] = solid[i] && sizes[comp[i]] >= min;
        return keep;
    }

    /** Crops to the solid voxels: the model's feet on y = 0. Colours stay as ARGB in a temporary palette-less grid. */
    private static Object[] crop(int nx, int ny, int nz, boolean[] solid, int[] col) {
        int x0 = nx, y0 = ny, z0 = nz, x1 = -1, y1 = -1, z1 = -1;
        for (int y = 0; y < ny; y++)
            for (int z = 0; z < nz; z++)
                for (int x = 0; x < nx; x++)
                    if (solid[(y * nz + z) * nx + x]) {
                        x0 = Math.min(x0, x);
                        y0 = Math.min(y0, y);
                        z0 = Math.min(z0, z);
                        x1 = Math.max(x1, x);
                        y1 = Math.max(y1, y);
                        z1 = Math.max(z1, z);
                    }
        if (x1 < 0) throw new IllegalArgumentException("Nothing was left after voxelising (is the model empty or see-through?).");
        int mx = x1 - x0 + 1, my = y1 - y0 + 1, mz = z1 - z0 + 1;
        int[] c = new int[mx * my * mz];
        for (int y = 0; y < my; y++)
            for (int z = 0; z < mz; z++)
                for (int x = 0; x < mx; x++) {
                    int i = ((y + y0) * nz + (z + z0)) * nx + (x + x0);
                    c[(y * mz + z) * mx + x] = solid[i] ? col[i] | 0xFF000000 : 0;
                }
        return new Object[]{mx, my, mz, c};
    }

    /** k-means (in CIELAB) of the surface colours down to `k` flat colours. */
    private static Voxels reduce(Object[] g, int k) {
        int nx = (int) g[0], ny = (int) g[1], nz = (int) g[2];
        int[] c = (int[]) g[3];
        int n = c.length;
        // surface voxels drive the palette; the hidden inside just takes the nearest colour
        int[] surf = new int[n];
        int ns = 0;
        for (int y = 0; y < ny; y++)
            for (int z = 0; z < nz; z++)
                for (int x = 0; x < nx; x++) {
                    int i = (y * nz + z) * nx + x;
                    if (c[i] == 0) continue;
                    boolean open = false;
                    for (int d = 0; d < 6 && !open; d++) {
                        int ax = x + DX[d], ay = y + DY[d], az = z + DZ[d];
                        open = ax < 0 || ay < 0 || az < 0 || ax >= nx || ay >= ny || az >= nz || c[(ay * nz + az) * nx + ax] == 0;
                    }
                    if (open) surf[ns++] = i;
                }
        float[][] lab = new float[ns][];
        for (int i = 0; i < ns; i++) lab[i] = Colour.lab(c[surf[i]]);
        float[][] centres = Colour.kmeans(lab, Math.max(2, Math.min(64, k)), new Random(20261127L));
        int[] pal = new int[centres.length];
        for (int i = 0; i < pal.length; i++) pal[i] = Colour.fromLab(centres[i]);
        byte[] cell = new byte[n];
        for (int i = 0; i < n; i++) {
            if (c[i] == 0) continue;
            cell[i] = (byte) (Colour.nearest(centres, Colour.lab(c[i])) + 1);
        }
        return new Voxels(nx, ny, nz, cell, pal);
    }

    // --- transfer -------------------------------------------------------------------------------------------------

    public byte[] encode() {
        try {
            ByteArrayOutputStream bo = new ByteArrayOutputStream();
            try (DataOutputStream o = new DataOutputStream(new DeflaterOutputStream(bo))) {
                o.writeInt(0x504B5A56);                                 // "PKZV"
                o.writeByte(1);
                o.writeShort(nx);
                o.writeShort(ny);
                o.writeShort(nz);
                o.writeByte(palette.length);
                for (int p : palette) {
                    o.writeByte(p >> 16);
                    o.writeByte(p >> 8);
                    o.writeByte(p);
                }
                o.write(cell);
            }
            return bo.toByteArray();
        } catch (IOException e) {
            throw new IllegalStateException(e);
        }
    }

    /** Decodes (and checks) an upload. */
    public static Voxels decode(byte[] data) throws IOException {
        try (DataInputStream in = new DataInputStream(new InflaterInputStream(new ByteArrayInputStream(data)))) {
            if (in.readInt() != 0x504B5A56 || in.readByte() != 1) throw new IOException("not a Pokeizer voxel model");
            int nx = in.readUnsignedShort(), ny = in.readUnsignedShort(), nz = in.readUnsignedShort();
            if (nx < 1 || ny < 1 || nz < 1 || nx > MAX_DIM || ny > MAX_DIM || nz > MAX_DIM) throw new IOException("bad size");
            int np = in.readUnsignedByte();
            if (np < 1) throw new IOException("no colours");
            int[] pal = new int[np];
            for (int i = 0; i < np; i++) pal[i] = 0xFF000000 | in.readUnsignedByte() << 16 | in.readUnsignedByte() << 8 | in.readUnsignedByte();
            byte[] cell = new byte[nx * ny * nz];
            in.readFully(cell);
            int solid = 0;
            for (byte b : cell) {
                if ((b & 0xFF) > np) throw new IOException("bad colour index");
                if (b != 0) solid++;
            }
            if (solid == 0) throw new IOException("empty model");
            return new Voxels(nx, ny, nz, cell, pal);
        }
    }
}
