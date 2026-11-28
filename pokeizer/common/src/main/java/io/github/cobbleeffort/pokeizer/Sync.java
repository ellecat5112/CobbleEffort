package io.github.cobbleeffort.pokeizer;

import com.google.gson.JsonObject;
import dev.architectury.event.events.common.PlayerEvent;
import dev.architectury.event.events.common.TickEvent;
import dev.architectury.networking.NetworkManager;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.entity.player.Player;

import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayDeque;
import java.util.HashMap;
import java.util.Iterator;
import java.util.Map;
import java.util.UUID;

/**
 * Creations' assets reach every player: on joining (and after each new creation) the server sends the manifest of
 * its creations' resource pack; the client asks for the files it lacks, which are sent in chunks a few per tick.
 */
public final class Sync {
    private static final Map<UUID, ArrayDeque<Send>> QUEUE = new HashMap<>();

    private static final class Send {
        final String path;
        final byte[] data;
        int offset;

        Send(String path, byte[] data) {
            this.path = path;
            this.data = data;
        }
    }

    private Sync() {
    }

    static void init() {
        PlayerEvent.PLAYER_JOIN.register(Sync::sendManifest);
        PlayerEvent.PLAYER_QUIT.register(p -> QUEUE.remove(p.getUUID()));
        TickEvent.SERVER_POST.register(Sync::pump);
    }

    static void sendManifest(ServerPlayer p) {
        if (Store.root() == null) return;
        JsonObject o = new JsonObject();
        for (var e : Store.manifest().entrySet()) o.addProperty(e.getKey(), e.getValue());
        NetworkManager.sendToPlayer(p, new Packets.Manifest(o.toString()));
    }

    public static void broadcast(MinecraftServer server) {
        for (ServerPlayer p : server.getPlayerList().getPlayers()) sendManifest(p);
    }

    static void request(Player player, String path) {
        if (!(player instanceof ServerPlayer) || Store.root() == null || !Store.manifest().containsKey(path)) return;
        Path f = Store.pack().resolve(path).normalize();
        if (!f.startsWith(Store.pack())) return;
        try {
            ArrayDeque<Send> q = QUEUE.computeIfAbsent(player.getUUID(), k -> new ArrayDeque<>());
            for (Send s : q) if (s.path.equals(path)) return;
            q.add(new Send(path, Files.readAllBytes(f)));
        } catch (IOException e) {
            Pokeizer.LOG.warn("Could not send {}", path, e);
        }
    }

    private static void pump(MinecraftServer server) {
        if (QUEUE.isEmpty()) return;
        for (Iterator<Map.Entry<UUID, ArrayDeque<Send>>> it = QUEUE.entrySet().iterator(); it.hasNext(); ) {
            Map.Entry<UUID, ArrayDeque<Send>> e = it.next();
            ServerPlayer p = server.getPlayerList().getPlayer(e.getKey());
            ArrayDeque<Send> q = e.getValue();
            if (p == null || q.isEmpty()) {
                it.remove();
                continue;
            }
            for (int n = 0; n < 4 && !q.isEmpty(); n++) {         // up to 1 MB a tick
                Send s = q.peek();
                int len = Math.min(Packets.DOWN_CHUNK, s.data.length - s.offset);
                byte[] buf = new byte[len];
                System.arraycopy(s.data, s.offset, buf, 0, len);
                NetworkManager.sendToPlayer(p, new Packets.FileData(s.path, s.offset, s.data.length, buf));
                s.offset += len;
                if (s.offset >= s.data.length) q.poll();
            }
        }
    }
}
