package io.github.cobbleeffort.pokeizer;

import net.minecraft.world.level.GameRules;

/** Who may create, and how much. */
public final class PokeizerRules {
    /** Only operators may create (default: everyone). */
    public static final GameRules.Key<GameRules.BooleanValue> OPS_ONLY = GameRules.register("pokeizerOpsOnly",
            GameRules.Category.MISC, GameRules.BooleanValue.create(false));
    /** Creations per player (operators have no limit). */
    public static final GameRules.Key<GameRules.IntegerValue> PER_PLAYER = GameRules.register("pokeizerMaxPerPlayer",
            GameRules.Category.MISC, GameRules.IntegerValue.create(20));
    /** The most detail (voxels along the longest side) a creation may have. */
    public static final GameRules.Key<GameRules.IntegerValue> MAX_DETAIL = GameRules.register("pokeizerMaxDetail",
            GameRules.Category.MISC, GameRules.IntegerValue.create(64));

    private PokeizerRules() {
    }

    static void init() {
        // touching the class registers the rules
    }
}
