package io.github.cobbleeffort.pokeizer.client;

import com.cobblemon.mod.common.api.types.ElementalType;
import com.cobblemon.mod.common.api.types.ElementalTypes;
import com.google.gson.JsonObject;
import com.google.gson.JsonParser;
import com.mojang.blaze3d.platform.NativeImage;
import dev.architectury.networking.NetworkManager;
import io.github.cobbleeffort.pokeizer.Packets;
import io.github.cobbleeffort.pokeizer.Pokeizer;
import io.github.cobbleeffort.pokeizer.pipeline.Design;
import io.github.cobbleeffort.pokeizer.pipeline.Designer;
import io.github.cobbleeffort.pokeizer.pipeline.Mesh;
import io.github.cobbleeffort.pokeizer.pipeline.ModelBuilder;
import io.github.cobbleeffort.pokeizer.pipeline.ModelFile;
import io.github.cobbleeffort.pokeizer.pipeline.Preview;
import io.github.cobbleeffort.pokeizer.pipeline.Rig;
import io.github.cobbleeffort.pokeizer.pipeline.Voxels;
import net.minecraft.Util;
import net.minecraft.client.Minecraft;
import net.minecraft.client.gui.GuiGraphics;
import net.minecraft.client.gui.components.Button;
import net.minecraft.client.gui.components.CycleButton;
import net.minecraft.client.gui.components.EditBox;
import net.minecraft.client.gui.components.MultiLineEditBox;
import net.minecraft.client.gui.screens.Screen;
import net.minecraft.client.renderer.texture.DynamicTexture;
import net.minecraft.network.chat.Component;
import net.minecraft.resources.ResourceLocation;

import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;
import java.util.Locale;
import java.util.concurrent.CompletableFuture;
import java.util.stream.Stream;

/**
 * The Pokeizer screen. Page 1 (Model): pick a file from <game dir>/pokeizer_models, set which way is up, turn it to
 * face you, choose the detail, colours and prefab; the model is voxelised and rigged right here, shown turning (or
 * coloured by bone). "Analyse" sends the voxels to the server, which answers with suggestions; pages 2-5 (Basics,
 * Moves, Evolution, Pokédex) edit them, and "Create!" asks the server to build it.
 */
public final class PokeizerScreen extends Screen {
    private static final ResourceLocation PREVIEW = Pokeizer.id("preview");
    private static final int PW = 400, PH = 232, PREV = 120;
    private static final List<String> UPS = List.of("y", "z", "-z", "x", "-x", "-y");
    private static final List<Integer> DETAILS = List.of(24, 32, 40, 48, 64);
    private static final List<Integer> COLOURS = List.of(8, 12, 20, 32);
    private static final List<String> KINDS = List.of("", "biped", "quadruped", "floater", "serpent");
    private static final List<Float> GENDERS = List.of(0.5f, 0.875f, 0.75f, 0.25f, 0.125f, 1f, 0f, -1f);

    // state kept across page switches and window resizes
    private static Path lastFile;
    private int page;
    private List<Path> files = new ArrayList<>();
    private int scroll;
    private Path file;
    private Mesh mesh;
    private float[] meshPos;
    private String up = "y";
    private int turns, detail = 40, colours = 20;
    private boolean mirror, bones;
    private String kind = "";
    private Voxels voxels;
    private Rig rig;
    private int generation;
    private Design design;
    private String summary = "";
    private String status = "Pick a model file.";
    private int statusColour = 0xFFFFFF;
    private boolean waiting;
    private float yaw = 20;
    private int ticks;
    private DynamicTexture texture;

    private int left, top;
    private final List<Object[]> labels = new ArrayList<>();
    // builder widgets
    private EditBox name, heightBox, ab1, ab2, hidden, catchRate, eggGroups, eggMoves, evoSpecies, evoLevel, evoItem, preSpecies,
            preLevel, preItem, spawnLevels, biomes;
    private final EditBox[] stats = new EditBox[6];
    private MultiLineEditBox levelMoves, tmMoves, entry;

