package io.github.cobbleeffort.pokeizer.pipeline;

import java.nio.ByteBuffer;
import java.nio.ByteOrder;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.List;
import java.util.function.Function;

/** PLY (Stanford), ASCII or binary: vertex x/y/z, colours (red/green/blue[/alpha], bytes or floats), texture
 *  coordinates (s/t, u/v, texture_u/texture_v) with a "comment TextureFile" texture, faces (vertex_indices). */
final class Ply {
    private Ply() {
    }

    private record Prop(String name, String type, String countType) {
        boolean list() {
            return countType != null;
        }
    }

    private record Element(String name, int count, List<Prop> props) {
    }

    static Mesh load(byte[] d, Function<String, byte[]> sib) {
        int end = indexOf(d, "end_header");
        if (end < 0 || !new String(d, 0, Math.min(3, d.length), StandardCharsets.US_ASCII).equals("ply"))
            throw new IllegalArgumentException("Not a PLY file.");
        int bodyStart = end + "end_header".length();
        while (bodyStart < d.length && d[bodyStart] != '\n') bodyStart++;
        bodyStart++;
        String header = new String(d, 0, end, StandardCharsets.US_ASCII);
        String format = "ascii";
        String textureFile = null;
        List<Element> els = new ArrayList<>();
        for (String raw : header.split("\n")) {
            String[] t = raw.trim().split("\\s+");
            switch (t[0]) {
                case "format" -> format = t[1];
                case "comment", "obj_info" -> {
                    if (t.length >= 3 && t[1].equalsIgnoreCase("TextureFile")) textureFile = raw.trim().substring(raw.trim().indexOf(t[2]));
                }
                case "element" -> els.add(new Element(t[1], Integer.parseInt(t[2]), new ArrayList<>()));
                case "property" -> {
                    if (els.isEmpty()) continue;
                    if (t[1].equals("list")) els.get(els.size() - 1).props().add(new Prop(t[4], t[3], t[2]));
                    else els.get(els.size() - 1).props().add(new Prop(t[2], t[1], null));
                }
                default -> {
                }
            }
        }
        Reader r = format.equals("ascii") ? new Ascii(new String(d, bodyStart, d.length - bodyStart, StandardCharsets.US_ASCII))
                : new Binary(ByteBuffer.wrap(d, bodyStart, d.length - bodyStart).order(format.contains("big") ? ByteOrder.BIG_ENDIAN : ByteOrder.LITTLE_ENDIAN));
        float[][] verts = null;
        int[] vcol = null;
        float[][] vuv = null;
        Mesh m = new Mesh();
        int mat = m.material("default");
        List<int[]> faces = new ArrayList<>();
        List<float[]> faceUv = new ArrayList<>();
        for (Element e : els) {
            if (e.name().equals("vertex")) {
                verts = new float[e.count()][3];
                vcol = new int[e.count()];
                vuv = new float[e.count()][];
                int ix = find(e, "x"), iy = find(e, "y"), iz = find(e, "z");
                int ir = find(e, "red", "r", "diffuse_red"), ig = find(e, "green", "g", "diffuse_green"), ib = find(e, "blue", "b", "diffuse_blue");
                int iu = find(e, "s", "u", "texture_u", "texture_s"), iv = find(e, "t", "v", "texture_v", "texture_t");
                double[] vals = new double[e.props().size()];
                for (int i = 0; i < e.count(); i++) {
                    for (int p = 0; p < vals.length; p++) {
                        Prop pr = e.props().get(p);
                        if (pr.list()) {
                            int n = (int) r.read(pr.countType());
                            for (int k = 0; k < n; k++) r.read(pr.type());
                        } else vals[p] = r.read(pr.type());
                    }
                    verts[i][0] = (float) vals[ix];
                    verts[i][1] = (float) vals[iy];
                    verts[i][2] = (float) vals[iz];
                    if (ir >= 0 && ig >= 0 && ib >= 0) {
                        boolean bytes = !e.props().get(ir).type().startsWith("float") && !e.props().get(ir).type().equals("double");
                        float sc = bytes ? 255f : 1f;
                        vcol[i] = ModelFile.rgb((float) vals[ir] / sc, (float) vals[ig] / sc, (float) vals[ib] / sc, 1);
                    } else vcol[i] = 0xFFFFFFFF;
                    if (iu >= 0 && iv >= 0) vuv[i] = new float[]{(float) vals[iu], (float) vals[iv]};
                }
                if (ir < 0 && textureFile == null) m.materials.get(mat).colour = 0xFFB4B4BC;
            } else if (e.name().equals("face")) {
                int iv = find(e, "vertex_indices", "vertex_index");
                int it = find(e, "texcoord");
                for (int i = 0; i < e.count(); i++) {
                    int[] idx = null;
                    float[] tc = null;
                    for (int p = 0; p < e.props().size(); p++) {
                        Prop pr = e.props().get(p);
                        if (pr.list()) {
                            int n = (int) r.read(pr.countType());
                            if (n < 0 || n > 1_000_000) throw new IllegalArgumentException("Bad PLY face.");
                            if (p == iv) {
                                idx = new int[n];
                                for (int k = 0; k < n; k++) idx[k] = (int) r.read(pr.type());
                            } else if (p == it) {
                                tc = new float[n];
                                for (int k = 0; k < n; k++) tc[k] = (float) r.read(pr.type());
                            } else for (int k = 0; k < n; k++) r.read(pr.type());
                        } else r.read(pr.type());
                    }
                    if (idx != null) {
                        faces.add(idx);
                        faceUv.add(tc);
                    }
                }
            } else {
                for (int i = 0; i < e.count(); i++)
                    for (Prop pr : e.props()) {
                        if (pr.list()) {
                            int n = (int) r.read(pr.countType());
                            for (int k = 0; k < n; k++) r.read(pr.type());
                        } else r.read(pr.type());
                    }
            }
        }
        if (verts == null) throw new IllegalArgumentException("The PLY file has no vertices.");
        if (textureFile != null) m.materials.get(mat).texture = ModelFile.image(ModelFile.sibling(sib, textureFile));
        for (int f = 0; f < faces.size(); f++) {
            int[] idx = faces.get(f);
            float[] tc = faceUv.get(f);
            for (int i = 1; i + 1 < idx.length; i++) {
                int a = idx[0], b = idx[i], c = idx[i + 1];
                if (a < 0 || b < 0 || c < 0 || a >= verts.length || b >= verts.length || c >= verts.length) continue;
                float[] ta = vuv[a], tb = vuv[b], tcc = vuv[c];
                if (tc != null && tc.length >= 2 * idx.length) {
                    ta = new float[]{tc[0], tc[1]};
                    tb = new float[]{tc[2 * i], tc[2 * i + 1]};
                    tcc = new float[]{tc[2 * i + 2], tc[2 * i + 3]};
                }
                m.add(verts[a], verts[b], verts[c], ta, tb, tcc, vcol[a], vcol[b], vcol[c], mat);
            }
        }
        return m;
    }

