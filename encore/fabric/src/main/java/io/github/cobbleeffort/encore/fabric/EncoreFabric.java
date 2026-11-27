package io.github.cobbleeffort.encore.fabric;

import io.github.cobbleeffort.encore.Encore;
import net.fabricmc.api.ModInitializer;

public final class EncoreFabric implements ModInitializer {
    @Override
    public void onInitialize() {
        Encore.init();
    }
}
