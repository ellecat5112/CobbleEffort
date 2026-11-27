package io.github.cobbleeffort.encore.fabric;

import io.github.cobbleeffort.encore.client.DiscSound;
import net.fabricmc.fabric.api.client.sound.v1.FabricSoundInstance;
import net.minecraft.client.sounds.AudioStream;
import net.minecraft.client.sounds.SoundBufferLibrary;
import net.minecraft.core.BlockPos;
import net.minecraft.resources.ResourceLocation;

import java.nio.file.Path;
import java.util.concurrent.CompletableFuture;

/** Fabric API asks the sound instance for its stream: the burned song instead of the placeholder file. */
public final class FabricDiscSound extends DiscSound implements FabricSoundInstance {
    public FabricDiscSound(BlockPos pos, Path file, String format, double skip) {
        super(pos, file, format, skip);
    }

    @Override
    public CompletableFuture<AudioStream> getAudioStream(SoundBufferLibrary loader, ResourceLocation id, boolean repeatInstantly) {
        return open();
    }
}
