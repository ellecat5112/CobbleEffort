package io.github.cobbleeffort.pokeizer.client;

import dev.architectury.event.events.client.ClientPlayerEvent;
import dev.architectury.networking.NetworkManager;
import io.github.cobbleeffort.pokeizer.Packets;
import io.github.cobbleeffort.pokeizer.PokeizerBlock;
import net.minecraft.client.Minecraft;

/** Pokeizer on the client: the screen, the server's replies and the creations' pack. */
public final class PokeizerClient {
    private PokeizerClient() {
    }

    public static void init() {
        PokeizerBlock.screenOpener = pos -> Minecraft.getInstance().setScreen(new PokeizerScreen());
        NetworkManager.registerReceiver(NetworkManager.Side.S2C, Packets.Reply.TYPE, Packets.Reply.CODEC, (p, ctx) -> ctx.queue(() -> {
            if (Minecraft.getInstance().screen instanceof PokeizerScreen s) s.onReply(p.code(), p.text());
            else if (p.code() != Packets.Reply.DESIGN && Minecraft.getInstance().player != null)
                Minecraft.getInstance().player.displayClientMessage(net.minecraft.network.chat.Component.literal(p.text()), false);
        }));
        NetworkManager.registerReceiver(NetworkManager.Side.S2C, Packets.Manifest.TYPE, Packets.Manifest.CODEC, (p, ctx) -> ctx.queue(() -> ClientPack.onManifest(p.json())));
        NetworkManager.registerReceiver(NetworkManager.Side.S2C, Packets.FileData.TYPE, Packets.FileData.CODEC, (p, ctx) -> ctx.queue(() -> ClientPack.onData(p)));
        ClientPlayerEvent.CLIENT_PLAYER_QUIT.register(player -> ClientPack.reset());
        SelfTest.init();
    }
}
