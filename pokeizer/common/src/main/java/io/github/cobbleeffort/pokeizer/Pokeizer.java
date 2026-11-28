package io.github.cobbleeffort.pokeizer;

import dev.architectury.registry.CreativeTabRegistry;
import dev.architectury.registry.registries.DeferredRegister;
import dev.architectury.registry.registries.RegistrySupplier;
import net.minecraft.core.registries.Registries;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.item.BlockItem;
import net.minecraft.world.item.CreativeModeTabs;
import net.minecraft.world.item.Item;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.SoundType;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraft.world.level.material.MapColor;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

/**
 * CobbleEffort: Pokeizer. The Pokeizer block turns a 3D model file (glTF/GLB, OBJ, STL, PLY) into a new Pokémon: the
 * player's game voxelises it, the server rigs it on a prefab skeleton (biped, quadruped, floater, serpent), animates
 * it, paints Cobblemon-style box-UV textures and suggests its types, stats, abilities, moves and spawns, which the
 * player edits in the builder. Creations live in the world (a data pack + a resource pack every player downloads)
 * and join the game after the world restarts (Cobblemon loads species once per server).
 */
public final class Pokeizer {
    public static final String MOD_ID = "cobbleeffort_pokeizer";
    public static final Logger LOG = LoggerFactory.getLogger("CobbleEffort Pokeizer");

    public static final DeferredRegister<Item> ITEMS = DeferredRegister.create(MOD_ID, Registries.ITEM);
    public static final DeferredRegister<Block> BLOCKS = DeferredRegister.create(MOD_ID, Registries.BLOCK);

    public static final RegistrySupplier<Block> POKEIZER = BLOCKS.register("pokeizer", () -> new PokeizerBlock(
            BlockBehaviour.Properties.of().mapColor(MapColor.COLOR_RED).strength(3.0F, 6.0F).sound(SoundType.METAL)
                    .lightLevel(s -> 7).requiresCorrectToolForDrops()));
    public static final RegistrySupplier<Item> POKEIZER_ITEM = ITEMS.register("pokeizer", () ->
            new BlockItem(POKEIZER.get(), new Item.Properties().arch$tab(CreativeModeTabs.FUNCTIONAL_BLOCKS)));

    private Pokeizer() {
    }

    public static ResourceLocation id(String path) {
        return ResourceLocation.fromNamespaceAndPath(MOD_ID, path);
    }

    public static void init() {
        BLOCKS.register();
        ITEMS.register();
        PokeizerRules.init();
        Packets.init();
        Store.init();
        Workshop.init();
        Sync.init();
        PokeizerCommand.init();
    }
}
