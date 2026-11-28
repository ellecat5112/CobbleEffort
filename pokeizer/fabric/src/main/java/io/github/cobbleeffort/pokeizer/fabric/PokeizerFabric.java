package io.github.cobbleeffort.pokeizer.fabric;

import io.github.cobbleeffort.pokeizer.Pokeizer;
import net.fabricmc.api.ModInitializer;

public final class PokeizerFabric implements ModInitializer {
    @Override
    public void onInitialize() {
        Pokeizer.init();
    }
}
