"""Check on the candidate, not a variant: its positions acted on 0, 15, 30, 45, 60 minutes after the hour, on Binance's 15-minute closes. The bot acts within 30 seconds; a gain that needs the exact
close would show a cliff between 0 and 15 minutes.  WRITTEN BEFORE: a cliff = more than a third of the Sharpe after costs gone at 15 minutes.   VENV_PYTHON minutes_late.py -> results/minutes_late.json
Why this can't leak: the hour's position is put on its LAST quarter of an hour, so it earns from the next one; prices to 2021-12-31."""
import json, sys
import numpy as np, pandas as pd
import walk as W, signals as S, fast
sys.path.insert(0, str(W.HERE.parent / "scales" / "share")); import candles
X, b = S.build(fast.COINS); z = pd.read_pickle(S.CACHE / "said_trees_4h_real.pkl"); pos = W.rule((z["size"] * z["way"] * b["s"] * 2).where(b["age"] >= 2160))
px = candles.panel("15min"); px["close"] = px["close"]["2018-04-01":]; q = pos.copy(); q.index += pd.Timedelta("45min"); q = q.reindex(px["close"].index, method="ffill", limit=3)[list(px["close"])]; out = {}
for k in range(5):
    h, r, g, c, f, t, n = fast.run(q, px, k); d = (g - c - f).sum(axis=1).div(n).fillna(0).resample("D").sum(); out[f"{15 * k} minutes"] = {"sharpe": fast.sh(d), "a day %": round(100 * float(d.mean()), 3)}
(W.RES / "minutes_late.json").write_text(json.dumps(out, indent=1) + "\n"); print(json.dumps(out, indent=1))
