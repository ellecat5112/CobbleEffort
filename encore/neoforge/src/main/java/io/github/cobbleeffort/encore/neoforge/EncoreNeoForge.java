package io.github.cobbleeffort.encore.neoforge;

import io.github.cobbleeffort.encore.Encore;
import net.neoforged.api.distmarker.Dist;
import net.neoforged.fml.common.Mod;
import net.neoforged.fml.loading.FMLEnvironment;

@Mod(Encore.MOD_ID)
public final class EncoreNeoForge {
    public EncoreNeoForge() {
        Encore.init();
        if (FMLEnvironment.dist == Dist.CLIENT) NeoClient.init();     // (a separate class: no client classes on servers)
    }
}
