package io.github.cobbleeffort.pokeizer;

import dev.architectury.networking.NetworkManager;
import dev.architectury.platform.Platform;
import dev.architectury.utils.Env;
import net.minecraft.network.RegistryFriendlyByteBuf;
import net.minecraft.network.codec.StreamCodec;
import net.minecraft.network.protocol.common.custom.CustomPacketPayload;

/**
 * Pokeizer's packets. Client to server: Upload (the voxel model, in chunks under the 32 KB serverbound limit),
 * Analyse (rig it and suggest a design), Create (the finished design), RequestFile (a creation asset it lacks).
 * Server to client: Reply (a design to edit, a result or an error), Manifest (every creation asset with its SHA-1)
 * and FileData (an asset's bytes).
 */
public final class Packets {
    public static final int CHUNK = 30_000;
    public static final int DOWN_CHUNK = 262_144;
    public static final int MAX_TEXT = 1 << 20;

    private Packets() {
    }

    static void init() {
        NetworkManager.registerReceiver(NetworkManager.Side.C2S, Upload.TYPE, Upload.CODEC, (p, ctx) -> ctx.queue(() -> Workshop.upload(ctx.getPlayer(), p)));
        NetworkManager.registerReceiver(NetworkManager.Side.C2S, Analyse.TYPE, Analyse.CODEC, (p, ctx) -> ctx.queue(() -> Workshop.analyse(ctx.getPlayer(), p)));
        NetworkManager.registerReceiver(NetworkManager.Side.C2S, Create.TYPE, Create.CODEC, (p, ctx) -> ctx.queue(() -> Workshop.create(ctx.getPlayer(), p.design())));
        NetworkManager.registerReceiver(NetworkManager.Side.C2S, RequestFile.TYPE, RequestFile.CODEC, (p, ctx) -> ctx.queue(() -> Sync.request(ctx.getPlayer(), p.path())));
        if (Platform.getEnvironment() == Env.SERVER) {      // (the client registers these with its receivers)
            NetworkManager.registerS2CPayloadType(Reply.TYPE, Reply.CODEC);
            NetworkManager.registerS2CPayloadType(Manifest.TYPE, Manifest.CODEC);
            NetworkManager.registerS2CPayloadType(FileData.TYPE, FileData.CODEC);
        }
    }

    private static <T extends CustomPacketPayload> CustomPacketPayload.Type<T> typeOf(String name) {
        return new CustomPacketPayload.Type<>(Pokeizer.id(name));
    }

    public record Upload(int offset, int total, byte[] data) implements CustomPacketPayload {
        public static final Type<Upload> TYPE = typeOf("upload");
        public static final StreamCodec<RegistryFriendlyByteBuf, Upload> CODEC = StreamCodec.ofMember(Upload::write, Upload::new);

        Upload(RegistryFriendlyByteBuf b) {
            this(b.readVarInt(), b.readVarInt(), b.readByteArray(CHUNK));
        }

        void write(RegistryFriendlyByteBuf b) {
            b.writeVarInt(offset).writeVarInt(total);
            b.writeByteArray(data);
        }

        @Override
        public Type<? extends CustomPacketPayload> type() {
            return TYPE;
        }
    }

    /** Rig the uploaded model. kind: "" (decide) or a prefab; height in blocks (0 = suggest). */
    public record Analyse(String fileName, String kind, float height) implements CustomPacketPayload {
        public static final Type<Analyse> TYPE = typeOf("analyse");
        public static final StreamCodec<RegistryFriendlyByteBuf, Analyse> CODEC = StreamCodec.ofMember(Analyse::write, Analyse::new);

        Analyse(RegistryFriendlyByteBuf b) {
            this(b.readUtf(256), b.readUtf(16), b.readFloat());
        }

        void write(RegistryFriendlyByteBuf b) {
            b.writeUtf(fileName, 256).writeUtf(kind, 16);
            b.writeFloat(height);
        }

        @Override
        public Type<? extends CustomPacketPayload> type() {
            return TYPE;
        }
    }

    public record Create(String design) implements CustomPacketPayload {
        public static final Type<Create> TYPE = typeOf("create");
        public static final StreamCodec<RegistryFriendlyByteBuf, Create> CODEC = StreamCodec.ofMember(Create::write, Create::new);

        Create(RegistryFriendlyByteBuf b) {
            this(b.readUtf(30_000));
        }

        void write(RegistryFriendlyByteBuf b) {
            b.writeUtf(design, 30_000);
        }

        @Override
        public Type<? extends CustomPacketPayload> type() {
            return TYPE;
        }
    }

    public record RequestFile(String path) implements CustomPacketPayload {
        public static final Type<RequestFile> TYPE = typeOf("request_file");
        public static final StreamCodec<RegistryFriendlyByteBuf, RequestFile> CODEC = StreamCodec.ofMember(RequestFile::write, RequestFile::new);

        RequestFile(RegistryFriendlyByteBuf b) {
            this(b.readUtf(512));
        }

        void write(RegistryFriendlyByteBuf b) {
            b.writeUtf(path, 512);
        }

        @Override
        public Type<? extends CustomPacketPayload> type() {
            return TYPE;
        }
    }

    /** DESIGN: text = {"design": ..., "summary": ...}; CREATED / ERROR / INFO: text = a message. */
    public record Reply(int code, String text) implements CustomPacketPayload {
        public static final int DESIGN = 0, CREATED = 1, ERROR = 2, INFO = 3;
        public static final Type<Reply> TYPE = typeOf("reply");
        public static final StreamCodec<RegistryFriendlyByteBuf, Reply> CODEC = StreamCodec.ofMember(Reply::write, Reply::new);

        Reply(RegistryFriendlyByteBuf b) {
            this(b.readVarInt(), b.readUtf(MAX_TEXT));
        }

        void write(RegistryFriendlyByteBuf b) {
            b.writeVarInt(code).writeUtf(text, MAX_TEXT);
        }

        @Override
        public Type<? extends CustomPacketPayload> type() {
            return TYPE;
        }
    }

    /** JSON {path: "sha1 size", ...} of every file in the creations' resource pack. */
    public record Manifest(String json) implements CustomPacketPayload {
        public static final Type<Manifest> TYPE = typeOf("manifest");
        public static final StreamCodec<RegistryFriendlyByteBuf, Manifest> CODEC = StreamCodec.ofMember(Manifest::write, Manifest::new);

        Manifest(RegistryFriendlyByteBuf b) {
            this(b.readUtf(MAX_TEXT));
        }

        void write(RegistryFriendlyByteBuf b) {
            b.writeUtf(json, MAX_TEXT);
        }

        @Override
        public Type<? extends CustomPacketPayload> type() {
            return TYPE;
        }
    }

    public record FileData(String path, int offset, int total, byte[] data) implements CustomPacketPayload {
        public static final Type<FileData> TYPE = typeOf("file_data");
        public static final StreamCodec<RegistryFriendlyByteBuf, FileData> CODEC = StreamCodec.ofMember(FileData::write, FileData::new);

        FileData(RegistryFriendlyByteBuf b) {
            this(b.readUtf(512), b.readVarInt(), b.readVarInt(), b.readByteArray(DOWN_CHUNK));
        }

        void write(RegistryFriendlyByteBuf b) {
            b.writeUtf(path, 512).writeVarInt(offset).writeVarInt(total);
            b.writeByteArray(data);
        }

        @Override
        public Type<? extends CustomPacketPayload> type() {
            return TYPE;
        }
    }
}
