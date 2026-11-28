package io.github.cobbleeffort.pokeizer;

import com.google.gson.JsonArray;
import com.google.gson.JsonObject;
import com.google.gson.JsonParser;
import dev.architectury.event.events.common.LifecycleEvent;
import io.github.cobbleeffort.pokeizer.pipeline.Design;
import io.github.cobbleeffort.pokeizer.pipeline.ModelBuilder;
import io.github.cobbleeffort.pokeizer.pipeline.SpeciesWriter;
import net.minecraft.server.MinecraftServer;
import net.minecraft.world.level.storage.LevelResource;
import org.jetbrains.annotations.Nullable;

import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.security.MessageDigest;
import java.util.ArrayList;
import java.util.Comparator;
import java.util.HexFormat;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.TreeMap;
import java.util.stream.Stream;

/**
 * The world's creations: <world>/pokeizer/ holds creations.json (id, name, dex number, creator), designs/, voxels/
 * (to rebuild), import/ (model files for /pokeizer import) and pack/ (the resource pack every player downloads:
 * models, animations, posers, resolvers, textures, lang). The species data goes into the data pack
 * <world>/datapacks/pokeizer/, which Minecraft enables by itself at the next start.
 */
public final class Store {
    public static final int FIRST_DEX = 7001;
    private static Path root, datapack;
    private static final Map<String, Entry> ENTRIES = new LinkedHashMap<>();
    private static Map<String, String> manifest;

    public record Entry(String id, String name, int dex, String by, long at) {
    }

    private Store() {
    }

    static void init() {
        LifecycleEvent.SERVER_BEFORE_START.register(Store::load);
        LifecycleEvent.SERVER_STOPPED.register(s -> {
            ENTRIES.clear();
            root = null;
            manifest = null;
        });
    }

    public static Path root() {
        return root;
    }

    public static Path pack() {
        return root.resolve("pack");
    }

    public static Path importDir() {
        return root.resolve("import");
    }

    private static void load(MinecraftServer server) {
        root = server.getWorldPath(LevelResource.ROOT).toAbsolutePath().normalize().resolve("pokeizer");
        datapack = server.getWorldPath(LevelResource.DATAPACK_DIR).toAbsolutePath().normalize().resolve("pokeizer");
        ENTRIES.clear();
        try {
            Files.createDirectories(importDir());
            Files.createDirectories(pack());
            writeIfChanged(pack().resolve("pack.mcmeta"), packMeta(34, "Pokeizer creations of this world"));
            Files.createDirectories(datapack);
            writeIfChanged(datapack.resolve("pack.mcmeta"), packMeta(48, "Pokeizer creations: species, spawns, evolutions"));
            Path idx = root.resolve("creations.json");
            if (Files.exists(idx)) {
                JsonArray a = JsonParser.parseString(Files.readString(idx, StandardCharsets.UTF_8)).getAsJsonArray();
                for (var e : a) {
                    JsonObject o = e.getAsJsonObject();
                    Entry en = new Entry(o.get("id").getAsString(), o.get("name").getAsString(), o.get("dex").getAsInt(),
                            o.get("by").getAsString(), o.get("at").getAsLong());
                    ENTRIES.put(en.id(), en);
                }
            }
            rebuildShared();
            Pokeizer.LOG.info("Pokeizer: {} creations in this world", ENTRIES.size());
        } catch (Exception e) {
            Pokeizer.LOG.error("Could not read the Pokeizer store", e);
        }
    }

    private static byte[] packMeta(int format, String description) {
        JsonObject o = new JsonObject(), p = new JsonObject();
        p.addProperty("pack_format", format);
        p.addProperty("description", description);
        o.add("pack", p);
        return ModelBuilder.GSON.toJson(o).getBytes(StandardCharsets.UTF_8);
    }

    public static Map<String, Entry> all() {
        return ENTRIES;
    }

    @Nullable
    public static Entry get(String id) {
        return ENTRIES.get(id);
    }

    public static int count(String by) {
        int n = 0;
        for (Entry e : ENTRIES.values()) if (e.by().equals(by)) n++;
        return n;
    }

    public static int nextDex() {
        int d = FIRST_DEX - 1;
        for (Entry e : ENTRIES.values()) d = Math.max(d, e.dex());
        return d + 1;
    }

    @Nullable
    public static Design design(String id) {
        try {
            Path f = root.resolve("designs").resolve(id + ".json");
            return Files.exists(f) ? ModelBuilder.GSON.fromJson(Files.readString(f, StandardCharsets.UTF_8), Design.class) : null;
        } catch (Exception e) {
            return null;
        }
    }

    /** Saves a finished creation: its assets (into pack/), its data (into the data pack), design and voxels. */
    public static synchronized void save(Design d, int dex, String by, byte[] voxels, Map<String, byte[]> assets, Map<String, byte[]> data) throws IOException {
        for (var e : assets.entrySet()) write(pack().resolve(e.getKey()), e.getValue());
        for (var e : data.entrySet()) write(datapack.resolve(e.getKey()), e.getValue());
        write(root.resolve("designs").resolve(d.id + ".json"), ModelBuilder.GSON.toJson(d).getBytes(StandardCharsets.UTF_8));
        write(root.resolve("voxels").resolve(d.id + ".pkzv"), voxels);
        ENTRIES.put(d.id, new Entry(d.id, d.name, dex, by, System.currentTimeMillis()));
        saveIndex();
        rebuildShared();
    }

