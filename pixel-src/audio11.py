#!/usr/bin/env python3
"""Audio render11: VO takar + musik + SFX -> mix_v11.wav"""
from audiolib import make
from render11 import TOTAL
make("vo/vo_takar.wav", TOTAL, [5.55, 10.7, 20.5, 27.15, 31.8, 40.25, 46.5], [('popx', 1.66, 0.45), ('thud', 4.4, 0.55), ('popx', 6.06, 0.35), ('popx', 6.5, 0.35), ('popx', 6.95, 0.35), ('blip', 8.44, 0.3), ('buzz', 9.5, 0.25), ('blip', 13.9, 0.35), ('blip', 15.02, 0.35), ('blip', 16.24, 0.35), ('blip', 16.98, 0.35), ('ding', 19.54, 0.3), ('popx', 24.38, 0.45), ('popx', 26.48, 0.45), ('thud', 25.76, 0.55), ('ding', 30.66, 0.3), ('buzz', 35.7, 0.25), ('buzz', 37.96, 0.25), ('sparkle', 44.28, 0.4), ('jingle', 46.94, 0.45)], "mix_v11.wav")
