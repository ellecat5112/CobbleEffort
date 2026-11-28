package io.github.cobbleeffort.pokeizer.pipeline;

import com.google.gson.JsonArray;
import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import com.google.gson.JsonParser;

import java.nio.ByteBuffer;
import java.nio.ByteOrder;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.Base64;
import java.util.List;
import java.util.function.Function;

/**
 * glTF 2.0, .gltf (JSON + buffers/images as data URIs or files next to it) or .glb (binary): the default scene's
 * node tree (matrix or translation/rotation/scale), triangle primitives (lists, strips, fans), POSITION, TEXCOORD_0,
 * COLOR_0 and each material's base colour factor and texture. Compressed meshes (Draco, meshopt) are refused.
 */
final class Gltf {
    private final JsonObject root;
    private final List<ByteBuffer> buffers = new ArrayList<>();
    private final Mesh mesh = new Mesh();
    private final List<Mesh.Texture> images = new ArrayList<>();

    private Gltf(JsonObject root) {
        this.root = root;
    }

    static Mesh load(byte[] d, Function<String, byte[]> sib) {
        JsonObject json;
        byte[] bin = null;
        if (d.length >= 12 && d[0] == 'g' && d[1] == 'l' && d[2] == 'T' && d[3] == 'F') {
            ByteBuffer b = ByteBuffer.wrap(d).order(ByteOrder.LITTLE_ENDIAN);
            int total = Math.min(b.getInt(8), d.length);
            int at = 12;
            String text = null;
            while (at + 8 <= total) {
                int len = b.getInt(at), type = b.getInt(at + 4);
                if (len < 0 || at + 8 + len > d.length) break;
                if (type == 0x4E4F534A) text = new String(d, at + 8, len, StandardCharsets.UTF_8);
                else if (type == 0x004E4942) {
                    bin = new byte[len];
                    System.arraycopy(d, at + 8, bin, 0, len);
                }
                at += 8 + ((len + 3) & ~3);
            }
            if (text == null) throw new IllegalArgumentException("Broken GLB file (no JSON chunk).");
            json = JsonParser.parseString(text).getAsJsonObject();
        } else {
            json = JsonParser.parseString(new String(d, StandardCharsets.UTF_8)).getAsJsonObject();
        }
        Gltf g = new Gltf(json);
        g.read(bin, sib);
        return g.mesh;
    }

