"""What would the 28-day coin-against-coin book (cross_section_wide.py: missed its bar, t 2.26) add beside the portfolio? Days to 2021 only.
  STUDY_CACHE=DIR VENV_PYTHON runs/study_1m/momentum_adds.py
Written before: one blend, a quarter of the risk to it (volatility of the last 90 days, known the day before), three quarters to the replay without
hindsight (paid costs, funding). It is worth proposing if the blend's Sharpe is at least 0.2 above the replay's own. Its result there is the best of
18 tries: the real gain is smaller. 2022 on is not read. Why this can't leak: as cross_section_wide.py; the split uses days before."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import cross_section as cs, cross_section_wide as cw, capacity as cp
C, V, top = cw.load("2021-12-31"); r, B = cs.books(C, V, top); k = next(x for x in B if "28" in x)
m = cs.run(B[k], r, pd.DataFrame(0.0, index=C.index, columns=C.columns), 15e-4)
p = cp.daily(cp.frame("replay"), 0, 1, None, bps=9.5); d = pd.concat([p, m], axis=1, keys=["p", "m"]).dropna()[:"2021-12-31"]
u = d / d.rolling(90, min_periods=60).std().shift(1); u = u.dropna(); b = .75 * u.p + .25 * u.m; sh = lambda z: round(float(z.mean() / z.std() * 365 ** .5), 2)
y = lambda z: round(100 * float((1 + z * cp.at20(lambda s: z * s)).prod() ** (365 / len(z)) - 1), 1)
out = {"book": k, "days": len(u), "from": str(u.index[0].date()), "correlation": round(float(d.corr().iloc[0, 1]), 2), "sharpe": {"portfolio": sh(u.p), "momentum": sh(u.m), "blend": sh(b)}, "yearly at a 20 % fall": {"portfolio": y(u.p), "blend": y(b)}}
print(json.dumps(out, indent=1)); (HERE / "momentum_adds.json").write_text(json.dumps(out, indent=1) + "\n")
