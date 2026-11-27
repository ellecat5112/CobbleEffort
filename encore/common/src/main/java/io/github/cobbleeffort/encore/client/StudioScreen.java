package io.github.cobbleeffort.encore.client;

import io.github.cobbleeffort.encore.AudioInfo;
import io.github.cobbleeffort.encore.Encore;
import net.minecraft.Util;
import net.minecraft.client.gui.GuiGraphics;
import net.minecraft.client.gui.components.Button;
import net.minecraft.client.gui.components.EditBox;
import net.minecraft.client.gui.screens.Screen;
import net.minecraft.core.BlockPos;
import net.minecraft.network.chat.Component;

import java.io.InputStream;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;
import java.util.stream.Stream;

/**
 * The Recording Studio's screen: the MP3 and OGG files in <game dir>/encore_music (a button opens the folder), a
 * title and an artist (filled from the file's tags or name), and Burn. Not a pause screen, so a singleplayer world
 * keeps running while the song uploads.
 */
public final class StudioScreen extends Screen {
    private static final int ROWS = 6;
    private static final long MAX_BYTES = 64L * 1024 * 1024;
    private final BlockPos pos;
    private final List<Path> files = new ArrayList<>();
    private int page, selected = -1;
    private EditBox title, artist;
    private boolean autoFilled = true;
    private String local = "";

    public StudioScreen(BlockPos pos) {
        super(Component.translatable("block." + Encore.MOD_ID + ".recording_studio"));
        this.pos = pos;
    }

    @Override
    public boolean isPauseScreen() {
        return false;
    }

    private void scan() {
        files.clear();
        try (Stream<Path> s = Files.list(EncoreClient.musicDir())) {
            s.filter(p -> p.getFileName().toString().toLowerCase(Locale.ROOT).matches(".*\\.(mp3|ogg)"))
                    .sorted().forEach(files::add);
        } catch (Exception e) {
            local = "Couldn't read the encore_music folder: " + e.getMessage();
        }
        page = Math.min(page, Math.max(0, (files.size() - 1) / ROWS));
    }

    @Override
    protected void init() {
        scan();
        int x = width / 2 - 130, y = 40;
        for (int i = 0; i < ROWS; i++) {
            int row = i;
            int idx = page * ROWS + i;
            if (idx >= files.size()) break;
            String name = files.get(idx).getFileName().toString();
            if (name.length() > 38) name = name.substring(0, 36) + "...";
            addRenderableWidget(Button.builder(Component.literal((idx == selected ? "> " : "") + name), b -> select(page * ROWS + row))
                    .bounds(x, y + i * 22, 260, 20).build());
        }
        int ny = y + ROWS * 22 + 2;
        addRenderableWidget(Button.builder(Component.literal("<"), b -> {
            if (page > 0) { page--; rebuildWidgets(); }
        }).bounds(x, ny, 20, 20).build());
        addRenderableWidget(Button.builder(Component.literal(">"), b -> {
            if ((page + 1) * ROWS < files.size()) { page++; rebuildWidgets(); }
        }).bounds(x + 240, ny, 20, 20).build());
        String t = title != null ? title.getValue() : "", a = artist != null ? artist.getValue() : "";
        title = new EditBox(font, x + 50, ny + 26, 210, 18, Component.translatable(Encore.MOD_ID + ".studio.title"));
        title.setMaxLength(64);
        title.setValue(t);
        title.setResponder(v -> autoFilled = false);
        artist = new EditBox(font, x + 50, ny + 48, 210, 18, Component.translatable(Encore.MOD_ID + ".studio.artist"));
        artist.setMaxLength(64);
        artist.setValue(a);
        artist.setResponder(v -> autoFilled = false);
        addRenderableWidget(title);
        addRenderableWidget(artist);
        int by = ny + 72;
        addRenderableWidget(Button.builder(Component.translatable(Encore.MOD_ID + ".studio.burn"), b -> burn())
                .bounds(x, by, 84, 20).build());
        addRenderableWidget(Button.builder(Component.translatable(Encore.MOD_ID + ".studio.folder"), b -> {
            try {
                Util.getPlatform().openFile(EncoreClient.musicDir().toFile());
            } catch (Exception e) {
                local = e.getMessage();
            }
        }).bounds(x + 88, by, 84, 20).build());
        addRenderableWidget(Button.builder(Component.translatable(Encore.MOD_ID + ".studio.refresh"), b -> rebuildWidgets())
                .bounds(x + 176, by, 84, 20).build());
    }