    /** Removes a creation (its species stays until the next restart). */
    public static synchronized boolean delete(String id) throws IOException {
        if (ENTRIES.remove(id) == null) return false;
        String ns = ModelBuilder.NS;
        for (String dir : new String[]{"models", "animations", "posers", "resolvers"})
            deleteTree(pack().resolve("assets/" + ns + "/bedrock/pokemon/" + dir + "/" + id));
        deleteTree(pack().resolve("assets/" + ns + "/textures/pokemon/" + id));
        Files.deleteIfExists(datapack.resolve("data/" + ns + "/species/custom/" + id + ".json"));
        Files.deleteIfExists(datapack.resolve("data/" + ns + "/species_additions/" + id + "_from.json"));
        Files.deleteIfExists(datapack.resolve("data/" + ns + "/spawn_pool_world/" + id + ".json"));
        Files.deleteIfExists(datapack.resolve("data/" + ns + "/dex_entries/pokemon/" + id + ".json"));
        Files.deleteIfExists(root.resolve("designs").resolve(id + ".json"));
        Files.deleteIfExists(root.resolve("voxels").resolve(id + ".pkzv"));
        saveIndex();
        rebuildShared();
        return true;
    }

    private static void saveIndex() throws IOException {
        JsonArray a = new JsonArray();
        for (Entry e : ENTRIES.values()) {
            JsonObject o = new JsonObject();
            o.addProperty("id", e.id());
            o.addProperty("name", e.name());
            o.addProperty("dex", e.dex());
            o.addProperty("by", e.by());
            o.addProperty("at", e.at());
            a.add(o);
        }
        write(root.resolve("creations.json"), ModelBuilder.GSON.toJson(a).getBytes(StandardCharsets.UTF_8));
    }

    /** The files every creation shares: the lang file, the Pokeizer Pokédex and its place in the national one. */
    private static void rebuildShared() throws IOException {
        String ns = ModelBuilder.NS;
        JsonObject lang = new JsonObject();
        lang.addProperty("block." + Pokeizer.MOD_ID + ".pokeizer", "Pokeizer");
        JsonArray dexEntries = new JsonArray();
        List<Entry> sorted = new ArrayList<>(ENTRIES.values());
        sorted.sort(Comparator.comparingInt(Entry::dex));
        for (Entry e : sorted) {
            Design d = design(e.id());
            if (d == null) continue;
            for (var l : SpeciesWriter.lang(d).entrySet()) lang.addProperty(l.getKey(), l.getValue());
            dexEntries.add(ns + ":" + e.id());
        }
        write(pack().resolve("assets/" + ns + "/lang/en_us.json"), ModelBuilder.GSON.toJson(lang).getBytes(StandardCharsets.UTF_8));
        Path dexes = datapack.resolve("data/" + ns + "/dexes/pokeizer.json"), add = datapack.resolve("data/" + ns + "/dex_additions/national.json");
        if (dexEntries.isEmpty()) {
            Files.deleteIfExists(dexes);
            Files.deleteIfExists(add);
        } else {
            JsonObject dex = new JsonObject();
            dex.addProperty("type", "cobblemon:simple_pokedex_def");
            dex.addProperty("id", ns + ":pokeizer");
            dex.addProperty("sortOrder", 40);
            dex.add("entries", dexEntries);
            writeIfChanged(dexes, ModelBuilder.GSON.toJson(dex).getBytes(StandardCharsets.UTF_8));
            JsonObject na = new JsonObject();
            na.addProperty("dexId", "cobblemon:national");
            JsonArray en = new JsonArray();
            en.add(ns + ":pokeizer");
            na.add("entries", en);
            writeIfChanged(add, ModelBuilder.GSON.toJson(na).getBytes(StandardCharsets.UTF_8));
        }
        manifest = null;
    }

    /** path -> "sha1 size" of every file in pack/. */
    public static synchronized Map<String, String> manifest() {
        if (manifest != null) return manifest;
        Map<String, String> m = new TreeMap<>();
        try (Stream<Path> s = Files.walk(pack())) {
            for (Path p : (Iterable<Path>) s.filter(Files::isRegularFile)::iterator) {
                byte[] b = Files.readAllBytes(p);
                m.put(pack().relativize(p).toString().replace('\\', '/'), sha1(b) + " " + b.length);
            }
        } catch (IOException e) {
            Pokeizer.LOG.warn("Could not list the Pokeizer pack", e);
        }
        manifest = m;
        return m;
    }

    public static String sha1(byte[] b) {
        try {
            return HexFormat.of().formatHex(MessageDigest.getInstance("SHA-1").digest(b));
        } catch (Exception e) {
            throw new IllegalStateException(e);
        }
    }

    private static void write(Path p, byte[] b) throws IOException {
        Files.createDirectories(p.getParent());
        Files.write(p, b);
    }

    private static void writeIfChanged(Path p, byte[] b) throws IOException {
        if (Files.exists(p) && java.util.Arrays.equals(Files.readAllBytes(p), b)) return;
        write(p, b);
    }

    private static void deleteTree(Path p) throws IOException {
        if (!Files.exists(p)) return;
        try (Stream<Path> s = Files.walk(p)) {
            for (Path q : s.sorted(Comparator.reverseOrder()).toList()) Files.deleteIfExists(q);
        }
    }
}
