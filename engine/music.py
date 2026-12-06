"""Procedural, royalty-free background music bed (soft lo-fi electric piano).

Generated from scratch with numpy so there is zero copyright / Content ID risk.
"""
import numpy as np

SR = 24000


def _note(freq, dur, sr=SR, vel=1.0):
    t = np.arange(int(dur * sr)) / sr
    env = np.exp(-t * 1.6) * (1 - np.exp(-t * 60))
    # electric-piano-ish: fundamental + soft harmonics + slight tremolo
    w = (np.sin(2 * np.pi * freq * t) + 0.35 * np.sin(2 * np.pi * 2 * freq * t) * np.exp(-t * 3)
         + 0.12 * np.sin(2 * np.pi * 3 * freq * t) * np.exp(-t * 5))
    w *= 1 + 0.08 * np.sin(2 * np.pi * 4.5 * t)
    return w * env * vel


def _hz(midi):
    return 440.0 * 2 ** ((midi - 69) / 12)


# a few gentle progressions (MIDI notes); one is picked per video for variety
PROGRESSIONS = [
    [[48, 55, 59, 64], [45, 52, 55, 60], [41, 48, 52, 57], [43, 50, 53, 59]],   # Cmaj7 Am7 Fmaj7 G7sus
    [[50, 57, 60, 65], [46, 53, 57, 62], [41, 48, 52, 57], [48, 55, 58, 64]],   # Dm7 Bbmaj7 Fmaj7 C7
    [[45, 52, 55, 60], [41, 48, 52, 57], [48, 55, 59, 64], [43, 50, 55, 59]],   # Am7 Fmaj7 Cmaj7 G
]


def make_bed(seconds, seed=0, bpm=72):
    rng = np.random.default_rng(seed)
    prog = PROGRESSIONS[seed % len(PROGRESSIONS)]
    beat = 60 / bpm
    bar = beat * 4
    n = int((seconds + bar) * SR)
    out = np.zeros(n + SR * 4)
    t0, i = 0.0, 0
    while t0 < seconds + bar:
        chord = prog[i % len(prog)]
        # sustained chord, slightly strummed
        for k, m in enumerate(chord):
            st = int((t0 + k * 0.03) * SR)
            w = _note(_hz(m), bar * 1.4, vel=0.5)
            out[st:st + len(w)] += w[: len(out) - st]
        # soft melody notes on top (pentatonic-ish, from chord tones up an octave)
        for b in range(4):
            if rng.random() < 0.55:
                m = chord[rng.integers(1, 4)] + 12 + (2 if rng.random() < 0.2 else 0)
                st = int((t0 + b * beat + rng.choice([0, beat / 2])) * SR)
                w = _note(_hz(m), beat * 2, vel=0.22)
                out[st:st + len(w)] += w[: len(out) - st]
        # bass
        st = int(t0 * SR)
        w = _note(_hz(chord[0] - 12), bar, vel=0.55)
        out[st:st + len(w)] += w[: len(out) - st]
        t0 += bar
        i += 1
    # cheap reverb: a few decaying echoes
    rev = out.copy()
    for d, g in ((0.043, 0.35), (0.071, 0.28), (0.113, 0.22), (0.167, 0.15), (0.251, 0.1)):
        k = int(d * SR)
        rev[k:] += out[:-k] * g
    # warm low-pass (one-pole)
    try:
        from scipy.signal import lfilter
        y = lfilter([0.18], [1, -0.82], rev)
    except ImportError:  # fallback: moving average
        y = np.convolve(rev, np.ones(6) / 6, mode="same")
    y = y[: int(seconds * SR)]
    # fade in/out
    f = int(3 * SR)
    y[:f] *= np.linspace(0, 1, f)
    y[-f:] *= np.linspace(1, 0, f)
    y /= (np.max(np.abs(y)) + 1e-9)
    return y.astype(np.float32)
