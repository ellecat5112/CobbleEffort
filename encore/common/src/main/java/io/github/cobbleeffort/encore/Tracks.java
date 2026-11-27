package io.github.cobbleeffort.encore;

import com.google.gson.Gson;
import com.google.gson.GsonBuilder;
import com.google.gson.JsonObject;
import com.google.gson.JsonParser;
import dev.architectury.event.events.common.LifecycleEvent;
import net.minecraft.server.MinecraftServer;
import net.minecraft.world.level.storage.LevelResource;
import org.jetbrains.annotations.Nullable;

import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.LinkedHashMap;
import java.util.Map;

/**
 * The world's song store: <world>/cobbleeffort_encore/tracks/<sha1>.<mp3|ogg> plus tracks.json (title, artist,
 * length, format, size, who added it). Files are named by their SHA-1, so the same song burned twice is kept once,
 * and a client's download cache can trust the name. Server operators can drop files into
 * <world>/cobbleeffort_encore/import/ and burn them with /encore import.
 */
public final class Tracks {
    private static final Gson GSON = new GsonBuilder().setPrettyPrinting().create();
    private static Path root;
    private static final Map<String, BurnedDiscItem.Track> INDEX = new LinkedHashMap<>();

    private Tracks() {
    }

    static void init() {
        LifecycleEvent.SERVER_STARTED.register(Tracks::load);
        LifecycleEvent.SERVER_STOPPED.register(server -> {
            INDEX.clear();
            root = null;
        });
    }

    public static Path dir() {
        return root;
    }

    public static Path importDir() {
        return root.resolve("import");
    }

    private static void load(MinecraftServer server) {
        root = server.getWorldPath(LevelResource.ROOT).toAbsolutePath().normalize().resolve("cobbleeffort_encore");
        INDEX.clear();
        try {
            Files.createDirectories(root.resolve("tracks"));
            Files.createDirectories(importDir());
            Path idx = root.resolve("tracks.json");
            if (Files.exists(idx)) {
                JsonObject o = JsonParser.parseString(Files.readString(idx, StandardCharsets.UTF_8)).getAsJsonObject();
                for (String id : o.keySet()) {
                    JsonObject t = o.getAsJsonObject(id);
                    BurnedDiscItem.Track track = new BurnedDiscItem.Track(id, t.get("format").getAsString(), t.get("size").getAsInt(),
                            t.get("seconds").getAsInt(), t.get("title").getAsString(), t.get("artist").getAsString());
                    if (Files.exists(file(track))) INDEX.put(id, track);
                }
            }
            Encore.LOG.info("Encore: {} burned songs in this world", INDEX.size());
        } catch (Exception e) {
            Encore.LOG.error("Could not read the Encore song store", e);
        }
    }

    public static Path file(BurnedDiscItem.Track t) {
        return root.resolve("tracks").resolve(t.id() + "." + t.format());
    }

    @Nullable
    public static BurnedDiscItem.Track get(String id) {
        return INDEX.get(id);
    }

    public static Map<String, BurnedDiscItem.Track> all() {
        return INDEX;
    }

    /** Stores a song (or reuses the copy already there) and returns its track. */
    public static BurnedDiscItem.Track add(byte[] data, String format, String title, String artist, String by) throws IOException {
        String id = AudioInfo.sha1(data);
        BurnedDiscItem.Track have = INDEX.get(id);
        int seconds = have != null ? have.seconds() : AudioInfo.seconds(data, format);
        BurnedDiscItem.Track t = new BurnedDiscItem.Track(id, format, data.length, Math.max(1, seconds),
                AudioInfo.clean(title, 64), AudioInfo.clean(artist, 64));
        if (have == null) {
            Files.write(file(t), data);
        }
        INDEX.put(id, t);
        save(by);
        return t;
    }

    public static boolean remove(String id) throws IOException {
        BurnedDiscItem.Track t = INDEX.remove(id);
        if (t == null) return false;
        Files.deleteIfExists(file(t));
        save(null);
        return true;
    }

    private static void save(@Nullable String by) throws IOException {
        JsonObject o = new JsonObject();
        for (BurnedDiscItem.Track t : INDEX.values()) {
            JsonObject j = new JsonObject();
            j.addProperty("title", t.title());
            j.addProperty("artist", t.artist());
            j.addProperty("seconds", t.seconds());
            j.addProperty("format", t.format());
            j.addProperty("size", t.size());
            o.add(t.id(), j);
        }
        Files.writeString(root.resolve("tracks.json"), GSON.toJson(o), StandardCharsets.UTF_8);
        if (by != null) Encore.LOG.info("Encore: {} burned a song ({} songs stored)", by, INDEX.size());
    }
}
