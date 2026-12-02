import wave
from pathlib import Path

import numpy as np

SAMPLE_RATE = 44_100
DURATION = 47.0
OUTPUT = Path(__file__).parent / "assets" / "ambient.wav"


def pad_chord(signal, times, start, freqs, length=9.0):
    mask = (times >= start) & (times < start + length)
    local = times[mask] - start
    attack = np.minimum(1.0, local / 2.4)
    release = np.minimum(1.0, (length - local) / 2.8)
    envelope = np.minimum(attack, release)
    chord = np.zeros_like(local)
    for freq in freqs:
        chord += np.sin(2 * np.pi * freq * local)
        chord += 0.28 * np.sin(2 * np.pi * freq * 2.005 * local + 0.4)
    signal[mask] += 0.055 * envelope * chord / max(1, len(freqs))


def pluck(signal, times, start, freq):
    mask = (times >= start) & (times < start + 2.2)
    local = times[mask] - start
    tone = np.sin(2 * np.pi * freq * local) + 0.35 * np.sin(2 * np.pi * freq * 2 * local)
    signal[mask] += 0.035 * tone * np.exp(-3.2 * local)


def main():
    times = np.arange(int(SAMPLE_RATE * DURATION)) / SAMPLE_RATE
    signal = np.zeros_like(times)
    chords = [
        (0.0, [130.81, 164.81, 196.0, 246.94]),
        (8.0, [110.0, 130.81, 164.81, 220.0]),
        (16.0, [87.31, 110.0, 130.81, 174.61]),
        (24.0, [98.0, 123.47, 146.83, 196.0]),
        (32.0, [130.81, 164.81, 196.0, 261.63]),
        (40.0, [110.0, 164.81, 220.0, 246.94]),
    ]
    for start, freqs in chords:
        pad_chord(signal, times, start, freqs)
    for start, freq in [
        (4.45, 523.25),
        (8.5, 659.25),
        (17.0, 587.33),
        (25.0, 523.25),
        (33.0, 659.25),
        (41.45, 783.99),
    ]:
        pluck(signal, times, start, freq)

    fade_in = np.minimum(1.0, times / 2.0)
    fade_out = np.minimum(1.0, (DURATION - times) / 3.0)
    signal *= np.minimum(fade_in, fade_out)
    signal *= 0.75 / max(1e-9, np.max(np.abs(signal)))
    pcm = np.int16(np.clip(signal, -1, 1) * 32767)
    stereo = np.column_stack([pcm, pcm])

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(OUTPUT), "wb") as wav:
        wav.setnchannels(2)
        wav.setsampwidth(2)
        wav.setframerate(SAMPLE_RATE)
        wav.writeframes(stereo.tobytes())
    print(OUTPUT)


if __name__ == "__main__":
    main()
