"""Original stand-in tunes for CobbleEffort: Encore's discs.

Nothing here is copied from any real song: each tune is generated from its disc's seed and its voice's style
(tempo, mode, groove, timbre, register in encore_roster.py): a chord progression, a melody in phrases (verse A A, chorus B B,
with a repeated motif per section), bass, chords, arpeggios and drums for the groove, and a lead "singing" voice made
by additive formant synthesis (harmonics shaped by vowel formants, sung on "la", "na", "oo"... syllables, with
portamento and vibrato). The result is a mono 22.05 kHz signal of about 40 s (mono: Minecraft attenuates jukebox
audio by distance only for mono sounds), encoded to Ogg Vorbis by ffmpeg.

    python3 tools/encore/compose.py <out.ogg> <voice key> <song slug>     # one tune (also: --wav)
"""
from __future__ import annotations

import math
import subprocess
import sys
import zlib
from pathlib import Path

import numpy as np

SR = 22050
TARGET = 40.0                     # seconds, about

SCALES = {"major": [0, 2, 4, 5, 7, 9, 11], "minor": [0, 2, 3, 5, 7, 8, 10], "dorian": [0, 2, 3, 5, 7, 9, 10],
          "mixo": [0, 2, 4, 5, 7, 9, 10], "phrygian": [0, 1, 3, 5, 7, 8, 10], "harmonic": [0, 2, 3, 5, 7, 8, 11],
          "yo": [0, 2, 5, 7, 9], "insen": [0, 1, 5, 7, 10], "pmajor": [0, 2, 4, 7, 9], "pminor": [0, 3, 5, 7, 10]}
PARENT = {"yo": "major", "pmajor": "major", "insen": "phrygian", "pminor": "minor"}   # chords for pentatonic modes
MAJORISH = {"major", "mixo", "yo", "pmajor"}
PROGS_MAJOR = [[0, 4, 5, 3], [5, 3, 0, 4], [0, 5, 3, 4], [3, 4, 2, 5], [0, 3, 4, 4], [0, 4, 3, 3]]
PROGS_MINOR = [[0, 5, 2, 6], [0, 3, 6, 2], [5, 6, 0, 0], [0, 6, 5, 4], [0, 3, 4, 0], [0, 5, 3, 4]]
VOWELS = {"a": (800, 1200, 2600), "e": (480, 1900, 2600), "i": (300, 2300, 3000), "o": (500, 880, 2500),
          "u": (340, 760, 2400), "m": (280, 1000, 2300)}
SYLLABLES = ["la", "la", "na", "ra", "lu", "le", "lo", "da", "ya", "a", "o", "mi"]


def midi_hz(m):
    return 440.0 * 2 ** ((np.asarray(m, dtype=float) - 69) / 12)


