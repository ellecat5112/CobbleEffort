package io.github.cobbleeffort.pokeizer.pipeline;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.Comparator;
import java.util.List;
import java.util.Locale;

/**
 * The auto-rigger: reads a voxel model's shape and gives it a skeleton from one of four prefabs, named the way the
 * prefab animations expect (body, head, arm_left/right, wing_left/right, tail, legs; anything else sways as an extra).
 *
 * <ol>
 * <li>Legs: slicing up from the ground, pieces that stay separate for at least an eighth of the height and then
 *     join the body are legs (the most at any one height). 2 legs = biped, 3+ = quadruped (insects too).</li>
 * <li>Head: the narrowest cross-section ("neck") in the upper part of an upright body, or the front part of a
 *     long body; failing that, the top (bipeds) or front (quadrupeds) of the body.</li>
 * <li>Torso: a morphological opening (erode then dilate by about half the body's thickness) keeps the thick
 *     core; what sticks out are limbs. Paired flat ones are wings, paired side ones arms, one at the back pointing
 *     back a tail, a big one on top/front with no head found the head; the rest sway as extras.</li>
 * </ol>
 * Long bodies whose bigger, higher end is at the back are probably facing the wrong way: {@link #backwards}.
 */
public final class Rig {
    public enum Kind {
        BIPED, QUADRUPED, FLOATER, SERPENT;

        /** The animation style (tools/megas/_rig.py's kinds). */
        public String anim() {
            return switch (this) {
                case QUADRUPED -> "quadruped";
                case FLOATER -> "floater";
                default -> "biped";
            };
        }

        public static Kind parse(String s) {
            if (s == null) return null;
            for (Kind k : values()) if (k.name().equalsIgnoreCase(s)) return k;
            return null;
        }
    }

    public static final class Bone {
        public final String name, parent;
        public final float[] pivot;
        public int voxels;

        Bone(String name, String parent, float[] pivot) {
            this.name = name;
            this.parent = parent;
            this.pivot = pivot;
        }
    }

    public final Voxels v;
    public final Kind kind;
    public final List<Bone> bones = new ArrayList<>();
    /** Per cell: the index of the bone that owns it (-1 = empty). */
    public final int[] owner;
    /** Floaters hover: every box and pivot is raised by this many units. */
    public final float lift;
    public final boolean backwards;
    public final String summary;

    private Rig(Voxels v, Kind kind, int[] owner, float lift, boolean backwards, String summary) {
        this.v = v;
        this.kind = kind;
        this.owner = owner;
        this.lift = lift;
        this.backwards = backwards;
        this.summary = summary;
    }

    public List<String> names() {
        List<String> out = new ArrayList<>();
        for (int i = 1; i < bones.size(); i++) out.add(bones.get(i).name);
        return out;
    }

    // ----------------------------------------------------------------------------------------------------------------

    /** Rigs a model. `force` picks the prefab (null = decide from the shape). */
    public static Rig of(Voxels v, String root, Kind force) {
        return new Builder(v, root, force).build();
    }

    private static final class Builder {
        final Voxels v;
        final int nx, ny, nz, n;
        final String root;
        final Kind force;
        final boolean[] solid;
        final int total;
        final int[] owner;
        final List<Bone> bones = new ArrayList<>();
        final List<String> notes = new ArrayList<>();

        Builder(Voxels v, String root, Kind force) {
            this.v = v;
            this.nx = v.nx;
            this.ny = v.ny;
            this.nz = v.nz;
            this.n = nx * ny * nz;
            this.root = root;
            this.force = force;
            solid = new boolean[n];
            int t = 0;
            for (int i = 0; i < n; i++)
                if (v.cell[i] != 0) {
                    solid[i] = true;
                    t++;
                }
            total = t;
            owner = new int[n];
            Arrays.fill(owner, -1);
        }

        int x(int i) {
            return i % nx;
        }

        int z(int i) {
            return (i / nx) % nz;
        }

        int y(int i) {
            return i / (nx * nz);
        }

        /** Model-space position of a voxel's centre. */
        float mx(int i) {
            return x(i) - nx / 2f + 0.5f;
        }

        float mz(int i) {
            return z(i) - nz / 2f + 0.5f;
        }

