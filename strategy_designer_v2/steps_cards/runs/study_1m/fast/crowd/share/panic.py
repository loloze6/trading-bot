"""Signals of the crowd direction that show something to 2021, for the other directions (each use there is a variant).
  sys.path.insert(0, ".../fast/crowd/share"); import panic
  panic.worst(px, H)     px: {"close": frame bar x coin}, H = bars an hour (4 for 15 minutes, 1 for an hour). Position in [-1, 1], held 24 h after a market panic: long the coins that fell most.
  panic.hourly(name, px) name: "excited", "all_panic", "panic", "seen"; px = fast.panel("1h"). Position in [0, 1], held 24 h. Needs STUDY_CACHE/hours.pkl (../fetch_hours.py, 20 seconds) for volumes.
Why this can't leak: closed bars only, stamped by their start; a position is decided at the bar's close (tests: crowd.py test, the cut in fills.py)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import crowd as K
from minutes import worst  # noqa
def hourly(name, px): return K.signal(name, px, K.extra())