    public PokeizerScreen() {
        super(Component.literal("Pokeizer"));
    }

    @Override
    public boolean isPauseScreen() {
        return false;
    }

    static Path modelsDir() {
        Path d = Minecraft.getInstance().gameDirectory.toPath().resolve("pokeizer_models");
        try {
            Files.createDirectories(d);
        } catch (Exception ignored) {
        }
        return d;
    }

    @Override
    protected void init() {
        left = Math.max(4, (width - PW) / 2);
        top = Math.max(4, (height - PH) / 2);
        labels.clear();
        if (texture == null) {
            texture = new DynamicTexture(new NativeImage(PREV, PREV, true));
            Minecraft.getInstance().getTextureManager().register(PREVIEW, texture);
        }
        String[] tabs = {"1 Model", "2 Basics", "3 Moves", "4 Evolution", "5 Pokédex"};
        for (int i = 0; i < tabs.length; i++) {
            int p = i;
            Button b = Button.builder(Component.literal(tabs[i]), x -> switchPage(p)).bounds(left + i * 80, top, 78, 18).build();
            b.active = p != page && (p == 0 || design != null);
            addRenderableWidget(b);
        }
        if (page == 0) initModel();
        else if (design != null) {
            switch (page) {
                case 1 -> initBasics();
                case 2 -> initMoves();
                case 3 -> initEvolution();
                default -> initDex();
            }
        }
        int by = top + PH - 20;
        if (page == 0) {
            Button go = Button.builder(Component.literal(design == null ? "Analyse >" : "Analyse again >"), b -> analyse())
                    .bounds(left + PW - 110, by, 110, 20).build();
            go.active = voxels != null && !waiting;
            addRenderableWidget(go);
        } else {
            Button create = Button.builder(Component.literal("Create!"), b -> create()).bounds(left + PW - 80, by, 80, 20).build();
            create.active = !waiting;
            addRenderableWidget(create);
        }
    }

    private void switchPage(int p) {
        readFields();
        page = p;
        rebuildWidgets();
    }

    // --- page 1: the model -------------------------------------------------------------------------------------------

