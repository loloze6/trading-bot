"""Dig 5, book: what every script here reads. Hours H, UTC. I(level) = (buyers' money - sellers') / sum, hour's average known at H (fetch.py). `x`: a coin's I less its own 30-day average, over its 30-day deviation, within 3; `m`: average of the coins (8 at least): exactly depth/rules.py's zed.
CAN'T LEAK: all rolling windows end at H; `after` is the price one minute after H."""
import sys; from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent), str(HERE.parent / "depth"), str(HERE)]; import fast, rules as R
import importlib.util as iu; s_ = iu.spec_from_file_location("book_fetch", HERE / "fetch.py"); fetch = iu.module_from_spec(s_); s_.loader.exec_module(fetch)
D = Path("/root/book"); COINS = R.M.COINS; YEARS = (2023, 2024, 2025, 2026); IDX = pd.date_range("2022-11-01", "2026-08-31 23:00", freq="h")
def raw(c, k="h", clean=True):
    """clean: the archive's own faults taken out (found 2026-12-24, before any cause was looked for): an hour is empty for a coin when more than half its rows repeat the row before (feed frozen: ALL coins, 2025-04-16 12:00 to 2025-05-19 11:00), or when in more than half
    its rows one side holds under a tenth of the money (|I| > 0.8: half the coins and more on 2025-08-25/26, 08-29, 10-10 to 10-15, 10-30; ETH and XRP also at other hours). The rule is the coin's own rows, no price."""
    f = D / f"{k}_{c}.pkl"
    if not f.exists():
        x = fetch.table(c, k); w = pd.concat([v for v in (pd.read_pickle(D / f"rows_{c}_{y}.pkl") for y in YEARS) if v is not None]); h = (w.index + pd.Timedelta("1min")).ceil(k); same = (w[[-5., -1., 1., 5.]].diff().abs().sum(axis=1) == 0).groupby(h).mean(); x["bad"] = ((same > .5) | ((((w[-1.] - w[1.]) / (w[-1.] + w[1.])).abs() > .8).groupby(h).mean() > .5)).reindex(x.index); x.to_pickle(f)
    x = pd.read_pickle(f); b = x.pop("bad").squeeze().astype(bool)
    if clean: x.loc[b.to_numpy(), "n"] = 0
    return x
def prices(): P = {c: pd.read_pickle(D / f"price_{c}.pkl") for c in COINS}; return tuple(pd.DataFrame({c: P[c][k] for c in COINS}).reindex(IDX) for k in ("at", "after"))
def imbalance(levels=(1,), k="mean", clean=True):
    O = {l: {} for l in levels}
    for c in COINS:
        b = raw(c, clean=clean); m = b[k]
        for l in levels: O[l][c] = ((m[-l] - m[l]) / (m[-l] + m[l])).where(b["n"].squeeze() >= 30)
    return {l: pd.DataFrame(v).reindex(IDX) for l, v in O.items()}
