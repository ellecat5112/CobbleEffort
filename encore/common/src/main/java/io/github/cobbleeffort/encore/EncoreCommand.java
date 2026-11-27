package io.github.cobbleeffort.encore;

import com.mojang.brigadier.arguments.StringArgumentType;
import com.mojang.brigadier.context.CommandContext;
import dev.architectury.event.events.common.CommandRegistrationEvent;
import net.minecraft.commands.CommandSourceStack;
import net.minecraft.commands.Commands;
import net.minecraft.commands.SharedSuggestionProvider;
import net.minecraft.commands.arguments.EntityArgument;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerPlayer;

import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;
import java.util.stream.Stream;

/**
 * /encore (ops): tracks (list the world's burned songs), import <file> [title] (burn a file from
 * <world>/cobbleeffort_encore/import/ into the store and give its disc to you), disc <id> [player] (a disc for a
 * stored song), delete <id>.
 */
public final class EncoreCommand {
    private EncoreCommand() {
    }

    static void init() {
        CommandRegistrationEvent.EVENT.register((dispatcher, registry, selection) -> dispatcher.register(
                Commands.literal("encore").requires(src -> src.hasPermission(2))
                        .then(Commands.literal("tracks").executes(EncoreCommand::tracks))
                        .then(Commands.literal("import")
                                .then(Commands.argument("file", StringArgumentType.string()).suggests((c, b) -> SharedSuggestionProvider.suggest(files(), b))
                                        .executes(ctx -> importFile(ctx, null))
                                        .then(Commands.argument("title", StringArgumentType.greedyString())
                                                .executes(ctx -> importFile(ctx, StringArgumentType.getString(ctx, "title"))))))
                        .then(Commands.literal("disc")
                                .then(Commands.argument("id", StringArgumentType.word()).suggests((c, b) -> SharedSuggestionProvider.suggest(Tracks.all().keySet(), b))
                                        .executes(ctx -> disc(ctx, ctx.getSource().getPlayerOrException()))
                                        .then(Commands.argument("player", EntityArgument.player())
                                                .executes(ctx -> disc(ctx, EntityArgument.getPlayer(ctx, "player"))))))
                        .then(Commands.literal("delete")
                                .then(Commands.argument("id", StringArgumentType.word()).suggests((c, b) -> SharedSuggestionProvider.suggest(Tracks.all().keySet(), b))
                                        .executes(EncoreCommand::delete)))));
    }

    private static List<String> files() {
        List<String> out = new ArrayList<>();
        if (Tracks.dir() == null) return out;
        try (Stream<Path> s = Files.list(Tracks.importDir())) {
            s.map(p -> p.getFileName().toString()).filter(n -> n.toLowerCase().matches(".*\\.(mp3|ogg)")).forEach(out::add);
        } catch (Exception ignored) {
        }
        return out;
    }

    private static int tracks(CommandContext<CommandSourceStack> ctx) {
        ctx.getSource().sendSuccess(() -> Component.literal(Tracks.all().size() + " burned songs:"), false);
        for (BurnedDiscItem.Track t : Tracks.all().values()) {
            ctx.getSource().sendSuccess(() -> Component.literal("  " + t.id().substring(0, 10) + "  " + t.label() + "  ("
                    + t.seconds() / 60 + ":" + String.format("%02d", t.seconds() % 60) + ", " + t.size() / 1024 + " KB)"), false);
        }
        return Tracks.all().size();
    }

    private static int importFile(CommandContext<CommandSourceStack> ctx, String title) {
        String name = StringArgumentType.getString(ctx, "file");
        try {
            Path base = Tracks.importDir().toAbsolutePath().normalize();
            Path f = base.resolve(name).normalize();
            if (!f.startsWith(base) || !Files.isRegularFile(f)) {
                ctx.getSource().sendFailure(Component.literal("No file " + name + " in " + Tracks.importDir()));
                return 0;
            }
            byte[] data = Files.readAllBytes(f);
            String format = AudioInfo.format(data);
            if (format == null) {
                ctx.getSource().sendFailure(Component.literal(name + " isn't an MP3 or OGG file."));
                return 0;
            }
            String[] tags = AudioInfo.tags(data);
            String t = title != null ? title : !tags[0].isBlank() ? tags[0] : name.replaceAll("\\.[^.]+$", "");
            BurnedDiscItem.Track track = Tracks.add(data, format, t, tags[1], ctx.getSource().getTextName());
            ctx.getSource().sendSuccess(() -> Component.literal("Stored " + track.label() + " as " + track.id() + " ("
                    + track.seconds() + " s)."), true);
            if (ctx.getSource().getEntity() instanceof ServerPlayer p) give(p, track);
            return 1;
        } catch (Exception e) {
            ctx.getSource().sendFailure(Component.literal("Import failed: " + e.getMessage()));
            return 0;
        }
    }

    private static int disc(CommandContext<CommandSourceStack> ctx, ServerPlayer p) {
        String id = StringArgumentType.getString(ctx, "id");
        BurnedDiscItem.Track t = find(id);
        if (t == null) {
            ctx.getSource().sendFailure(Component.literal("No burned song " + id + " (see /encore tracks)."));
            return 0;
        }
        give(p, t);
        ctx.getSource().sendSuccess(() -> Component.literal("Gave " + p.getGameProfile().getName() + " a disc of " + t.label() + "."), true);
        return 1;
    }

    private static int delete(CommandContext<CommandSourceStack> ctx) {
        BurnedDiscItem.Track t = find(StringArgumentType.getString(ctx, "id"));
        try {
            if (t != null && Tracks.remove(t.id())) {
                ctx.getSource().sendSuccess(() -> Component.literal("Deleted " + t.label() + " (its discs go silent)."), true);
                return 1;
            }
        } catch (Exception e) {
            ctx.getSource().sendFailure(Component.literal("Delete failed: " + e.getMessage()));
            return 0;
        }
        ctx.getSource().sendFailure(Component.literal("No such burned song."));
        return 0;
    }

    private static BurnedDiscItem.Track find(String prefix) {
        for (BurnedDiscItem.Track t : Tracks.all().values()) if (t.id().startsWith(prefix.toLowerCase())) return t;
        return null;
    }

    private static void give(ServerPlayer p, BurnedDiscItem.Track t) {
        var stack = BurnedDiscItem.make(t);
        if (!p.getInventory().add(stack)) p.drop(stack, false);
    }
}