    private void initModel() {
        if (files.isEmpty()) refreshFiles();
        int y = top + 24, rows = 7;
        for (int i = 0; i < rows && scroll + i < files.size(); i++) {
            Path f = files.get(scroll + i);
            String n = f.getFileName().toString();
            String shown = (f.equals(file) ? "> " : "") + (n.length() > 20 ? n.substring(0, 19) + "…" : n);
            Button b = Button.builder(Component.literal(shown), x -> pick(f)).bounds(left, y + i * 17, 130, 16).build();
            addRenderableWidget(b);
        }
        if (files.isEmpty()) label("No models yet: put .glb .obj", left, y + 4, 0xAAAAAA);
        if (files.isEmpty()) label(".stl .ply files in", left, y + 14, 0xAAAAAA);
        if (files.isEmpty()) label("pokeizer_models", left, y + 24, 0xFFFF80);
        int sy = y + rows * 17 + 2;
        addRenderableWidget(Button.builder(Component.literal("▲"), b -> {
            scroll = Math.max(0, scroll - 3);
            rebuildWidgets();
        }).bounds(left, sy, 30, 16).build());
        addRenderableWidget(Button.builder(Component.literal("▼"), b -> {
            scroll = Math.max(0, Math.min(Math.max(0, files.size() - rows), scroll + 3));
            rebuildWidgets();
        }).bounds(left + 32, sy, 30, 16).build());
        addRenderableWidget(Button.builder(Component.literal("Refresh"), b -> {
            refreshFiles();
            rebuildWidgets();
        }).bounds(left + 64, sy, 66, 16).build());
        addRenderableWidget(Button.builder(Component.literal("Open folder"), b -> Util.getPlatform().openFile(modelsDir().toFile()))
                .bounds(left, sy + 18, 130, 16).build());

        int ox = left + 262, oy = top + 24, ow = 138;
        addRenderableWidget(CycleButton.<String>builder(s -> Component.literal(s.toUpperCase(Locale.ROOT))).withValues(UPS).withInitialValue(up)
                .create(ox, oy, ow, 16, Component.literal("Up axis"), (b, v) -> {
                    up = v;
                    convert();
                }));
        addRenderableWidget(CycleButton.<Integer>builder(t -> Component.literal(t * 90 + "°")).withValues(0, 1, 2, 3).withInitialValue(turns)
                .create(ox, oy + 18, ow, 16, Component.literal("Turn"), (b, v) -> {
                    turns = v;
                    convert();
                }));
        addRenderableWidget(CycleButton.onOffBuilder(mirror).create(ox, oy + 36, ow, 16, Component.literal("Mirror"), (b, v) -> {
            mirror = v;
            convert();
        }));
        addRenderableWidget(CycleButton.<Integer>builder(d -> Component.literal(String.valueOf(d))).withValues(DETAILS).withInitialValue(detail)
                .create(ox, oy + 54, ow, 16, Component.literal("Detail"), (b, v) -> {
                    detail = v;
                    convert();
                }));
        addRenderableWidget(CycleButton.<Integer>builder(d -> Component.literal(String.valueOf(d))).withValues(COLOURS).withInitialValue(colours)
                .create(ox, oy + 72, ow, 16, Component.literal("Colours"), (b, v) -> {
                    colours = v;
                    convert();
                }));
        addRenderableWidget(CycleButton.<String>builder(k -> Component.literal(k.isEmpty() ? "Auto" : cap(k))).withValues(KINDS).withInitialValue(kind)
                .create(ox, oy + 90, ow, 16, Component.literal("Prefab"), (b, v) -> {
                    kind = v;
                    if (design != null) design.kind = v.isEmpty() && rig != null ? rig.kind.name().toLowerCase(Locale.ROOT) : v;
                    rerig();
                }));
        addRenderableWidget(CycleButton.onOffBuilder(bones).create(ox, oy + 108, ow, 16, Component.literal("Show bones"), (b, v) -> {
            bones = v;
            redraw();
        }));
        label("Blender? Export .glb or .obj", ox, oy + 130, 0x9999AA);
        label("(.blend/.fbx can't be read)", ox, oy + 140, 0x9999AA);
    }

    private void refreshFiles() {
        files = new ArrayList<>();
        try (Stream<Path> s = Files.list(modelsDir())) {
            s.filter(Files::isRegularFile).filter(p -> {
                String ext = ModelFile.extension(p.getFileName().toString());
                return ModelFile.READABLE.contains(ext) || ModelFile.EXPORT_FIRST.contains(ext);
            }).sorted().forEach(files::add);
        } catch (Exception e) {
            status("Can't read " + modelsDir() + ": " + e.getMessage(), 0xFF6060);
        }
        if (file == null && lastFile != null && files.contains(lastFile)) pick(lastFile);
    }

    private void pick(Path f) {
        String note = ModelFile.unsupported(f.getFileName().toString());
        if (note != null) {
            status(note, 0xFFC040);
            return;
        }
        file = f;
        lastFile = f;
        up = ModelFile.defaultUp(f.getFileName().toString());
        turns = 0;
        mirror = false;
        mesh = null;
        voxels = null;
        rig = null;
        design = null;
        status("Reading " + f.getFileName() + "...", 0xFFFFFF);
        int gen = ++generation;
        Path dir = modelsDir().toAbsolutePath().normalize();
        CompletableFuture.supplyAsync(() -> {
            try {
                return ModelFile.load(f.getFileName().toString(), Files.readAllBytes(f), rel -> {
                    Path q = f.toAbsolutePath().resolveSibling(rel).normalize();
                    try {
                        return q.startsWith(dir) && Files.isRegularFile(q) ? Files.readAllBytes(q) : null;
                    } catch (Exception e) {
                        return null;
                    }
                });
            } catch (Exception e) {
                throw new RuntimeException(e.getMessage() == null ? e.toString() : e.getMessage(), e);
            }
        }, Util.backgroundExecutor()).whenComplete((m, err) -> minecraft.execute(() -> {
            if (gen != generation) return;
            if (err != null) {
                status("Couldn't read it: " + (err.getCause() != null ? err.getCause().getMessage() : err.getMessage()), 0xFF6060);
                return;
            }
            mesh = m;
            meshPos = Arrays.copyOf(m.pos, m.count * 9);
            convert();
        }));
        rebuildWidgets();
    }

