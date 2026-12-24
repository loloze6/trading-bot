"""Dig 5, book: what every script here reads. Hours H, UTC. I(level) = (buyers' money - sellers') / sum, hour's average known at H (fetch.py). `x`: a coin's I less its own 30-day average, over its 30-day deviation, within 3; `m`: average of the coins (8 at least): exactly depth/rules.py's zed.
CAN'T LEAK: all rolling windows end at H; `after` is the price one minute after H."""
import sys; from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent), str(HERE.parent / "depth"), str(HERE)]; import fast, rules as R
import importlib.util as iu; s_ = iu.spec_from_file_location("book_fetch", HERE / "fetch.py"); fetch = iu.module_from_spec(s_); s_.loader.exec_module(fetch)
D = Path("/root/book"); COINS = R.M.COINS; YEARS = (2023, 2024, 2025, 2026); IDX = pd.date_range("2022-11-01", "2026-08-31 23:00", freq="h")
def raw(c, k="h"):
    f = D / f"{k}_{c}.pkl"
    if not f.exists(): fetch.table(c, k).to_pickle(f)
    return pd.read_pickle(f)
def prices(): P = {c: pd.read_pickle(D / f"price_{c}.pkl") for c in COINS}; return tuple(pd.DataFrame({c: P[c][k] for c in COINS}).reindex(IDX) for k in ("at", "after"))
def imbalance(levels=(1,), k="mean"):
    O = {l: {} for l in levels}
    for c in COINS:
        b = raw(c); m = b[k]
        for l in levels: O[l][c] = ((m[-l] - m[l]) / (m[-l] + m[l])).where(b["n"].squeeze() >= 30)
    return {l: pd.DataFrame(v).reindex(IDX) for l, v in O.items()}