    private void read(byte[] bin, Function<String, byte[]> sib) {
        for (JsonElement e : arr("extensionsRequired")) {
            String ext = e.getAsString();
            if (ext.contains("draco") || ext.contains("meshopt"))
                throw new IllegalArgumentException("This glTF is compressed (" + ext + "): export it again without compression.");
        }
        JsonArray bufs = arr("buffers");
        for (int i = 0; i < bufs.size(); i++) {
            JsonObject b = bufs.get(i).getAsJsonObject();
            byte[] data = null;
            if (b.has("uri")) data = uri(b.get("uri").getAsString(), sib);
            else if (i == 0) data = bin;
            buffers.add(data == null ? null : ByteBuffer.wrap(data).order(ByteOrder.LITTLE_ENDIAN));
        }
        JsonArray imgs = arr("images");
        for (JsonElement e : imgs) {
            JsonObject im = e.getAsJsonObject();
            byte[] data = null;
            if (im.has("uri")) data = uri(im.get("uri").getAsString(), sib);
            else if (im.has("bufferView")) data = view(im.get("bufferView").getAsInt());
            images.add(ModelFile.image(data));
        }
        JsonArray mats = arr("materials");
        for (int i = 0; i < mats.size(); i++) {
            JsonObject mo = mats.get(i).getAsJsonObject();
            Mesh.Material mat = mesh.materials.get(mesh.material("m" + i));
            JsonObject pbr = mo.has("pbrMetallicRoughness") ? mo.getAsJsonObject("pbrMetallicRoughness") : null;
            JsonObject sg = mo.has("extensions") && mo.getAsJsonObject("extensions").has("KHR_materials_pbrSpecularGlossiness")
                    ? mo.getAsJsonObject("extensions").getAsJsonObject("KHR_materials_pbrSpecularGlossiness") : null;
            JsonArray factor = pbr != null && pbr.has("baseColorFactor") ? pbr.getAsJsonArray("baseColorFactor")
                    : sg != null && sg.has("diffuseFactor") ? sg.getAsJsonArray("diffuseFactor") : null;
            if (factor != null) mat.colour = ModelFile.rgb(ModelFile.srgb(factor.get(0).getAsFloat()), ModelFile.srgb(factor.get(1).getAsFloat()),
                    ModelFile.srgb(factor.get(2).getAsFloat()), factor.size() > 3 ? factor.get(3).getAsFloat() : 1);
            JsonObject tex = pbr != null && pbr.has("baseColorTexture") ? pbr.getAsJsonObject("baseColorTexture")
                    : sg != null && sg.has("diffuseTexture") ? sg.getAsJsonObject("diffuseTexture") : null;
            if (tex != null) mat.texture = texture(tex.get("index").getAsInt());
        }
        int def = mesh.material("default");
        mesh.materials.get(def).colour = 0xFFB4B4BC;
        JsonArray scenes = arr("scenes");
        List<Integer> roots = new ArrayList<>();
        if (scenes.size() > 0) {
            int s = root.has("scene") ? root.get("scene").getAsInt() : 0;
            for (JsonElement n : scenes.get(Math.min(s, scenes.size() - 1)).getAsJsonObject().getAsJsonArray("nodes")) roots.add(n.getAsInt());
        } else {
            boolean[] child = new boolean[arr("nodes").size()];
            for (JsonElement n : arr("nodes")) {
                JsonObject no = n.getAsJsonObject();
                if (no.has("children")) for (JsonElement c : no.getAsJsonArray("children")) child[c.getAsInt()] = true;
            }
            for (int i = 0; i < child.length; i++) if (!child[i]) roots.add(i);
        }
        double[] id = {1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1};
        if (roots.isEmpty() && arr("meshes").size() > 0) {                 // no nodes at all: the meshes as they are
            for (int i = 0; i < arr("meshes").size(); i++) addMesh(i, id, def);
        }
        for (int r : roots) node(r, id, def, 0);
    }

    private Mesh.Texture texture(int index) {
        JsonArray texs = arr("textures");
        if (index < 0 || index >= texs.size()) return null;
        JsonObject t = texs.get(index).getAsJsonObject();
        if (!t.has("source")) return null;                                 // e.g. only a KTX2/WebP source: no texture
        int s = t.get("source").getAsInt();
        return s >= 0 && s < images.size() ? images.get(s) : null;
    }

    private void node(int i, double[] parent, int def, int depth) {
        JsonArray nodes = arr("nodes");
        if (i < 0 || i >= nodes.size() || depth > 64) return;
        JsonObject n = nodes.get(i).getAsJsonObject();
        double[] local;
        if (n.has("matrix")) {
            local = new double[16];
            JsonArray a = n.getAsJsonArray("matrix");
            for (int k = 0; k < 16; k++) local[k] = a.get(k).getAsDouble();       // column-major
        } else {
            double tx = 0, ty = 0, tz = 0, qx = 0, qy = 0, qz = 0, qw = 1, sx = 1, sy = 1, sz = 1;
            if (n.has("translation")) {
                JsonArray a = n.getAsJsonArray("translation");
                tx = a.get(0).getAsDouble();
                ty = a.get(1).getAsDouble();
                tz = a.get(2).getAsDouble();
            }
            if (n.has("rotation")) {
                JsonArray a = n.getAsJsonArray("rotation");
                qx = a.get(0).getAsDouble();
                qy = a.get(1).getAsDouble();
                qz = a.get(2).getAsDouble();
                qw = a.get(3).getAsDouble();
            }
            if (n.has("scale")) {
                JsonArray a = n.getAsJsonArray("scale");
                sx = a.get(0).getAsDouble();
                sy = a.get(1).getAsDouble();
                sz = a.get(2).getAsDouble();
            }
            double[] r = {
                    1 - 2 * (qy * qy + qz * qz), 2 * (qx * qy + qz * qw), 2 * (qx * qz - qy * qw),
                    2 * (qx * qy - qz * qw), 1 - 2 * (qx * qx + qz * qz), 2 * (qy * qz + qx * qw),
                    2 * (qx * qz + qy * qw), 2 * (qy * qz - qx * qw), 1 - 2 * (qx * qx + qy * qy)};
            local = new double[]{r[0] * sx, r[1] * sx, r[2] * sx, 0, r[3] * sy, r[4] * sy, r[5] * sy, 0,
                    r[6] * sz, r[7] * sz, r[8] * sz, 0, tx, ty, tz, 1};
        }
        double[] world = mul(parent, local);
        if (n.has("mesh")) addMesh(n.get("mesh").getAsInt(), world, def);
        if (n.has("children")) for (JsonElement c : n.getAsJsonArray("children")) node(c.getAsInt(), world, def, depth + 1);
    }

