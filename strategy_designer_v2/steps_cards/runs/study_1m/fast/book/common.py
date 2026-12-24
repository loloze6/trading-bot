"""Dig 5, book: what every script here reads. Hours H, UTC. I(level) = (buyers' money - sellers') / sum, hour's average known at H (fetch.py). `x`: a coin's I less its own 30-day average, over its 30-day deviation, within 3; `m`: average of the coins (8 at least): exactly depth/rules.py's zed.
CAN'T LEAK: all rolling windows end at H; `after` is the price one minute after H."""
import sys; from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent), str(HERE.parent / "depth"), str(HERE)]; import fast, rules as R
D = Path("/root/book"); COINS = R.M.COINS; YEARS = (2023, 2024, 2025, 2026); IDX = pd.date_range("2022-11-01", "2026-08-31 23:00", freq="h")
def raw(c, k="h"): o = [pd.read_pickle(D / f"book_{c}_{y}.pkl") for y in YEARS]; x = pd.concat([v[k] for v in o if v is not None]); return x[~x.index.duplicated(keep="first")] if k == "5min" else merge(x)
def merge(x):       # the first hour of a year is cut in two files: weighted by their rows
    d = x.index[x.index.duplicated()].unique()
    for h in d: g = x.loc[[h]]; n = g["n"].to_numpy().ravel(); v = g.iloc[-1].copy(); v["mean"] = (g["mean"].to_numpy() * n[:, None]).sum(0) / n.sum(); v["n"] = n.sum(); x = x.drop(h); x.loc[h] = v.to_numpy()
    return x.sort_index()
def prices(): P = {c: pd.read_pickle(D / f"price_{c}.pkl") for c in COINS}; return tuple(pd.DataFrame({c: P[c][k] for c in COINS}).reindex(IDX) for k in ("at", "after"))
def imbalance(levels=(1,), k="mean"):
    O = {l: {} for l in levels}
    for c in COINS:
        b = raw(c); m = b[k]
        for l in levels: O[l][c] = ((m[-l] - m[l]) / (m[-l] + m[l])).where(b["n"].squeeze() >= 30)
    return {l: pd.DataFrame(v).reindex(IDX) for l, v in O.items()}
