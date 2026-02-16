# backend/rules/raga_rules.py

SWARAS = [
    "S", "R1", "R2", "R3",
    "G1", "G2", "G3",
    "M1", "M2",
    "P",
    "D1", "D2", "D3",
    "N1", "N2", "N3"
]

BASE_FREQ = 220  # Base Sa frequency

# Valid Ri-Ga combinations
RI_GA_COMBOS = [
    ("R1", "G1"),
    ("R1", "G2"),
    ("R1", "G3"),
    ("R2", "G2"),
    ("R2", "G3"),
    ("R3", "G3"),
]

# Valid Dha-Ni combinations
DHA_NI_COMBOS = [
    ("D1", "N1"),
    ("D1", "N2"),
    ("D1", "N3"),
    ("D2", "N2"),
    ("D2", "N3"),
    ("D3", "N3"),
]

def generate_72_melakarta():
    ragas = {}
    melakarta_number = 1

    for madhyama in ["M1", "M2"]:
        for ri, ga in RI_GA_COMBOS:
            for dha, ni in DHA_NI_COMBOS:
                ragas[melakarta_number] = {
                    "name": f"Melakarta_{melakarta_number}",
                    "scale": ["S", ri, ga, madhyama, "P", dha, ni]
                }
                melakarta_number += 1

    return ragas


MELAKARTA_RAGAS = generate_72_melakarta()


def get_all_raga_names():
    return [r["name"] for r in MELAKARTA_RAGAS.values()]


def get_raga_swaras_by_name(raga_name):
    for raga in MELAKARTA_RAGAS.values():
        if raga["name"].lower() == raga_name.lower():
            return raga["scale"]

    raise ValueError(f"Invalid raga selected: {raga_name}")


def get_raga_freqs(raga_name):
    swaras = get_raga_swaras_by_name(raga_name)

    semitone_map = {
        "S": 0,
        "R1": 1, "R2": 2, "R3": 3,
        "G1": 2, "G2": 3, "G3": 4,
        "M1": 5, "M2": 6,
        "P": 7,
        "D1": 8, "D2": 9, "D3": 10,
        "N1": 9, "N2": 10, "N3": 11
    }

    freqs = []
    for swara in swaras:
        semitone = semitone_map[swara]
        freq = BASE_FREQ * (2 ** (semitone / 12))
        freqs.append(freq)

    return freqs
