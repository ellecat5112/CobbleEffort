package io.github.cobbleeffort.encore;

import net.minecraft.ChatFormatting;
import net.minecraft.core.component.DataComponents;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.chat.Component;
import net.minecraft.world.item.EitherHolder;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.JukeboxPlayable;
import net.minecraft.world.item.TooltipFlag;
import net.minecraft.world.item.component.CustomData;
import org.jetbrains.annotations.Nullable;

import java.util.List;

/**
 * A disc burned at the Recording Studio. It carries the placeholder jukebox song (so any jukebox takes it and "plays"
 * it, silently, for an hour at most) and, in its custom data, the track: the SHA-1 of the uploaded file, its format,
 * size, length, title and artist. The server stops the jukebox when the track ends; clients stream the file.
 */
public final class BurnedDiscItem extends Item {
    public static final String KEY = "cobbleeffort_encore_track";

    public BurnedDiscItem(Properties properties) {
        super(properties.component(DataComponents.JUKEBOX_PLAYABLE, new JukeboxPlayable(new EitherHolder<>(Encore.BURNED_SONG), false)));
    }

    /** The track a disc carries. */
    public record Track(String id, String format, int size, int seconds, String title, String artist) {
        public CompoundTag save() {
            CompoundTag t = new CompoundTag();
            t.putString("id", id);
            t.putString("format", format);
            t.putInt("size", size);
            t.putInt("seconds", seconds);
            t.putString("title", title);
            t.putString("artist", artist);
            return t;
        }

        static Track load(CompoundTag t) {
            return new Track(t.getString("id"), t.getString("format"), t.getInt("size"), t.getInt("seconds"),
                    t.getString("title"), t.getString("artist"));
        }

        public String label() {
            return artist.isBlank() ? title : artist + " - " + title;
        }
    }

    @Nullable
    public static Track track(ItemStack stack) {
        CustomData data = stack.get(DataComponents.CUSTOM_DATA);
        if (data == null) return null;
        CompoundTag tag = data.copyTag();
        if (!tag.contains(KEY)) return null;
        Track t = Track.load(tag.getCompound(KEY));
        return t.id().length() == 40 ? t : null;
    }

    public static ItemStack make(Track track) {
        ItemStack stack = new ItemStack(Encore.BURNED_DISC.get());
        CompoundTag tag = new CompoundTag();
        tag.put(KEY, track.save());
        stack.set(DataComponents.CUSTOM_DATA, CustomData.of(tag));
        return stack;
    }

    @Override
    public Component getName(ItemStack stack) {
        Track t = track(stack);
        return t == null ? super.getName(stack) : Component.translatable(Encore.MOD_ID + ".burned_disc.named", t.title());
    }

    @Override
    public void appendHoverText(ItemStack stack, TooltipContext context, List<Component> lines, TooltipFlag flag) {
        Track t = track(stack);
        if (t == null) {
            lines.add(Component.translatable(Encore.MOD_ID + ".burned_disc.empty").withStyle(ChatFormatting.GRAY));
            return;
        }
        lines.add(Component.literal(t.label()).withStyle(ChatFormatting.GRAY));
        lines.add(Component.literal(String.format("%d:%02d  %s", t.seconds() / 60, t.seconds() % 60,
                t.format().toUpperCase())).withStyle(ChatFormatting.DARK_GRAY));
    }
}
