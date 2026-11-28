package io.github.cobbleeffort.pokeizer.neoforge;

import io.github.cobbleeffort.pokeizer.Pokeizer;
import net.neoforged.api.distmarker.Dist;
import net.neoforged.fml.common.Mod;
import net.neoforged.fml.loading.FMLEnvironment;

@Mod(Pokeizer.MOD_ID)
public final class PokeizerNeoForge {
    public PokeizerNeoForge() {
        Pokeizer.init();
        if (FMLEnvironment.dist == Dist.CLIENT) NeoClient.init();     // (a separate class: no client classes on servers)
    }
}
