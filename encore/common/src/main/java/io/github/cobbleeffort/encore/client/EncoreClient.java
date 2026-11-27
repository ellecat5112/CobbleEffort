package io.github.cobbleeffort.encore.client;

import dev.architectury.event.events.client.ClientPlayerEvent;
import dev.architectury.event.events.client.ClientTickEvent;
import dev.architectury.networking.NetworkManager;
import io.github.cobbleeffort.encore.AudioInfo;
import io.github.cobbleeffort.encore.Encore;
import io.github.cobbleeffort.encore.Packets;
import io.github.cobbleeffort.encore.StudioBlock;
import net.minecraft.client.Minecraft;
import net.minecraft.core.BlockPos;
import net.minecraft.network.chat.Component;

import java.io.IOException;
import java.io.OutputStream;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardCopyOption;
import java.nio.file.StandardOpenOption;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

/**
 * Encore on the client: the Recording Studio's upload (chunks sent a few a tick, so the game stays smooth), and the
 * burned discs' songs: a jukebox announced by the server (PlayTrack) plays the song from this game's cache
 * (<game dir>/cobbleeffort_encore/cache/<sha1>.<format>), downloading it first if needed; StopTrack stops it.
 * Songs to burn are read from <game dir>/encore_music/.
 */
public final class EncoreClient {
    /** Set by the platform's client init (the class that knows how to feed a stream to that loader's sound engine). */
    public static DiscSound.Factory soundFactory;

    // --- upload state (one at a time) ---
    static byte[] upload;
    static int uploadSent = -1;           // -1 = waiting for the server's READY
    static String status = "";
    static float progress;

    // --- playback ---
    private record Play(Packets.PlayTrack packet, long receivedAt) {
    }

    private static final Map<BlockPos, DiscSound> PLAYING = new HashMap<>();
    private static final Map<BlockPos, Play> WAITING = new HashMap<>();
    private static final Map<String, Download> DOWNLOADS = new HashMap<>();

    private static final class Download {
        final Path tmp, file;
        final OutputStream out;
        int received;

        Download(Path file) throws IOException {
            this.file = file;
            this.tmp = file.resolveSibling(file.getFileName() + ".part");
            this.out = Files.newOutputStream(tmp, StandardOpenOption.CREATE, StandardOpenOption.TRUNCATE_EXISTING);
        }
    }

    private EncoreClient() {
    }

    public static void init() {
        StudioBlock.screenOpener = pos -> Minecraft.getInstance().setScreen(new StudioScreen(pos));
        NetworkManager.registerReceiver(NetworkManager.Side.S2C, Packets.Status.TYPE, Packets.Status.CODEC, (p, ctx) -> ctx.queue(() -> onStatus(p)));
        NetworkManager.registerReceiver(NetworkManager.Side.S2C, Packets.PlayTrack.TYPE, Packets.PlayTrack.CODEC, (p, ctx) -> ctx.queue(() -> onPlay(p)));
        NetworkManager.registerReceiver(NetworkManager.Side.S2C, Packets.StopTrack.TYPE, Packets.StopTrack.CODEC, (p, ctx) -> ctx.queue(() -> stop(p.pos())));
        NetworkManager.registerReceiver(NetworkManager.Side.S2C, Packets.TrackData.TYPE, Packets.TrackData.CODEC, (p, ctx) -> ctx.queue(() -> onData(p)));
        ClientTickEvent.CLIENT_POST.register(mc -> tick());
        ClientPlayerEvent.CLIENT_PLAYER_QUIT.register(player -> reset());
    }

    public static Path gameDir() {
        return Minecraft.getInstance().gameDirectory.toPath();
    }

    public static Path musicDir() throws IOException {
        return Files.createDirectories(gameDir().resolve("encore_music"));
    }

    static Path cacheFile(String id, String format) throws IOException {
        return Files.createDirectories(gameDir().resolve("cobbleeffort_encore").resolve("cache")).resolve(id + "." + format);
    }

    // --- uploading -------------------------------------------------------------------------------------------------

    /** Starts burning a file: the server answers READY (send it), DONE (it already had it) or ERROR. */
    static void burn(byte[] data, String format, String title, String artist) {
        String id = AudioInfo.sha1(data);
        upload = data;
        uploadSent = -1;
        progress = 0;
        status = "Contacting the server...";
        try {                                                   // our own copy goes straight into the cache
            Path c = cacheFile(id, format);
            if (!Files.exists(c)) Files.write(c, data);
        } catch (IOException ignored) {
        }
        NetworkManager.sendToServer(new Packets.UploadStart(id, format, data.length, AudioInfo.seconds(data, format),
                AudioInfo.clean(title, 64), AudioInfo.clean(artist, 64)));
    }

