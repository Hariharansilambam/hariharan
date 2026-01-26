def apply_gamaka(note, gamaka):
    if gamaka == "Kampitam":
        return [(note, 0.6), (note, 0.4)]
    if gamaka == "Jaru":
        return [(note, 1.0)]
    if gamaka == "Nokku":
        return [(note, 0.3), (note, 0.7)]
    return [(note, 1.0)]
