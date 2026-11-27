package io.github.cobbleeffort.encore;

import dev.architectury.networking.NetworkManager;
import dev.architectury.platform.Platform;
import dev.architectury.utils.Env;
import net.minecraft.core.BlockPos;
import net.minecraft.network.RegistryFriendlyByteBuf;
import net.minecraft.network.codec.StreamCodec;
import net.minecraft.network.protocol.common.custom.CustomPacketPayload;

/**
 * Encore's packets. Uploading (client to server, in chunks under the 32 KB serverbound limit): UploadStart, then
 * UploadChunk after the server answers Status READY, then UploadEnd. Playing (server to client): PlayTrack when a
 * jukebox near the player plays a burned disc (with how far into the song it is), StopTrack, and TrackData chunks of a
 * file the client asked for with RequestTrack.
 */
public final class Packets {
    public static final int CHUNK = 30_000;           // upload chunk (serverbound payloads are capped at 32767 bytes)
    public static final int DOWN_CHUNK = 262_144;     // download chunk

    private Packets() {
    }

    static void init() {
        NetworkManager.registerReceiver(NetworkManager.Side.C2S, UploadStart.TYPE, UploadStart.CODEC, (p, ctx) -> ctx.queue(() -> Uploads.start(ctx.getPlayer(), p)));
        NetworkManager.registerReceiver(NetworkManager.Side.C2S, UploadChunk.TYPE, UploadChunk.CODEC, (p, ctx) -> ctx.queue(() -> Uploads.chunk(ctx.getPlayer(), p)));
        NetworkManager.registerReceiver(NetworkManager.Side.C2S, UploadEnd.TYPE, UploadEnd.CODEC, (p, ctx) -> ctx.queue(() -> Uploads.end(ctx.getPlayer())));
        NetworkManager.registerReceiver(NetworkManager.Side.C2S, RequestTrack.TYPE, RequestTrack.CODEC, (p, ctx) -> ctx.queue(() -> Radio.request(ctx.getPlayer(), p.id())));
        if (Platform.getEnvironment() == Env.SERVER) {      // (the client registers these with its receivers)
            NetworkManager.registerS2CPayloadType(Status.TYPE, Status.CODEC);
            NetworkManager.registerS2CPayloadType(PlayTrack.TYPE, PlayTrack.CODEC);
            NetworkManager.registerS2CPayloadType(StopTrack.TYPE, StopTrack.CODEC);
            NetworkManager.registerS2CPayloadType(TrackData.TYPE, TrackData.CODEC);
        }
    }

    private static <T extends CustomPacketPayload> CustomPacketPayload.Type<T> typeOf(String name) {
        return new CustomPacketPayload.Type<>(Encore.id(name));
    }

    public record UploadStart(String id, String format, int size, int seconds, String title, String artist) implements CustomPacketPayload {
        public static final Type<UploadStart> TYPE = typeOf("upload_start");
        public static final StreamCodec<RegistryFriendlyByteBuf, UploadStart> CODEC = StreamCodec.ofMember(UploadStart::write, UploadStart::new);

        UploadStart(RegistryFriendlyByteBuf b) {
            this(b.readUtf(64), b.readUtf(8), b.readVarInt(), b.readVarInt(), b.readUtf(128), b.readUtf(128));
        }

        void write(RegistryFriendlyByteBuf b) {
            b.writeUtf(id, 64).writeUtf(format, 8);
            b.writeVarInt(size).writeVarInt(seconds);
            b.writeUtf(title, 128).writeUtf(artist, 128);
        }

        @Override
        public Type<? extends CustomPacketPayload> type() {
            return TYPE;
        }
    }

    public record UploadChunk(byte[] data) implements CustomPacketPayload {
        public static final Type<UploadChunk> TYPE = typeOf("upload_chunk");
        public static final StreamCodec<RegistryFriendlyByteBuf, UploadChunk> CODEC = StreamCodec.ofMember(UploadChunk::write, UploadChunk::new);

        UploadChunk(RegistryFriendlyByteBuf b) {
            this(b.readByteArray(CHUNK));
        }

        void write(RegistryFriendlyByteBuf b) {
            b.writeByteArray(data);
        }

        @Override
        public Type<? extends CustomPacketPayload> type() {
            return TYPE;
        }
    }

