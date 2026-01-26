RAGAMS = {
    "Kalyani": ["S", "R2", "G3", "M2", "P", "D2", "N3"],
    "Shankarabharanam": ["S", "R2", "G3", "M1", "P", "D2", "N3"],
    "Todi": ["S", "R1", "G2", "M1", "P", "D1", "N2"],
    "Kharaharapriya": ["S", "R2", "G2", "M1", "P", "D2", "N2"]
}

def validate_ragam(ragam, swaras):
    allowed = RAGAMS.get(ragam, [])
    return [s for s in swaras if s in allowed]
