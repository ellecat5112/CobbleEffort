package io.github.cobbleeffort.pokeizer;

import com.mojang.serialization.MapCodec;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.context.BlockPlaceContext;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.HorizontalDirectionalBlock;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.phys.BlockHitResult;

import java.util.function.Consumer;

/** The Pokeizer: using it opens the Pokeizer screen (client side), which reads model files from the player's
 *  pokeizer_models folder. */
public final class PokeizerBlock extends HorizontalDirectionalBlock {
    public static final MapCodec<PokeizerBlock> CODEC = simpleCodec(PokeizerBlock::new);
    /** Set by the client init, so the block never loads client classes on a server. */
    public static Consumer<BlockPos> screenOpener = pos -> {
    };

    public PokeizerBlock(Properties properties) {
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

    @Override
    protected InteractionResult useWithoutItem(BlockState state, Level level, BlockPos pos, Player player, BlockHitResult hit) {
        if (level.isClientSide) screenOpener.accept(pos);
        return InteractionResult.sidedSuccess(level.isClientSide);
    }
}