        Rig build() {
            bones.add(new Bone(root, null, new float[]{0, 0, 0}));
            Bone body = new Bone("body", root, new float[]{0, ny / 2f, 0});
            bones.add(body);

            // 1. legs
            List<int[]> legs = force == Kind.FLOATER || force == Kind.SERPENT ? List.of() : legs();
            boolean[] rest = solid.clone();
            for (int[] leg : legs) for (int i : leg) rest[i] = false;
            Kind kind = force != null ? force : legs.size() >= 3 ? Kind.QUADRUPED : legs.size() >= 1 ? Kind.BIPED : null;

            // shape of what's left
            int[] bb = bounds(rest);
            int hU = bb[4] - bb[1] + 1, dU = bb[5] - bb[2] + 1, wU = bb[3] - bb[0] + 1;
            boolean upright = kind == Kind.BIPED || kind != Kind.QUADRUPED && kind != Kind.SERPENT && hU >= 0.9f * dU;
            if (kind == null) {
                int ground = 0;
                for (int i = 0; i < n; i++) if (rest[i] && y(i) == 0) ground++;
                boolean lying = !upright && dU >= 1.8f * hU && ground >= 0.25f * wU * dU;
                kind = lying ? Kind.SERPENT : upright && hU >= 1.2f * Math.max(dU, wU) ? Kind.BIPED : Kind.FLOATER;
                if (kind == Kind.BIPED) notes.add("no legs found: it stands on its body");
            }

            // 2. head
            boolean backwards = false;
            int[] head = upright ? neckUp(rest, bb) : neckFront(rest, bb);
            if (!upright) backwards = facesBack(rest, bb);
            if (head == null && kind == Kind.BIPED && hU >= 10) head = topPart(rest, bb, 0.3f);
            if (head == null && kind == Kind.QUADRUPED) head = frontPart(rest, bb, 0.25f);
            if (head == null && kind == Kind.SERPENT) head = frontPart(rest, bb, 0.2f);
            float[] headPivot = null;
            if (head != null) {
                for (int i : head) rest[i] = false;
                headPivot = upright ? basePivot(head, true) : basePivot(head, false);
            }

            // a serpent's back half is its tail (it sways from the middle)
            int[] serpentTail = null;
            float[] serpentPivot = null;
            if (kind == Kind.SERPENT) {
                for (int i : head == null ? new int[0] : head) rest[i] = false;
                int[] rb = bounds(rest);
                final int cut = rb[2] + Math.round((rb[5] - rb[2] + 1) * 0.45f);
                serpentTail = pieceFrom(rest, i -> z(i) >= cut, i -> z(i) == cut);
                if (serpentTail != null) {
                    for (int i : serpentTail) rest[i] = false;
                    serpentPivot = frontPivot(serpentTail);
                }
            }

            // 3. torso core and protrusions
            float[] depth = depth();
            float dmax = 1;
            for (int i = 0; i < n; i++) if (rest[i]) dmax = Math.max(dmax, depth[i]);
            float r = Math.max(1.2f, dmax * 0.72f);
            boolean[] core;
            boolean[] other;
            int[][] parts;
            int minPart = Math.max(6, Math.round(total * 0.012f));
            int restCount = count(rest);
            while (true) {
                core = largest(open(rest, depth, r));
                if (count(core) < total * 0.05f) core = rest.clone();          // no thick core: it's all body
                // what the opening rounded off a box-like torso (edges, corners) stays torso: only voxels reaching
                // more than ~2.6 voxels beyond the core are limbs
                final boolean[] core0 = core;
                float[] toCore = edt(i -> core0[i], false);
                other = new boolean[n];
                for (int i = 0; i < n; i++) {
                    if (!rest[i] || core[i]) continue;
                    if (toCore[i] <= 2.6f) core[i] = true;
                    else other[i] = true;
                }
                parts = components(other);
                int biggest = 0;
                for (int[] p : parts) biggest = Math.max(biggest, p.length);
                // a "limb" bigger than the torso means the radius only found a thick lump (e.g. the head): smaller
                if (biggest <= Math.max(count(core) * 0.8f, restCount * 0.3f) || r <= 1.3f) break;
                r = Math.max(1.2f, r * 0.8f);
            }
            List<Part> ps = new ArrayList<>();
            for (int[] p : parts) if (p.length < minPart) for (int i : p) core[i] = true;
            float[] cc = centroid(core);
            int[] cb = bounds(core);
            for (int[] p : parts) {
                if (p.length < minPart) continue;
                Part part = new Part(p, core);
                if (part.dir[0] == 0 && part.dir[1] == 0 && part.dir[2] == 0) {      // a loose piece: it moves with the body
                    for (int i : p) core[i] = true;
                    continue;
                }
                ps.add(part);
            }
            body.pivot[0] = cc[0];
            body.pivot[1] = cc[1];
            body.pivot[2] = cc[2];

            float halfW = Math.max(1, (cb[3] - cb[0] + 1) / 2f), halfH = Math.max(1, (cb[4] - cb[1] + 1) / 2f), halfD = Math.max(1, (cb[5] - cb[2] + 1) / 2f);
            // a long neck with the head on it is a protrusion: take it as the head when the slices found none
            if (head == null) {
                Part best = null;
                for (Part p : ps) {
                    boolean top = upright && p.dir[1] > 0.5f && p.pivot[1] > cc[1] + 0.3f * halfH && Math.abs(p.pivot[0] - cc[0]) < 0.5f * halfW;
                    boolean front = !upright && p.dir[2] < -0.5f && p.pivot[2] < cc[2] - 0.3f * halfD && Math.abs(p.pivot[0] - cc[0]) < 0.5f * halfW;
                    if ((top || front) && p.vox.length >= total * 0.04f && (best == null || p.vox.length > best.vox.length)) best = p;
                }
                if (best != null) {
                    head = best.vox;
                    headPivot = best.pivot;
                    ps.remove(best);
                }
            }

            // classify the rest
            List<Part> wings = new ArrayList<>(), arms = new ArrayList<>(), tails = new ArrayList<>();
            for (Part p : ps) {
                boolean side = Math.abs(p.pivot[0] - cc[0]) > 0.35f * halfW || Math.abs(p.dir[0]) > 0.6f;
                boolean back = p.pivot[2] > cc[2] + 0.25f * halfD;
                boolean flat = p.flat < 0.3f && p.vox.length >= total * 0.03f;
                if (flat && (side || back && Math.abs(p.dir[0]) > 0.3f) && p.pivot[1] >= cc[1] - 0.2f * halfH) wings.add(p);
                else if (back && p.dir[2] > 0.35f || kind != Kind.QUADRUPED && p.dir[1] < -0.6f && p.pivot[1] < cc[1] - 0.4f * halfH && !side) tails.add(p);
                else if (side && p.pivot[1] > cb[1] + 0.25f * (cb[4] - cb[1])) arms.add(p);
            }
            List<Part> extras = new ArrayList<>(ps);
            Part[] wing = pair(wings, cc);
            Part[] arm = pair(arms, cc);
            if (wing != null) extras.removeAll(Arrays.asList(wing));
            if (arm != null) extras.removeAll(Arrays.asList(arm));
            tails.sort(Comparator.comparingInt((Part p) -> -p.vox.length));
            Part tail = tails.isEmpty() ? null : tails.get(0);
            if (tail != null) extras.remove(tail);
            if (wing == null && arm == null && !wings.isEmpty()) {        // one wing on its own: still flaps as a wing
                // (left as an extra: a lone wing has no partner to mirror)
            }

            // 4. bones
            int bodyIdx = 1;
            for (int i = 0; i < n; i++) if (core[i]) owner[i] = bodyIdx;
            if (head != null) assign(head, new Bone("head", "body", headPivot));
            if (arm != null) {
                assign(arm[0].vox, new Bone("arm_left", "body", arm[0].pivot));
                assign(arm[1].vox, new Bone("arm_right", "body", arm[1].pivot));
            }
            if (wing != null) {
                assign(wing[0].vox, new Bone("wing_left", "body", wing[0].pivot));
                assign(wing[1].vox, new Bone("wing_right", "body", wing[1].pivot));
            }
            if (tail != null) assign(tail.vox, new Bone("tail", "body", tail.pivot));
            else if (serpentTail != null) assign(serpentTail, new Bone("tail", "body", serpentPivot));
            if (tail != null && serpentTail != null) for (int i : serpentTail) owner[i] = bodyIdx;
            extras.sort(Comparator.comparingDouble((Part p) -> p.pivot[1]).reversed());
            int en = 0;
            for (Part p : extras) {
                String side = p.pivot[0] > 0.75f ? "_left" : p.pivot[0] < -0.75f ? "_right" : "";
                assign(p.vox, new Bone("part" + (++en) + side, "body", p.pivot));
            }
            for (int[] leg : legs) assign(leg, new Bone("leg", root, legTop(leg)));   // pivot: where it meets the body
            nameLegs(legs.size());
            // anything unowned (shouldn't happen) joins the body
            for (int i = 0; i < n; i++) if (solid[i] && owner[i] < 0) owner[i] = bodyIdx;
            for (Bone b : bones) b.voxels = 0;
            for (int i = 0; i < n; i++) if (owner[i] >= 0) bones.get(owner[i]).voxels++;

            float lift = kind == Kind.FLOATER ? Math.max(2, Math.round(ny * 0.15f)) : 0;
            Rig rig = new Rig(v, kind, owner, lift, backwards, summary(kind, head != null, arm != null, wing != null, tail != null || serpentTail != null, legs.size(), extras.size()));
            rig.bones.addAll(bones);
            return rig;
        }

