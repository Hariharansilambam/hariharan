import sys
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from scipy.io.wavfile import write
import numpy as np
from scipy.io.wavfile import write

RATE = 44100

def render_audio(sequence, path):
    audio = np.array([], dtype=np.float32)

    for freq, dur in sequence:
        t = np.linspace(0, dur, int(RATE * dur), False)
        wave = np.sin(2 * np.pi * freq * t)
        audio = np.concatenate((audio, wave))

    audio /= np.max(np.abs(audio))
    write(path, RATE, audio)