    /** Voxelises (and rigs) the mesh with the current options, in the background. */
    private void convert() {
        if (mesh == null) return;
        int gen = ++generation;
        String u = up;
        int t = turns, det = detail, col = colours;
        boolean mir = mirror;
        Rig.Kind k = Rig.Kind.parse(kind);
        status("Converting...", 0xFFFFFF);
        CompletableFuture.supplyAsync(() -> {
            synchronized (mesh) {
                System.arraycopy(meshPos, 0, mesh.pos, 0, meshPos.length);
                mesh.orient(u, t, mir);
                Voxels v = Voxels.of(mesh, det, col);
                return new Object[]{v, Rig.of(v, "creation", k)};
            }
        }, Util.backgroundExecutor()).whenComplete((r, err) -> minecraft.execute(() -> {
            if (gen != generation) return;
            if (err != null) {
                status("Couldn't convert it: " + (err.getCause() != null ? err.getCause().getMessage() : err.getMessage()), 0xFF6060);
                return;
            }
            voxels = (Voxels) r[0];
            rig = (Rig) r[1];
            summary = rig.summary;
            status(voxels.nx + "x" + voxels.ny + "x" + voxels.nz + " voxels, " + voxels.palette.length + " colours"
                    + (rig.backwards ? ". It may face backwards: try Turn 180°" : ""), rig.backwards ? 0xFFC040 : 0x80FF80);
            redraw();
            rebuildWidgets();
        }));
    }

    private void rerig() {
        if (voxels == null) return;
        rig = Rig.of(voxels, "creation", Rig.Kind.parse(kind));
        summary = rig.summary;
        redraw();
    }

    private void redraw() {
        if (voxels == null || texture == null || texture.getPixels() == null) return;
        int[] img = Preview.render(voxels, bones && rig != null ? rig.owner : null, PREV, PREV, yaw, 15);
        NativeImage n = texture.getPixels();
        for (int y = 0; y < PREV; y++)
            for (int x = 0; x < PREV; x++) {
                int c = img[y * PREV + x];
                // ARGB -> NativeImage's ABGR
                n.setPixelRGBA(x, y, (c & 0xFF00FF00) | (c & 0xFF) << 16 | (c >> 16) & 0xFF);
            }
        texture.upload();
    }

    @Override
    public void tick() {
        super.tick();
        if (page == 0 && voxels != null && ++ticks % 3 == 0) {
            yaw += 9;
            redraw();
        }
    }

    private void analyse() {
        if (voxels == null || file == null) return;
        byte[] data = voxels.encode();
        for (int off = 0; off < data.length; off += Packets.CHUNK) {
            byte[] c = Arrays.copyOfRange(data, off, Math.min(data.length, off + Packets.CHUNK));
            NetworkManager.sendToServer(new Packets.Upload(off, data.length, c));
        }
        NetworkManager.sendToServer(new Packets.Analyse(file.getFileName().toString(), kind, design != null ? design.height : 0));
        waiting = true;
        status("Analysing...", 0xFFFFFF);
        rebuildWidgets();
    }

    // --- builder pages ---------------------------------------------------------------------------------------------

    private EditBox box(int x, int y, int w, String value, int max, String label) {
        EditBox b = new EditBox(font, x, y, w, 16, Component.literal(label));
        b.setMaxLength(max);
        b.setValue(value == null ? "" : value);
        addRenderableWidget(b);
        if (!label.isEmpty()) label(label, x, y - 9, 0xC0C0C0);
        return b;
    }

