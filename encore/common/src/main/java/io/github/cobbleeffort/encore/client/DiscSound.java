package io.github.cobbleeffort.encore.client;

import io.github.cobbleeffort.encore.Encore;
import net.minecraft.Util;
import net.minecraft.client.resources.sounds.AbstractSoundInstance;
import net.minecraft.client.resources.sounds.SoundInstance;
import net.minecraft.client.sounds.AudioStream;
import net.minecraft.client.sounds.JOrbisAudioStream;
import net.minecraft.core.BlockPos;
import net.minecraft.sounds.SoundSource;

import java.io.BufferedInputStream;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.concurrent.CompletableFuture;
import java.util.concurrent.CompletionException;

/**
 * A burned disc's song playing at a jukebox, like a vanilla record (records volume, 64-block linear fall-off). Its
 * sound event (cobbleeffort_encore:burned_disc, a silent streamed file) only gets it into the sound engine: the
 * platform subclass hands the engine {@link #open()} instead (Fabric: FabricSoundInstance.getAudioStream; NeoForge:
 * SoundInstance.getStream).
 */
public abstract class DiscSound extends AbstractSoundInstance {
    public interface Factory {
        DiscSound create(BlockPos pos, Path file, String format, double skip);
    }

    private final Path file;
    private final String format;
    private final double skip;

    protected DiscSound(BlockPos pos, Path file, String format, double skip) {
        super(Encore.BURNED_SOUND, SoundSource.RECORDS, SoundInstance.createUnseededRandom());
        this.file = file;
        this.format = format;
        this.skip = Math.max(0, skip);
        this.x = pos.getX() + 0.5;
        this.y = pos.getY() + 0.5;
        this.z = pos.getZ() + 0.5;
        this.volume = 4.0F;
        this.pitch = 1.0F;
        this.attenuation = Attenuation.LINEAR;
        this.looping = false;
        this.delay = 0;
        this.relative = false;
    }

    /** Decodes the file (off the render thread). */
    public CompletableFuture<AudioStream> open() {
        return CompletableFuture.supplyAsync(() -> {
            try {
                var in = new BufferedInputStream(Files.newInputStream(file), 1 << 16);
                if ("ogg".equals(format)) return new MonoStream(new JOrbisAudioStream(in), skip);
                return new Mp3Stream(in, skip);
            } catch (Exception e) {
                Encore.LOG.warn("Could not play burned song {}", file.getFileName(), e);
                throw new CompletionException(e);
            }
        }, Util.backgroundExecutor());
    }
}