    private static void onStatus(Packets.Status p) {
        switch (p.code()) {
            case Packets.Status.READY -> {
                uploadSent = 0;
                status = "Uploading...";
            }
            case Packets.Status.DONE -> {
                upload = null;
                progress = 1;
                status = "Burned \"" + p.message() + "\"!";
            }
            default -> {
                upload = null;
                status = p.message();
            }
        }
    }

    private static void pumpUpload() {
        if (upload == null || uploadSent < 0 || Minecraft.getInstance().getConnection() == null) return;
        for (int n = 0; n < 8 && uploadSent < upload.length; n++) {      // ~240 KB a tick
            int len = Math.min(Packets.CHUNK, upload.length - uploadSent);
            byte[] chunk = new byte[len];
            System.arraycopy(upload, uploadSent, chunk, 0, len);
            NetworkManager.sendToServer(new Packets.UploadChunk(chunk));
            uploadSent += len;
        }
        progress = uploadSent / (float) upload.length;
        if (uploadSent >= upload.length) {
            NetworkManager.sendToServer(new Packets.UploadEnd());
            uploadSent = -1;
            upload = new byte[0];                                   // keep the screen's "busy" state until DONE
            status = "Burning...";
        }
    }

    // --- playing ---------------------------------------------------------------------------------------------------

    private static long now() {
        var level = Minecraft.getInstance().level;
        return level == null ? 0 : level.getGameTime();
    }

    private static void onPlay(Packets.PlayTrack p) {
        try {
            Path f = cacheFile(p.id(), p.format());
            Play play = new Play(p, now());
            if (Files.exists(f) && Files.size(f) == p.size()) {
                start(play, f);
                return;
            }
            WAITING.put(p.pos(), play);
            if (!DOWNLOADS.containsKey(p.id())) {
                DOWNLOADS.put(p.id(), new Download(f));
                NetworkManager.sendToServer(new Packets.RequestTrack(p.id()));
            }
        } catch (IOException e) {
            Encore.LOG.warn("Could not prepare burned song {}", p.title(), e);
        }
    }

    private static void onData(Packets.TrackData p) {
        Download d = DOWNLOADS.get(p.id());
        if (d == null || p.offset() != d.received) return;
        try {
            d.out.write(p.data());
            d.received += p.data().length;
            if (d.received >= p.total()) {
                d.out.close();
                DOWNLOADS.remove(p.id());
                Files.move(d.tmp, d.file, StandardCopyOption.REPLACE_EXISTING);
                List<Play> ready = new ArrayList<>();
                for (Play w : WAITING.values()) if (w.packet().id().equals(p.id())) ready.add(w);
                for (Play w : ready) {
                    WAITING.remove(w.packet().pos());
                    start(w, d.file);
                }
            }
        } catch (IOException e) {
            Encore.LOG.warn("Downloading a burned song failed", e);
            DOWNLOADS.remove(p.id());
        }
    }

    private static void start(Play play, Path file) {
        Packets.PlayTrack p = play.packet();
        stop(p.pos());
        if (soundFactory == null) return;
        double skip = (p.elapsedTicks() + Math.max(0, now() - play.receivedAt())) / 20.0;
        DiscSound s = soundFactory.create(p.pos(), file, p.format(), skip);
        PLAYING.put(p.pos(), s);
        Minecraft mc = Minecraft.getInstance();
        mc.getSoundManager().play(s);
        mc.gui.setNowPlaying(Component.literal(p.artist().isBlank() ? p.title() : p.artist() + " - " + p.title()));
    }

    static void stop(BlockPos pos) {
        WAITING.remove(pos);
        DiscSound s = PLAYING.remove(pos);
        if (s != null) Minecraft.getInstance().getSoundManager().stop(s);
    }

    private static void reset() {
        for (DiscSound s : PLAYING.values()) Minecraft.getInstance().getSoundManager().stop(s);
        PLAYING.clear();
        WAITING.clear();
        for (Download d : DOWNLOADS.values()) {
            try {
                d.out.close();
                Files.deleteIfExists(d.tmp);
            } catch (IOException ignored) {
            }
        }
        DOWNLOADS.clear();
        upload = null;
    }

    private static void tick() {
        pumpUpload();
    }
}
