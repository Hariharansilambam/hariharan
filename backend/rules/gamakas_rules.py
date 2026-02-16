# backend/rules/gamakas_rules.py

import numpy as np

GAMAKAS = {
    "plain": lambda f: [f],

    "kampita": lambda f: [
        f,
        f * 0.98,
        f * 1.02,
        f * 0.99,
        f
    ],

    "nokku": lambda f: [
        f * 1.05,
        f
    ],

    "spurita": lambda f: [
        f,
        f * 1.03,
        f
    ],

    "jaarU": lambda f: [
        f * 0.9,
        f
    ],

    "andolita": lambda f: [
        f * 0.97,
        f,
        f * 1.03
    ],

    "pratyahata": lambda f: [
        f,
        0,
        f
    ],

    "ahata": lambda f: [
        0,
        f
    ],

    "valita": lambda f: [
        f,
        f * 1.01,
        f * 0.99
    ],

    "tribhinna": lambda f: [
        f * 0.97,
        f,
        f * 1.03
    ],

    "mudrita": lambda f: [
        f * 0.95,
        f
    ],

    "kurula": lambda f: [
        f,
        f * 1.02,
        f * 1.04
    ],

    "kampana": lambda f: [
        f * 0.96,
        f,
        f * 1.04
    ],

    "plavita": lambda f: [
        f * 0.92,
        f * 0.97,
        f
    ],

    "sphurita": lambda f: [
        f,
        f * 1.06,
        f
    ]
}

def apply_gamaka(freq, gamaka_name):
    if gamaka_name not in GAMAKAS:
        return [freq]
    return GAMAKAS[gamaka_name](freq)