    private static int find(Element e, String... names) {
        for (String n : names)
            for (int i = 0; i < e.props().size(); i++) if (e.props().get(i).name().equalsIgnoreCase(n)) return i;
        return -1;
    }

    private static int indexOf(byte[] d, String s) {
        byte[] p = s.getBytes(StandardCharsets.US_ASCII);
        outer:
        for (int i = 0; i + p.length <= Math.min(d.length, 1 << 16); i++) {
            for (int k = 0; k < p.length; k++) if (d[i + k] != p[k]) continue outer;
            return i;
        }
        return -1;
    }

    private interface Reader {
        double read(String type);
    }

    private static final class Ascii implements Reader {
        private final String[] tok;
        private int i;

        Ascii(String s) {
            tok = s.trim().split("\\s+");
        }

        public double read(String type) {
            return i < tok.length ? Double.parseDouble(tok[i++]) : 0;
        }
    }

    private static final class Binary implements Reader {
        private final ByteBuffer b;

        Binary(ByteBuffer b) {
            this.b = b;
        }

        public double read(String type) {
            return switch (type) {
                case "char", "int8" -> b.get();
                case "uchar", "uint8" -> b.get() & 0xFF;
                case "short", "int16" -> b.getShort();
                case "ushort", "uint16" -> b.getShort() & 0xFFFF;
                case "int", "int32" -> b.getInt();
                case "uint", "uint32" -> b.getInt() & 0xFFFFFFFFL;
                case "float", "float32" -> b.getFloat();
                case "double", "float64" -> b.getDouble();
                default -> throw new IllegalArgumentException("Unknown PLY type " + type);
            };
        }
    }
}
