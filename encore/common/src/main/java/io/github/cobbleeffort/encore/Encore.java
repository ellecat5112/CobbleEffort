package io.github.cobbleeffort.encore;

import com.google.gson.JsonArray;
import com.google.gson.JsonElement;
import com.google.gson.JsonParser;
import com.mojang.serialization.JsonOps;
import dev.architectury.registry.CreativeTabRegistry;
import dev.architectury.registry.registries.DeferredRegister;
import dev.architectury.registry.registries.RegistrySupplier;
import net.minecraft.core.registries.Registries;
import net.minecraft.network.chat.Component;
import net.minecraft.resources.ResourceKey;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.item.BlockItem;
import net.minecraft.world.item.CreativeModeTab;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.JukeboxSong;
import net.minecraft.world.item.Rarity;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.SoundType;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraft.world.level.material.MapColor;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

import java.io.InputStream;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;

/**
 * CobbleEffort: Encore. Melodroid and its singers (data, built by tools/newmons/build.py), 61 music discs
 * (tools/encore/make_encore.py) and, since 0.2.0, the Recording Studio: burn your own MP3 or OGG songs onto discs
 * that play in any jukebox. The Music type and the jukebox evolutions live in CobbleEffort: Distortion.
 */
public final class Encore {
    public static final String MOD_ID = "cobbleeffort_encore";
    public static final Logger LOG = LoggerFactory.getLogger("CobbleEffort Encore");

    public static final DeferredRegister<CreativeModeTab> TABS = DeferredRegister.create(MOD_ID, Registries.CREATIVE_MODE_TAB);
    public static final DeferredRegister<Item> ITEMS = DeferredRegister.create(MOD_ID, Registries.ITEM);
    public static final DeferredRegister<Block> BLOCKS = DeferredRegister.create(MOD_ID, Registries.BLOCK);

    /** The jukebox song every burned disc carries: a silent placeholder (its own namespace, so Distortion's jukebox
     *  listener, which reacts to cobbleeffort_encore songs, ignores it); the real song is streamed by EncoreClient. */
    public static final ResourceKey<JukeboxSong> BURNED_SONG =
            ResourceKey.create(Registries.JUKEBOX_SONG, ResourceLocation.fromNamespaceAndPath("encore_burned", "disc"));
    public static final ResourceLocation BURNED_SOUND = id("burned_disc");

    public static final RegistrySupplier<CreativeModeTab> TAB = TABS.register("encore", () -> CreativeTabRegistry.create(b -> b
            .title(Component.translatable("itemGroup." + MOD_ID))
            .icon(() -> new ItemStack(Encore.STUDIO_ITEM.get()))
            .displayItems((params, out) -> {
                out.accept(Encore.STUDIO_ITEM.get());
                out.accept(Encore.BLANK_DISC.get());
                for (ItemStack s : discs(params.holders())) out.accept(s);
            })));

    public static final RegistrySupplier<Block> STUDIO = BLOCKS.register("recording_studio", () -> new StudioBlock(
            BlockBehaviour.Properties.of().mapColor(MapColor.WOOD).strength(2.0F).sound(SoundType.WOOD)));
    public static final RegistrySupplier<Item> STUDIO_ITEM = ITEMS.register("recording_studio", () ->
            new BlockItem(STUDIO.get(), new Item.Properties()));
    public static final RegistrySupplier<Item> BLANK_DISC = ITEMS.register("blank_disc", () ->
            new Item(new Item.Properties().stacksTo(16)));
    public static final RegistrySupplier<Item> BURNED_DISC = ITEMS.register("burned_disc", () ->
            new BurnedDiscItem(new Item.Properties().stacksTo(1).rarity(Rarity.RARE)));

    private Encore() {
    }

    public static ResourceLocation id(String path) {
        return ResourceLocation.fromNamespaceAndPath(MOD_ID, path);
    }

    public static void init() {
        TABS.register();
        BLOCKS.register();
        ITEMS.register();
        EncoreRules.init();
        Packets.init();
        Tracks.init();
        Radio.init();
        EncoreCommand.init();
    }

    /** The 61 Encore discs (data/cobbleeffort_encore/encore/discs.json, written by make_encore.py) for the tab. */
    private static java.util.List<ItemStack> discs(net.minecraft.core.HolderLookup.Provider holders) {
        java.util.List<ItemStack> out = new java.util.ArrayList<>();
        try (InputStream in = Encore.class.getResourceAsStream("/data/" + MOD_ID + "/encore/discs.json")) {
            if (in == null) return out;
            JsonArray arr = JsonParser.parseReader(new InputStreamReader(in, StandardCharsets.UTF_8)).getAsJsonArray();
            var ops = holders.createSerializationContext(JsonOps.INSTANCE);
            for (JsonElement e : arr) ItemStack.CODEC.parse(ops, e).result().ifPresent(out::add);
        } catch (Throwable t) {
            LOG.warn("Could not list the Encore discs for the creative tab", t);
        }
        return out;
    }
}
