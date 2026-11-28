package io.github.cobbleeffort.pokeizer;

import com.cobblemon.mod.common.api.abilities.Abilities;
import com.cobblemon.mod.common.api.moves.Moves;
import com.cobblemon.mod.common.api.pokemon.PokemonSpecies;
import com.cobblemon.mod.common.api.types.ElementalTypes;
import com.cobblemon.mod.common.pokemon.Species;
import com.google.gson.JsonObject;
import dev.architectury.event.events.common.PlayerEvent;
import dev.architectury.networking.NetworkManager;
import io.github.cobbleeffort.pokeizer.pipeline.Design;
import io.github.cobbleeffort.pokeizer.pipeline.Designer;
import io.github.cobbleeffort.pokeizer.pipeline.ModelBuilder;
import io.github.cobbleeffort.pokeizer.pipeline.Rig;
import io.github.cobbleeffort.pokeizer.pipeline.SpeciesWriter;
import io.github.cobbleeffort.pokeizer.pipeline.Voxels;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.entity.player.Player;

import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.UUID;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;

/**
 * The server half of the Pokeizer: receives a player's voxel model, rigs it and suggests a design (on a worker
 * thread, so the game never stalls), then checks the finished design against Cobblemon's registries and builds the
 * creation's assets and data into the world's store.
 */
public final class Workshop {
    static final int MAX_UPLOAD = 4 << 20;
    private static final ExecutorService WORKER = Executors.newSingleThreadExecutor(r -> {
        Thread t = new Thread(r, "Pokeizer worker");
        t.setDaemon(true);
        return t;
    });

    private static final class Session {
        byte[] data;
        int received;
        Voxels voxels;
        String fileName = "";
        boolean busy;
    }

    private static final Map<UUID, Session> SESSIONS = new HashMap<>();

    private Workshop() {
    }

    static void init() {
        PlayerEvent.PLAYER_QUIT.register(p -> SESSIONS.remove(p.getUUID()));
    }

    /** What Cobblemon knows on this server. */
    public static final Designer.Known KNOWN = new Designer.Known() {
        @Override
        public boolean move(String id) {
            return id != null && id.matches("[a-z0-9]+") && Moves.getByName(id) != null;
        }

        @Override
        public boolean ability(String id) {
            return id != null && id.matches("[a-z0-9]+") && Abilities.get(id) != null;
        }

        @Override
        public int bst(String species) {
            Species s = species(species);
            if (s == null) return -1;
            int t = 0;
            for (int v : s.getBaseStats().values()) t += v;
            return t;
        }
    };

    static Species species(String id) {
        try {
            return PokemonSpecies.getByIdentifier(ResourceLocation.parse(id.contains(":") ? id : "cobblemon:" + id));
        } catch (Exception e) {
            return null;
        }
    }

    /** Whether a species exists now or will after the restart (another creation). */
    static boolean speciesExists(String id) {
        if (id == null || id.isBlank()) return false;
        if (id.startsWith(ModelBuilder.NS + ":") && Store.get(id.substring(ModelBuilder.NS.length() + 1)) != null) return true;
        return species(id) != null;
    }

    static boolean itemExists(String id) {
        try {
            return id != null && BuiltInRegistries.ITEM.containsKey(ResourceLocation.parse(id));
        } catch (Exception e) {
            return false;
        }
    }

    static void reply(Player p, int code, String text) {
        if (p instanceof ServerPlayer sp) NetworkManager.sendToPlayer(sp, new Packets.Reply(code, text));
    }

    /** Whether this player may create now (an error message, or null). */
    static String mayCreate(Player p) {
        if (!(p instanceof ServerPlayer sp)) return "Players only.";
        MinecraftServer server = sp.server;
        boolean op = sp.hasPermissions(2);
        if (server.getGameRules().getBoolean(PokeizerRules.OPS_ONLY) && !op) return "Only operators may use the Pokeizer on this server.";
        int max = server.getGameRules().getInt(PokeizerRules.PER_PLAYER);
        if (!op && max >= 0 && Store.count(sp.getGameProfile().getName()) >= max)
            return "You already have " + max + " creations (the pokeizerMaxPerPlayer rule).";
        return null;
    }

    static void upload(Player p, Packets.Upload u) {
        Session s = SESSIONS.computeIfAbsent(p.getUUID(), k -> new Session());
        if (u.total() <= 0 || u.total() > MAX_UPLOAD) {
            reply(p, Packets.Reply.ERROR, "The model is too big to send (" + u.total() / 1024 + " KB).");
            return;
        }
        if (u.offset() == 0) {
            s.data = new byte[u.total()];
            s.received = 0;
            s.voxels = null;
        }
        if (s.data == null || s.data.length != u.total() || u.offset() != s.received || u.offset() + u.data().length > u.total()) {
            reply(p, Packets.Reply.ERROR, "The upload got out of step: try again.");
            s.data = null;
            return;
        }
        System.arraycopy(u.data(), 0, s.data, u.offset(), u.data().length);
        s.received += u.data().length;
    }

