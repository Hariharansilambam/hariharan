from rules.talam_rules import talam_duration
from rules.gamakas_rules import apply_gamaka
from rules.ragam_rules import validate_ragam

SWARA_FREQ = {
    "S": 261.63,
    "R1": 277.18, "R2": 293.66,
    "G2": 311.13, "G3": 329.63,
    "M1": 349.23, "M2": 369.99,
    "P": 392.00,
    "D1": 415.30, "D2": 440.00,
    "N2": 466.16, "N3": 493.88
}

def build_music(data):
    lyrics = data["lyrics"].split()
    ragam = data["ragam"]
    talam = data["talam"]
    gamaka = data["gamaka"]
    pitch = float(data["pitch"])
    tempo = float(data["tempo"])

    swaras = validate_ragam(ragam, list(SWARA_FREQ.keys()))
    duration = talam_duration(talam, tempo)

    sequence = []

    for i, _ in enumerate(lyrics):
        note = swaras[i % len(swaras)]
        gamaka_notes = apply_gamaka(note, gamaka)

        for g_note, weight in gamaka_notes:
            freq = SWARA_FREQ[g_note] * (pitch / 220)
            sequence.append((freq, duration * weight / len(lyrics)))

    return sequence
