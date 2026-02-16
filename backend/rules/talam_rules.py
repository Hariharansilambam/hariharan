# backend/rules/talam_rules.py

TALAMS = {
    "Adi": {
        "aksharas": 8,
        "beats": [1,1,1,1,1,1,1,1]
    },
    "Rupaka": {
        "aksharas": 6,
        "beats": [1,1,1,1,1,1]
    },
    "Misra": {
        "aksharas": 7,
        "beats": [1,1,1,1,1,1,1]
    },
    "Khanda": {
        "aksharas": 5,
        "beats": [1,1,1,1,1]
    },
    "Tisra": {
        "aksharas": 3,
        "beats": [1,1,1]
    },
    "Ata": {
        "aksharas": 14,
        "beats": [1]*14
    },
    "Eka": {
        "aksharas": 4,
        "beats": [1,1,1,1]
    }
}

def get_talam_pattern(talam_name):
    if talam_name not in TALAMS:
        raise ValueError(f"Invalid talam: {talam_name}")
    return TALAMS[talam_name]

def apply_talam_to_pitch_curve(pitch_curve, talam_name, tempo):
    talam = get_talam_pattern(talam_name)
    beats = talam["beats"]

    adjusted = []
    beat_duration = 60 / tempo  # seconds per beat

    for i, freq in enumerate(pitch_curve):
        duration = beat_duration * beats[i % len(beats)]
        adjusted.append((freq, duration))

    return adjusted