    static void analyse(Player p, Packets.Analyse a) {
        Session s = SESSIONS.get(p.getUUID());
        String no = mayCreate(p);
        if (no != null) {
            reply(p, Packets.Reply.ERROR, no);
            return;
        }
        if (s == null || s.data == null || s.received < s.data.length) {
            reply(p, Packets.Reply.ERROR, "The model hasn't arrived yet.");
            return;
        }
        if (s.busy) return;
        s.busy = true;
        s.fileName = a.fileName();
        byte[] data = s.data;
        int maxDetail = ((ServerPlayer) p).server.getGameRules().getInt(PokeizerRules.MAX_DETAIL);
        MinecraftServer server = ((ServerPlayer) p).server;
        WORKER.execute(() -> {
            String err = null;
            JsonObject out = new JsonObject();
            try {
                Voxels v = Voxels.decode(data);
                if (Math.max(v.nx, Math.max(v.ny, v.nz)) > maxDetail + 2) throw new IllegalArgumentException("Too much detail for this server (pokeizerMaxDetail " + maxDetail + ").");
                Rig rig = Rig.of(v, "creation", Rig.Kind.parse(a.kind()));
                Design d = Designer.suggest(rig, a.fileName(), a.height(), KNOWN);
                uniqueName(d);
                s.voxels = v;
                out.add("design", ModelBuilder.GSON.toJsonTree(d));
                out.addProperty("summary", rig.summary + (rig.backwards ? " - it may be facing backwards: try Turn 180" : ""));
            } catch (Exception e) {
                err = "Couldn't read the model: " + e.getMessage();
            }
            String fe = err;
            server.execute(() -> {
                s.busy = false;
                if (fe != null) reply(p, Packets.Reply.ERROR, fe);
                else reply(p, Packets.Reply.DESIGN, out.toString());
            });
        });
    }

    /** Makes a suggested name free: "Dragon" -> "Dragon 2" when a Dragon exists. */
    static void uniqueName(Design d) {
        String id = freeId(d.id);
        if (!id.equals(d.id)) d.name = d.name + " " + id.substring(d.id.length());
        d.id = id;
    }

    /** An id no species uses yet (adds 2, 3... to the name). */
    static String freeId(String id) {
        String base = id;
        for (int n = 2; speciesExists(ModelBuilder.NS + ":" + id) || species("cobblemon:" + id) != null; n++) id = base + n;
        return id;
    }

    static void create(Player p, String json) {
        Session s = SESSIONS.get(p.getUUID());
        String no = mayCreate(p);
        if (no != null) {
            reply(p, Packets.Reply.ERROR, no);
            return;
        }
        if (s == null || s.voxels == null) {
            reply(p, Packets.Reply.ERROR, "Analyse a model first.");
            return;
        }
        if (s.busy) return;
        Design d;
        try {
            d = ModelBuilder.GSON.fromJson(json, Design.class);
        } catch (Exception e) {
            reply(p, Packets.Reply.ERROR, "Bad design: " + e.getMessage());
            return;
        }
        build(((ServerPlayer) p).server, d, s.voxels, p.getGameProfile().getName(), msg -> reply(p, Packets.Reply.ERROR, msg),
                msg -> reply(p, Packets.Reply.CREATED, msg), busy -> s.busy = busy);
    }

    /** Checks and builds a creation; reports on the server thread. */
    static void build(MinecraftServer server, Design d, Voxels v, String by, java.util.function.Consumer<String> fail,
                      java.util.function.Consumer<String> done, java.util.function.Consumer<Boolean> busy) {
        d.id = Designer.slug(d.name);
        if (Store.get(d.id) != null || species("cobblemon:" + d.id) != null || species(ModelBuilder.NS + ":" + d.id) != null) {
            fail.accept("The name " + d.name + " is taken: pick another.");
            return;
        }
        if (d.types != null) for (String t : d.types) if (ElementalTypes.get(t) == null) {
            fail.accept("Unknown type " + t + ".");
            return;
        }
        List<String> errors = Designer.check(d, KNOWN, Workshop::speciesExists, Workshop::itemExists);
        if (d.evolution != null && d.evolution.species.equals(ModelBuilder.NS + ":" + d.id)) errors.add("It can't evolve into itself.");
        if (!errors.isEmpty()) {
            fail.accept(String.join("\n", errors.subList(0, Math.min(8, errors.size()))));
            return;
        }
        busy.accept(true);
        int dex = Store.nextDex();
        WORKER.execute(() -> {
            String err = null;
            try {
                Rig.Kind kind = Rig.Kind.parse(d.kind);
                Rig rig = Rig.of(v, d.id, kind);
                float longest = Math.max(v.ny + rig.lift, Math.max(v.nx, v.nz));
                double scale = SpeciesWriter.scale(d, longest);
                ModelBuilder.Result model = ModelBuilder.build(rig, d.id, scale, 0.4f);
                var data = SpeciesWriter.data(d, dex, model.height, model.width, rig.kind, rig.names().contains("wing_left"));
                Store.save(d, dex, by, v.encode(), model.files, data);
                Pokeizer.LOG.info("Pokeizer: {} created {} (#{}, {} boxes)", by, d.name, dex, model.boxes);
            } catch (Exception e) {
                Pokeizer.LOG.error("Pokeizer: building {} failed", d.name, e);
                err = "Building it failed: " + e.getMessage();
            }
            String fe = err;
            server.execute(() -> {
                busy.accept(false);
                if (fe != null) fail.accept(fe);
                else {
                    done.accept(d.name + " (#" + dex + ") is saved! It joins the game when the world restarts "
                            + "(single player: Save and Quit, then open the world again; servers: restart).");
                    Sync.broadcast(server);
                }
            });
        });
    }

    /** All of a creation's checks and errors, for commands. */
    static List<String> problems(Design d) {
        return new ArrayList<>(Designer.check(d, KNOWN, Workshop::speciesExists, Workshop::itemExists));
    }
}
