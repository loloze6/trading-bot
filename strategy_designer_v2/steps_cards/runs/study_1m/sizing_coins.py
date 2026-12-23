"""Lead 4: (a) does sizing by the portfolio's own recent swing pay; (b) what does the number of coins bring.
  STUDY_CACHE=DIR VENV_PYTHON runs/study_1m/sizing_coins.py
Rules, written before the result (2026-12-23), on the replay without hindsight (spot, 9.5 bps, funding):
(a) each day's size x (the average swing so far / the swing of the last N days, known the day before), between 0.5 and 2; N = 20, 60 (2 variants).
    Chosen by Sharpe to 2021-12-31; kept only if the Sharpe and the return at a 20 % worst fall are both higher from 2022 on.
(b) 200 random draws of K coins among the 25 (K = 6, 12, 18, 25), from 2022: the middle Sharpe. It says what a longer list could bring; it picks
    no coin.
Why this can't leak: a day's size uses returns to the day before; (b) draws at random, never by result."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import capacity as cap
if __name__ == "__main__":
    x = cap.frame("replay"); x["net"] = x.gross - x.t * 9.5e-4 - x.p * x.f; d = x.net.groupby(level="day").mean(); out = {}
    sh = lambda z: round(float(z.mean() / z.std() * 365 ** .5), 2)
    def line(z):
        a, b = z[:"2021"], z["2022":]; k = cap.at20(lambda s: b * s); return {"sharpe to 2021": sh(a), "sharpe from 2022": sh(b), "from 2022, a year at a 20 % fall over these days": round(100 * float((1 + b * k).prod() ** (365 / len(b)) - 1), 1)}
    out["as today"] = line(d["2019":])
    for n in (20, 60):
        s = (d.expanding(90).std().shift(1) / d.rolling(n).std().shift(1)).clip(.5, 2).fillna(1); out[f"swing of {n} days"] = line((d * s)["2019":])
    M = x.net.unstack("coin")["2022":]; rng = np.random.default_rng(1)
    for k in (6, 12, 18, 25):
        q = [sh(M[list(rng.choice(M.columns, k, replace=False))].mean(axis=1).fillna(0)) for _ in range(200 if k < 25 else 1)]; out[f"{k} coins, from 2022"] = {"middle sharpe": round(float(np.median(q)), 2), "10 to 90 %": [round(float(np.quantile(q, a)), 2) for a in (.1, .9)]}
    for a, v in out.items(): print(a, v)
    (HERE / "sizing_coins.json").write_text(json.dumps(out, indent=1) + "\n")
