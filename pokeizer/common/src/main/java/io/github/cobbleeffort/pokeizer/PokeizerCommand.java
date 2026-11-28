package io.github.cobbleeffort.pokeizer;

import com.mojang.brigadier.arguments.FloatArgumentType;
import com.mojang.brigadier.arguments.IntegerArgumentType;
import com.mojang.brigadier.arguments.StringArgumentType;
import com.mojang.brigadier.context.CommandContext;
import dev.architectury.event.events.common.CommandRegistrationEvent;
import io.github.cobbleeffort.pokeizer.pipeline.Design;
import io.github.cobbleeffort.pokeizer.pipeline.Designer;
import io.github.cobbleeffort.pokeizer.pipeline.Mesh;
import io.github.cobbleeffort.pokeizer.pipeline.ModelFile;
import io.github.cobbleeffort.pokeizer.pipeline.Rig;
import io.github.cobbleeffort.pokeizer.pipeline.Voxels;
import net.minecraft.commands.CommandSourceStack;
import net.minecraft.commands.Commands;
import net.minecraft.commands.SharedSuggestionProvider;
import net.minecraft.network.chat.Component;

import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;
import java.util.stream.Stream;

/**
 * /pokeizer list | info <id> | delete <id> (operators, or the creator) | import <file> [prefab] [detail] [height]
 * (operators: builds a creation from a model file in <world>/pokeizer/import/ with the builder's suggestions).
 */
public final class PokeizerCommand {
    private PokeizerCommand() {
    }

    static void init() {
        CommandRegistrationEvent.EVENT.register((dispatcher, registry, selection) -> dispatcher.register(
                Commands.literal("pokeizer")
                        .then(Commands.literal("list").executes(PokeizerCommand::list))
                        .then(Commands.literal("info").then(Commands.argument("id", StringArgumentType.word())
                                .suggests((c, b) -> SharedSuggestionProvider.suggest(Store.all().keySet(), b)).executes(PokeizerCommand::info)))
                        .then(Commands.literal("delete").then(Commands.argument("id", StringArgumentType.word())
                                .suggests((c, b) -> SharedSuggestionProvider.suggest(Store.all().keySet(), b)).executes(PokeizerCommand::delete)))
                        .then(Commands.literal("import").requires(s -> s.hasPermission(2))
                                .then(Commands.argument("file", StringArgumentType.string()).suggests((c, b) -> SharedSuggestionProvider.suggest(files(), b))
                                        .executes(ctx -> importFile(ctx, "", 40, 0))
                                        .then(Commands.argument("prefab", StringArgumentType.word())
                                                .suggests((c, b) -> SharedSuggestionProvider.suggest(List.of("auto", "biped", "quadruped", "floater", "serpent"), b))
                                                .executes(ctx -> importFile(ctx, StringArgumentType.getString(ctx, "prefab"), 40, 0))
                                                .then(Commands.argument("detail", IntegerArgumentType.integer(16, 96))
                                                        .executes(ctx -> importFile(ctx, StringArgumentType.getString(ctx, "prefab"), IntegerArgumentType.getInteger(ctx, "detail"), 0))
                                                        .then(Commands.argument("height", FloatArgumentType.floatArg(0.1f, 64f))
                                                                .executes(ctx -> importFile(ctx, StringArgumentType.getString(ctx, "prefab"),
                                                                        IntegerArgumentType.getInteger(ctx, "detail"), FloatArgumentType.getFloat(ctx, "height"))))))))));
    }

    private static List<String> files() {
        List<String> out = new ArrayList<>();
        if (Store.root() == null) return out;
        try (Stream<Path> s = Files.list(Store.importDir())) {
            s.map(p -> p.getFileName().toString()).filter(n -> ModelFile.unsupported(n) == null).forEach(n -> out.add("\"" + n + "\""));
        } catch (Exception ignored) {
        }
        return out;
    }

