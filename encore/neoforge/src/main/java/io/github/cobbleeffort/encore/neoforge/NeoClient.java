package io.github.cobbleeffort.encore.neoforge;

import io.github.cobbleeffort.encore.client.EncoreClient;

final class NeoClient {
    private NeoClient() {
    }

    static void init() {
        EncoreClient.soundFactory = NeoDiscSound::new;
        EncoreClient.init();
    }
}