    private List<String> typeNames() {
        List<String> out = new ArrayList<>();
        try {
            for (ElementalType t : ElementalTypes.all()) out.add(t.getShowdownId());
        } catch (Throwable e) {
            out.addAll(Designer.TYPES);
        }
        if (out.isEmpty()) out.addAll(Designer.TYPES);
        return out;
    }

    private void initBasics() {
        Design d = design;
        int x = left, y = top + 34;
        name = box(x, y, 120, d.name, 32, "Name");
        heightBox = box(x + 126, y, 44, fmt(d.height), 6, "Size (blocks)");
        addRenderableWidget(CycleButton.onOffBuilder(d.legendary).create(x + 220, y, 110, 16, Component.literal("Legendary"), (b, v) -> d.legendary = v));
        y += 28;
        List<String> types = typeNames();
        List<String> second = new ArrayList<>();
        second.add("");
        second.addAll(types);
        String t1 = d.types.isEmpty() ? types.get(0) : d.types.get(0), t2 = d.types.size() > 1 ? d.types.get(1) : "";
        if (!types.contains(t1)) types.add(t1);
        addRenderableWidget(CycleButton.<String>builder(t -> Component.literal(cap(t))).withValues(types).withInitialValue(t1)
                .create(x, y, 120, 16, Component.literal("Type"), (b, v) -> setType(0, v)));
        addRenderableWidget(CycleButton.<String>builder(t -> Component.literal(t.isEmpty() ? "None" : cap(t))).withValues(second)
                .withInitialValue(second.contains(t2) ? t2 : "").create(x + 126, y, 120, 16, Component.literal("Type 2"), (b, v) -> setType(1, v)));
        float g = GENDERS.contains(d.maleRatio) ? d.maleRatio : 0.5f;
        addRenderableWidget(CycleButton.<Float>builder(r -> Component.literal(r < 0 ? "Genderless" : "♂ " + (int) (r * 1000) / 10.0 + "%"))
                .withValues(GENDERS).withInitialValue(g).create(x + 252, y, 148, 16, Component.literal("Gender"), (b, v) -> d.maleRatio = v));
        y += 30;
        String[] sn = {"HP", "Atk", "Def", "SpA", "SpD", "Spe"};
        for (int i = 0; i < 6; i++) stats[i] = box(x + i * 44, y, 40, String.valueOf(d.stats[i]), 3, sn[i]);
        label("Total", x + 268, y - 9, 0xC0C0C0);
        y += 28;
        ab1 = box(x, y, 120, d.abilities.isEmpty() ? "" : d.abilities.get(0), 32, "Ability");
        ab2 = box(x + 126, y, 120, d.abilities.size() > 1 ? d.abilities.get(1) : "", 32, "Ability 2");
        hidden = box(x + 252, y, 148, d.hidden, 32, "Hidden ability");
        y += 28;
        catchRate = box(x, y, 44, String.valueOf(d.catchRate), 3, "Catch rate");
        addRenderableWidget(CycleButton.<String>builder(s -> Component.literal(s.replace('_', ' '))).withValues(Designer.GROWTH)
                .withInitialValue(Designer.GROWTH.contains(d.growth) ? d.growth : "medium_fast")
                .create(x + 50, y, 150, 16, Component.literal("Growth"), (b, v) -> d.growth = v));
        eggGroups = box(x + 206, y, 194, String.join(", ", d.eggGroups), 64, "Egg groups");
        y += 22;
        addRenderableWidget(Button.builder(Component.literal("Suggest again"), b -> {
            design = null;
            page = 0;
            analyse();
        }).bounds(x, y, 100, 16).build());
        addRenderableWidget(Button.builder(Component.literal("New name"), b -> {
            readFields();
            design.name = Designer.invent(rig == null ? Rig.Kind.BIPED : rig.kind, design.types, (int) System.nanoTime());
            rebuildWidgets();
        }).bounds(x + 104, y, 80, 16).build());
    }