        String summary(Kind k, boolean head, boolean arms, boolean wings, boolean tail, int legs, int extras) {
            List<String> s = new ArrayList<>();
            if (head) s.add("head");
            if (arms) s.add("2 arms");
            if (wings) s.add("2 wings");
            if (legs > 0) s.add(legs + (legs == 1 ? " leg" : " legs"));
            if (tail) s.add("tail");
            if (extras > 0) s.add(extras + (extras == 1 ? " swaying part" : " swaying parts"));
            String kind = k.name().charAt(0) + k.name().substring(1).toLowerCase(Locale.ROOT);
            return kind + (s.isEmpty() ? " (one solid body)" : ": " + String.join(", ", s)) + (notes.isEmpty() ? "" : " (" + String.join("; ", notes) + ")");
        }

        void assign(int[] vox, Bone b) {
            bones.add(b);
            int idx = bones.size() - 1;
            for (int i : vox) owner[i] = idx;
        }

        /** Legs get anatomical names: left/right (+x is the creature's left), front/back for four or more. */
        void nameLegs(int count) {
            List<Bone> legs = new ArrayList<>();
            for (Bone b : bones) if (b.name.equals("leg")) legs.add(b);
            if (legs.isEmpty()) return;
            java.util.IdentityHashMap<Bone, Bone> renamed = new java.util.IdentityHashMap<>();
            if (count <= 2) {
                legs.sort(Comparator.comparingDouble(b -> -b.pivot[0]));
                for (int i = 0; i < legs.size(); i++)
                    renamed.put(legs.get(i), rename(legs.get(i), count == 1 ? "leg" : i == 0 ? "leg_left" : "leg_right"));
            } else if (count == 4) {
                legs.sort(Comparator.comparingDouble(b -> b.pivot[2]));
                for (int i = 0; i < 4; i++) {
                    Bone b = legs.get(i);
                    Bone mate = legs.get(i < 2 ? 1 - i : 5 - i);
                    String side = b.pivot[0] >= mate.pivot[0] ? "left" : "right";
                    renamed.put(b, rename(b, "leg_" + (i < 2 ? "front_" : "back_") + side));
                }
            } else {
                legs.sort(Comparator.comparingDouble(b -> b.pivot[2]));
                int row = 0;
                for (int i = 0; i < legs.size(); i++) {
                    Bone b = legs.get(i);
                    String side = b.pivot[0] > 0.5f ? "left" : b.pivot[0] < -0.5f ? "right" : "mid";
                    String pos = i < legs.size() / 3 ? "front" : i >= legs.size() - legs.size() / 3 ? "back" : "mid";
                    renamed.put(b, rename(b, "leg_" + pos + "_" + (++row) + "_" + side));
                }
            }
            for (int i = 0; i < bones.size(); i++) {
                Bone nb = renamed.get(bones.get(i));
                if (nb != null) bones.set(i, nb);
            }
        }

