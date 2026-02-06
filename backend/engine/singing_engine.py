import numpy as np
import soundfile as sf

def generate_sine(freq, duration, sr=22050):
    t = np.linspace(0, duration, int(sr * duration), False)
    wave = np.sin(2 * np.pi * freq * t)
    envelope = np.linspace(0.1, 1.0, len(wave))
    return wave * envelope

def apply_gamaka_curve(freq, gamaka, duration, sr=22050):
    t = np.linspace(0, duration, int(sr * duration))
    
    if gamaka == "kampita":
        mod = 0.04 * freq * np.sin(12 * np.pi * t)
        f = freq + mod
    elif gamaka == "jaru":
        f = np.linspace(freq * 0.95, freq, len(t))
    else:
        f = np.full(len(t), freq)

    wave = np.sin(2 * np.pi * f * t)
    return wave

def synthesize(sequence, output_path):
    audio = np.array([], dtype=np.float32)

    for freq, duration, gamaka in sequence:
        note = apply_gamaka_curve(freq, gamaka, duration)
        audio = np.concatenate((audio, note))

    sf.write(output_path, audio, 22050)
