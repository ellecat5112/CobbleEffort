package io.github.cobbleeffort.encore.fabric;

import io.github.cobbleeffort.encore.client.EncoreClient;
import net.fabricmc.api.ClientModInitializer;

public final class EncoreFabricClient implements ClientModInitializer {
    @Override
    public void onInitializeClient() {
        EncoreClient.soundFactory = FabricDiscSound::new;
        EncoreClient.init();
    }
}
