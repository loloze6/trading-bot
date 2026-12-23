"""All the signals of this direction in the common format (fast.share_signal), failed ones too, for the crossings. Days to 2021-12-31.
  VENV_PYTHON write_signals.py      -> share/signals/*.csv.gz
- The 10 patterns of patterns.py at 1h, 4h, 1d on our 25 (fast.panel), with the size expected over their hours (share/large_moves.py; 1, 4 or 24 h, the first at least as long; at 1d
  no size). 15min is left out: on Binance's closes, large files; positions(candles.panel("15min")) in patterns.py gives them.
- lift and lift_waited (clocks.py, wait.py) at 4h; own16 (unseen_coins.py) at 4 levels a side, -1 to 1: its hourly average rounded to a quarter of its usual largest size.
Why this can't leak: as the scripts they come from; known_at is the bar's close."""
import json, warnings; warnings.filterwarnings("ignore")
from pathlib import Path
import numpy as np, pandas as pd
import patterns as P, clocks as K, wait as Z, unseen_coins as U, large_moves as lm
from patterns import fast, hold
OUT = Path(__file__).resolve().parent / "share"; h1 = fast.panel("1h"); S = {h: lm.expected(h1, h) for h in (1, 4, 24)}
def size(px, hrs): h = next((x for x in (1, 4, 24) if x >= hrs), 24); s = S[h].copy(); s.index = s.index + pd.Timedelta("1h"); return s.reindex(px["close"].index + pd.Timedelta(px["bar"]))
def put(name, w, px, hrs): return fast.share_signal(name, w, px, hrs, None if px["bar"] == "1d" else size(px, hrs), folder=OUT)
n = {}
for bar in ("1h", "4h", "1d"):
    px = h1 if bar == "1h" else fast.panel(bar)
    for k, (s, m, way) in P.positions(px).items(): n[f"{k}_{bar}"] = put(f"{k}_{bar}", hold(s, m, way).where(px["close"].notna()), px, m * fast.H[bar])
    if bar == "4h": C = px["close"]; n["lift_4h"] = put("lift_4h", hold(K.lift(C)[0], 4, 1), px, 16); n["lift_waited_4h"] = put("lift_waited_4h", Z.rule(C, C.notna()), px, 16)
w = U.own16(h1["close"]); q = float(w.abs().stack().quantile(.99)); n["own16_1h"] = put("own16_1h", (w / q * 4).round().clip(-4, 4) / 4, h1, 16)
print(n)
