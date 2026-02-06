def apply_gamaka(note, gamaka_type):
    gamakas = {
        "plain": [(note, 1.0)],

        "kampita": [
            (note, 0.6),
            (note, 0.4)
        ],

        "nokku": [
            (note, 0.3),
            (note, 0.7)
        ],

        "spurita": [
            (note, 0.5),
            (note, 0.5)
        ],

        "jaru": [
            (note, 1.0)
        ],

        "andolita": [
            (note, 0.4),
            (note, 0.6)
        ],

        "tribhinna": [
            (note, 0.33),
            (note, 0.33),
            (note, 0.34)
        ],

        "mudrita": [
            (note, 0.8),
            (note, 0.2)
        ],

        "ahata": [
            (note, 0.25),
            (note, 0.75)
        ],

        "pratyahata": [
            (note, 0.75),
            (note, 0.25)
        ],

        "ravai": [
            (note, 0.5),
            (note, 0.25),
            (note, 0.25)
        ],

        "khampita": [
            (note, 0.4),
            (note, 0.3),
            (note, 0.3)
        ],

        "ullasita": [
            (note, 0.6),
            (note, 0.2),
            (note, 0.2)
        ],

        "plavita": [
            (note, 0.2),
            (note, 0.8)
        ],

        "kurula": [
            (note, 0.34),
            (note, 0.33),
            (note, 0.33)
        ]
    }

    return gamakas.get(gamaka_type, [(note, 1.0)])
