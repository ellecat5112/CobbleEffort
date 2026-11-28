package io.github.cobbleeffort.pokeizer.pipeline;

import java.util.Arrays;

/** A small software renderer for the Pokeizer screen: the voxel model seen from the front (turned by `yaw`),
 *  lit from the upper left, as ARGB pixels on a transparent background. With `owner`, voxels are coloured by bone. */
public final class Preview {
    public static final int[] BONE_COLOURS = {0xFFE04848, 0xFF48C048, 0xFF4888FF, 0xFFFFD048, 0xFFC058FF, 0xFF48E0E0,
            0xFFFF8828, 0xFFA0A0A0, 0xFFF0F0F0, 0xFF8C5028, 0xFF3050B0, 0xFFA8FFA8, 0xFFFF88C8, 0xFF307030, 0xFF808000, 0xFF505050};

    private Preview() {
    }

    public static int[] render(Voxels v, int[] owner, int w, int h, float yawDeg, float pitchDeg) {
        int[] img = new int[w * h];
        float[] zb = new float[w * h];
        Arrays.fill(zb, Float.MAX_VALUE);
        double yaw = Math.toRadians(yawDeg), pitch = Math.toRadians(pitchDeg);
        float cy = (float) Math.cos(yaw), sy = (float) Math.sin(yaw), cp = (float) Math.cos(pitch), sp = (float) Math.sin(pitch);
        float ox = v.nx / 2f, oz = v.nz / 2f, oy = v.ny / 2f;
        float diag = (float) Math.sqrt(v.nx * v.nx + v.ny * v.ny + v.nz * v.nz);
        float s = Math.min(w, h) * 0.92f / diag;
        float[] lx = {-0.45f, 0.8f, -0.4f};                       // light: upper left, a little in front
        float ln = (float) Math.sqrt(lx[0] * lx[0] + lx[1] * lx[1] + lx[2] * lx[2]);
        float[][] corner = new float[4][3];
        for (int y = 0; y < v.ny; y++)
            for (int z = 0; z < v.nz; z++)
                for (int x = 0; x < v.nx; x++) {
                    int i = v.idx(x, y, z);
                    if (v.cell[i] == 0) continue;
                    int col = owner != null ? BONE_COLOURS[Math.max(0, owner[i]) % BONE_COLOURS.length] : v.colour(x, y, z);
                    for (int f = 0; f < 6; f++) {
                        int dx = Voxels.DX[f], dyy = Voxels.DY[f], dz = Voxels.DZ[f];
                        if (v.solid(x + dx, y + dyy, z + dz)) continue;
                        // the face normal in view space: back faces are skipped
                        float nx1 = dx * cy - dz * sy, nz1 = dx * sy + dz * cy;
                        float ny2 = dyy * cp - nz1 * sp, nz2 = dyy * sp + nz1 * cp;
                        if (nz2 >= 0) continue;                         // facing away (the camera looks along +z)
                        float lit = Math.max(0, (dx * lx[0] + dyy * lx[1] + dz * lx[2]) / ln);
                        int c = Colour.scale(col, 0.55f + 0.5f * lit);
                        // the face's corners
                        int a1, a2;                                         // the two in-plane axes
                        if (dyy != 0) {
                            a1 = 0;
                            a2 = 2;
                        } else if (dx != 0) {
                            a1 = 1;
                            a2 = 2;
                        } else {
                            a1 = 0;
                            a2 = 1;
                        }
                        float[] base = {x + (dx > 0 ? 1 : 0), y + (dyy > 0 ? 1 : 0), z + (dz > 0 ? 1 : 0)};
                        int[][] off = {{0, 0}, {1, 0}, {1, 1}, {0, 1}};
                        for (int k = 0; k < 4; k++) {
                            float[] p = base.clone();
                            p[a1] += off[k][0];
                            p[a2] += off[k][1];
                            float px = p[0] - ox, py = p[1] - oy, pz = p[2] - oz;      // model space (front -z)
                            float x1 = px * cy - pz * sy, z1 = px * sy + pz * cy;
                            float y2 = py * cp - z1 * sp, z2 = py * sp + z1 * cp;
                            corner[k][0] = w / 2f + x1 * s;
                            corner[k][1] = h / 2f - y2 * s;
                            corner[k][2] = z2;
                        }
                        tri(img, zb, w, h, corner[0], corner[1], corner[2], c);
                        tri(img, zb, w, h, corner[0], corner[2], corner[3], c);
                    }
                }
        return img;
    }

    private static void tri(int[] img, float[] zb, int w, int h, float[] a, float[] b, float[] c, int col) {
        int x0 = Math.max(0, (int) Math.floor(Math.min(a[0], Math.min(b[0], c[0]))));
        int x1 = Math.min(w - 1, (int) Math.ceil(Math.max(a[0], Math.max(b[0], c[0]))));
        int y0 = Math.max(0, (int) Math.floor(Math.min(a[1], Math.min(b[1], c[1]))));
        int y1 = Math.min(h - 1, (int) Math.ceil(Math.max(a[1], Math.max(b[1], c[1]))));
        float area = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]);
        if (Math.abs(area) < 1e-6f) return;
        for (int y = y0; y <= y1; y++)
            for (int x = x0; x <= x1; x++) {
                float px = x + 0.5f, py = y + 0.5f;
                float w0 = ((b[0] - px) * (c[1] - py) - (b[1] - py) * (c[0] - px)) / area;
                float w1 = ((c[0] - px) * (a[1] - py) - (c[1] - py) * (a[0] - px)) / area;
                float w2 = 1 - w0 - w1;
                if (w0 < -1e-4f || w1 < -1e-4f || w2 < -1e-4f) continue;
                float z = w0 * a[2] + w1 * b[2] + w2 * c[2];
                int i = y * w + x;
                if (z < zb[i]) {
                    zb[i] = z;
                    img[i] = col;
                }
            }
    }
}
