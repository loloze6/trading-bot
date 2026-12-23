"""Lead 3: does free outside information say, a day ahead, how the coins or our portfolio will do over the next 20 days?
  STUDY_CACHE=DIR VENV_PYTHON runs/study_1m/outside.py
Rules, written before the result (2026-12-23):
- 7 signals from files here, each as its value against its own past 250 days (value minus mean, over swing), read from its file's
  `timestamp` (when it was available): the 20-day change of the S&P 500, VIX, US 2-year rate, US 10-year rate, dollar lending rate
  (Bitfinex); the level of VIX and of fear and greed.
- 2 targets: the next 20 days of (a) the 25 research coins held in equal parts, (b) the replay without hindsight. 14 variants.
- t from a regression with errors for overlapping days (Newey-West, 40 lags). On days to 2021-12-31: goes on if |t| >= 2.7 (14 tries).
  From 2022, read only for those: the same sign and |t| >= 1.5. None: no research run is asked on this information for now.
Why this can't leak: each value is used from the first day after its file's timestamp; the 250 days are past days."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import capacity as cap, cross_section as cs, coins as cn
def rd(f):
    d = pd.read_csv(cs.LOCAL / f); s = pd.Series(d.iloc[:, 1 if f.startswith("fear") else 2].astype(float).to_numpy(), index=pd.to_datetime(d.timestamp).dt.normalize() + pd.Timedelta(days=1))
    return s[~s.index.duplicated(keep="last")].asfreq("D").ffill(limit=7)
def tstat(x, y, L=40):
    j = pd.concat([x, y], axis=1).dropna(); a = j.iloc[:, 0] - j.iloc[:, 0].mean(); b = j.iloc[:, 1] - j.iloc[:, 1].mean(); be = (a * b).sum() / (a * a).sum(); u = (a * (b - be * a)).to_numpy()
    v = (u @ u) + 2 * sum((1 - l / (L + 1)) * (u[l:] @ u[:-l]) for l in range(1, L + 1)); return round(float(be * (a * a).sum() / v ** .5), 2), len(j)
if __name__ == "__main__":
    sp, vx, r2, r10, le, fg = (rd(f) for f in ("fred_SP500_1d.csv", "fred_VIXCLS_1d.csv", "fred_DGS2_1d.csv", "fred_DGS10_1d.csv", "bitfinex_fUSD_p30_1d.csv", "fear_greed_daily.csv"))
    sig = {"S&P change": np.log(sp).diff(20), "VIX change": np.log(vx).diff(20), "2y change": r2.diff(20), "10y change": r10.diff(20), "lending change": le.diff(20), "VIX level": vx, "fear and greed": fg}
    sig = {k: (s - s.rolling(250, min_periods=200).mean()) / s.rolling(250, min_periods=200).std() for k, s in sig.items()}
    C = {}
    for c in cn.common_record_coins():
        d = pd.read_csv(cs.LOCAL / f"kraken_{c}USD_1d.csv", usecols=["timestamp", "close"]); d.index = pd.to_datetime(d.timestamp.str[:10]); d = d[d.index <= cs.END]; C[c] = d.close[~d.index.duplicated()]
    m = pd.DataFrame(C).asfreq("D").pct_change(fill_method=None)["2016":].mean(axis=1); x = cap.frame("replay"); p = (x.gross - x.t * 9.5e-4 - x.p * x.f).groupby(level="day").mean(); out = {}
    for tn, t in (("coins", m), ("portfolio", p)):
        y = t.rolling(20).sum().shift(-20)            # row d: the days d+1 to d+20
        for k, s in sig.items():
            a, n = tstat(s, y[:"2021-12-11"]); o = {"t to 2021": a, "days": n}
            if abs(a) >= 2.7: o["t from 2022"] = tstat(s, y["2022":])[0]
            out[f"{tn} | {k}"] = o; print(tn, "|", k, o)
    (HERE / "outside.json").write_text(json.dumps(out, indent=1) + "\n")
