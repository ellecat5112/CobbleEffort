package io.github.cobbleeffort.encore;

import dev.architectury.event.events.common.PlayerEvent;
import dev.architectury.event.events.common.TickEvent;
import dev.architectury.networking.NetworkManager;
import net.minecraft.core.BlockPos;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.block.entity.BlockEntity;
import net.minecraft.world.level.block.entity.JukeboxBlockEntity;
import net.minecraft.world.level.chunk.LevelChunk;

import java.io.IOException;
import java.io.RandomAccessFile;
import java.util.ArrayDeque;
import java.util.HashMap;
import java.util.HashSet;
import java.util.Iterator;
import java.util.Map;
import java.util.Set;
import java.util.UUID;

/**
 * Burned discs in jukebox: every half second, each player's nearby jukeboxes (64 blocks) are checked; a newly heard
 * burned disc is announced to the player (PlayTrack, with how far into the song it is, so late arrivals join in at the
 * right place), one that stopped or is out of range is withdrawn (StopTrack). A jukebox is stopped when its song ends
 * (the placeholder jukebox song is an hour long). Clients that lack a song ask for it (RequestTrack): the file is sent
 * in chunks, a few per tick.
 */
public final class Radio {
    static final int RANGE = 64;
    /** What each player was told is playing where: the song and the game tick it started on. */
    private record Told(String id, long start) {
    }

    private static final Map<UUID, Map<Long, Told>> TOLD = new HashMap<>();
    private static final Map<UUID, String> TOLD_DIM = new HashMap<>();
    private static final Map<UUID, ArrayDeque<Download>> DOWNLOADS = new HashMap<>();
    private static int clock;

    private static final class Download {
        final BurnedDiscItem.Track track;
        int offset;

        Download(BurnedDiscItem.Track track) {
            this.track = track;
        }
    }

    private Radio() {
    }

    static void init() {
        TickEvent.SERVER_POST.register(Radio::tick);
        PlayerEvent.PLAYER_QUIT.register(p -> {
            TOLD.remove(p.getUUID());
            TOLD_DIM.remove(p.getUUID());
            DOWNLOADS.remove(p.getUUID());
            Uploads.forget(p.getUUID());
        });
    }

    private static void tick(MinecraftServer server) {
        pumpDownloads(server);
        if (++clock % 10 != 0) return;
        for (ServerPlayer p : server.getPlayerList().getPlayers()) {
            try {
                watch(p);
            } catch (Throwable t) {
                Encore.LOG.warn("Encore jukebox check failed", t);
            }
        }
    }

    private static void watch(ServerPlayer p) {
        ServerLevel level = p.serverLevel();
        String dim = level.dimension().location().toString();
        Map<Long, Told> told = TOLD.computeIfAbsent(p.getUUID(), k -> new HashMap<>());
        if (!dim.equals(TOLD_DIM.put(p.getUUID(), dim))) {         // a new dimension: the old jukeboxes are gone
            for (long k : told.keySet()) NetworkManager.sendToPlayer(p, new Packets.StopTrack(BlockPos.of(k)));
            told.clear();
        }
        Set<Long> heard = new HashSet<>();
        BlockPos at = p.blockPosition();
        for (int cx = (at.getX() - RANGE) >> 4; cx <= (at.getX() + RANGE) >> 4; cx++) {
            for (int cz = (at.getZ() - RANGE) >> 4; cz <= (at.getZ() + RANGE) >> 4; cz++) {
                LevelChunk chunk = level.getChunkSource().getChunkNow(cx, cz);
                if (chunk == null) continue;
                for (BlockEntity be : chunk.getBlockEntities().values()) {
                    if (!(be instanceof JukeboxBlockEntity box) || !box.getSongPlayer().isPlaying()) continue;
                    ItemStack disc = box.getTheItem();
                    if (!disc.is(Encore.BURNED_DISC.get())) continue;
                    BurnedDiscItem.Track t = BurnedDiscItem.track(disc);
                    if (t == null || Tracks.get(t.id()) == null) continue;
                    long elapsed = box.getSongPlayer().getTicksSinceSongStarted();
                    if (elapsed > t.seconds() * 20L + 40) {             // the song is over: stop the jukebox
                        box.getSongPlayer().stop(level, box.getBlockState());
                        continue;
                    }
                    if (be.getBlockPos().distSqr(at) > RANGE * RANGE) continue;
                    long key = be.getBlockPos().asLong();
                    heard.add(key);
                    long start = level.getGameTime() - elapsed;
                    Told was = told.get(key);
                    if (was == null || !was.id().equals(t.id()) || Math.abs(was.start() - start) > 40) {   // new, or restarted
                        told.put(key, new Told(t.id(), start));
                        NetworkManager.sendToPlayer(p, new Packets.PlayTrack(be.getBlockPos(), t.id(), t.format(), t.size(),
                                t.title(), t.artist(), (int) Math.min(Integer.MAX_VALUE, elapsed)));
                    }
                }
            }
        }
        for (Iterator<Map.Entry<Long, Told>> it = told.entrySet().iterator(); it.hasNext(); ) {
            Map.Entry<Long, Told> e = it.next();
            if (!heard.contains(e.getKey())) {
                NetworkManager.sendToPlayer(p, new Packets.StopTrack(BlockPos.of(e.getKey())));
                it.remove();
            }
        }
    }

    /** A client wants a song's file. */
    static void request(net.minecraft.world.entity.player.Player player, String id) {
        BurnedDiscItem.Track t = Tracks.get(id);
        if (t == null || !(player instanceof ServerPlayer)) return;
        ArrayDeque<Download> q = DOWNLOADS.computeIfAbsent(player.getUUID(), k -> new ArrayDeque<>());
        for (Download d : q) if (d.track.id().equals(id)) return;
        if (q.size() < 8) q.add(new Download(t));
    }

    private static void pumpDownloads(MinecraftServer server) {
        if (DOWNLOADS.isEmpty()) return;
        for (Iterator<Map.Entry<UUID, ArrayDeque<Download>>> it = DOWNLOADS.entrySet().iterator(); it.hasNext(); ) {
            Map.Entry<UUID, ArrayDeque<Download>> e = it.next();
            ServerPlayer p = server.getPlayerList().getPlayer(e.getKey());
            ArrayDeque<Download> q = e.getValue();
            if (p == null || q.isEmpty()) {
                it.remove();
                continue;
            }
            Download d = q.peek();
            try (RandomAccessFile f = new RandomAccessFile(Tracks.file(d.track).toFile(), "r")) {
                int total = (int) f.length();
                for (int n = 0; n < 2 && d.offset < total; n++) {             // two chunks (512 KB) a tick
                    byte[] buf = new byte[Math.min(Packets.DOWN_CHUNK, total - d.offset)];
                    f.seek(d.offset);
                    f.readFully(buf);
                    NetworkManager.sendToPlayer(p, new Packets.TrackData(d.track.id(), d.offset, total, buf));
                    d.offset += buf.length;
                }
                if (d.offset >= total) q.poll();
            } catch (IOException ex) {
                Encore.LOG.warn("Could not send song {}", d.track.id(), ex);
                q.poll();
            }
        }
    }
}