        Bone rename(Bone b, String name) {
            return new Bone(name, b.parent, b.pivot);
        }

        // --- legs ---------------------------------------------------------------------------------------------------

        /** Pieces that stand on the ground and stay separate while slicing upwards: at each height, the slab below it
         *  is split into pieces; leg-shaped ones (taller than wide-ish, not huge, similar in size) are counted, and the
         *  highest slab with the most legs wins. */
        List<int[]> legs() {
            if (ny < 6) return List.of();
            int foot = Math.max(0, Math.round(ny * 0.06f));
            int minH = Math.max(foot + 2, Math.round(ny * 0.12f)), maxH = Math.round(ny * 0.65f);
            int minLeg = Math.max(2, Math.round(total * 0.004f));
            List<int[]> best = List.of();
            for (int h = minH; h <= maxH; h++) {
                final int hh = h;
                boolean[] slab = new boolean[n];
                for (int i = 0; i < n; i++) slab[i] = solid[i] && y(i) < hh;
                List<int[]> valid = new ArrayList<>();
                for (int[] c : components(slab)) {
                    int[] b = boundsOf(c);
                    if (b[1] > foot || c.length < minLeg || c.length > total * 0.3f) continue;
                    int height = b[4] - b[1] + 1, span = Math.max(b[3] - b[0] + 1, b[5] - b[2] + 1);
                    if (span > Math.max(3, 1.6f * height)) continue;           // a tail or wing lying on the ground
                    valid.add(c);
                }
                if (valid.size() >= 2) {
                    // similar sizes: a stray claw or wingtip much smaller than the rest isn't a leg
                    int[] sizes = valid.stream().mapToInt(c -> c.length).sorted().toArray();
                    int med = sizes[sizes.length / 2];
                    valid.removeIf(c -> c.length < 0.3f * med || c.length > 3.5f * med);
                }
                if (valid.size() > 8) valid = List.of();                     // a fringe or skirt, not legs
                if (valid.size() >= 2 && valid.size() >= best.size()) best = valid;
            }
            return best;
        }

        int[] boundsOf(int[] vox) {
            int[] b = {nx, ny, nz, -1, -1, -1};
            for (int i : vox) {
                b[0] = Math.min(b[0], x(i));
                b[1] = Math.min(b[1], y(i));
                b[2] = Math.min(b[2], z(i));
                b[3] = Math.max(b[3], x(i));
                b[4] = Math.max(b[4], y(i));
                b[5] = Math.max(b[5], z(i));
            }
            return b;
        }