    private static int list(CommandContext<CommandSourceStack> ctx) {
        ctx.getSource().sendSuccess(() -> Component.literal(Store.all().size() + " Pokeizer creations:"), false);
        for (Store.Entry e : Store.all().values()) {
            boolean live = Workshop.species("pokeizer:" + e.id()) != null;
            ctx.getSource().sendSuccess(() -> Component.literal("  #" + e.dex() + " " + e.name() + " (pokeizer:" + e.id() + ") by " + e.by()
                    + (live ? "" : "  [joins after a restart]")), false);
        }
        return Store.all().size();
    }

    private static int info(CommandContext<CommandSourceStack> ctx) {
        String id = StringArgumentType.getString(ctx, "id");
        Design d = Store.design(id);
        if (d == null) {
            ctx.getSource().sendFailure(Component.literal("No creation " + id + "."));
            return 0;
        }
        String evo = d.evolution == null ? "" : ", evolves into " + d.evolution.species + " (" + d.evolution.method + ")";
        String pre = d.preEvolution == null ? "" : ", evolves from " + d.preEvolution.species;
        ctx.getSource().sendSuccess(() -> Component.literal(d.name + ": " + String.join("/", d.types) + ", " + d.kind + ", "
                + d.height + " blocks, stats " + java.util.Arrays.toString(d.stats) + " (" + d.total() + "), abilities "
                + String.join(", ", d.abilities) + (d.hidden.isBlank() ? "" : " / hidden " + d.hidden) + ", "
                + d.levelMoves.size() + " level-up moves" + evo + pre), false);
        return 1;
    }

    private static int delete(CommandContext<CommandSourceStack> ctx) {
        String id = StringArgumentType.getString(ctx, "id");
        Store.Entry e = Store.get(id);
        if (e == null) {
            ctx.getSource().sendFailure(Component.literal("No creation " + id + "."));
            return 0;
        }
        if (!ctx.getSource().hasPermission(2) && !ctx.getSource().getTextName().equals(e.by())) {
            ctx.getSource().sendFailure(Component.literal("Only operators or " + e.by() + " may delete it."));
            return 0;
        }
        try {
            Store.delete(id);
            Sync.broadcast(ctx.getSource().getServer());
            ctx.getSource().sendSuccess(() -> Component.literal("Deleted " + e.name() + " (gone after the next restart)."), true);
            return 1;
        } catch (Exception ex) {
            ctx.getSource().sendFailure(Component.literal("Delete failed: " + ex.getMessage()));
            return 0;
        }
    }

    private static int importFile(CommandContext<CommandSourceStack> ctx, String prefab, int detail, float height) {
        String name = StringArgumentType.getString(ctx, "file");
        CommandSourceStack src = ctx.getSource();
        try {
            Path base = Store.importDir().toAbsolutePath().normalize();
            Path f = base.resolve(name).normalize();
            if (!f.startsWith(base) || !Files.isRegularFile(f)) {
                src.sendFailure(Component.literal("No file " + name + " in " + base));
                return 0;
            }
            Mesh m = ModelFile.load(name, Files.readAllBytes(f), p -> {
                Path q = f.resolveSibling(p).normalize();
                try {
                    return q.startsWith(base) ? Files.readAllBytes(q) : null;
                } catch (Exception e) {
                    return null;
                }
            });
            m.orient(ModelFile.defaultUp(name), 0, false);
            Voxels v = Voxels.of(m, detail, 20);
            Rig.Kind kind = prefab.isEmpty() || prefab.equals("auto") ? null : Rig.Kind.parse(prefab);
            Rig rig = Rig.of(v, "creation", kind);
            Design d = Designer.suggest(rig, name, height, Workshop.KNOWN);
            Workshop.uniqueName(d);
            src.sendSuccess(() -> Component.literal("Rigged " + name + ": " + rig.summary + ". Building " + d.name + "..."), false);
            Workshop.build(src.getServer(), d, v, src.getTextName(), msg -> src.sendFailure(Component.literal(msg)),
                    msg -> src.sendSuccess(() -> Component.literal(msg), true), busy -> {
                    });
            return 1;
        } catch (Exception e) {
            src.sendFailure(Component.literal("Import failed: " + e.getMessage()));
            return 0;
        }
    }
}
