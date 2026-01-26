TALAMS = {
    "Adi": 8,
    "Rupaka": 6,
    "Misra Chapu": 7,
    "Khanda Chapu": 5
}

def talam_duration(talam, tempo):
    beats = TALAMS.get(talam, 8)
    tempo = float(tempo)
    return beats * (60 / tempo)
