package io.github.cobbleeffort.pokeizer.mixin;

import io.github.cobbleeffort.pokeizer.client.ClientPack;
import net.minecraft.client.resources.ClientPackSource;
import net.minecraft.server.packs.repository.PackRepository;
import net.minecraft.server.packs.repository.RepositorySource;
import org.spongepowered.asm.mixin.Final;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Mutable;
import org.spongepowered.asm.mixin.Shadow;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

import java.util.LinkedHashSet;
import java.util.Set;

/** Adds the Pokeizer creations pack to the client's resource pack repository (the one holding the vanilla pack). */
@Mixin(PackRepository.class)
public abstract class PackRepositoryMixin {
    @Shadow
    @Final
    @Mutable
    private Set<RepositorySource> sources;

    @Inject(method = "<init>", at = @At("RETURN"), require = 0)
    private void pokeizer$addCreations(RepositorySource[] given, CallbackInfo ci) {
        for (RepositorySource s : given) {
            if (s instanceof ClientPackSource) {
                Set<RepositorySource> all = new LinkedHashSet<>(sources);      // mutable: NeoForge adds sources later
                all.add(ClientPack.source());
                sources = all;
                return;
            }
        }
    }
}