        float[] legTop(int[] leg) {
            int top = 0;
            for (int i : leg) top = Math.max(top, y(i));
            float sx = 0, sz = 0;
            int c = 0;
            for (int i : leg)
                if (y(i) == top) {
                    sx += mx(i);
                    sz += mz(i);
                    c++;
                }
            return new float[]{sx / c, top + 1, sz / c};
        }

        static int find(int[] p, int i) {
            while (p[i] != i) {
                p[i] = p[p[i]];
                i = p[i];
            }
            return i;
        }

        static void union(int[] p, int a, int b) {
            int ra = find(p, a), rb = find(p, b);
            if (ra != rb) p[ra] = rb;
        }

        // --- head ---------------------------------------------------------------------------------------------------

        /** The neck of an upright body: the narrowest slice in its upper part, much narrower than above and below. */
        int[] neckUp(boolean[] rest, int[] bb) {
            int y0 = bb[1], y1 = bb[4], h = y1 - y0 + 1;
            if (h < 8) return null;
            int[] area = new int[ny];
            for (int i = 0; i < n; i++) if (rest[i]) area[y(i)]++;
            int lo = y0 + Math.round(h * 0.45f), hi = y1 - Math.max(2, Math.round(h * 0.12f));
            int bestY = -1;
            float bestRatio = 0.7f;
            for (int y = lo; y <= hi; y++) {
                int above = 0, below = 0;
                for (int k = y + 1; k <= y1; k++) above = Math.max(above, area[k]);
                for (int k = y0; k < y; k++) below = Math.max(below, area[k]);
                if (above == 0 || below == 0 || area[y] == 0) continue;
                float ratio = Math.max(area[y] / (float) above, area[y] / (float) below);
                if (ratio < bestRatio) {
                    bestRatio = ratio;
                    bestY = y;
                }
            }
            if (bestY < 0) return null;
            final int neck = bestY;
            int[] head = pieceFrom(rest, i -> y(i) >= neck, i -> y(i) == neck);
            if (head == null || head.length < total * 0.04f || head.length > total * 0.6f) return null;
            return head;
        }

        /** The neck of a long body: the narrowest front-to-back slice in its front half. */
        int[] neckFront(boolean[] rest, int[] bb) {
            int z0 = bb[2], z1 = bb[5], d = z1 - z0 + 1;
            if (d < 8) return null;
            int[] area = new int[nz];
            for (int i = 0; i < n; i++) if (rest[i]) area[z(i)]++;
            int lo = z0 + Math.max(2, Math.round(d * 0.12f)), hi = z0 + Math.round(d * 0.5f);
            int bestZ = -1;
            float bestRatio = 0.7f;
            for (int z = lo; z <= hi; z++) {
                int front = 0, back = 0;
                for (int k = z0; k < z; k++) front = Math.max(front, area[k]);
                for (int k = z + 1; k <= z1; k++) back = Math.max(back, area[k]);
                if (front == 0 || back == 0 || area[z] == 0) continue;
                float ratio = Math.max(area[z] / (float) front, area[z] / (float) back);
                if (ratio < bestRatio) {
                    bestRatio = ratio;
                    bestZ = z;
                }
            }
            if (bestZ < 0) return null;
            final int neck = bestZ;
            int[] head = pieceFrom(rest, i -> z(i) <= neck, i -> z(i) == neck);
            if (head == null || head.length < total * 0.04f || head.length > total * 0.5f) return null;
            return head;
        }

        /** The 26-connected piece of `rest` within `region` that holds the most voxels of the `seed` slice. */
        int[] pieceFrom(boolean[] rest, java.util.function.IntPredicate region, java.util.function.IntPredicate seed) {
            boolean[] m = new boolean[n];
            for (int i = 0; i < n; i++) m[i] = rest[i] && region.test(i);
            int[] best = null;
            int bestSeed = 0;
            for (int[] c : components(m)) {
                int s = 0;
                for (int i : c) if (seed.test(i)) s++;
                if (s > bestSeed) {
                    bestSeed = s;
                    best = c;
                }
            }
            return best;
        }

        int[] topPart(boolean[] rest, int[] bb, float frac) {
            int cut = bb[4] - Math.round((bb[4] - bb[1] + 1) * frac) + 1;
            int[] p = pieceFrom(rest, i -> y(i) >= cut, i -> y(i) == cut);
            return p != null && p.length >= total * 0.04f ? p : null;
        }

        int[] frontPart(boolean[] rest, int[] bb, float frac) {
            int cut = bb[2] + Math.round((bb[5] - bb[2] + 1) * frac) - 1;
            int[] p = pieceFrom(rest, i -> z(i) <= cut, i -> z(i) == cut);
            return p != null && p.length >= total * 0.04f ? p : null;
        }

