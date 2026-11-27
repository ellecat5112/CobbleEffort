package io.github.cobbleeffort.encore;

import dev.architectury.networking.NetworkManager;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ItemStack;

import java.io.ByteArrayOutputStream;
import java.util.HashMap;
import java.util.Map;
import java.util.UUID;

/**
 * The server side of burning a song: a player at a Recording Studio, holding a Blank Disc or a Burned Disc, sends
 * UploadStart (its SHA-1, format, size, length, title, artist). If the world already has that file, the disc is burned
 * at once; otherwise the server answers READY, collects the chunks, checks the size and SHA-1, stores the file
 * (Tracks) and burns the disc. Game rules: encoreUploads (on/off) and encoreMaxUploadMb.
 */
public final class Uploads {
    private record Pending(Packets.UploadStart start, ByteArrayOutputStream data) {
    }

    private static final Map<UUID, Pending> PENDING = new HashMap<>();

    private Uploads() {
    }

    private static void status(ServerPlayer p, int code, String msg) {
        NetworkManager.sendToPlayer(p, new Packets.Status(code, msg));
    }

    static void start(Player player, Packets.UploadStart s) {
        if (!(player instanceof ServerPlayer p)) return;
        PENDING.remove(p.getUUID());
        var rules = p.serverLevel().getGameRules();
        if (!rules.getBoolean(EncoreRules.UPLOADS) && !p.hasPermissions(2)) {
            status(p, Packets.Status.ERROR, "This server doesn't allow burning songs (game rule encoreUploads).");
            return;
        }
        int max = rules.getInt(EncoreRules.MAX_UPLOAD_MB);
        if (s.size() <= 0 || s.size() > max * 1024 * 1024) {
            status(p, Packets.Status.ERROR, "That file is too big: this server takes up to " + max + " MB (game rule encoreMaxUploadMb).");
            return;
        }
        if (!s.format().equals("mp3") && !s.format().equals("ogg")) {
            status(p, Packets.Status.ERROR, "Only MP3 and OGG files can be burned.");
            return;
        }
        if (disc(p) == null) {
            status(p, Packets.Status.ERROR, "Hold a Blank Disc (or a Burned Disc) to burn onto.");
            return;
        }
        BurnedDiscItem.Track have = Tracks.get(s.id());
        if (have != null) {                                     // already stored: just burn it
            burn(p, new BurnedDiscItem.Track(have.id(), have.format(), have.size(), have.seconds(),
                    AudioInfo.clean(s.title(), 64), AudioInfo.clean(s.artist(), 64)));
            return;
        }
        PENDING.put(p.getUUID(), new Pending(s, new ByteArrayOutputStream(s.size())));
        status(p, Packets.Status.READY, "");
    }

    static void chunk(Player player, Packets.UploadChunk c) {
        Pending up = PENDING.get(player.getUUID());
        if (up == null) return;
        if (up.data().size() + c.data().length > up.start().size()) {
            PENDING.remove(player.getUUID());
            if (player instanceof ServerPlayer p) status(p, Packets.Status.ERROR, "The upload was longer than announced.");
            return;
        }
        up.data().writeBytes(c.data());
    }

    static void end(Player player) {
        if (!(player instanceof ServerPlayer p)) return;
        Pending up = PENDING.remove(p.getUUID());
        if (up == null) return;
        byte[] data = up.data().toByteArray();
        Packets.UploadStart s = up.start();
        try {
            if (data.length != s.size() || !AudioInfo.sha1(data).equals(s.id())) {
                status(p, Packets.Status.ERROR, "The upload arrived damaged; try again.");
                return;
            }
            if (!s.format().equals(AudioInfo.format(data))) {
                status(p, Packets.Status.ERROR, "That doesn't look like an " + s.format().toUpperCase() + " file.");
                return;
            }
            BurnedDiscItem.Track t = Tracks.add(data, s.format(), s.title(), s.artist(), p.getGameProfile().getName());
            burn(p, t);
        } catch (Exception e) {
            Encore.LOG.error("Burning a song failed", e);
            status(p, Packets.Status.ERROR, "The server couldn't store the song: " + e.getMessage());
        }
    }

    private static InteractionHand disc(ServerPlayer p) {
        for (InteractionHand h : InteractionHand.values()) {
            if (StudioBlock.isDisc(p.getItemInHand(h))) return h;
        }
        return null;
    }

    /** Turns the disc in hand into a Burned Disc carrying the track. */
    static void burn(ServerPlayer p, BurnedDiscItem.Track t) {
        InteractionHand hand = disc(p);
        if (hand == null) {
            status(p, Packets.Status.ERROR, "Hold a Blank Disc (or a Burned Disc) to burn onto.");
            return;
        }
        ItemStack held = p.getItemInHand(hand);
        ItemStack burned = BurnedDiscItem.make(t);
        if (held.getCount() > 1) {
            held.shrink(1);
            if (!p.getInventory().add(burned)) p.drop(burned, false);
        } else {
            p.setItemInHand(hand, burned);
        }
        p.level().playSound(null, p.blockPosition(), SoundEvents.BEACON_ACTIVATE, SoundSource.BLOCKS, 0.6F, 1.6F);
        p.displayClientMessage(Component.translatable(Encore.MOD_ID + ".studio.burned", t.label()), false);
        status(p, Packets.Status.DONE, t.title());
    }

    static void forget(UUID player) {
        PENDING.remove(player);
    }
}
