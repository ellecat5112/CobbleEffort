package io.github.cobbleeffort.pokeizer.pipeline;

import java.io.ByteArrayOutputStream;
import java.io.DataOutputStream;
import java.io.IOException;
import java.util.zip.CRC32;
import java.util.zip.Deflater;
import java.util.zip.DeflaterOutputStream;

/** A small RGBA PNG writer (filter "up" on every row, which suits flat-coloured textures). */
public final class Png {
    private Png() {
    }

    public static byte[] encode(int[] argb, int w, int h) {
        try {
            ByteArrayOutputStream raw = new ByteArrayOutputStream();
            Deflater def = new Deflater(9);
            try (DeflaterOutputStream z = new DeflaterOutputStream(raw, def)) {
                byte[] prev = new byte[w * 4], row = new byte[w * 4], out = new byte[w * 4 + 1];
                for (int y = 0; y < h; y++) {
                    for (int x = 0; x < w; x++) {
                        int c = argb[y * w + x];
                        row[4 * x] = (byte) (c >> 16);
                        row[4 * x + 1] = (byte) (c >> 8);
                        row[4 * x + 2] = (byte) c;
                        row[4 * x + 3] = (byte) (c >>> 24);
                    }
                    out[0] = 2;                                          // Up
                    for (int i = 0; i < row.length; i++) out[i + 1] = (byte) (row[i] - prev[i]);
                    z.write(out);
                    byte[] t = prev;
                    prev = row;
                    row = t;
                }
            } finally {
                def.end();
            }
            ByteArrayOutputStream bo = new ByteArrayOutputStream();
            DataOutputStream o = new DataOutputStream(bo);
            o.write(new byte[]{(byte) 0x89, 'P', 'N', 'G', '\r', '\n', 0x1A, '\n'});
            ByteArrayOutputStream ihdr = new ByteArrayOutputStream();
            DataOutputStream ih = new DataOutputStream(ihdr);
            ih.writeInt(w);
            ih.writeInt(h);
            ih.write(new byte[]{8, 6, 0, 0, 0});
            chunk(o, "IHDR", ihdr.toByteArray());
            chunk(o, "IDAT", raw.toByteArray());
            chunk(o, "IEND", new byte[0]);
            return bo.toByteArray();
        } catch (IOException e) {
            throw new IllegalStateException(e);
        }
    }

    private static void chunk(DataOutputStream o, String type, byte[] data) throws IOException {
        byte[] t = type.getBytes(java.nio.charset.StandardCharsets.US_ASCII);
        o.writeInt(data.length);
        o.write(t);
        o.write(data);
        CRC32 crc = new CRC32();
        crc.update(t);
        crc.update(data);
        o.writeInt((int) crc.getValue());
    }
}