    private void select(int idx) {
        selected = idx;
        local = "";
        if (autoFilled || title.getValue().isBlank()) {
            Path f = files.get(idx);
            String[] tags = {"", ""};
            try (InputStream in = Files.newInputStream(f)) {
                tags = AudioInfo.tags(in.readNBytes(512 * 1024));
            } catch (Exception ignored) {
            }
            title.setValue(!tags[0].isBlank() ? tags[0] : f.getFileName().toString().replaceAll("\\.[^.]+$", ""));
            artist.setValue(tags[1]);
            autoFilled = true;
        }
        rebuildWidgets();
    }

    private void burn() {
        if (EncoreClient.upload != null) return;
        if (selected < 0 || selected >= files.size()) {
            local = "Pick a song first.";
            return;
        }
        try {
            Path f = files.get(selected);
            if (Files.size(f) > MAX_BYTES) {
                local = "That file is over 64 MB.";
                return;
            }
            byte[] data = Files.readAllBytes(f);
            String format = AudioInfo.format(data);
            if (format == null) {
                local = "That isn't an MP3 or OGG file.";
                return;
            }
            local = "";
            String t = title.getValue().isBlank() ? f.getFileName().toString().replaceAll("\\.[^.]+$", "") : title.getValue();
            EncoreClient.burn(data, format, t, artist.getValue());
        } catch (Exception e) {
            local = "Couldn't read the file: " + e.getMessage();
        }
    }

    @Override
    public void render(GuiGraphics g, int mouseX, int mouseY, float partialTick) {
        super.render(g, mouseX, mouseY, partialTick);
        int x = width / 2 - 130;
        g.drawCenteredString(font, getTitle(), width / 2, 14, 0xFFFFFF);
        if (files.isEmpty()) {
            g.drawCenteredString(font, Component.translatable(Encore.MOD_ID + ".studio.empty"), width / 2, 50, 0xBBBBBB);
            g.drawCenteredString(font, Component.literal(".minecraft/encore_music"), width / 2, 62, 0x88CCFF);
        } else {
            g.drawString(font, Component.translatable(Encore.MOD_ID + ".studio.pick"), x, 28, 0xBBBBBB);
        }
        int ny = 40 + ROWS * 22 + 2;
        int pages = Math.max(1, (files.size() + ROWS - 1) / ROWS);
        g.drawCenteredString(font, (page + 1) + " / " + pages, width / 2, ny + 6, 0xBBBBBB);
        g.drawString(font, Component.translatable(Encore.MOD_ID + ".studio.title"), x, ny + 31, 0xDDDDDD);
        g.drawString(font, Component.translatable(Encore.MOD_ID + ".studio.artist"), x, ny + 53, 0xDDDDDD);
        int sy = ny + 98;
        String msg = !local.isEmpty() ? local : EncoreClient.status;
        if (!msg.isEmpty()) g.drawCenteredString(font, msg, width / 2, sy, 0xFFE070);
        if (EncoreClient.upload != null || EncoreClient.progress > 0) {
            g.fill(x, sy + 12, x + 260, sy + 18, 0xFF303030);
            g.fill(x, sy + 12, x + (int) (260 * Math.min(1, EncoreClient.progress)), sy + 18, 0xFF60D060);
        }
        g.drawCenteredString(font, Component.translatable(Encore.MOD_ID + ".studio.hint"), width / 2, sy + 26, 0x888888);
    }

    @Override
    public void onClose() {
        if (EncoreClient.upload == null) {
            EncoreClient.status = "";
            EncoreClient.progress = 0;
        }
        super.onClose();
    }
}