    private void setType(int i, String v) {
        readFields();
        List<String> t = new ArrayList<>(design.types);
        while (t.size() < 2) t.add("");
        t.set(i, v);
        t.removeIf(String::isEmpty);
        if (t.size() == 2 && t.get(0).equals(t.get(1))) t.remove(1);
        if (t.isEmpty()) t.add("normal");
        design.types = t;
    }

    private void initMoves() {
        Design d = design;
        int x = left, y = top + 34;
        label("Level-up moves (level:move, one per line or comma separated)", x, y - 9, 0xC0C0C0);
        levelMoves = new MultiLineEditBox(font, x, y, PW, 70, Component.literal("1:tackle"), Component.literal("Level-up moves"));
        levelMoves.setCharacterLimit(4000);
        levelMoves.setValue(String.join(", ", d.levelMoves));
        addRenderableWidget(levelMoves);
        y += 84;
        label("TM moves", x, y - 9, 0xC0C0C0);
        tmMoves = new MultiLineEditBox(font, x, y, PW, 56, Component.literal("protect"), Component.literal("TM moves"));
        tmMoves.setCharacterLimit(4000);
        tmMoves.setValue(String.join(", ", d.tmMoves));
        addRenderableWidget(tmMoves);
        y += 70;
        eggMoves = box(x, y, PW, String.join(", ", d.eggMoves), 1000, "Egg moves");
    }

    private void initEvolution() {
        Design d = design;
        int x = left, y = top + 34;
        Design.Evo e = d.evolution != null ? d.evolution : new Design.Evo(), p = d.preEvolution != null ? d.preEvolution : new Design.Evo();
        evoSpecies = box(x, y, 130, d.evolution == null ? "" : e.species, 64, "Evolves into (species)");
        addRenderableWidget(methodButton(x + 136, y, e.method, v -> evoMethod = v));
        evoMethod = e.method;
        evoLevel = box(x + 240, y, 36, String.valueOf(e.level), 3, "Level");
        evoItem = box(x + 282, y, 118, e.item, 64, "Item (method item)");
        y += 30;
        preSpecies = box(x, y, 130, d.preEvolution == null ? "" : p.species, 64, "Evolves from (species)");
        addRenderableWidget(methodButton(x + 136, y, p.method, v -> preMethod = v));
        preMethod = p.method;
        preLevel = box(x + 240, y, 36, String.valueOf(p.level), 3, "Level");
        preItem = box(x + 282, y, 118, p.item, 64, "Item");
        y += 24;
        label("Species: e.g. pikachu, cobblemon:eevee or pokeizer:<another creation>", x, y, 0x9999AA);
        y += 22;
        Design.Spawn s = d.spawn;
        addRenderableWidget(CycleButton.onOffBuilder(s.enabled).create(x, y, 96, 16, Component.literal("Spawns"), (b, v) -> s.enabled = v));
        addRenderableWidget(CycleButton.<String>builder(Component::literal).withValues(Designer.BUCKETS)
                .withInitialValue(Designer.BUCKETS.contains(s.bucket) ? s.bucket : "common")
                .create(x + 100, y, 130, 16, Component.literal("Rarity"), (b, v) -> s.bucket = v));
        addRenderableWidget(CycleButton.<String>builder(Component::literal).withValues("any", "day", "night")
                .withInitialValue(s.time).create(x + 234, y, 90, 16, Component.literal("Time"), (b, v) -> s.time = v));
        spawnLevels = box(x + 330, y, 70, s.levels, 7, "Levels");
        y += 30;
        biomes = box(x, y, PW, String.join(", ", s.biomes), 1000, "Biomes (#cobblemon:is_forest, minecraft:plains...)");
    }

    private String evoMethod = "level", preMethod = "level";