class Song:
    def __init__(self, voice, slug, bpm, mode, groove):
        self.v, self.slug, self.bpm, self.mode, self.groove = voice, slug, bpm, mode, groove
        self.rng = np.random.default_rng(zlib.crc32(f"{voice['key']}/{slug}".encode()))
        self.beats = 3 if groove == "waltz" else 4
        self.beat = 60.0 / bpm
        bars = max(8, int(round(TARGET / (self.beat * self.beats))))
        self.bars = bars
        self.n = int((bars * self.beats * self.beat + 3.0) * SR)          # + a tail for the last notes to ring
        self.out = np.zeros(self.n)
        self.scale = SCALES[mode]
        self.chord_scale = SCALES[PARENT.get(mode, mode)]
        self.tonic = 50 + int(self.rng.integers(0, 12))                    # key: D3..C#4 (bass/chords around it)
        progs = PROGS_MAJOR if mode in MAJORISH else PROGS_MINOR
        self.verse = progs[int(self.rng.integers(len(progs)))]
        self.chorus = progs[int(self.rng.integers(len(progs)))]

    # --- time and pitch helpers -------------------------------------------------------------------------------------
    def t(self, bar, beat=0.0):
        return (bar * self.beats + beat) * self.beat

    def idx(self, seconds):
        return int(seconds * SR)

    def chord(self, degree, octave=0):
        """Triad on a degree of the chord scale, MIDI notes from the tonic."""
        s, n = self.chord_scale, len(self.chord_scale)
        out = []
        for k in (0, 2, 4):
            d = degree + k
            out.append(self.tonic + 12 * octave + s[d % n] + 12 * (d // n))
        return out

    def degree_note(self, d, centre):
        s, n = self.scale, len(self.scale)
        return centre + s[d % n] + 12 * (d // n)

    def add(self, sig, start):
        i = self.idx(start)
        if i >= self.n:
            return
        j = min(self.n, i + len(sig))
        self.out[i:j] += sig[: j - i]

    # --- instruments --------------------------------------------------------------------------------------------------
    def tone(self, midi, dur, kind="saw", amp=0.2, attack=0.01, release=0.08, decay=None, detune=0.0):
        n = int((dur + release) * SR)
        if n <= 0:
            return np.zeros(1)
        tt = np.arange(n) / SR
        f = float(midi_hz(midi))
        sig = np.zeros(n)
        if kind == "sine":
            sig = np.sin(2 * np.pi * f * tt)
        elif kind == "bell":
            for r, a, dk in ((1.0, 1.0, 1.6), (2.71, 0.45, 2.6), (5.05, 0.25, 4.0), (8.2, 0.1, 6.0)):
                sig += a * np.sin(2 * np.pi * f * r * tt) * np.exp(-tt * dk)
        else:
            top = int(min(40, 6000 / max(f, 1)))
            for k in range(1, max(2, top) + 1):
                if kind == "square" and k % 2 == 0:
                    continue
                tilt = 1.0 / k if kind in ("saw", "square") else 1.0 / k ** 2
                ph = 2 * np.pi * f * k * tt
                sig += tilt * np.sin(ph)
                if detune:
                    sig += tilt * np.sin(ph * (1 + detune))
            if detune:
                sig *= 0.5
        env = np.ones(n)
        a = max(1, int(attack * SR))
        env[:a] = np.linspace(0, 1, a)
        if decay:
            env *= np.exp(-tt / decay)
        r0 = int(dur * SR)
        if r0 < n:
            env[r0:] *= np.linspace(1, 0, n - r0)
        return amp * sig * env

    def noise(self, dur, amp, hp=0.0, decay=0.05):
        n = int(dur * SR)
        x = self.rng.standard_normal(n)
        if hp:
            x = np.diff(np.concatenate([[0.0], x])) * hp + x * (1 - hp)
        return amp * x * np.exp(-np.arange(n) / SR / decay)

    def kick(self, amp=0.9):
        n = int(0.32 * SR)
        tt = np.arange(n) / SR
        f = 48 + 110 * np.exp(-tt * 28)
        return amp * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 9)

    def snare(self, amp=0.45):
        a = self.noise(0.22, amp, hp=0.7, decay=0.06)
        b = self.tone(54, 0.08, "sine", amp * 0.6, release=0.04, decay=0.05)
        a[: len(b)] += b[: len(a)]
        return a

    def hat(self, amp=0.12, open_=False):
        return self.noise(0.25 if open_ else 0.05, amp, hp=1.0, decay=0.08 if open_ else 0.015)

    # --- the parts ------------------------------------------------------------------------------------------------------
    def progression(self, bar):
        sec = self.section(bar)
        prog = self.chorus if sec == "B" else self.verse
        return prog[bar % 4]

    def section(self, bar):
        if bar < 2:
            return "intro"
        if bar >= self.bars - 1:
            return "outro"
        return "AABB"[((bar - 2) // 4) % 4]

    def drums(self):
        g, b = self.groove, self.beats
        if g == "chant":
            for bar in range(self.bars):
                self.add(self.tone(38, 0.5, "sine", 0.35, release=0.3, decay=0.25), self.t(bar))
            return
        for bar in range(self.bars):
            sec = self.section(bar)
            if sec == "outro":
                self.add(self.kick(), self.t(bar))
                self.add(self.hat(0.1, True), self.t(bar))
                continue
            full = sec != "intro"
            for beat in range(b):
                s = self.t(bar, beat)
                if g == "waltz":
                    if beat == 0:
                        self.add(self.kick(0.6), s)
                    elif full:
                        self.add(self.hat(0.08), s)
                    continue
                if g == "trap":
                    if beat in (0,) or (beat == 2 and bar % 2):
                        self.add(self.kick(1.0), s)
                    if beat == 2 and full:
                        self.add(self.snare(0.5), s)
                    for k in range(4 if full else 2):
                        self.add(self.hat(0.07), s + k * self.beat / (4 if full else 2))
                    continue
                kick = beat in (0, 2) or g in ("electro", "disco", "metal") or (g == "march" and beat in (0, 2))
                if g == "ballad":
                    kick = beat == 0 or (beat == 2 and full)
                if kick:
                    self.add(self.kick(0.85 if g != "ballad" else 0.6), s)
                if beat in (1, 3) and full:
                    self.add(self.snare(0.4 if g != "ballad" else 0.25), s)
                if g == "swing":
                    self.add(self.hat(0.09), s)
                    if full:
                        self.add(self.hat(0.06), s + self.beat * 2 / 3)
                elif g == "metal":
                    for k in range(4):
                        self.add(self.hat(0.06), s + k * self.beat / 4)
                    if full:
                        self.add(self.kick(0.5), s + self.beat / 2)
                elif g == "march":
                    if full and beat == 3:
                        for k in range(4):
                            self.add(self.snare(0.18), s + k * self.beat / 4)
                else:
                    self.add(self.hat(0.1, g == "disco"), s + self.beat / 2)
                    if g in ("electro", "pop", "rock"):
                        self.add(self.hat(0.06), s)

    def bass(self):
        g = self.groove
        for bar in range(self.bars):
            ch = self.chord(self.progression(bar), -1)
            root = ch[0] - 12 if ch[0] > 45 else ch[0]
            if self.section(bar) == "outro":
                root = self.tonic - 24
                self.add(self.tone(root, self.beat * self.beats, "saw", 0.28, release=0.6), self.t(bar))
                continue
            if g in ("ballad", "chant"):
                self.add(self.tone(root, self.beat * self.beats * 0.95, "sine" if g == "chant" else "saw", 0.3,
                                   attack=0.05, release=0.2), self.t(bar))
            elif g == "waltz":
                self.add(self.tone(root, self.beat * 0.9, "saw", 0.28), self.t(bar))
            elif g == "swing":
                walk = [root, ch[1] - 12, ch[2] - 12, root + 11 if bar % 2 else root + 2]
                for k, m in enumerate(walk):
                    self.add(self.tone(m, self.beat * 0.85, "saw", 0.26), self.t(bar, k))
            elif g == "trap":
                self.add(self.tone(root - 12, self.beat * 3.5, "sine", 0.55, release=0.3), self.t(bar))
            elif g == "metal":
                for k in range(self.beats * 4):
                    self.add(self.tone(root, self.beat / 4 * 0.8, "saw", 0.22), self.t(bar, k / 4))
            elif g == "electro":
                for k in range(self.beats):
                    self.add(self.tone(root, self.beat * 0.45, "square", 0.26), self.t(bar, k + 0.5))
            elif g == "disco":
                for k in range(self.beats * 2):
                    self.add(self.tone(root + (12 if k % 2 else 0), self.beat * 0.4, "saw", 0.26), self.t(bar, k / 2))
            elif g == "march":
                for k, m in enumerate((root, root + 7, root, root + 7)):
                    self.add(self.tone(m, self.beat * 0.7, "saw", 0.26), self.t(bar, k))
            else:                                                      # pop, rock: driving 8ths
                for k in range(self.beats * 2):
                    self.add(self.tone(root, self.beat * 0.42, "saw", 0.24), self.t(bar, k / 2))

    def chords(self):
        g = self.groove
        for bar in range(self.bars):
            deg = self.progression(bar)
            ch = self.chord(deg if self.section(bar) != "outro" else 0, 0)
            span = self.beat * self.beats
            if g == "chant":
                for m in (self.tonic - 12, self.tonic - 5):                # drone: tonic and fifth
                    self.add(self.tone(m, span, "tri", 0.12, attack=0.8, release=0.8, detune=0.003), self.t(bar))
                if bar % 2 == 0:                                           # singing bowl
                    self.add(self.tone(self.tonic + 12, 6.0, "bell", 0.22, release=0.1), self.t(bar))
                continue
            if g in ("rock", "metal"):                                     # power chords, overdriven
                pc = [ch[0], ch[0] + 7, ch[0] + 12]
                hits = [0, 1.5, 2, 3] if g == "rock" else [0, 0.5, 1, 1.5, 2, 2.5, 3, 3.5]
                for h in hits:
                    sig = sum(self.tone(m, self.beat * 0.45, "saw", 0.12) for m in pc)
                    self.add(np.tanh(sig * 4) * 0.12, self.t(bar, h))
            elif g in ("electro", "trap"):                                 # arpeggio, 16ths
                arp = ch + [ch[0] + 12]
                for k in range(self.beats * 4):
                    m = arp[(k + bar) % len(arp)] + 12
                    self.add(self.tone(m, self.beat / 4 * 0.6, "square", 0.06, decay=0.08), self.t(bar, k / 4))
                for m in ch:
                    self.add(self.tone(m, span, "saw", 0.04, attack=0.2, release=0.3, detune=0.004), self.t(bar))
            elif g in ("ballad", "waltz"):                                 # piano-ish broken chords
                arp = [ch[0], ch[2], ch[1] + 12, ch[2]] if g == "ballad" else [ch[0] - 12, ch[1], ch[2]]
                steps = len(arp) * 2 if g == "ballad" else self.beats
                for k in range(steps):
                    m = arp[k % len(arp)]
                    at = k * self.beats / steps
                    if g == "waltz" and k == 0:
                        continue
                    self.add(self.tone(m, self.beat * 1.2, "tri", 0.1, attack=0.004, decay=0.5), self.t(bar, at))
            elif g == "swing":                                             # jazzy stabs with a seventh
                st = ch + [ch[0] + 10]
                for h in (0.0, 1.66, 3.0):
                    for m in st:
                        self.add(self.tone(m, self.beat * 0.3, "tri", 0.06, decay=0.2), self.t(bar, h))
            elif g == "march":                                             # brass-like held chords
                for m in ch:
                    self.add(self.tone(m, span * 0.9, "saw", 0.06, attack=0.04, release=0.1), self.t(bar))
            else:                                                          # pop/disco: offbeat stabs + pad
                for k in range(self.beats):
                    for m in ch:
                        self.add(self.tone(m + 12, self.beat * 0.22, "square", 0.035, decay=0.1), self.t(bar, k + 0.5))
                for m in ch:
                    self.add(self.tone(m, span, "saw", 0.035, attack=0.3, release=0.3, detune=0.005), self.t(bar))

    def melody(self):
        """The sung line: (start, dur, midi, syllable) notes, one motif per section, repeated with variations."""
        v, rng = self.v, self.rng
        centre = int(np.clip(self.tonic + 12 + v["register"] - (12 if v["register"] > 9 else 0), 48, 79))
        while centre - self.tonic > 24:
            centre -= 12
        centre = self.tonic + ((centre - self.tonic) // 12) * 12       # sing round a tonic octave
        if v["timbre"] == "chant":
            centre -= 12                                                # a low, calm chant
        n = len(self.scale)
        slow = self.groove in ("ballad", "chant") or self.bpm < 100
        slots = self.beats * 2                                          # 8th-note grid
        motifs = {}
        for sec in ("A", "B"):
            bars = []
            for _ in range(2):
                if self.groove == "chant":
                    pat = [1, 0, 0, 0, 1, 0, 0, 0][:slots]
                else:
                    dens = 0.42 if slow else (0.6 if sec == "B" else 0.55)
                    pat = [1] + [int(rng.random() < dens) for _ in range(slots - 1)]
                bars.append(pat)
            steps = rng.choice([-2, -1, -1, 0, 1, 1, 2, 3], size=32)
            motifs[sec] = (bars, steps)
        notes = []
        deg = 0
        for bar in range(2, self.bars - 1):
            sec = self.section(bar)
            bars, steps = motifs[sec]
            pat = bars[bar % 2]
            lift = 2 if sec == "B" else 0
            chord_deg = self.progression(bar)
            last_of_phrase = (bar - 2) % 4 == 3
            onsets = [k for k, on in enumerate(pat) if on]
            if last_of_phrase:                                          # phrase ends: fewer notes, a long last one
                onsets = onsets[: max(1, len(onsets) // 2)]
            for j, k in enumerate(onsets):
                end = onsets[j + 1] if j + 1 < len(onsets) else slots
                dur = (end - k) * self.beat / 2
                deg += int(steps[(bar * 3 + j) % len(steps)])
                if k % (slots // 2) == 0:                               # strong beats: snap to a chord tone
                    ct = [(chord_deg + o) % n for o in (0, 2, 4)] if n == 7 else [0, 2, 3]
                    base = deg - (deg % n)
                    deg = min((base + c for c in ct + [x + n for x in ct] + [x - n for x in ct]),
                              key=lambda d: abs(d - deg))
                deg = int(np.clip(deg, -3 + lift, 8 + lift))
                if last_of_phrase and j == len(onsets) - 1:
                    deg = 0 if sec == "A" else n                        # home: the tonic (chorus: an octave up)
                syl = SYLLABLES[int(rng.integers(len(SYLLABLES)))] if self.groove != "chant" else "om"
                notes.append((self.t(bar, k / 2), dur * 0.92, self.degree_note(deg, centre), syl))
        return notes

    def sing(self, notes):
        """Additive formant synthesis of the sung line: per sample f0 (glides + vibrato) and vowel formants."""
        v = self.v
        if not notes:
            return
        t_end = notes[-1][0] + notes[-1][1] + 0.4
        n = self.idx(t_end)
        f0 = np.zeros(n)
        amp = np.zeros(n)
        form = np.zeros((3, n))
        bright = {"bright": 1.12, "nasal": 1.06, "breathy": 1.1, "soft": 1.0, "growl": 0.92, "chant": 0.82}[v["timbre"]]
        prev = None
        for start, dur, midi, syl in notes:
            i0, i1 = self.idx(start), self.idx(start + dur)
            m = i1 - i0
            if m <= 0:
                continue
            tt = np.arange(m) / SR
            target = float(midi_hz(midi))
            glide = target if prev is None else prev
            pitch = target + (glide - target) * np.exp(-tt / 0.035)            # portamento
            vib_on = 0.0 if v["timbre"] == "chant" else np.clip((tt - 0.16) / 0.2, 0, 1)
            pitch = pitch * 2 ** (0.32 * vib_on * np.sin(2 * np.pi * 5.6 * tt) / 12)
            f0[i0:i1] = pitch
            env = np.minimum(1, tt / 0.03) * np.minimum(1, (dur - tt) / 0.06)
            cons = syl[0] if len(syl) > 1 and syl[0] not in "aeiou" else ""
            if cons:                                                           # a consonant: a quick dip in level
                env *= 1 - 0.55 * np.exp(-tt / 0.03)
            amp[i0:i1] = np.clip(env, 0, 1)
            vow = VOWELS.get(syl[-1], VOWELS["a"]) if syl != "om" else None
            for k in range(3):
                if vow is None:                                                # "om": o melting into m
                    a, b = VOWELS["o"][k], VOWELS["m"][k]
                    form[k, i0:i1] = a + (b - a) * np.clip(tt / max(dur, 0.01) * 1.4 - 0.3, 0, 1)
                else:
                    start_f = VOWELS["u"][k] if cons in ("l", "y") else (VOWELS["m"][k] if cons in ("n", "m") else vow[k])
                    form[k, i0:i1] = vow[k] + (start_f - vow[k]) * np.exp(-tt / 0.04)
            prev = target
        form *= bright
        voiced = amp > 0
        f0[~voiced] = 200.0
        sig = np.zeros(n)
        tilt = {"bright": 0.75, "nasal": 0.8, "breathy": 1.0, "soft": 1.15, "growl": 0.7, "chant": 1.0}[v["timbre"]]
        bw = np.array([90.0, 120.0, 180.0]) * (1.6 if v["timbre"] == "chant" else 1.0)
        gain = np.array([1.0, 0.7, 0.35])
        phase = 2 * np.pi * np.cumsum(f0) / SR
        top = int(4800 / max(80.0, float(np.min(f0[voiced])) if voiced.any() else 200.0))
        for k in range(1, top + 1):
            fk = f0 * k
            e = np.zeros(n)
            for j in range(3):
                e += gain[j] * np.exp(-0.5 * ((fk - form[j]) / bw[j]) ** 2)
            if v["timbre"] == "nasal":
                e += 0.35 * np.exp(-0.5 * ((fk - 2700) / 200) ** 2)
            e = (0.12 + e) / k ** tilt
            e[fk > 0.45 * SR] = 0
            sig += e * np.sin(k * phase)
        if v["timbre"] == "breathy":
            sig += 0.05 * self.rng.standard_normal(n) * np.convolve(np.abs(sig), np.ones(64) / 64, "same")
        if v["timbre"] == "growl":
            sig = np.tanh(sig * (1.6 + 0.4 * np.sin(2 * np.pi * 31 * np.arange(n) / SR))) * 0.6
        if v["timbre"] == "chant":                                             # an undertone an octave below
            sig += 0.35 * np.sin(phase / 2) * 0.5
        sig *= amp
        sig /= max(1e-9, np.max(np.abs(sig)))
        self.add(sig * 0.5, 0.0)

    def render(self):
        self.drums()
        self.bass()
        self.chords()
        acc_peak = np.max(np.abs(self.out)) or 1.0
        self.out *= 0.6 / acc_peak                                             # the band under the voice
        self.sing(self.melody())
        y = np.tanh(self.out * 1.4)
        fade_in, fade_out = int(0.05 * SR), int(2.5 * SR)
        y[:fade_in] *= np.linspace(0, 1, fade_in)
        y[-fade_out:] *= np.linspace(1, 0, fade_out)
        return y / max(1e-9, np.max(np.abs(y))) * 0.89


def compose(voice, slug, out: Path, wav=False):
    """Writes the tune; returns its length in seconds."""
    spec = next(s for s in voice["songs"] if s[0] == slug)
    song = Song(voice, slug, spec[2], spec[3], spec[4])
    y = song.render()
    pcm = (y * 32767).astype("<i2").tobytes()
    out.parent.mkdir(parents=True, exist_ok=True)
    codec = ["-c:a", "pcm_s16le"] if wav else ["-c:a", "libvorbis", "-q:a", "0"]
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-",
                    *codec, "-map_metadata", "-1", str(out)], input=pcm, check=True)
    return len(y) / SR


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import encore_roster as roster
    out, key, slug = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
    v = next(x for x in roster.ALL if x["key"] == key)
    print(round(compose(v, slug, out, wav="--wav" in sys.argv), 2), "s")
