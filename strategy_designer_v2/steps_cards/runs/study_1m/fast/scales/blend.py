"""OWN16 without the luck of its two lengths: its six neighbours held together, equal parts.
  VENV_PYTHON blend.py      -> blend.json
RULES, written before the result (2026-12-24 Paris), days 2018-08-26 to 2021-12-31: the average of the positions of past 16, 24, 48 h x held 16, 24 h (candidate.py; t alone 1.7 to 4.0,
 average 2.6), on the 25 most traded coins of the time. One variant: 182 tries. PASSES if t is at least 3.6, one hour late above 0, Sharpe above 0 in 3 of the 4 years, +0.1 beside the bot.
 It was thought of after candidate.py failed. If it fails, the own-part rule is closed as a price-only bet with this data; no other mix is tried.
Expected: t about 3, not enough. Why this can't leak: as candidate.py."""
import json, sys
import numpy as np, pandas as pd
import candidate as K
from patterns import fast
P = [K.U.own16(K.C, K.M, L=l, K=k) for l in (16, 24, 48) for k in (16, 24)]; p = sum(x.fillna(0) for x in P).where(K.C.notna()) / 6; d, g, h, t, w = K.net(p); L = K.net(p, late=1)[0]
bot = pd.read_csv(fast.HERE / "bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0]; k = pd.concat({"b": bot, "x": d}, axis=1).dropna(); u = (k / k.rolling(90, min_periods=60).std().shift(1)).dropna()
y = {int(a): fast.sh(v) for a, v in d.groupby(d.index.year)}; o = {"t": K.U.tt(d), "sharpe": fast.sh(d), "one hour late": K.U.tt(L), "by year": y, "per dollar traded, bps": round(1e4 * float(g.sum().sum() / t.sum()), 1), "beside the bot": [fast.sh(u.b), fast.sh(.75 * u.b + .25 * u.x)]}
o["PASSES"] = bool(o["t"] >= 3.6 and o["one hour late"] > 0 and sum(v > 0 for v in y.values()) >= 3 and o["beside the bot"][1] - o["beside the bot"][0] >= .1); print(json.dumps(o, indent=1)); (K.HERE / "blend.json").write_text(json.dumps(o, indent=1) + "\n")
