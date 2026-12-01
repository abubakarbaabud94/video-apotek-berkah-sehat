#!/usr/bin/env python3
"""Audio render10: VO demam + musik + SFX -> mix_v10.wav"""
from audiolib import make
from render10 import TOTAL
make("vo/vo_demam.wav", TOTAL, [4.45, 10.25, 17.15, 24.7, 36.2, 42.6, 47.85], [('popx', 1.42, 0.45), ('buzz', 2.46, 0.25), ('thud', 4.78, 0.5), ('buzz', 9.22, 0.3), ('buzz', 13.08, 0.25), ('buzz', 13.72, 0.25), ('thud', 15.54, 0.6), ('ding', 19.22, 0.3), ('blip', 22.36, 0.35), ('blip', 23.56, 0.35), ('buzz', 27.08, 0.2), ('buzz', 28.08, 0.2), ('buzz', 30.04, 0.2), ('buzz', 31.88, 0.2), ('buzz', 34.16, 0.2), ('thud', 39.68, 0.6), ('ding', 41.66, 0.3), ('sparkle', 45.24, 0.4), ('jingle', 48.3, 0.45)], "mix_v10.wav")
