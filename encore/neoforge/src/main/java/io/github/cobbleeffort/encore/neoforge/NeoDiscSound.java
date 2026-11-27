package io.github.cobbleeffort.encore.neoforge;

import io.github.cobbleeffort.encore.client.DiscSound;
import net.minecraft.client.resources.sounds.Sound;
import net.minecraft.client.sounds.AudioStream;
import net.minecraft.client.sounds.SoundBufferLibrary;
import net.minecraft.core.BlockPos;

import java.nio.file.Path;
import java.util.concurrent.CompletableFuture;

/** NeoForge asks the sound instance for its stream: the burned song instead of the placeholder file. */
public final class NeoDiscSound extends DiscSound {
    public NeoDiscSound(BlockPos pos, Path file, String format, double skip) {
        super(pos, file, format, skip);
    }

    @Override
    public CompletableFuture<AudioStream> getStream(SoundBufferLibrary soundBuffers, Sound sound, boolean looping) {
        return open();
    }
}
