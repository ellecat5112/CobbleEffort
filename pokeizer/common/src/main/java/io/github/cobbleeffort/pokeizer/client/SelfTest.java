package io.github.cobbleeffort.pokeizer.client;

import dev.architectury.event.events.client.ClientTickEvent;
import io.github.cobbleeffort.pokeizer.Pokeizer;
import net.minecraft.client.Minecraft;
import net.minecraft.client.Screenshot;
import net.minecraft.client.gui.screens.ConnectScreen;
import net.minecraft.client.gui.screens.TitleScreen;
import net.minecraft.client.multiplayer.ServerData;
import net.minecraft.client.multiplayer.resolver.ServerAddress;

/**
 * An automatic walk through the Pokeizer for testing on a computer with no one at it, only with
 * -Dpokeizer.selftest=<model file in pokeizer_models> -Dpokeizer.server=<host:port>: joins the server, waits for the
 * creations to sync, opens the screen, converts the model, analyses it, steps through the builder pages, creates it,
 * and saves a screenshot at each step (screenshots/pokeizer_*.png). Inactive otherwise.
 */
final class SelfTest {
    private static String file, server;
    private static int tick, stage;

    private SelfTest() {
    }

    static void init() {
        file = System.getProperty("pokeizer.selftest");
        server = System.getProperty("pokeizer.server");
        if (file == null || server == null) return;
        Pokeizer.LOG.info("Pokeizer self-test: {} on {}", file, server);
        ClientTickEvent.CLIENT_POST.register(SelfTest::tick);
    }

    private static void shot(Minecraft mc, String name) {
        Screenshot.grab(mc.gameDirectory, "pokeizer_" + name + ".png", mc.getMainRenderTarget(),
                c -> Pokeizer.LOG.info("Pokeizer self-test: {}", c.getString()));
    }

    /** Logs the Pokémon this client sees and turns the camera to the creations. */
    private static void look(Minecraft mc) {
        if (mc.player == null || mc.level == null) return;
        double sx = 0, sz = 0;
        int n = 0;
        for (var e : mc.level.entitiesForRendering()) {
            if (!(e instanceof com.cobblemon.mod.common.entity.pokemon.PokemonEntity p)) continue;
            String sp = p.getPokemon().getSpecies().getResourceIdentifier().toString();
            if (e.distanceTo(mc.player) > 30) continue;
            Pokeizer.LOG.info("Pokeizer self-test: sees {} at {} (scale {}, invisible {})", sp, e.blockPosition(),
                    p.getPokemon().getForm().getBaseScale(), e.isInvisible());
            if (sp.startsWith("pokeizer:")) {
                sx += e.getX();
                sz += e.getZ();
                n++;
            }
        }
        if (n > 0) {
            double dx = sx / n - mc.player.getX(), dz = sz / n - mc.player.getZ();
            mc.player.setYRot((float) Math.toDegrees(Math.atan2(-dx, dz)));
            mc.player.setXRot(20);
        }
    }

    private static void tick(Minecraft mc) {
        tick++;
        switch (stage) {
            case 0 -> {
                if (mc.screen instanceof TitleScreen && tick > 100) {
                    ConnectScreen.startConnecting(mc.screen, mc, ServerAddress.parseString(server),
                            new ServerData("test", server, ServerData.Type.OTHER), false, null);
                    stage = 1;
                    tick = 0;
                }
            }
            case 1 -> {
                if (mc.player != null && mc.level != null && tick > 400 && Boolean.getBoolean("pokeizer.worldonly")) {
                    stage = 4;
                    tick = 0;
                    return;
                }
                if (mc.player != null && mc.level != null && tick > 400) {
                    shot(mc, "1_world");
                    PokeizerScreen s = new PokeizerScreen();
                    mc.setScreen(s);
                    stage = 2;
                    tick = 0;
                }
            }
            case 2 -> {
                if (tick == 20 && mc.screen instanceof PokeizerScreen s) s.testPick(file);
                if (tick == 300) shot(mc, "2_model");
                if (tick == 320 && mc.screen instanceof PokeizerScreen s) s.testBones();
                if (tick == 340) shot(mc, "3_bones");
                if (tick == 360 && mc.screen instanceof PokeizerScreen s) s.testAnalyse();
                if (tick > 360 && mc.screen instanceof PokeizerScreen s && s.testPage() == 1) {
                    stage = 3;
                    tick = 0;
                }
            }
            case 3 -> {
                if (!(mc.screen instanceof PokeizerScreen s)) return;
                if (tick == 20) shot(mc, "4_basics");
                if (tick == 40) s.testPage(2);
                if (tick == 60) shot(mc, "5_moves");
                if (tick == 80) s.testPage(3);
                if (tick == 100) shot(mc, "6_evolution");
                if (tick == 120) s.testPage(4);
                if (tick == 140) shot(mc, "7_pokedex");
                if (tick == 160) s.testCreate();
                if (tick == 400) {
                    shot(mc, "8_created");
                    stage = 4;
                    tick = 0;
                }
            }
            case 4 -> {
                if (tick == 20) mc.setScreen(null);
                if (tick == 580) look(mc);
                if (tick == 600) shot(mc, "9_spawned");
                if (tick == 640) {
                    stage = 5;
                    Pokeizer.LOG.info("Pokeizer self-test: done");
                }
            }
            default -> {                                    // keep watching: an aimed world screenshot every 15 s
                if (tick % 300 == 280) look(mc);
                if (tick % 300 == 0 && tick <= 1800) shot(mc, "world_" + tick / 300);
            }
        }
    }
}
