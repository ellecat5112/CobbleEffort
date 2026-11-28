package io.github.cobbleeffort.pokeizer.fabric;

import io.github.cobbleeffort.pokeizer.client.PokeizerClient;
import net.fabricmc.api.ClientModInitializer;

public final class PokeizerFabricClient implements ClientModInitializer {
    @Override
    public void onInitializeClient() {
        PokeizerClient.init();
    }
}
