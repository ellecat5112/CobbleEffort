package io.github.cobbleeffort.pokeizer.client;

import com.google.gson.JsonObject;
import com.google.gson.JsonParser;
import dev.architectury.networking.NetworkManager;
import dev.architectury.platform.Platform;
import io.github.cobbleeffort.pokeizer.Packets;
import io.github.cobbleeffort.pokeizer.Pokeizer;
import io.github.cobbleeffort.pokeizer.Store;
import net.minecraft.client.Minecraft;
import net.minecraft.network.chat.Component;
import net.minecraft.server.packs.PackLocationInfo;
import net.minecraft.server.packs.PackSelectionConfig;
import net.minecraft.server.packs.PackType;
import net.minecraft.server.packs.PathPackResources;
import net.minecraft.server.packs.repository.Pack;
import net.minecraft.server.packs.repository.PackSource;
import net.minecraft.server.packs.repository.RepositorySource;

import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Comparator;
import java.util.HashMap;
import java.util.HashSet;
import java.util.Map;
import java.util.Optional;
import java.util.Set;
import java.util.stream.Stream;

/**
 * The creations' resource pack on this computer: <game dir>/pokeizer/pack, an always-on pack (added to the
 * client's pack repository by PackRepositoryMixin). It mirrors the server's: files the manifest lists with another
 * SHA-1 are downloaded, files it doesn't list are removed, then resources reload once.
 */
public final class ClientPack {
    private static final Map<String, Download> PENDING = new HashMap<>();
    private static boolean changed;

    private record Download(String sha1, byte[] data) {
    }

    private ClientPack() {
    }

    public static Path dir() {
        return Platform.getGameFolder().resolve("pokeizer").resolve("pack");
    }

    /** The pack source (registered by the mixin when the client's pack repository is made). */
    public static RepositorySource source() {
        return consumer -> {
            try {
                Path d = dir();
                Files.createDirectories(d);
                Path meta = d.resolve("pack.mcmeta");
                if (!Files.exists(meta)) Files.writeString(meta,
                        "{\"pack\": {\"pack_format\": 34, \"description\": \"Pokeizer creations\"}}", StandardCharsets.UTF_8);
                Pack p = Pack.readMetaAndCreate(new PackLocationInfo("pokeizer_creations", Component.literal("Pokeizer creations"),
                                PackSource.BUILT_IN, Optional.empty()), new PathPackResources.PathResourcesSupplier(d),
                        PackType.CLIENT_RESOURCES, new PackSelectionConfig(true, Pack.Position.TOP, false));
                if (p != null) consumer.accept(p);
            } catch (Exception e) {
                Pokeizer.LOG.warn("Pokeizer: could not add the creations pack", e);
            }
        };
    }

    static void onManifest(String json) {
        try {
            JsonObject m = JsonParser.parseString(json).getAsJsonObject();
            Path d = dir();
            Files.createDirectories(d);
            Set<String> keep = new HashSet<>(m.keySet());
            PENDING.clear();
            for (String path : m.keySet()) {
                String sha = m.get(path).getAsString().split(" ")[0];
                Path f = d.resolve(path).normalize();
                if (!f.startsWith(d)) continue;
                if (Files.exists(f) && Store.sha1(Files.readAllBytes(f)).equals(sha)) continue;
                PENDING.put(path, new Download(sha, null));
                NetworkManager.sendToServer(new Packets.RequestFile(path));
            }
            // files of creations this world doesn't have (deleted, or another world's)
            Path assets = d.resolve("assets");
            if (Files.exists(assets)) {
                try (Stream<Path> s = Files.walk(assets)) {
                    for (Path f : s.filter(Files::isRegularFile).toList()) {
                        String rel = d.relativize(f).toString().replace('\\', '/');
                        if (!keep.contains(rel)) {
                            Files.deleteIfExists(f);
                            changed = true;
                        }
                    }
                }
                try (Stream<Path> s = Files.walk(assets)) {        // empty folders left behind
                    for (Path f : s.sorted(Comparator.reverseOrder()).toList())
                        if (Files.isDirectory(f) && !f.equals(assets)) try (Stream<Path> in = Files.list(f)) {
                            if (in.findAny().isEmpty()) Files.delete(f);
                        }
                }
            }
            finishIfDone();
        } catch (Exception e) {
            Pokeizer.LOG.warn("Pokeizer: bad manifest", e);
        }
    }

    static void onData(Packets.FileData p) {
        Download dl = PENDING.get(p.path());
        if (dl == null) return;
        byte[] buf = dl.data() == null ? new byte[p.total()] : dl.data();
        if (p.offset() + p.data().length > buf.length) return;
        System.arraycopy(p.data(), 0, buf, p.offset(), p.data().length);
        dl = new Download(dl.sha1(), buf);
        PENDING.put(p.path(), dl);
        if (p.offset() + p.data().length < p.total()) return;
        try {
            if (!Store.sha1(buf).equals(dl.sha1())) throw new IOException("checksum mismatch");
            Path f = dir().resolve(p.path()).normalize();
            if (!f.startsWith(dir())) throw new IOException("bad path");
            Files.createDirectories(f.getParent());
            Files.write(f, buf);
            changed = true;
        } catch (Exception e) {
            Pokeizer.LOG.warn("Pokeizer: could not save {}", p.path(), e);
        }
        PENDING.remove(p.path());
        finishIfDone();
    }

    private static void finishIfDone() {
        if (!PENDING.isEmpty() || !changed) return;
        changed = false;
        Minecraft mc = Minecraft.getInstance();
        Pokeizer.LOG.info("Pokeizer: creations updated, reloading resources");
        mc.execute(mc::reloadResourcePacks);
    }

    static void reset() {
        PENDING.clear();
    }
}