    private CycleButton<String> methodButton(int x, int y, String value, java.util.function.Consumer<String> set) {
        return CycleButton.<String>builder(Component::literal).withValues("level", "item", "friendship")
                .withInitialValue(List.of("level", "item", "friendship").contains(value) ? value : "level")
                .create(x, y, 100, 16, Component.literal("By"), (b, v) -> set.accept(v));
    }

    private void initDex() {
        Design d = design;
        int x = left, y = top + 34;
        label("Pokédex entry", x, y - 9, 0xC0C0C0);
        entry = new MultiLineEditBox(font, x, y, PW, 70, Component.literal("..."), Component.literal("Pokédex entry"));
        entry.setCharacterLimit(400);
        entry.setValue(d.entry);
        addRenderableWidget(entry);
    }

    /** Copies the current page's fields into the design. */
    private void readFields() {
        Design d = design;
        if (d == null) return;
        if (page == 1 && name != null) {
            d.name = name.getValue().trim();
            d.height = parseF(heightBox.getValue(), d.height);
            for (int i = 0; i < 6; i++) d.stats[i] = parseI(stats[i].getValue(), d.stats[i]);
            d.abilities = new ArrayList<>();
            for (EditBox b : new EditBox[]{ab1, ab2}) if (!b.getValue().isBlank()) d.abilities.add(id(b.getValue()));
            d.hidden = id(hidden.getValue());
            d.catchRate = parseI(catchRate.getValue(), d.catchRate);
            d.eggGroups = split(eggGroups.getValue()).stream().map(g -> g.toLowerCase(Locale.ROOT).replace(' ', '_')).toList();
        } else if (page == 2 && levelMoves != null) {
            d.levelMoves = new ArrayList<>();
            for (String m : split(levelMoves.getValue())) {
                int c = m.indexOf(':');
                d.levelMoves.add(c > 0 ? m.substring(0, c).trim() + ":" + id(m.substring(c + 1)) : "1:" + id(m));
            }
            d.tmMoves = split(tmMoves.getValue()).stream().map(PokeizerScreen::id).toList();
            d.eggMoves = split(eggMoves.getValue()).stream().map(PokeizerScreen::id).toList();
        } else if (page == 3 && evoSpecies != null) {
            d.evolution = evo(evoSpecies, evoMethod, evoLevel, evoItem);
            d.preEvolution = evo(preSpecies, preMethod, preLevel, preItem);
            d.spawn.levels = spawnLevels.getValue().trim();
            d.spawn.biomes = split(biomes.getValue());
        } else if (page == 4 && entry != null) {
            d.entry = entry.getValue().trim();
        }
    }

    private static Design.Evo evo(EditBox species, String method, EditBox level, EditBox item) {
        String s = species.getValue().trim().toLowerCase(Locale.ROOT).replace(" ", "");
        if (s.isEmpty()) return null;
        Design.Evo e = new Design.Evo();
        e.species = s.contains(":") ? s : "cobblemon:" + s;
        e.method = method;
        e.level = parseI(level.getValue(), 20);
        String it = item.getValue().trim().toLowerCase(Locale.ROOT);
        e.item = it.isEmpty() || it.contains(":") ? it : "cobblemon:" + it;
        return e;
    }

    private void create() {
        readFields();
        if (design == null) return;
        if (!kind.isEmpty()) design.kind = kind;
        NetworkManager.sendToServer(new Packets.Create(ModelBuilder.GSON.toJson(design)));
        waiting = true;
        status("Building " + design.name + "...", 0xFFFFFF);
        rebuildWidgets();
    }

    void onReply(int code, String text) {
        waiting = false;
        switch (code) {
            case Packets.Reply.DESIGN -> {
                JsonObject o = JsonParser.parseString(text).getAsJsonObject();
                design = ModelBuilder.GSON.fromJson(o.get("design"), Design.class);
                summary = o.get("summary").getAsString();
                status("Suggestions ready: change anything, then Create!", 0x80FF80);
                page = 1;
            }
            case Packets.Reply.CREATED -> status(text, 0x80FF80);
            default -> status(text, code == Packets.Reply.ERROR ? 0xFF6060 : 0xFFFFFF);
        }
        rebuildWidgets();
    }

