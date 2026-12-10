"""Original ambient synth-pad BGM for Astral Age Sprint.
Four slow dreamy chords (Am9 - Fmaj7 - Cmaj7 - G6), each 12.5 s, built
from detuned sine partials with a slow attack, plus sparse pentatonic
bell tones. No borrowed audio. Writes a 16-bit stereo WAV.
Usage: python3 make_bgm.py [duration] [out.wav]
"""
import sys

import numpy as np

SR = 44100
DURATION = float(sys.argv[1]) if len(sys.argv) > 1 else 50.0
OUT = sys.argv[2] if len(sys.argv) > 2 else "bgm.wav"

# midi note -> frequency
def f(m):
    return 440.0 * 2.0 ** ((m - 69) / 12.0)


# chords as midi notes: Am9, Fmaj7, Cmaj7, G6
CHORDS = [
    [57, 60, 64, 67, 71],   # A2 C3 E3 G3 B3
    [53, 57, 60, 64, 69],   # F2 A2 C3 E3 A3
    [48, 55, 60, 64, 67],   # C2 G2 C3 E3 G3
    [55, 59, 62, 64, 67],   # G2 B2 D3 E3 G3
]

# sparse bell melody (midi, time in s): A minor pentatonic, dreamy
BELLS = [
    (76, 2.0), (79, 5.5), (81, 9.0), (76, 13.5),
    (74, 17.0), (79, 21.5), (81, 25.0), (84, 29.0),
    (81, 33.5), (79, 37.0), (76, 41.5), (79, 45.0), (88, 47.5),
]


def main():
    n = int(SR * DURATION)
    t = np.arange(n, dtype=np.float64) / SR
    mix = np.zeros(n, dtype=np.float64)
    chord_len = DURATION / len(CHORDS)
    for ci, chord in enumerate(CHORDS):
        start = ci * chord_len
        idx = np.where((t >= start) & (t < start + chord_len))[0]
        lt = t[idx] - start
        env = np.minimum(1.0, lt / 3.0) * np.minimum(1.0, (chord_len - lt) / 3.0)
        env = env ** 1.5
        for m in chord:
            base = f(m)
            for mult, amp in ((1.0, 0.20), (2.0, 0.07), (3.0, 0.03)):
                for det in (-0.0015, 0.0015):
                    mix[idx] += amp * env * np.sin(2 * np.pi * base * mult * (1 + det) * lt)
        # slow shimmer LFO on the chord
        mix[idx] *= 1.0 + 0.08 * np.sin(2 * np.pi * 0.07 * lt + ci)
    # bell tones with long decay
    for m, bt in BELLS:
        idx = np.where(t >= bt)[0]
        lt = t[idx] - bt
        env = np.exp(-lt / 1.8)
        mix[idx] += 0.22 * env * np.sin(2 * np.pi * f(m) * lt)
        mix[idx] += 0.08 * env * np.sin(2 * np.pi * f(m) * 2.76 * lt)
    # gentle stereo widening: delay right channel by a few ms
    delay = int(0.008 * SR)
    left = mix.copy()
    right = np.zeros_like(mix)
    right[delay:] = mix[:-delay] * 0.92
    right[:delay] = mix[:delay] * 0.92
    stereo = np.stack([left, right], axis=1)
    # overall fade in/out and normalise
    fade = np.minimum(1.0, t / 1.5) * np.minimum(1.0, (DURATION - t) / 2.0)
    stereo *= fade[:, None]
    peak = np.max(np.abs(stereo))
    stereo = (stereo / peak * 0.85 * 32767).astype(np.int16)
    import wave
    with wave.open(OUT, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(stereo.tobytes())
    print("wrote %s (%.1fs, peak %.3f)" % (OUT, DURATION, peak))


if __name__ == "__main__":
    main()
