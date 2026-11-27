package io.github.cobbleeffort.encore;

import net.minecraft.world.level.GameRules;

/** Encore's game rules: whether players may burn their own songs at the Recording Studio, and the largest file. */
public final class EncoreRules {
    public static final GameRules.Key<GameRules.BooleanValue> UPLOADS = GameRules.register("encoreUploads",
            GameRules.Category.MISC, GameRules.BooleanValue.create(true));
    public static final GameRules.Key<GameRules.IntegerValue> MAX_UPLOAD_MB = GameRules.register("encoreMaxUploadMb",
            GameRules.Category.MISC, GameRules.IntegerValue.create(24));

    private EncoreRules() {
    }

    static void init() {
        // touching the class registers the rules
    }
}