        /** A long body whose back end is clearly bigger and higher than its front probably faces backwards. */
        boolean facesBack(boolean[] rest, int[] bb) {
            int d = bb[5] - bb[2] + 1;
            if (d < 10) return false;
            int q = Math.max(1, d / 4);
            int fv = 0, bv = 0, fy = 0, by = 0;
            for (int i = 0; i < n; i++) {
                if (!rest[i]) continue;
                if (z(i) < bb[2] + q) {
                    fv++;
                    fy = Math.max(fy, y(i));
                } else if (z(i) > bb[5] - q) {
                    bv++;
                    by = Math.max(by, y(i));
                }
            }
            return bv > fv * 1.25f && by > fy + Math.max(1, (bb[4] - bb[1]) * 0.1f);
        }

        /** The centre of a piece's front slice (a serpent's tail turns there). */
        float[] frontPivot(int[] p) {
            int edge = Integer.MAX_VALUE;
            for (int i : p) edge = Math.min(edge, z(i));
            float sx = 0, sy = 0;
            int c = 0;
            for (int i : p)
                if (z(i) == edge) {
                    sx += mx(i);
                    sy += y(i) + 0.5f;
                    c++;
                }
            return new float[]{sx / c, sy / c, edge - nz / 2f};
        }

        /** Where a piece joins the body: the centre of its lowest slice (upright) or its back slice (long bodies). */
        float[] basePivot(int[] p, boolean upright) {
            int edge = upright ? Integer.MAX_VALUE : Integer.MIN_VALUE;
            for (int i : p) edge = upright ? Math.min(edge, y(i)) : Math.max(edge, z(i));
            float sx = 0, sy = 0, sz = 0;
            int c = 0;
            for (int i : p) {
                if ((upright ? y(i) : z(i)) != edge) continue;
                sx += mx(i);
                sy += y(i) + 0.5f;
                sz += mz(i);
                c++;
            }
            if (upright) return new float[]{sx / c, edge, sz / c};
            return new float[]{sx / c, sy / c, edge - nz / 2f + 1};
        }

        // --- torso --------------------------------------------------------------------------------------------------

        /** Euclidean distance of every voxel centre to the nearest empty voxel (0 for empty ones). */
        float[] depth() {
            float[] d2 = edt(i -> !solid[i], true);
            float[] d = new float[n];
            for (int i = 0; i < n; i++) d[i] = (float) Math.sqrt(d2[i]);
            return d;
        }

        /** Opening of `m` by a ball of radius r: the voxels deeper than r, grown back by r inside m. */
        boolean[] open(boolean[] m, float[] depth, float r) {
            boolean[] eroded = new boolean[n];
            boolean any = false;
            for (int i = 0; i < n; i++)
                if (m[i] && depth[i] > r) {
                    eroded[i] = true;
                    any = true;
                }
            if (!any) return eroded;
            float[] d2 = edt(i -> eroded[i], false);
            boolean[] out = new boolean[n];
            float rr = (r + 0.5f) * (r + 0.5f);
            for (int i = 0; i < n; i++) out[i] = m[i] && d2[i] <= rr;
            return out;
        }

        /** Squared Euclidean distance transform (Felzenszwalb): for every voxel, the squared distance to the nearest
         *  voxel where `zero` holds; `border`: whether outside the grid counts as zero too (open air around it). */
        float[] edt(java.util.function.IntPredicate zero, boolean border) {
            int px = nx + 2, py = ny + 2, pz = nz + 2;
            float inf = 1e12f;
            float[] f = new float[px * py * pz];
            java.util.Arrays.fill(f, border ? 0 : inf);
            for (int y = 0; y < ny; y++)
                for (int z = 0; z < nz; z++)
                    for (int x = 0; x < nx; x++) {
                        int i = (y * nz + z) * nx + x;
                        f[((y + 1) * pz + (z + 1)) * px + (x + 1)] = zero.test(i) ? 0 : inf;
                    }
            int mx = Math.max(px, Math.max(py, pz));
            float[] line = new float[mx], out = new float[mx], zz = new float[mx + 1];
            int[] vv = new int[mx];
            for (int y = 0; y < py; y++)                  // along x
                for (int z = 0; z < pz; z++) {
                    int base = (y * pz + z) * px;
                    for (int x = 0; x < px; x++) line[x] = f[base + x];
                    dt1(line, px, out, vv, zz);
                    for (int x = 0; x < px; x++) f[base + x] = out[x];
                }
            for (int y = 0; y < py; y++)                  // along z
                for (int x = 0; x < px; x++) {
                    for (int z = 0; z < pz; z++) line[z] = f[(y * pz + z) * px + x];
                    dt1(line, pz, out, vv, zz);
                    for (int z = 0; z < pz; z++) f[(y * pz + z) * px + x] = out[z];
                }
            for (int z = 0; z < pz; z++)                  // along y
                for (int x = 0; x < px; x++) {
                    for (int y = 0; y < py; y++) line[y] = f[(y * pz + z) * px + x];
                    dt1(line, py, out, vv, zz);
                    for (int y = 0; y < py; y++) f[(y * pz + z) * px + x] = out[y];
                }
            float[] res = new float[n];
            for (int y = 0; y < ny; y++)
                for (int z = 0; z < nz; z++)
                    for (int x = 0; x < nx; x++)
                        res[(y * nz + z) * nx + x] = f[((y + 1) * pz + (z + 1)) * px + (x + 1)];
            return res;
        }