    public record UploadEnd() implements CustomPacketPayload {
        public static final Type<UploadEnd> TYPE = typeOf("upload_end");
        public static final StreamCodec<RegistryFriendlyByteBuf, UploadEnd> CODEC = StreamCodec.unit(new UploadEnd());

        @Override
        public Type<? extends CustomPacketPayload> type() {
            return TYPE;
        }
    }

    public record RequestTrack(String id) implements CustomPacketPayload {
        public static final Type<RequestTrack> TYPE = typeOf("request_track");
        public static final StreamCodec<RegistryFriendlyByteBuf, RequestTrack> CODEC = StreamCodec.ofMember(RequestTrack::write, RequestTrack::new);

        RequestTrack(RegistryFriendlyByteBuf b) {
            this(b.readUtf(64));
        }

        void write(RegistryFriendlyByteBuf b) {
            b.writeUtf(id, 64);
        }

        @Override
        public Type<? extends CustomPacketPayload> type() {
            return TYPE;
        }
    }

    /** The server's answer to an upload: READY (send the chunks), DONE (burned; message = title), ERROR (message). */
    public record Status(int code, String message) implements CustomPacketPayload {
        public static final int READY = 0, DONE = 1, ERROR = 2;
        public static final Type<Status> TYPE = typeOf("status");
        public static final StreamCodec<RegistryFriendlyByteBuf, Status> CODEC = StreamCodec.ofMember(Status::write, Status::new);

        Status(RegistryFriendlyByteBuf b) {
            this(b.readVarInt(), b.readUtf(512));
        }

        void write(RegistryFriendlyByteBuf b) {
            b.writeVarInt(code).writeUtf(message, 512);
        }

        @Override
        public Type<? extends CustomPacketPayload> type() {
            return TYPE;
        }
    }

    public record PlayTrack(BlockPos pos, String id, String format, int size, String title, String artist, int elapsedTicks)
            implements CustomPacketPayload {
        public static final Type<PlayTrack> TYPE = typeOf("play_track");
        public static final StreamCodec<RegistryFriendlyByteBuf, PlayTrack> CODEC = StreamCodec.ofMember(PlayTrack::write, PlayTrack::new);

        PlayTrack(RegistryFriendlyByteBuf b) {
            this(b.readBlockPos(), b.readUtf(64), b.readUtf(8), b.readVarInt(), b.readUtf(128), b.readUtf(128), b.readVarInt());
        }

        void write(RegistryFriendlyByteBuf b) {
            b.writeBlockPos(pos).writeUtf(id, 64).writeUtf(format, 8);
            b.writeVarInt(size);
            b.writeUtf(title, 128).writeUtf(artist, 128);
            b.writeVarInt(elapsedTicks);
        }

        @Override
        public Type<? extends CustomPacketPayload> type() {
            return TYPE;
        }
    }

    public record StopTrack(BlockPos pos) implements CustomPacketPayload {
        public static final Type<StopTrack> TYPE = typeOf("stop_track");
        public static final StreamCodec<RegistryFriendlyByteBuf, StopTrack> CODEC = StreamCodec.ofMember(StopTrack::write, StopTrack::new);

        StopTrack(RegistryFriendlyByteBuf b) {
            this(b.readBlockPos());
        }

        void write(RegistryFriendlyByteBuf b) {
            b.writeBlockPos(pos);
        }

        @Override
        public Type<? extends CustomPacketPayload> type() {
            return TYPE;
        }
    }

    public record TrackData(String id, int offset, int total, byte[] data) implements CustomPacketPayload {
        public static final Type<TrackData> TYPE = typeOf("track_data");
        public static final StreamCodec<RegistryFriendlyByteBuf, TrackData> CODEC = StreamCodec.ofMember(TrackData::write, TrackData::new);

        TrackData(RegistryFriendlyByteBuf b) {
            this(b.readUtf(64), b.readVarInt(), b.readVarInt(), b.readByteArray(DOWN_CHUNK));
        }

        void write(RegistryFriendlyByteBuf b) {
            b.writeUtf(id, 64);
            b.writeVarInt(offset).writeVarInt(total);
            b.writeByteArray(data);
        }

        @Override
        public Type<? extends CustomPacketPayload> type() {
            return TYPE;
        }
    }
}
