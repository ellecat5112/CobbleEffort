package io.github.cobbleeffort.encore;

import com.mojang.serialization.MapCodec;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.network.chat.Component;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.ItemInteractionResult;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.context.BlockPlaceContext;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.HorizontalDirectionalBlock;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.phys.BlockHitResult;

import java.util.function.Consumer;

/**
 * The Recording Studio. Use it holding a Blank Disc (or a burned one, to burn over it): the client opens its screen,
 * which lists the MP3 and OGG files in the player's encore_music folder; the chosen song is uploaded to the server
 * (Uploads) and the disc in hand becomes a Burned Disc that plays it in any jukebox.
 */
public final class StudioBlock extends HorizontalDirectionalBlock {
    public static final MapCodec<StudioBlock> CODEC = simpleCodec(StudioBlock::new);
    /** Set by the client init, so the block never loads client classes on a server. */
    public static Consumer<BlockPos> screenOpener = pos -> {
    };

    public StudioBlock(Properties properties) {
        super(properties);
        registerDefaultState(stateDefinition.any().setValue(FACING, Direction.NORTH));
    }

    @Override
    protected MapCodec<? extends HorizontalDirectionalBlock> codec() {
        return CODEC;
    }

    @Override
    protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> builder) {
        builder.add(FACING);
    }

    @Override
    public BlockState getStateForPlacement(BlockPlaceContext ctx) {
        return defaultBlockState().setValue(FACING, ctx.getHorizontalDirection().getOpposite());
    }

    static boolean isDisc(ItemStack stack) {
        return stack.is(Encore.BLANK_DISC.get()) || stack.is(Encore.BURNED_DISC.get());
    }

    @Override
    protected ItemInteractionResult useItemOn(ItemStack stack, BlockState state, Level level, BlockPos pos, Player player,
                                              InteractionHand hand, BlockHitResult hit) {
        if (!isDisc(stack)) return ItemInteractionResult.PASS_TO_DEFAULT_BLOCK_INTERACTION;
        if (level.isClientSide) screenOpener.accept(pos);
        return ItemInteractionResult.sidedSuccess(level.isClientSide);
    }

    @Override
    protected InteractionResult useWithoutItem(BlockState state, Level level, BlockPos pos, Player player, BlockHitResult hit) {
        if (!level.isClientSide) {
            player.displayClientMessage(Component.translatable(Encore.MOD_ID + ".studio.need_disc"), true);
        }
        return InteractionResult.sidedSuccess(level.isClientSide);
    }
}