        /** 1-D squared distance transform of f (lower envelope of parabolas). */
        static void dt1(float[] f, int len, float[] d, int[] v, float[] z) {
            int k = 0;
            v[0] = 0;
            z[0] = -Float.MAX_VALUE;
            z[1] = Float.MAX_VALUE;
            for (int q = 1; q < len; q++) {
                float s;
                while (true) {
                    int p = v[k];
                    s = ((f[q] + q * q) - (f[p] + p * p)) / (2f * q - 2f * p);
                    if (s <= z[k] && k > 0) k--;
                    else break;
                }
                if (s <= z[k]) {                                 // k == 0 and the new parabola wins everywhere
                    v[0] = q;
                    z[0] = -Float.MAX_VALUE;
                    z[1] = Float.MAX_VALUE;
                    continue;
                }
                k++;
                v[k] = q;
                z[k] = s;
                z[k + 1] = Float.MAX_VALUE;
            }
            k = 0;
            for (int q = 0; q < len; q++) {
                while (z[k + 1] < q) k++;
                float dq = q - v[k];
                d[q] = dq * dq + f[v[k]];
            }
        }

        boolean[] largest(boolean[] m) {
            int[][] cs = components(m);
            int[] big = null;
            for (int[] c : cs) if (big == null || c.length > big.length) big = c;
            boolean[] out = new boolean[n];
            if (big != null) for (int i : big) out[i] = true;
            return out;
        }

        int count(boolean[] m) {
            int c = 0;
            for (boolean b : m) if (b) c++;
            return c;
        }

        int[][] components(boolean[] m) {
            int[] comp = new int[n];
            Arrays.fill(comp, -1);
            int[] q = new int[n];
            List<int[]> out = new ArrayList<>();
            for (int s = 0; s < n; s++) {
                if (!m[s] || comp[s] >= 0) continue;
                int head = 0, tail = 0;
                q[tail++] = s;
                comp[s] = out.size();
                while (head < tail) {
                    int i = q[head++];
                    int x = x(i), y = y(i), z = z(i);
                    for (int dy = -1; dy <= 1; dy++)
                        for (int dz = -1; dz <= 1; dz++)
                            for (int dx = -1; dx <= 1; dx++) {
                                int ax = x + dx, ay = y + dy, az = z + dz;
                                if (ax < 0 || ay < 0 || az < 0 || ax >= nx || ay >= ny || az >= nz) continue;
                                int j = (ay * nz + az) * nx + ax;
                                if (m[j] && comp[j] < 0) {
                                    comp[j] = comp[s];
                                    q[tail++] = j;
                                }
                            }
                }
                out.add(Arrays.copyOf(q, tail));
            }
            return out.toArray(new int[0][]);
        }

        int[] bounds(boolean[] m) {
            int[] b = {nx, ny, nz, -1, -1, -1};
            for (int i = 0; i < n; i++) {
                if (!m[i]) continue;
                b[0] = Math.min(b[0], x(i));
                b[1] = Math.min(b[1], y(i));
                b[2] = Math.min(b[2], z(i));
                b[3] = Math.max(b[3], x(i));
                b[4] = Math.max(b[4], y(i));
                b[5] = Math.max(b[5], z(i));
            }
            if (b[3] < 0) return new int[]{0, 0, 0, nx - 1, ny - 1, nz - 1};
            return b;
        }

        float[] centroid(boolean[] m) {
            double sx = 0, sy = 0, sz = 0;
            int c = 0;
            for (int i = 0; i < n; i++)
                if (m[i]) {
                    sx += mx(i);
                    sy += y(i) + 0.5;
                    sz += mz(i);
                    c++;
                }
            if (c == 0) return new float[]{0, ny / 2f, 0};
            return new float[]{(float) (sx / c), (float) (sy / c), (float) (sz / c)};
        }

