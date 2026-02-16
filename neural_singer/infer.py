import torch
import numpy as np
import soundfile as sf
from pathlib import Path

def neural_sing(
    lyrics,
    pitch_curve,
    output_path="output.wav",
    model_path="model/singer.pt"
):
    """
    lyrics      : string
    pitch_curve : list of Hz values
    """

    # Placeholder neural inference (replace with trained model later)
    sr = 22050
    duration = len(pitch_curve) / 10

    t = np.linspace(0, duration, int(sr * duration))
    signal = np.zeros_like(t)

    for i, freq in enumerate(pitch_curve):
        start = int(i * sr / 10)
        end = start + int(sr / 10)
        signal[start:end] += np.sin(2 * np.pi * freq * t[: end-start])

    signal /= np.max(np.abs(signal))
    sf.write(output_path, signal, sr)

    return output_path
