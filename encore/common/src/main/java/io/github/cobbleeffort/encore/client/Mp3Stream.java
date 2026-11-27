package io.github.cobbleeffort.encore.client;

import javazoom.jl.decoder.Bitstream;
import javazoom.jl.decoder.Decoder;
import javazoom.jl.decoder.Header;
import javazoom.jl.decoder.SampleBuffer;
import net.minecraft.client.sounds.AudioStream;
import org.lwjgl.BufferUtils;

import javax.sound.sampled.AudioFormat;
import java.io.BufferedInputStream;
import java.io.IOException;
import java.io.InputStream;
import java.nio.ByteBuffer;

/**
 * An MP3 decoded with JLayer into 16-bit MONO PCM (Minecraft only places mono sounds in the world: a stereo stream
 * would be heard at full volume everywhere), starting `skip` seconds in (frames before that are skipped undecoded).
 */
public final class Mp3Stream implements AudioStream {
    private final Bitstream bits;
    private final Decoder decoder = new Decoder();
    private final AudioFormat format;
    private Header pending;                 // a frame read (to learn the format) but not decoded yet
    private short[] left = new short[0];
    private int leftPos;
    private boolean done;

    public Mp3Stream(InputStream in, double skip) throws IOException {
        bits = new Bitstream(new BufferedInputStream(in, 1 << 16));
        try {
            Header h = bits.readFrame();
            if (h == null) throw new IOException("Not an MP3 file");
            format = new AudioFormat(h.frequency(), 16, 1, true, false);
            long frames = (long) (skip * 1000.0 / h.ms_per_frame());
            while (frames-- > 0 && h != null) {
                bits.closeFrame();
                h = bits.readFrame();
            }
            pending = h;
            done = h == null;
        } catch (javazoom.jl.decoder.BitstreamException e) {
            throw new IOException(e);
        }
    }

    @Override
    public AudioFormat getFormat() {
        return format;
    }

    /** The next decoded frame as mono samples, or null at the end. */
    private short[] frame() throws IOException {
        try {
            Header h = pending != null ? pending : bits.readFrame();
            pending = null;
            if (h == null) return null;
            SampleBuffer out = (SampleBuffer) decoder.decodeFrame(h, bits);
            bits.closeFrame();
            short[] buf = out.getBuffer();
            int n = out.getBufferLength();
            int ch = Math.max(1, decoder.getOutputChannels());
            short[] mono = new short[n / ch];
            for (int i = 0; i < mono.length; i++) {
                int sum = 0;
                for (int c = 0; c < ch; c++) sum += buf[i * ch + c];
                mono[i] = (short) (sum / ch);
            }
            return mono;
        } catch (Exception e) {                // a damaged frame ends the song rather than the game
            return null;
        }
    }

    @Override
    public ByteBuffer read(int size) throws IOException {
        ByteBuffer out = BufferUtils.createByteBuffer(size);
        while (out.remaining() >= 2 && !done) {
            if (leftPos >= left.length) {
                short[] f = frame();
                if (f == null) {
                    done = true;
                    break;
                }
                left = f;
                leftPos = 0;
            }
            while (leftPos < left.length && out.remaining() >= 2) out.putShort(left[leftPos++]);
        }
        out.flip();
        return out;
    }

    @Override
    public void close() throws IOException {
        try {
            bits.close();
        } catch (Exception e) {
            throw new IOException(e);
        }
    }
}
