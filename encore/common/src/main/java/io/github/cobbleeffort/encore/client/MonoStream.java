package io.github.cobbleeffort.encore.client;

import net.minecraft.client.sounds.AudioStream;
import org.lwjgl.BufferUtils;

import javax.sound.sampled.AudioFormat;
import java.io.IOException;
import java.nio.ByteBuffer;
import java.nio.ByteOrder;

/** Another stream (Minecraft's Ogg Vorbis decoder) folded to 16-bit mono and started `skip` seconds in. */
public final class MonoStream implements AudioStream {
    private final AudioStream in;
    private final int channels;
    private final AudioFormat format;

    public MonoStream(AudioStream in, double skip) throws IOException {
        this.in = in;
        AudioFormat f = in.getFormat();
        channels = Math.max(1, f.getChannels());
        format = new AudioFormat(f.getSampleRate(), 16, 1, true, false);
        long bytes = (long) (skip * f.getSampleRate()) * channels * 2;
        while (bytes > 0) {                                  // skip ahead
            ByteBuffer b = in.read((int) Math.min(bytes, 65536));
            if (!b.hasRemaining()) break;
            bytes -= b.remaining();
        }
    }

    @Override
    public AudioFormat getFormat() {
        return format;
    }

    @Override
    public ByteBuffer read(int size) throws IOException {
        ByteBuffer src = in.read(size * channels);
        src.order(ByteOrder.nativeOrder());
        ByteBuffer out = BufferUtils.createByteBuffer(src.remaining() / channels + 2);
        while (src.remaining() >= 2 * channels) {
            int sum = 0;
            for (int c = 0; c < channels; c++) sum += src.getShort();
            out.putShort((short) (sum / channels));
        }
        out.flip();
        return out;
    }

    @Override
    public void close() throws IOException {
        in.close();
    }
}
