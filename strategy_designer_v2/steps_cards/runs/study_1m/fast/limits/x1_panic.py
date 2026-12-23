"""Crossing 1: the crowd's panic x orders already waiting under the price (CROSSINGS.md), on the coins most traded at the time.
  STUDY_CACHE=DIR VENV_PYTHON limits/x1_panic.py
Known before: at market the panic rule fails on these coins (its gain is gone within 15 minutes); panic_days.py: my candidate already fills in panics, 45 % of its fills, +65 bps after costs there against +111 outside.
RULES, written before any result of this file (2026-12-24):
- Panic at an hour's close: over 4 hours the members' average coin fell at least 3 of its own usual swings (30 days). Then, on the half of the members that fell most over those 4 hours (each in its own usual swing), a purchase waits
  60 minutes at k usual hourly moves under the close, a quarter of the coin's money; `half`: out at half the way back to that close, else at market 4 hours after the decision; `4 h`: out at market then.
- 4 VARIANTS: k = 1, 2, each with `half` and `4 h`. Tried: 36 here + 23 of crowd + 4 = 63. BAR: t >= 3.3 on both fills, still earning one hour late on both, 3 of the years 2018 to 2021 above 0 on both (2018 from 08-26).
- Expected: it fails: in a panic the price runs far through a waiting order (middle 305 bps in the hour under k = 4). WRONG if one passes.
Why this can't leak: panic and ranks use closed hours up to the decision; members from the days before."""
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd, sim, book, at_the_time as T
def closes(c): a = T.load(c, 0); B = sim.bars(a); return pd.Series(B["c"], index=B["i"] + a["t0"], name=c).where(B["i"] >= a["first"])
def picks(M):
    with ProcessPoolExecutor(4) as ex: C = pd.concat(list(ex.map(closes, M.columns)), axis=1).sort_index()
    day = pd.to_datetime(C.index // 1440 * 1440 * 60, unit="s"); mem = M.reindex(day).set_axis(C.index).fillna(False).astype(bool); r = np.log(C).diff(); m = r.where(mem).mean(axis=1); on = m.rolling(4).sum() / (m.rolling(720, min_periods=480).std() * 2) <= -3
    z = (r.rolling(4).sum() / (r.rolling(720, min_periods=600).std() * 2)).where(mem); k = z.rank(axis=1, pct=True) <= .5; return k.where(on, False).astype(bool)
def rule(a, k, half):
    B = sim.bars(a); c = B["c"]; s = book.swing(c); on = PICK[a["coin"]].reindex(B["i"] + a["t0"]).fillna(False).to_numpy(bool); return sim.orders(B["i"], 1., (np.isfinite(s) & on) / 4, c * (1 - k * s), 60, B["i"] + 240, tgt=c * (1 - k * s / 2) if half else None)
if __name__ == "__main__":
    M = pd.read_pickle(T.F); M = M.loc[:, M.any()]; PICK = picks(M); print("hours of panic", int(PICK.any(axis=1).sum())); book.MEMBERS, book.LOAD, book.FROM, book.COINS = M, T.load, T.A, list(M.columns)
    book.table([book.result(rule, f"X1 panic k{k} {'half' if h else '4 h'}", (k, h), verbose=False)[0] for k in (1, 2) for h in (0, 1)])
