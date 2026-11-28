package io.github.cobbleeffort.pokeizer.pipeline;

import java.nio.ByteBuffer;
import java.nio.ByteOrder;
import java.nio.charset.StandardCharsets;

/** STL, ASCII or binary. Binary files may carry VisCAM/SolidView colours (bit 15 set, 5 bits each of R, G, B). */
final class Stl {
    private Stl() {
    }

    static Mesh load(byte[] d) {
        Mesh m = new Mesh();
        int mat = m.material("default");
        m.materials.get(mat).colour = 0xFFB4B4BC;            // STL has no colour: a neutral light grey
        if (d.length >= 84) {
            ByteBuffer b = ByteBuffer.wrap(d).order(ByteOrder.LITTLE_ENDIAN);
            long n = b.getInt(80) & 0xFFFFFFFFL;
            if (84 + 50 * n == d.length) {
                for (int i = 0; i < n; i++) {
                    int o = 84 + 50 * i + 12;
                    float[][] c = new float[3][3];
                    for (int k = 0; k < 3; k++) for (int a = 0; a < 3; a++) c[k][a] = b.getFloat(o + 12 * k + 4 * a);
                    int attr = b.getShort(o + 36) & 0xFFFF;
                    int col = 0xFFFFFFFF;
                    if ((attr & 0x8000) != 0) {
                        int r = attr & 31, g = (attr >> 5) & 31, bl = (attr >> 10) & 31;
                        col = 0xFF000000 | (r * 255 / 31) << 16 | (g * 255 / 31) << 8 | (bl * 255 / 31);
                    }
                    m.add(c[0], c[1], c[2], null, null, null, col, col, col, mat);
                }
                return m;
            }
        }
        String text = new String(d, StandardCharsets.US_ASCII);
        float[][] c = new float[3][];
        int k = 0;
        for (String raw : text.split("\n")) {
            String line = raw.trim();
            if (line.startsWith("vertex")) {
                String[] t = line.split("\\s+");
                if (t.length < 4) continue;
                if (k < 3) c[k++] = new float[]{Float.parseFloat(t[1]), Float.parseFloat(t[2]), Float.parseFloat(t[3])};
            } else if (line.startsWith("endloop")) {
                if (k == 3) m.add(c[0], c[1], c[2], null, null, null, 0xFFFFFFFF, 0xFFFFFFFF, 0xFFFFFFFF, mat);
                k = 0;
            }
        }
        return m;
    }
}
