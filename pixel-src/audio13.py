#!/usr/bin/env python3
"""Audio render13: VO lupa + musik + SFX -> mix_v13.wav"""
from audiolib import make
from render13 import TOTAL
make("vo/vo_lupa.wav", TOTAL, [4.85, 10.7, 15.8, 22.7, 32.05, 39.05, 43.5], [('buzz', 0.0, 0.2), ('popx', 2.36, 0.45), ('thud', 4.2, 0.65), ('buzz', 6.54, 0.3), ('blip', 9.4, 0.3), ('tear', 11.18, 0.4), ('ding', 14.84, 0.3), ('blip', 17.96, 0.3), ('blip', 19.4, 0.3), ('blip', 21.4, 0.3), ('popx', 25.72, 0.35), ('popx', 26.68, 0.35), ('popx', 27.82, 0.35), ('popx', 29.1, 0.35), ('ding', 31.26, 0.3), ('ding', 33.98, 0.35), ('blip', 35.38, 0.35), ('blip', 36.8, 0.35), ('sparkle', 41.5, 0.4), ('jingle', 43.96, 0.45)], "mix_v13.wav")