    private void addMesh(int mi, double[] m, int def) {
        JsonArray meshes = arr("meshes");
        if (mi < 0 || mi >= meshes.size()) return;
        for (JsonElement pe : meshes.get(mi).getAsJsonObject().getAsJsonArray("primitives")) {
            JsonObject p = pe.getAsJsonObject();
            int mode = p.has("mode") ? p.get("mode").getAsInt() : 4;
            if (mode < 4) continue;                                             // points and lines
            JsonObject at = p.getAsJsonObject("attributes");
            if (at == null || !at.has("POSITION")) continue;
            float[][] pos = accessor(at.get("POSITION").getAsInt());
            float[][] uv = at.has("TEXCOORD_0") ? accessor(at.get("TEXCOORD_0").getAsInt()) : null;
            float[][] col = at.has("COLOR_0") ? accessor(at.get("COLOR_0").getAsInt()) : null;
            int mat = p.has("material") ? mesh.material("m" + p.get("material").getAsInt()) : def;
            int[] idx;
            if (p.has("indices")) {
                float[][] ix = accessor(p.get("indices").getAsInt());
                idx = new int[ix.length];
                for (int k = 0; k < ix.length; k++) idx[k] = (int) ix[k][0];
            } else {
                idx = new int[pos.length];
                for (int k = 0; k < idx.length; k++) idx[k] = k;
            }
            float[][] wp = new float[pos.length][];
            for (int k = 0; k < pos.length; k++) {
                float x = pos[k][0], y = pos[k][1], z = pos[k][2];
                wp[k] = new float[]{(float) (m[0] * x + m[4] * y + m[8] * z + m[12]),
                        (float) (m[1] * x + m[5] * y + m[9] * z + m[13]), (float) (m[2] * x + m[6] * y + m[10] * z + m[14])};
            }
            int[] vc = new int[pos.length];
            for (int k = 0; k < vc.length; k++) {
                if (col == null || k >= col.length) vc[k] = 0xFFFFFFFF;
                else vc[k] = ModelFile.rgb(ModelFile.srgb(col[k][0]), ModelFile.srgb(col[k][1]), ModelFile.srgb(col[k][2]),
                        col[k].length > 3 ? col[k][3] : 1);
            }
            int tris = mode == 4 ? idx.length / 3 : Math.max(0, idx.length - 2);
            for (int t = 0; t < tris; t++) {
                int a, b, c;
                if (mode == 4) {
                    a = idx[3 * t];
                    b = idx[3 * t + 1];
                    c = idx[3 * t + 2];
                } else if (mode == 5) {
                    a = idx[t];
                    b = idx[t + ((t & 1) == 0 ? 1 : 2)];
                    c = idx[t + ((t & 1) == 0 ? 2 : 1)];
                } else {
                    a = idx[0];
                    b = idx[t + 1];
                    c = idx[t + 2];
                }
                if (a < 0 || b < 0 || c < 0 || a >= wp.length || b >= wp.length || c >= wp.length) continue;
                mesh.add(wp[a], wp[b], wp[c], tc(uv, a), tc(uv, b), tc(uv, c), vc[a], vc[b], vc[c], mat);
            }
        }
    }

