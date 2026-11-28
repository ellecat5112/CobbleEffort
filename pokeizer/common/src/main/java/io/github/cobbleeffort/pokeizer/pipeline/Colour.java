package io.github.cobbleeffort.pokeizer.pipeline;

import java.util.Random;

/** Colour maths: CIELAB, k-means, HSV, hue turns for the shiny palette. */
public final class Colour {
    private Colour() {
    }

    private static double lin(int c) {
        double v = c / 255.0;
        return v <= 0.04045 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4);
    }

    private static int gam(double v) {
        v = Math.max(0, Math.min(1, v));
        v = v <= 0.0031308 ? v * 12.92 : 1.055 * Math.pow(v, 1 / 2.4) - 0.055;
        return (int) Math.round(v * 255);
    }

    private static double f(double t) {
        return t > 0.008856 ? Math.cbrt(t) : 7.787 * t + 16 / 116.0;
    }

    private static double fi(double t) {
        double c = t * t * t;
        return c > 0.008856 ? c : (t - 16 / 116.0) / 7.787;
    }

    public static float[] lab(int argb) {
        double r = lin((argb >> 16) & 255), g = lin((argb >> 8) & 255), b = lin(argb & 255);
        double x = (0.4124 * r + 0.3576 * g + 0.1805 * b) / 0.95047;
        double y = 0.2126 * r + 0.7152 * g + 0.0722 * b;
        double z = (0.0193 * r + 0.1192 * g + 0.9505 * b) / 1.08883;
        double fx = f(x), fy = f(y), fz = f(z);
        return new float[]{(float) (116 * fy - 16), (float) (500 * (fx - fy)), (float) (200 * (fy - fz))};
    }

    public static int fromLab(float[] l) {
        double fy = (l[0] + 16) / 116.0, fx = fy + l[1] / 500.0, fz = fy - l[2] / 200.0;
        double x = fi(fx) * 0.95047, y = fi(fy), z = fi(fz) * 1.08883;
        double r = 3.2406 * x - 1.5372 * y - 0.4986 * z;
        double g = -0.9689 * x + 1.8758 * y + 0.0415 * z;
        double b = 0.0557 * x - 0.2040 * y + 1.0570 * z;
        return 0xFF000000 | gam(r) << 16 | gam(g) << 8 | gam(b);
    }

    static float dist2(float[] a, float[] b) {
        float d0 = a[0] - b[0], d1 = a[1] - b[1], d2 = a[2] - b[2];
        return d0 * d0 + d1 * d1 + d2 * d2;
    }

    public static int nearest(float[][] centres, float[] p) {
        int best = 0;
        float bd = Float.MAX_VALUE;
        for (int i = 0; i < centres.length; i++) {
            float d = dist2(centres[i], p);
            if (d < bd) {
                bd = d;
                best = i;
            }
        }
        return best;
    }

    /** k-means++ then Lloyd iterations; returns at most k centres (fewer when there are fewer distinct colours). */
    public static float[][] kmeans(float[][] pts, int k, Random rnd) {
        if (pts.length == 0) return new float[][]{{70, 0, 0}};
        // distinct colours first: few-colour models keep their exact colours
        java.util.LinkedHashMap<Long, float[]> distinct = new java.util.LinkedHashMap<>();
        for (float[] p : pts) {
            long key = ((long) Math.round(p[0] * 4) << 40) ^ ((long) Math.round(p[1] * 4) << 20) ^ Math.round(p[2] * 4);
            distinct.putIfAbsent(key, p);
            if (distinct.size() > k) break;
        }
        if (distinct.size() <= k) return distinct.values().toArray(new float[0][]);
        float[][] c = new float[k][];
        c[0] = pts[rnd.nextInt(pts.length)].clone();
        float[] d = new float[pts.length];
        for (int i = 1; i < k; i++) {
            double sum = 0;
            for (int p = 0; p < pts.length; p++) {
                float best = Float.MAX_VALUE;
                for (int j = 0; j < i; j++) best = Math.min(best, dist2(pts[p], c[j]));
                d[p] = best;
                sum += best;
            }
            double r = rnd.nextDouble() * sum;
            int pick = pts.length - 1;
            for (int p = 0; p < pts.length; p++) {
                r -= d[p];
                if (r <= 0) {
                    pick = p;
                    break;
                }
            }
            c[i] = pts[pick].clone();
        }
        int[] asg = new int[pts.length];
        for (int it = 0; it < 12; it++) {
            double[][] s = new double[k][3];
            int[] n = new int[k];
            for (int p = 0; p < pts.length; p++) {
                int a = nearest(c, pts[p]);
                asg[p] = a;
                n[a]++;
                s[a][0] += pts[p][0];
                s[a][1] += pts[p][1];
                s[a][2] += pts[p][2];
            }
            for (int j = 0; j < k; j++) if (n[j] > 0) c[j] = new float[]{(float) (s[j][0] / n[j]), (float) (s[j][1] / n[j]), (float) (s[j][2] / n[j])};
        }
        // drop empty clusters
        int used = 0;
        boolean[] u = new boolean[k];
        for (int a : asg) u[a] = true;
        for (boolean b : u) if (b) used++;
        float[][] out = new float[used][];
        for (int j = 0, o = 0; j < k; j++) if (u[j]) out[o++] = c[j];
        return out;
    }

    /** {hue 0..1, saturation 0..1, value 0..1}. */
    public static float[] hsv(int argb) {
        float r = ((argb >> 16) & 255) / 255f, g = ((argb >> 8) & 255) / 255f, b = (argb & 255) / 255f;
        float max = Math.max(r, Math.max(g, b)), min = Math.min(r, Math.min(g, b)), d = max - min;
        float h = 0;
        if (d > 0) {
            if (max == r) h = ((g - b) / d) % 6;
            else if (max == g) h = (b - r) / d + 2;
            else h = (r - g) / d + 4;
            h /= 6;
            if (h < 0) h += 1;
        }
        return new float[]{h, max == 0 ? 0 : d / max, max};
    }

    public static int fromHsv(float h, float s, float v) {
        h = (h % 1 + 1) % 1;
        float c = v * s, x = c * (1 - Math.abs((h * 6) % 2 - 1)), m = v - c;
        float r, g, b;
        int seg = (int) (h * 6);
        switch (seg) {
            case 0 -> { r = c; g = x; b = 0; }
            case 1 -> { r = x; g = c; b = 0; }
            case 2 -> { r = 0; g = c; b = x; }
            case 3 -> { r = 0; g = x; b = c; }
            case 4 -> { r = x; g = 0; b = c; }
            default -> { r = c; g = 0; b = x; }
        }
        return 0xFF000000 | Math.round((r + m) * 255) << 16 | Math.round((g + m) * 255) << 8 | Math.round((b + m) * 255);
    }

    public static int scale(int argb, float f) {
        int r = Math.min(255, Math.round(((argb >> 16) & 255) * f));
        int g = Math.min(255, Math.round(((argb >> 8) & 255) * f));
        int b = Math.min(255, Math.round((argb & 255) * f));
        return (argb & 0xFF000000) | r << 16 | g << 8 | b;
    }

    /** The shiny palette: every colourful colour's hue turned by `turn` (greys and near-whites stay). */
    public static int shiny(int argb, float turn) {
        float[] h = hsv(argb);
        if (h[1] < 0.12f || h[2] < 0.08f) return argb;
        return (argb & 0xFF000000) | (fromHsv(h[0] + turn, h[1], h[2]) & 0xFFFFFF);
    }
}
