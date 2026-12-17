"""Shared measures for the night's coin-selection tests (record: ../../NIGHT_20261217_COIN_SELECTION_RUN.md).

- `load()`: the coin-days of build_coin_days.py as day x coin tables (net, gross, turn, active).
- `coin_factors(G, A, before)`: each coin's coin factor (common/sizing.md: reference volatility / the coin's combined
  return's volatility on active days), measured on the days before `before` only; a coin with fewer than 60 active
  days there gets the median of the others (as sizing.factors' default).
- `portfolio(N, coins, cf, start, end)`: the list's daily return: the coins with a row that day, each at its coin
  factor, averaged (rule 6).
- `measures(r)`: Sharpe, yearly, worst fall, and the return at a 20 % fall (the series scaled so its own worst fall is
  20 %: the frame of change.md, size = 0.40 / (2 x worst fall), on the judged days).
- `random_lists`: the luck figure, lists of the same size drawn from the same pool at each choice date.

Why this cannot leak: a coin factor uses days before the choice date only; a list is fixed at its choice date from
information dated before it (each test states which); the judged days come after it. The scale to a 20 % fall is
measured on the judged days themselves for every list alike (a reading, the same for the rule and its references).
"""
import math
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
REF = 0.20 / math.sqrt(365)
POOL_TESTED = ["AAVE", "ADA", "ALGO", "ATOM", "AVAX", "BCH", "BTC", "CRV", "DOGE", "DOT", "ETH", "FIL", "GRT", "INJ",
               "LDO", "LTC", "NEAR", "TRX", "XRP"]          # the present choice, minus its 5 final coins (not read)
NEW = ["ALICE", "APT", "ARB", "AXS", "BAT", "CFX", "ICP", "PAXG", "QNT"]
DATA_ONLY = ["ZEC", "XMR"]
POOL = POOL_TESTED + NEW


def load():
    d = pd.read_csv(HERE / "coin_days.csv.gz", parse_dates=["day"])
    t = {k: d.pivot(index="day", columns="coin", values=k) for k in ("net", "gross", "turn", "active", "cost")}
    t["active"] = t["active"].astype(float).fillna(0) > 0
    t["window"] = d.drop_duplicates("day").set_index("day").window.sort_index()
    t["cost1"] = d.groupby("coin").cost.first()
    return t


def coin_factors(G, A, before, min_days=60):
    g = G[G.index < before]
    a = A.reindex(g.index).fillna(False)
    vol = {c: g[c][a[c] & g[c].notna()].std() for c in G.columns if (a[c] & g[c].notna()).sum() >= min_days}
    cf = {c: REF / v for c, v in vol.items() if v > 0}
    default = float(np.median(list(cf.values()))) if cf else 1.0
    return {c: cf.get(c, default) for c in G.columns}


def portfolio(N, coins, cf, start=None, end=None):
    x = N[list(coins)]
    if start is not None:
        x = x[x.index >= start]
    if end is not None:
        x = x[x.index < end]
    x = x * pd.Series({c: cf[c] for c in coins})
    return x.mean(axis=1, skipna=True).dropna()


def measures(r, fall=0.20):
    if len(r) < 30 or r.std() == 0:
        return {"sharpe": np.nan, "yearly": np.nan, "worst_fall": np.nan, "at20": np.nan, "days": len(r)}
    eq = (1 + r).cumprod()
    wf = float((1 - eq / eq.cummax()).max())
    yearly = float(eq.iloc[-1] ** (365 / len(r)) - 1)
    k = fall / wf if wf > 0 else 1.0
    eq2 = (1 + k * r).cumprod()
    at = float(eq2.iloc[-1] ** (365 / len(r)) - 1)
    return {"sharpe": round(float(r.mean() / r.std() * math.sqrt(365)), 3), "yearly": round(yearly, 4),
            "worst_fall": round(wf, 4), "at20": round(at, 4), "days": len(r)}


def chain(pieces):
    """Concatenate the daily returns of consecutive judged periods (each list fixed at its own choice date)."""
    return pd.concat([p for p in pieces if len(p)]).sort_index()


def percentile(value, draws):
    draws = np.asarray([x for x in draws if not np.isnan(x)])
    return float((draws >= value).mean()) if len(draws) else np.nan
