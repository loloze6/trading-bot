"""Lookahead test of falls.py: every price after an hour is changed; no size decided before it may move.   VENV_PYTHON leak_falls.py"""
import numpy as np, pandas as pd, minutes, fast, falls
C = fast.panel("1h")["close"]; z = pd.Timestamp("2020-03-12 09:00"); Q = C.copy(); n = Q[z:].shape; Q[z:] = Q[z:].to_numpy() * np.exp(np.random.default_rng(0).normal(0, .05, n)); a, b = falls.signal(C), falls.signal(Q)
k = a.index + pd.Timedelta("4h") <= z; assert a[k].equals(b[k]) and not a[~k].equals(b[~k]); print(int(k.sum()), "bars decided before the change: identical; later ones moved")