    // --- for SelfTest ----------------------------------------------------------------------------------------------

    void testPick(String name) {
        refreshFiles();
        for (Path f : files) if (f.getFileName().toString().equals(name)) pick(f);
    }

    void testBones() {
        bones = true;
        redraw();
        rebuildWidgets();
    }

    void testAnalyse() {
        analyse();
    }

    int testPage() {
        return page;
    }

    void testPage(int p) {
        switchPage(p);
    }

    void testCreate() {
        create();
    }

    // --- drawing ---------------------------------------------------------------------------------------------------

    @Override
    public void render(GuiGraphics g, int mx, int my, float pt) {
        super.render(g, mx, my, pt);
        for (Object[] l : labels) g.drawString(font, (String) l[0], (int) l[1], (int) l[2], (int) l[3]);
        if (page == 0) {
            int px = left + 136, py = top + 24;
            g.fill(px - 1, py - 1, px + PREV + 1, py + PREV + 1, 0xFF505060);
            g.fill(px, py, px + PREV, py + PREV, 0xFF202028);
            if (voxels != null) g.blit(PREVIEW, px, py, 0f, 0f, PREV, PREV, PREV, PREV);
            if (!summary.isEmpty()) drawWrapped(g, summary, left + 136, py + PREV + 4, PREV + 2, 0xDDDDDD, 4);
        } else if (design != null) {
            int t = 0;
            for (int s : design.stats) t += s;
            if (page == 1 && stats[0] != null) {
                int live = 0;
                for (EditBox b : stats) live += parseI(b.getValue(), 0);
                g.drawString(font, String.valueOf(live), left + 270, top + 34 + 28 + 30 + 4, 0xFFFFFF);
            }
            String head = design.name + "  ·  " + String.join("/", design.types) + "  ·  " + cap(design.kind.isEmpty() ? "auto" : design.kind)
                    + "  ·  BST " + t;
            g.drawString(font, head, left, top + PH - 40, 0xFFE080);
        }
        drawWrapped(g, status, left, top + PH - 28 + (page == 0 ? 0 : 0), PW - 120, statusColour, 3);
    }

    private void drawWrapped(GuiGraphics g, String text, int x, int y, int w, int colour, int maxLines) {
        int n = 0;
        for (String part : text.split("\n")) {
            for (var line : font.split(Component.literal(part), w)) {
                if (n++ >= maxLines) return;
                g.drawString(font, line, x, y, colour);
                y += 10;
            }
        }
    }

    private void label(String text, int x, int y, int colour) {
        labels.add(new Object[]{text, x, y, colour});
    }

    private void status(String s, int colour) {
        status = s;
        statusColour = colour;
    }

    @Override
    public void removed() {
        super.removed();
        if (texture != null) {
            Minecraft.getInstance().getTextureManager().release(PREVIEW);
            texture = null;
        }
    }

    private static String cap(String s) {
        return s.isEmpty() ? s : Character.toUpperCase(s.charAt(0)) + s.substring(1);
    }

    private static String fmt(float f) {
        return f == Math.rint(f) ? String.valueOf((int) f) : String.valueOf(f);
    }

    private static int parseI(String s, int def) {
        try {
            return Integer.parseInt(s.trim());
        } catch (Exception e) {
            return def;
        }
    }

    private static float parseF(String s, float def) {
        try {
            return Float.parseFloat(s.trim());
        } catch (Exception e) {
            return def;
        }
    }

    /** "Thunder Bolt" -> "thunderbolt" (Showdown ids). */
    private static String id(String s) {
        return s.toLowerCase(Locale.ROOT).replaceAll("[^a-z0-9:]", "");
    }

    private static List<String> split(String s) {
        List<String> out = new ArrayList<>();
        for (String p : s.split("[,\\n]")) if (!p.isBlank()) out.add(p.trim());
        return out;
    }
}
