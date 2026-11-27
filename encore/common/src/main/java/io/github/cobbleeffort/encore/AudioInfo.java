package io.github.cobbleeffort.encore;

import javazoom.jl.decoder.Bitstream;
import javazoom.jl.decoder.Header;

import java.io.ByteArrayInputStream;
import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.util.HexFormat;

/**
 * What Encore needs to know about an audio file (both sides): its format (MP3 or Ogg Vorbis, from its first bytes),
 * its length in seconds (MP3: frame headers summed with JLayer; Ogg: the last page's granule position over the sample
 * rate), the title and artist an MP3's ID3v2 tag gives, and its SHA-1 (the track's id).
 */
public final class AudioInfo {
    private AudioInfo() {
    }

    /** "mp3", "ogg" or null. */
    public static String format(byte[] b) {
        if (b.length > 4 && b[0] == 'O' && b[1] == 'g' && b[2] == 'g' && b[3] == 'S') return "ogg";
        if (b.length > 3 && b[0] == 'I' && b[1] == 'D' && b[2] == '3') return "mp3";
        if (b.length > 2 && (b[0] & 0xFF) == 0xFF && (b[1] & 0xE0) == 0xE0) return "mp3";
        return null;
    }

    public static String sha1(byte[] b) {
        try {
            return HexFormat.of().formatHex(MessageDigest.getInstance("SHA-1").digest(b));
        } catch (Exception e) {
            throw new IllegalStateException(e);
        }
    }

    public static int seconds(byte[] b, String format) {
        try {
            return "ogg".equals(format) ? oggSeconds(b) : mp3Seconds(b);
        } catch (Throwable t) {
            Encore.LOG.warn("Could not read the length of a {} file", format, t);
            return 0;
        }
    }

    static int mp3Seconds(byte[] b) throws Exception {
        Bitstream bits = new Bitstream(new ByteArrayInputStream(b));
        double ms = 0;
        try {
            Header h;
            while ((h = bits.readFrame()) != null) {
                ms += h.ms_per_frame();
                bits.closeFrame();
            }
        } finally {
            bits.close();
        }
        return (int) Math.round(ms / 1000.0);
    }

    static int oggSeconds(byte[] b) {
        int rate = 0;
        for (int i = 0; i + 16 < Math.min(b.length, 512); i++) {             // the identification header
            if (b[i] == 1 && b[i + 1] == 'v' && b[i + 2] == 'o' && b[i + 3] == 'r' && b[i + 4] == 'b') {
                rate = le32(b, i + 12);
                break;
            }
        }
        for (int i = b.length - 14; i >= 0; i--) {                            // the last page's granule position
            if (b[i] == 'O' && b[i + 1] == 'g' && b[i + 2] == 'g' && b[i + 3] == 'S') {
                long granule = (le32(b, i + 6) & 0xFFFFFFFFL) | ((long) le32(b, i + 10) << 32);
                return rate > 0 ? (int) Math.round(granule / (double) rate) : 0;
            }
        }
        return 0;
    }

    private static int le32(byte[] b, int i) {
        return (b[i] & 0xFF) | (b[i + 1] & 0xFF) << 8 | (b[i + 2] & 0xFF) << 16 | (b[i + 3] & 0xFF) << 24;
    }

    /** {title, artist} from an MP3's ID3v2 tag (TIT2, TPE1), either may be "". */
    public static String[] tags(byte[] b) {
        String[] out = {"", ""};
        if (b.length < 10 || b[0] != 'I' || b[1] != 'D' || b[2] != '3') return out;
        int version = b[3];
        int size = syncsafe(b, 6);
        int i = 10;
        int end = Math.min(b.length, 10 + size);
        while (i + 10 <= end) {
            String id = new String(b, i, 4, StandardCharsets.ISO_8859_1);
            if (id.charAt(0) == 0) break;
            int len = version >= 4 ? syncsafe(b, i + 4) : ((b[i + 4] & 0xFF) << 24 | (b[i + 5] & 0xFF) << 16 | (b[i + 6] & 0xFF) << 8 | (b[i + 7] & 0xFF));
            if (len <= 0 || i + 10 + len > end) break;
            if (id.equals("TIT2") || id.equals("TPE1")) {
                String text = text(b, i + 10, len);
                out[id.equals("TIT2") ? 0 : 1] = text;
            }
            i += 10 + len;
        }
        return out;
    }

    private static int syncsafe(byte[] b, int i) {
        return (b[i] & 0x7F) << 21 | (b[i + 1] & 0x7F) << 14 | (b[i + 2] & 0x7F) << 7 | (b[i + 3] & 0x7F);
    }

    private static String text(byte[] b, int start, int len) {
        int enc = b[start];
        java.nio.charset.Charset cs = switch (enc) {
            case 1 -> StandardCharsets.UTF_16;
            case 2 -> StandardCharsets.UTF_16BE;
            case 3 -> StandardCharsets.UTF_8;
            default -> StandardCharsets.ISO_8859_1;
        };
        String s = new String(b, start + 1, len - 1, cs);
        int z = s.indexOf('\0');
        return (z >= 0 ? s.substring(0, z) : s).trim();
    }

    /** A title or artist cut to fit the packets and tooltips. */
    public static String clean(String s, int max) {
        s = s == null ? "" : s.replaceAll("\\p{Cntrl}", "").trim();
        return s.length() > max ? s.substring(0, max) : s;
    }
}
