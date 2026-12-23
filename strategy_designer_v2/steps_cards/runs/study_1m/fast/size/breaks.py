"""Size, first question: when the price leaves its place by a set distance, does it go on or come back, and does the size expected beforehand change the answer?
  VENV_PYTHON breaks.py [flip]     -> breaks.json (breaks_flip.json: the same on minutes whose way is drawn at random)
RULES AND BAR, written and committed before any result (the time is the commit's). Days 2018-01-01 to 2021-12-31, Binance spot minutes, 20 coins of the 25 (the others were listed later).
- Every H = 1, 4 or 24 hours (from 00:00 UTC), at each coin without a position: S = expected |move| over the next H hours (scales/share/large_moves.py, `all`, on hours closed before).
- Two levels, the last minute's close +/- k x S, k = 0.5, 1, 2, waiting H hours. The one touched is the entry; then held H hours. Protection: the opposite level (following), or the same distance again beyond the level (against).
- Both ways: follow the break; or bet it comes back. Three sets of moments: all; only when S is in the largest fifth of the last year's; only in the smallest fifth.
- 3 x 3 x 2 x 3 = **54 variants. Bar for 54: t at least 3.3** after 9.5 bps a side, the fill at the worse price and funding; sharpe above 0 in 3 of the 4 years; and still earning after costs when every entry and exit is done ONE HOUR late.
  Rule 11 beside it: the neighbours (k and H a third shorter and longer) and double cost.
- Expected (scales' table): under 4 hours breaks come back, at 24 hours they go on a little. What pays, if anything, is 24 h followed when a large move is expected (the cost is then small beside the move). A size alone
  cannot pay: on `flip` (same sizes, ways at random) every variant must lose its costs. If one earns there, the simulator is wrong.
Found after the run: the forecast has no value on Binance in 2018 (its line needs a year of hours), so this test covers 2019 to 2021. states.py uses the last day's swing instead, known from 2018.
Why this can't leak: S and its fifths use hours closed before the placement; the fifths' limits come from the year before; orders.py fills from the next minute on."""
import json, sys, time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
import minutes, orders, fast, candles, large_moves as lm
HERE = Path(__file__).resolve().parent; A, Z = pd.Timestamp("2018-01-01"), pd.Timestamp("2021-12-31"); DAYS = pd.date_range(A, Z); HS, KS, WAYS, SETS = (1, 4, 24), (.5, 1, 2), (1, -1), ("all", "largest", "smallest")
def size(H):
    f = minutes.DIR / f"expected_{H}h.pkl"
    if not f.exists(): lm.expected(candles.panel("1h"), H).to_pickle(f)
    return pd.read_pickle(f)
def limits(S, q):
    """each hour's limit: the q-th part of the forecasts of the year before its month, all coins"""
    v = {}
    for m in S.index.to_period("M").unique(): z = S[m.start_time - pd.Timedelta("365D"):m.start_time - pd.Timedelta("1h")].stack(); v[m] = z.quantile(q) if len(z) > 2000 else np.nan
    return pd.Series(S.index.to_period("M").map(v), S.index).astype(float)
def places(s, t0, n, H):
    """placement minutes (index in the coin's grid) every H hours, with the size known there: the row stamped one hour before"""
    s = s[A - pd.Timedelta("1h"):].dropna(); t = s.index + pd.Timedelta("1h"); ok = (t.hour % H == 0) & (t >= A) & (t <= Z + pd.Timedelta("23h")); i = ((t[ok] - t0) / pd.Timedelta("1min")).astype(int).to_numpy(); return i, s[ok].to_numpy(), t[ok]
def last_close(c, i):
    j = i - 1
    for _ in range(30): j = np.where(np.isnan(c[j]) & (j > 0), j - 1, j)
    return c[j]
def coin(a):
    c, jobs, seed = a; t0, M = minutes.load(c, "spot"); M = orders.flip(M, seed * 1000 + fast.COINS.index(c)) if seed else M; o, h, l, cl = (M[k] for k in ("open", "high", "low", "close")); out = {}; d0 = t0.normalize(); day0 = int((t0 - d0) / pd.Timedelta("1min")); days = (day0 + len(o)) // 1440 + 2
    for name, H, k, way, sel, late in jobs:
        S = size(H)[c] if c in size(H) else None
        if S is None or not S.notna().any(): continue
        i, s, t = places(S, t0, len(o), H); p = last_close(cl, i)
        if sel != "all": L = LIM[H, sel].reindex(t - pd.Timedelta("1h")).to_numpy(); s = np.where((s > L) if sel == "largest" else (s < L), s, np.nan)
        T, G, K = orders.sim(o, h, l, cl, i, p * (1 + k * s), p * (1 - k * s), p, H * 60, H * 60, way, 2., late, day0, days, fast.COST, i * 0); out[name] = (t0, T, G, K, d0)
    return c, out
LIM = {}
def run(jobs, seed=0, save=None, verbose=True):
    """jobs: (name, H, k, way, set, minutes late)"""
    for H in {j[1] for j in jobs}: S = size(H); LIM[H, "largest"], LIM[H, "smallest"] = limits(S, .8), limits(S, .2)
    with ProcessPoolExecutor(4) as ex: got = list(ex.map(coin, [(c, jobs, seed) for c in minutes.coins()]))
    res, daily, trades = {}, {}, {}
    for j in jobs:
        R = {c: o[j[0]] for c, o in got if j[0] in o}; live = size(j[1]).notna().resample("D").max().reindex(DAYS).fillna(False).astype(bool)[list(R)]; res[j[0]], daily[j[0]], trades[j[0]] = orders.judge(R, live, j[0])
    if save: (HERE / save).write_text(json.dumps(res, indent=1, default=float) + "\n")
    return res, daily, trades
def line(r): return " | ".join(str(r.get(k)) for k in ("trades", "right, of 100", "average win / average loss, after costs", "gain a trade before costs, bps", "after costs", "lost to the fill, bps", "sharpe before costs", "sharpe", "t"))
if __name__ == "__main__":
    seed = 1 if "flip" in sys.argv else 0; J = [(f"{H}h k{k} {'follow' if w > 0 else 'against'} {s}", H, k, w, s, 0) for H in HS for k in KS for w in WAYS for s in SETS]; t = time.time()
    for H in HS: size(H)
    r, _, _ = run(J, seed, "breaks_flip.json" if seed else "breaks.json"); print("variant | trades | right | win/loss | gross bps | net bps | fill bps | sharpe gross | sharpe | t")
    for k, v in r.items(): print(k, "|", line(v))
    print(round(time.time() - t), "s")
