package io.github.cobbleeffort.pokeizer.pipeline;

import javax.imageio.ImageIO;
import java.awt.image.BufferedImage;
import java.io.ByteArrayInputStream;
import java.nio.charset.StandardCharsets;
import java.util.Locale;
import java.util.Set;
import java.util.function.Function;

/**
 * Reads a model file into a {@link Mesh}: glTF/GLB, OBJ (+ its MTL and textures), STL (ASCII or binary, with
 * VisCAM colours) and PLY (ASCII or binary, vertex colours). Blender's .blend and Autodesk's .fbx are closed or
 * undocumented formats: they are refused with a note to export glTF or OBJ from Blender.
 */
public final class ModelFile {
    public static final Set<String> READABLE = Set.of("glb", "gltf", "obj", "stl", "ply");
    public static final Set<String> EXPORT_FIRST = Set.of("blend", "fbx", "dae", "3ds", "max", "ma", "mb", "c4d", "usd",
            "usdz", "usda", "usdc", "3mf", "x3d", "abc", "vox", "bbmodel");

    private ModelFile() {
    }

    public static String extension(String name) {
        int dot = name.lastIndexOf('.');
        return dot < 0 ? "" : name.substring(dot + 1).toLowerCase(Locale.ROOT);
    }

    /** A note for files we can't read, or null when the extension is readable. */
    public static String unsupported(String name) {
        String ext = extension(name);
        if (READABLE.contains(ext)) return null;
        if (ext.equals("blend")) return "Blender files can't be read in game: in Blender use File > Export > glTF 2.0 (.glb) or Wavefront (.obj).";
        if (EXPORT_FIRST.contains(ext)) return "." + ext + " can't be read in game: export it as glTF (.glb), OBJ, STL or PLY first (Blender can open it and export).";
        return "Not a model file (use .glb, .gltf, .obj, .stl or .ply).";
    }

    /** The format's usual up axis: CAD files (STL) stand on z. */
    public static String defaultUp(String name) {
        return extension(name).equals("stl") ? "z" : "y";
    }

    /** Reads a model. `sibling` loads files next to it (MTL, textures, glTF buffers) by their relative path, or null. */
    public static Mesh load(String name, byte[] data, Function<String, byte[]> sibling) throws Exception {
        String note = unsupported(name);
        if (note != null) throw new IllegalArgumentException(note);
        Function<String, byte[]> sib = path -> {
            if (sibling == null || path == null) return null;
            try {
                return sibling.apply(path);
            } catch (Exception e) {
                return null;
            }
        };
        Mesh m = switch (extension(name)) {
            case "glb", "gltf" -> Gltf.load(data, sib);
            case "obj" -> Obj.load(new String(data, StandardCharsets.UTF_8), sib);
            case "stl" -> Stl.load(data);
            case "ply" -> Ply.load(data, sib);
            default -> throw new IllegalArgumentException("unknown format");
        };
        if (m.count == 0) throw new IllegalArgumentException("The file has no triangles in it.");
        return m;
    }

    /** PNG/JPEG/BMP/GIF texture -> ARGB, or null when it can't be decoded. */
    static Mesh.Texture image(byte[] data) {
        if (data == null) return null;
        try {
            BufferedImage img = ImageIO.read(new ByteArrayInputStream(data));
            if (img == null) return null;
            int w = img.getWidth(), h = img.getHeight();
            if ((long) w * h > 4096L * 4096L) {                       // huge textures: every 2nd or 4th texel is plenty
                int step = (int) Math.ceil(Math.sqrt((double) w * h / (2048.0 * 2048.0)));
                int sw = w / step, sh = h / step;
                int[] out = new int[sw * sh];
                for (int y = 0; y < sh; y++) for (int x = 0; x < sw; x++) out[y * sw + x] = img.getRGB(x * step, y * step);
                return new Mesh.Texture(sw, sh, out);
            }
            return new Mesh.Texture(w, h, img.getRGB(0, 0, w, h, null, 0, w));
        } catch (Throwable t) {
            return null;
        }
    }

    static int rgb(float r, float g, float b, float a) {
        return clamp(a) << 24 | clamp(r) << 16 | clamp(g) << 8 | clamp(b);
    }

    static int clamp(float v) {
        return Math.max(0, Math.min(255, Math.round(v * 255)));
    }

    /** Linear 0..1 -> sRGB 0..1 (glTF factors and vertex colours are linear). */
    static float srgb(float v) {
        v = Math.max(0, Math.min(1, v));
        return v <= 0.0031308f ? v * 12.92f : (float) (1.055 * Math.pow(v, 1 / 2.4) - 0.055);
    }

    /** The last path element, for texture names written as absolute paths on someone else's computer. */
    static String baseName(String p) {
        String s = p.replace('\\', '/');
        return s.substring(s.lastIndexOf('/') + 1);
    }

    static byte[] sibling(Function<String, byte[]> sib, String path) {
        if (path == null || path.isBlank()) return null;
        String p = path.trim().replace('\\', '/');
        try {
            p = java.net.URLDecoder.decode(p.replace("+", "%2B"), StandardCharsets.UTF_8);
        } catch (Exception ignored) {
        }
        byte[] d = sib.apply(p);
        if (d == null) d = sib.apply(baseName(p));
        return d;
    }
}
