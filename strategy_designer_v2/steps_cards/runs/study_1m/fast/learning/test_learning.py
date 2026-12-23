"""VENV_PYTHON -m pytest -q test_learning.py : nothing later changes a signal, a model's saying or a position before it; the trading rule does what it says."""
import sys
from pathlib import Path
import numpy as np, pandas as pd
sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parent.parent)]
import signals as S, walk as W
C4 = ["BTC", "ETH", "LTC", "XRP"]; CUT = pd.Timestamp("2018-08-15 11:00")
def test_later_prices_change_nothing_before():
    p = S.load(C4, pd.Timestamp("2018-12-31 23:00")); q = {k: v.copy() for k, v in p.items()}; rng = np.random.default_rng(1)
    for k in q: q[k].loc[q[k].index > CUT] *= rng.uniform(.5, 2, q[k].loc[q[k].index > CUT].shape)
    (Xa, a), (Xb, b) = S.build(C4, p=p), S.build(C4, p=q); assert len(Xa) == 40, len(Xa)
    for k in Xa: pd.testing.assert_frame_equal(Xa[k][:CUT], Xb[k][:CUT])
    qs = W.Q[:3]; (sa, wa, *_), (sb, wb, *_) = (W.walk("linear", 24, X, z, z["close"], quarters=qs) for X, z in ((Xa, a), (Xb, b))); assert wa[:CUT].notna().sum().sum() > 5000
    pd.testing.assert_frame_equal(sa[:CUT], sb[:CUT]); pd.testing.assert_frame_equal(wa[:CUT], wb[:CUT]); assert not wa[CUT:].equals(wb[CUT:])
def test_rule():
    g = pd.DataFrame({"a": [0, .001, .003, .0001, -.0001, -.003, .003, np.nan]}); assert list(W.rule(g).a) == [0, 0, 1, 1, 0, -1, 1, 0]
