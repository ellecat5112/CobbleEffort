package io.github.cobbleeffort.distortion;

import com.cobblemon.mod.common.entity.pokemon.PokemonEntity;
import com.cobblemon.mod.common.pokemon.Pokemon;
import dev.architectury.event.events.common.TickEvent;
import net.minecraft.core.BlockPos;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.core.registries.Registries;
import net.minecraft.network.chat.Component;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.item.JukeboxSong;
import net.minecraft.world.level.block.entity.BlockEntity;
import net.minecraft.world.level.block.entity.JukeboxBlockEntity;
import net.minecraft.world.level.chunk.LevelChunk;

import java.util.HashSet;
import java.util.Set;

/**
 * CobbleEffort: Encore's singers evolve by listening: a sent-out Pokémon whose species carries the label
 * {@code encore_singer} (Melodroid) within {@link #RANGE} blocks of a jukebox playing one of Encore's songs
 * ({@code cobbleeffort_encore:<voice>/<song>}) takes the forced aspect {@code encore_<voice>_<song>}; each evolution
 * requires its own song's aspect, and Cobblemon's passive evolution check then offers it. The latest song heard
 * replaces any earlier one. Lives here (Encore itself is data only) next to the Music type.
 */
public final class EncoreJukebox {
    public static final String LABEL = "encore_singer";
    public static final String NAMESPACE = "cobbleeffort_encore";
    public static final String PREFIX = "encore_";
    public static final int RANGE = 20;
    private static int clock;

    private EncoreJukebox() {
    }

    public static void init() {
        TickEvent.SERVER_POST.register(EncoreJukebox::tick);
    }

    private static void tick(MinecraftServer server) {
        if (++clock % 20 != 0) return;                                   // once a second is plenty
        for (ServerPlayer player : server.getPlayerList().getPlayers()) {
            try {
                listen(player);
            } catch (Throwable t) {
                Distortion.LOG.warn("Encore jukebox check failed", t);
            }
        }
    }

    private static void listen(ServerPlayer player) {
        ServerLevel level = player.serverLevel();
        for (PokemonEntity entity : level.getEntitiesOfClass(PokemonEntity.class, player.getBoundingBox().inflate(64))) {
            Pokemon pokemon = entity.getPokemon();
            if (pokemon.getOwnerPlayer() != player || !pokemon.getSpecies().getLabels().contains(LABEL)) continue;
            ResourceLocation song = heard(level, entity.blockPosition());
            if (song == null) continue;
            String aspect = PREFIX + song.getPath().replace('/', '_');
            if (pokemon.getForcedAspects().contains(aspect)) continue;
            Set<String> forced = new HashSet<>();
            for (String a : pokemon.getForcedAspects()) if (!a.startsWith(PREFIX)) forced.add(a);
            forced.add(aspect);
            pokemon.setForcedAspects(forced);
            JukeboxSong value = level.registryAccess().registryOrThrow(Registries.JUKEBOX_SONG).get(song);
            Component title = value != null ? value.description() : Component.literal(song.getPath());
            player.sendSystemMessage(Component.translatable("cobbleeffort_distortion.encore.resonates",
                    pokemon.getDisplayName(false), title));
            level.sendParticles(ParticleTypes.NOTE, entity.getX(), entity.getY() + entity.getBbHeight() + 0.4, entity.getZ(),
                    8, 0.6, 0.3, 0.6, 1.0);
        }
    }

    /** The Encore song playing nearest to `at` within RANGE blocks, if any. */
    static ResourceLocation heard(ServerLevel level, BlockPos at) {
        var songs = level.registryAccess().registryOrThrow(Registries.JUKEBOX_SONG);
        ResourceLocation best = null;
        double bestD = RANGE * RANGE + 0.5;
        for (int cx = (at.getX() - RANGE) >> 4; cx <= (at.getX() + RANGE) >> 4; cx++) {
            for (int cz = (at.getZ() - RANGE) >> 4; cz <= (at.getZ() + RANGE) >> 4; cz++) {
                LevelChunk chunk = level.getChunkSource().getChunkNow(cx, cz);
                if (chunk == null) continue;
                for (BlockEntity be : chunk.getBlockEntities().values()) {
                    if (!(be instanceof JukeboxBlockEntity box) || !box.getSongPlayer().isPlaying()) continue;
                    double d = be.getBlockPos().distSqr(at);
                    if (d > bestD) continue;
                    JukeboxSong song = box.getSongPlayer().getSong();
                    ResourceLocation id = song == null ? null : songs.getKey(song);
                    if (id == null || !NAMESPACE.equals(id.getNamespace())) continue;
                    best = id;
                    bestD = d;
                }
            }
        }
        return best;
    }
}