        /** The biggest left/right pair: one piece each side, at about the same height, sizes within 3x. */
        Part[] pair(List<Part> cands, float[] cc) {
            Part[] best = null;
            int bestSize = 0;
            for (Part a : cands)
                for (Part b : cands) {
                    if (a == b || a.pivot[0] <= cc[0] || b.pivot[0] >= cc[0]) continue;
                    if (Math.abs(a.pivot[1] - b.pivot[1]) > Math.max(3, ny * 0.2f)) continue;
                    int lo = Math.min(a.vox.length, b.vox.length), hi = Math.max(a.vox.length, b.vox.length);
                    if (hi > 3 * lo) continue;
                    if (a.vox.length + b.vox.length > bestSize) {
                        bestSize = a.vox.length + b.vox.length;
                        best = new Part[]{a, b};
                    }
                }
            return best;
        }

        /** A piece sticking out of the core: where it joins, which way it points, how flat it is. */
        final class Part {
            final int[] vox;
            final float[] pivot, dir, centre;
            final float flat;

            Part(int[] vox, boolean[] core) {
                this.vox = vox;
                double ax = 0, ay = 0, az = 0;
                int ac = 0;
                for (int i : vox) {
                    int x = x(i), y = y(i), z = z(i);
                    boolean touch = false;
                    for (int dy = -1; dy <= 1 && !touch; dy++)
                        for (int dz = -1; dz <= 1 && !touch; dz++)
                            for (int dx = -1; dx <= 1 && !touch; dx++) {
                                int bx = x + dx, by = y + dy, bz = z + dz;
                                if (bx < 0 || by < 0 || bz < 0 || bx >= nx || by >= ny || bz >= nz) continue;
                                touch = core[(by * nz + bz) * nx + bx];
                            }
                    if (touch) {
                        ax += mx(i);
                        ay += y + 0.5;
                        az += mz(i);
                        ac++;
                    }
                }
                double cx = 0, cy = 0, cz = 0;
                for (int i : vox) {
                    cx += mx(i);
                    cy += y(i) + 0.5;
                    cz += mz(i);
                }
                cx /= vox.length;
                cy /= vox.length;
                cz /= vox.length;
                centre = new float[]{(float) cx, (float) cy, (float) cz};
                if (ac == 0) {                                           // a separate piece: it turns about its own centre
                    ax = cx;
                    ay = cy;
                    az = cz;
                    ac = 1;
                }
                pivot = new float[]{(float) (ax / ac), (float) (ay / ac), (float) (az / ac)};
                float[] d = {(float) cx - pivot[0], (float) cy - pivot[1], (float) cz - pivot[2]};
                float len = (float) Math.sqrt(d[0] * d[0] + d[1] * d[1] + d[2] * d[2]);
                dir = len < 1e-3f ? new float[]{0, 0, 0} : new float[]{d[0] / len, d[1] / len, d[2] / len};
                // flatness: the smallest spread over the largest (eigenvalues of the covariance)
                double[] cov = new double[6];
                for (int i : vox) {
                    double x = mx(i) - cx, y = y(i) + 0.5 - cy, z = mz(i) - cz;
                    cov[0] += x * x;
                    cov[1] += y * y;
                    cov[2] += z * z;
                    cov[3] += x * y;
                    cov[4] += x * z;
                    cov[5] += y * z;
                }
                double[] ev = eigen(cov);
                flat = ev[2] <= 0 ? 0 : (float) Math.sqrt(Math.max(0, ev[0]) / ev[2]);
            }
        }

        /** Eigenvalues (ascending) of a symmetric 3x3 matrix {xx, yy, zz, xy, xz, yz}. */
        static double[] eigen(double[] a) {
            double p1 = a[3] * a[3] + a[4] * a[4] + a[5] * a[5];
            double[] e = new double[3];
            if (p1 < 1e-12) {
                e = new double[]{a[0], a[1], a[2]};
            } else {
                double q = (a[0] + a[1] + a[2]) / 3;
                double p2 = (a[0] - q) * (a[0] - q) + (a[1] - q) * (a[1] - q) + (a[2] - q) * (a[2] - q) + 2 * p1;
                double p = Math.sqrt(p2 / 6);
                double b00 = (a[0] - q) / p, b11 = (a[1] - q) / p, b22 = (a[2] - q) / p, b01 = a[3] / p, b02 = a[4] / p, b12 = a[5] / p;
                double r = (b00 * (b11 * b22 - b12 * b12) - b01 * (b01 * b22 - b12 * b02) + b02 * (b01 * b12 - b11 * b02)) / 2;
                double phi = r <= -1 ? Math.PI / 3 : r >= 1 ? 0 : Math.acos(r) / 3;
                e[2] = q + 2 * p * Math.cos(phi);
                e[0] = q + 2 * p * Math.cos(phi + 2 * Math.PI / 3);
                e[1] = 3 * q - e[0] - e[2];
            }
            Arrays.sort(e);
            return e;
        }
    }
}
