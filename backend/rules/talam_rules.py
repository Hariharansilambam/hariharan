def talam_duration(talam, tempo):
    base = 0.6 / tempo

    talams = {
        "Adi":        [1,1,1,1,1,1,1,1],     # 8 beats
        "Rupaka":     [1,1,1],               # 3 beats
        "Misra":      [1,1,1,1,1,1,1],       # 7 beats
        "Khanda":     [1,1,1,1,1],           # 5 beats
        "Chaturasra":[1,1,1,1],              # 4 beats
        "Tisra":      [1,1,1],               # 3 beats (fast)
        "Sankeerna":  [1,1,1,1,1,1,1,1,1]    # 9 beats
    }

    beats = talams.get(talam, [1])
    return base * sum(beats)