    /** glTF's v runs down the image: flipped to the OBJ convention the Mesh uses. */
    private static float[] tc(float[][] uv, int i) {
        return uv == null || i >= uv.length ? null : new float[]{uv[i][0], 1 - uv[i][1]};
    }

    private float[][] accessor(int i) {
        JsonObject a = arr("accessors").get(i).getAsJsonObject();
        int count = a.get("count").getAsInt();
        int comps = switch (a.get("type").getAsString()) {
            case "SCALAR" -> 1;
            case "VEC2" -> 2;
            case "VEC3" -> 3;
            case "VEC4", "MAT2" -> 4;
            case "MAT3" -> 9;
            default -> 16;
        };
        int ct = a.get("componentType").getAsInt();
        boolean norm = a.has("normalized") && a.get("normalized").getAsBoolean();
        int size = switch (ct) {
            case 5120, 5121 -> 1;
            case 5122, 5123 -> 2;
            default -> 4;
        };
        float[][] out = new float[count][comps];
        if (!a.has("bufferView")) return out;
        JsonObject bv = arr("bufferViews").get(a.get("bufferView").getAsInt()).getAsJsonObject();
        ByteBuffer buf = buffers.get(bv.get("buffer").getAsInt());
        if (buf == null) throw new IllegalArgumentException("A glTF buffer is missing (keep the .bin file next to the .gltf).");
        int base = (bv.has("byteOffset") ? bv.get("byteOffset").getAsInt() : 0) + (a.has("byteOffset") ? a.get("byteOffset").getAsInt() : 0);
        int stride = bv.has("byteStride") ? bv.get("byteStride").getAsInt() : comps * size;
        for (int k = 0; k < count; k++) {
            for (int c = 0; c < comps; c++) {
                int o = base + k * stride + c * size;
                if (o + size > buf.limit()) throw new IllegalArgumentException("A glTF accessor runs past its buffer.");
                out[k][c] = switch (ct) {
                    case 5120 -> norm ? Math.max(buf.get(o) / 127f, -1) : buf.get(o);
                    case 5121 -> norm ? (buf.get(o) & 0xFF) / 255f : buf.get(o) & 0xFF;
                    case 5122 -> norm ? Math.max(buf.getShort(o) / 32767f, -1) : buf.getShort(o);
                    case 5123 -> norm ? (buf.getShort(o) & 0xFFFF) / 65535f : buf.getShort(o) & 0xFFFF;
                    case 5125 -> buf.getInt(o) & 0xFFFFFFFFL;
                    default -> buf.getFloat(o);
                };
            }
        }
        return out;
    }

    private byte[] view(int i) {
        JsonObject bv = arr("bufferViews").get(i).getAsJsonObject();
        ByteBuffer buf = buffers.get(bv.get("buffer").getAsInt());
        if (buf == null) return null;
        int off = bv.has("byteOffset") ? bv.get("byteOffset").getAsInt() : 0;
        int len = bv.get("byteLength").getAsInt();
        if (off + len > buf.limit()) return null;
        byte[] out = new byte[len];
        for (int k = 0; k < len; k++) out[k] = buf.get(off + k);
        return out;
    }

    private static byte[] uri(String uri, Function<String, byte[]> sib) {
        if (uri.startsWith("data:")) {
            int comma = uri.indexOf(',');
            return comma < 0 ? null : Base64.getDecoder().decode(uri.substring(comma + 1));
        }
        return ModelFile.sibling(sib, uri);
    }

    private JsonArray arr(String key) {
        return root.has(key) && root.get(key).isJsonArray() ? root.getAsJsonArray(key) : new JsonArray();
    }

    private static double[] mul(double[] a, double[] b) {          // column-major 4x4
        double[] o = new double[16];
        for (int c = 0; c < 4; c++)
            for (int r = 0; r < 4; r++) {
                double s = 0;
                for (int k = 0; k < 4; k++) s += a[k * 4 + r] * b[c * 4 + k];
                o[c * 4 + r] = s;
            }
        return o;
    }
}
