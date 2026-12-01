#!/usr/bin/env python3
"""Pemakaian: python mkmix.py 14  -> mix_v14.wav dari render14 (VO, BOUNDS, EVENTS)."""
import importlib, sys
from audiolib import make
n = sys.argv[1]; m = importlib.import_module(f"render{n}")
make(m.VO, m.TOTAL, m.BOUNDS, m.EVENTS, f"mix_v{n}.wav")
