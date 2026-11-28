package io.github.cobbleeffort.pokeizer.neoforge;

import io.github.cobbleeffort.pokeizer.client.PokeizerClient;

final class NeoClient {
    private NeoClient() {
    }

    static void init() {
        PokeizerClient.init();
    }
}
