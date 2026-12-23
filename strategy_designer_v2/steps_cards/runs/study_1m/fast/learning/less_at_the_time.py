"""Rule 17 on `keep` (variant 22, less.py), from what at_the_time.py saved; nothing taught again.   VENV_PYTHON less_at_the_time.py -> tables/less_at_the_time.json
WRITTEN BEFORE: it stands if on the list of the day Sharpe is at least 0.5 at 9.5 bps and it still earns one hour late; better than the candidate if above it at 15 bps on both sets of coins.
Binance's closes. A coin that leaves the list is sold. Why this can't leak: as at_the_time.py and less.py."""
import json
import pandas as pd
import walk as W, signals as S, at_the_time as A, less
M = A.listed(); out = {}
for k in ("list", "unseen"):
    z = pd.read_pickle(S.CACHE / f"time_{k}.pkl"); X, b = None, None; C = pd.DataFrame({c: pd.read_pickle(S.CACHE / "hours" / f"{c}.pkl")["close"] for c in z["way"]}).reindex(z["way"].index).ffill(limit=6); import numpy as np
    r = np.log(C).diff(); s = r.rolling(720, min_periods=480).std().clip(lower=1e-4); g = (z["size"] * z["way"] * s * 2).where(z["trade"]); old = W.rule(g); assert (old == z["pos"]).all().all(), k
    out[k] = {n: {a: v for a, v in A.judge(p, C, z["trade"]).items() if a in ("sharpe", "t", "one hour late", "at 15 bps", "at 20 bps", "by year", "bps a dollar traded")} for n, p in (("candidate", old), ("keep", less.keep(g)))}
(W.RES / "less_at_the_time.json").write_text(json.dumps(out, indent=1) + "\n")
for k, v in out.items():
    for n, x in v.items(): print(k, n, x)
