"""Lead 2: does being long the strong coins and short the weak ones pay, after real costs? (no model call)
  VENV_PYTHON runs/study_1m/cross_section.py choose | check NAME

THE RULES, written before any result (2026-12-23):
- Coins: the 35 portfolio coins (common/coins.py; the 4 final coins never read), each after its first 90 days, on joined daily prices.
  A day needs 6 coins at least.
- A book: each day the coins are ranked by a signal known at the close; weight = rank minus the average rank, scaled so that the
  weights' absolute values add to 1 (half long, half short). It is held H days: the average of the last H days' weights.
- Return of day d+1 = weights at d's close x each coin's return of d+1, minus 10 bps x the money traded, minus funding where a
  rate is on file (longs pay a positive rate); where none is, 0, and the share of coin-days without one is printed.
- 9 variants, no other:
    mom7 mom14 mom28 mom56 mom112   the past return over that many days, long the highest, H = 7
    rev1 rev3                       the past return over 1 and 3 days, long the LOWEST, H = 1 and 3
    calm28                          the 28-day swing, long the lowest, H = 7
    vol28                           the traded value of 7 days against 28 days, long the highest, H = 7
- `choose` reads days to 2021-12-31 only. A variant goes on only if its t (average / uncertainty) there is at least 2.5 (9 tries).
  `check` reads 2022-01-01 to 2026-08-31, once, for the best variant that goes on. It shows something if Sharpe > 0.5 there.
- WRONG if: no variant reaches 2.5, or the one that does is under 0.5 from 2022. Then no research is run on the lead as such.
Known bias: the list holds coins that still trade in 2026; coins that died are missing, which flatters buying weak coins (rev)
and hurts selling them (mom).
Why this can't leak: weights at d use closes and volumes to d only and earn from d+1; nothing after 2026-08-31 is loaded.
"""
import os, sys, json
from pathlib import Path
os.environ["PRICE_SERIES"] = "joined"
import numpy as np, pandas as pd
STEPS = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(STEPS / "common"))
import coins as cn  # noqa
LOCAL = STEPS.parents[1] / "trading-bot/local_data"; END = "2026-08-31"; COST = 10e-4

def load(end):
    C, V = {}, {}
    for c in cn.portfolio_group():
        d = pd.read_csv(cn.DATA / f"kraken_{c}USD_1d.csv", usecols=["timestamp", "close", "volume"])
        d.index = pd.to_datetime(d.timestamp.str[:10]); d = d[~d.index.duplicated()]
        d = d[d.index <= end]; C[c], V[c] = d.close, d.close * d.volume
    C, V = pd.DataFrame(C).asfreq("D"), pd.DataFrame(V).asfreq("D")
    C, V = C[C.index >= "2015-10-01"], V[V.index >= "2015-10-01"]
    old = C.notna().cumsum() > 90
    return C.ffill(limit=1), V, old

def funding(index, cols):
    """The day's funding rate a long pays, as a share of the position: Kraken's hours, else Binance's 8-hour rates."""
    F = pd.DataFrame(np.nan, index=index, columns=cols)
    b = STEPS.parents[1] / "live_preparation/funding/data/binance"
    for c in cols:
        for f in (LOCAL / f"krakenfutures_{c}USD_funding_1h.csv",):
            if f.exists():
                F.loc[:, c] = read_rate(f).reindex(index)
        for f in b.glob(f"{c}.csv.gz"):
            F[c] = F[c].fillna(read_rate(f).reindex(index))
    return F

def read_rate(f):
    d = pd.read_csv(f); t = next(x for x in d.columns if "time" in x.lower() or x == "day")
    r = next(x for x in d.columns if "relative" in x.lower()) if any("relative" in x.lower() for x in d.columns) else next(x for x in d.columns if "rate" in x.lower())
    ts = pd.to_datetime(d[t], unit="ms", utc=True) if np.issubdtype(d[t].dtype, np.number) else pd.to_datetime(d[t], utc=True, format="ISO8601")
    x = d[r].astype(float)
    if "_funding_1h" in str(f):     # a rate PER HOUR, one row every 8, 4 or 1 hours: it runs until the next row (local_data/README.md 3.3b). Fixed 2026-12-23: it was summed as is.
        x = x * (-ts.diff(-1).dt.total_seconds() / 3600).fillna(1).clip(1, 8)
    return x.groupby(ts.dt.tz_localize(None).dt.normalize()).sum()

def books(C, V, old):
    r = C.pct_change(fill_method=None)
    s = {f"mom{L}": (C / C.shift(L) - 1, 7) for L in (7, 14, 28, 56, 112)}
    s |= {f"rev{L}": (-(C / C.shift(L) - 1), L) for L in (1, 3)}
    s["calm28"] = (-r.rolling(28, min_periods=25).std(), 7)
    s["vol28"] = (V.rolling(7, min_periods=6).mean() / V.rolling(28, min_periods=25).mean(), 7)
    out = {}
    for k, (x, H) in s.items():
        x = x.where(old & C.notna()); n = x.notna().sum(axis=1)
        w = x.rank(axis=1); w = w.sub(w.mean(axis=1), axis=0); w = w.div(w.abs().sum(axis=1), axis=0)
        out[k] = w.where(n >= 6, 0.0).fillna(0.0).rolling(H, min_periods=1).mean()
    return r, out

def run(w, r, F, cost=COST):
    held = w.shift(1).fillna(0.0)
    return (held * r.fillna(0)).sum(axis=1) - (w - w.shift(1).fillna(0)).abs().sum(axis=1).shift(1).fillna(0) * cost - (held * F.fillna(0)).sum(axis=1)

def show(x, w):
    x = x[w.abs().sum(axis=1).shift(1).reindex(x.index) > 0]; n = len(x); e = (1 + x).cumprod()
    return {"days": n, "sharpe": round(x.mean() / x.std() * 365 ** .5, 2), "t": round(x.mean() / x.std() * n ** .5, 2), "yearly_%": round(x.mean() * 36500, 1),
            "worst_fall_%": round(100 * (1 - (e / e.cummax()).min()), 1), "traded_a_day": round(float(w.diff().abs().sum(axis=1).reindex(x.index).mean()), 3)}

if __name__ == "__main__":
    choose = sys.argv[1] == "choose"
    a, z = ("2016-01-01", "2021-12-31") if choose else ("2022-01-01", END)
    C, V, old = load(z); r, B = books(C, V, old); F = funding(C.index, C.columns)
    names = list(B) if choose else [sys.argv[2]]
    res = {}
    for k in names:
        net, w = run(B[k], r, F)[a:z], B[k][a:z]
        res[k] = {"net": show(net, w), "before costs": show(run(B[k], r, F * 0, 0)[a:z], w), "by_year_%": {int(y): round(100 * g.sum(), 1) for y, g in net.groupby(net.index.year)}}
        print(k, json.dumps(res[k]))
    held = (old & C.notna())[a:z]
    print("coins a day", held.sum(axis=1).groupby(held.index.year).mean().round(1).to_dict(), "| coin-days with a funding rate", round(float(F[a:z].notna().where(held).sum().sum() / held.sum().sum()), 2))
    (Path(__file__).parent / f"cross_section_{'choose' if choose else 'check_' + sys.argv[2]}.json").write_text(json.dumps(res, indent=1) + "\n")
