import numpy as np
import scipy.io.wavfile as wav
import os
import time

def sing(raga, lyrics, tala, tempo, gamaka):

    sample_rate = 44100
    words = lyrics.split()
    duration_per_word = 0.4
    total_duration = len(words) * duration_per_word

    t = np.linspace(0, total_duration, int(sample_rate * total_duration))

    base_frequency = 220 + (raga * 4)

    audio = np.zeros_like(t)

    for i, word in enumerate(words):
        start = int(i * duration_per_word * sample_rate)
        end = int((i+1) * duration_per_word * sample_rate)

        freq = base_frequency + (i * 8)

        # Gamaka effect
        if gamaka.lower() == "kampita":
            modulation = 5 * np.sin(2 * np.pi * 5 * t[start:end])
            tone = np.sin(2 * np.pi * (freq + modulation) * t[start:end])
        elif gamaka.lower() == "jaru":
            sweep = np.linspace(freq, freq+20, len(t[start:end]))
            tone = np.sin(2 * np.pi * sweep * t[start:end])
        else:
            tone = np.sin(2 * np.pi * freq * t[start:end])

        audio[start:end] = 0.5 * tone

    if not os.path.exists("outputs"):
        os.makedirs("outputs")

    filename = f"outputs/song_{int(time.time())}.wav"
    wav.write(filename, sample_rate, audio.astype(np.float32))

    return filename
