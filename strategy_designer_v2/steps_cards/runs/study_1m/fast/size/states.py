"""Size, second question: after a calm, does the break go on enough to pay? (the first test, breaks.py: at all 9 lengths and distances breaks out of small expected moves did better than breaks out of large ones)
  VENV_PYTHON states.py [flip]     -> states.json (states_flip.json: minutes whose way is drawn at random)
RULES AND BAR, written and committed before any result (the time is the commit's). Days 2018-01-01 to 2021-12-31, Binance spot minutes, 20 coins, fills and costs of orders.py.
- State, known at each hour: the coin's average hourly |move| over the last 24 hours, divided by its own over the last 30 days. Calm: in the lowest fifth of that ratio over the year before (all coins); agitated: in the highest.
- A. Every 4 hours, two stop orders for 4 hours: at the last close +/- one usual day's move (24-hour swing x root 24) [`swing`], or at the highest and lowest of the last 24 hours [`range`].
  Followed, held 24 or 72 hours, protection at the opposite level; in calm, at all times, in agitation: 12 variants. In agitation also bet against (protection as far again beyond): 4 variants.
- B. The day's first range, a clock where the size is known to grow (the US open, 13:30 UTC): the highest and lowest since 00:00 [`day`] or since 07:00 [`europe`], two stops from 13:00 to 20:00 UTC, out at 00:00 UTC.
  At all times, and in calm: 4 variants. The same at the European open (range since 00:00, stops 07:00 to 13:00, out at 00:00): 2 variants.
- 22 variants, 76 with breaks.py. **Bar for 76: t at least 3.3**, sharpe above 0 in 3 of 4 years, still earning one hour late (shown beside every variant). Neighbours and double cost for a candidate only.
- Expected: A in calm earns before costs (10 to 60 bps a trade), after costs a Sharpe of 0.3 to 1; in agitation followed it loses; B earns less than its cost. If A in calm is under t 2, size alone brings no money through breaks, and the next
  use of size is choosing WHEN another signal of direction is played.
Why this can't leak: state and levels come from minutes before the placement; the fifths' limits from the year before the month; fills from the placement's minute on."""
import json, sys, time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
import minutes, orders, fast
from breaks import limits, last_close, A, Z, DAYS, line
HERE = Path(__file__).resolve().parent; WARM = pd.Timedelta("90D")
def hours(t0, M):
    """hourly high, low, close of a coin from its minutes; index = the hour's start"""
    k = int((t0.ceil("h") - t0) / pd.Timedelta("1min")); n = (len(M["close"]) - k) // 60; idx = pd.date_range(t0.ceil("h"), periods=n, freq="h"); cut = lambda x: M[x][k:k + n * 60].reshape(n, 60)
    with np.errstate(all="ignore"):
        import warnings; warnings.simplefilter("ignore"); H = pd.DataFrame({"high": np.nanmax(cut("high"), 1), "low": np.nanmin(cut("low"), 1)}, idx); H["close"] = pd.DataFrame(cut("close")).ffill(axis=1).iloc[:, -1].to_numpy()
    return H
def state(H):
    a = H.close.pct_change(fill_method=None).abs(); r, u = a.rolling(24, min_periods=20).mean(), a.rolling(720, min_periods=600).mean(); ok = H.index >= H.index[0] + WARM; return pd.DataFrame({"swing": (r * 24 ** .5).where(ok), "ratio": (r / u).where(ok)})
def ratio(c): t0, M = minutes.load(c, "spot"); return state(hours(t0, M)).ratio
def levels(kind, H, S, at):
    """up, down at the hours `at` (placement = the hour's start: rows before it only)"""
    P = H.shift(1).reindex(at); s = S.shift(1).reindex(at); c = P.close.to_numpy()
    if kind == "swing": return c * (1 + s.swing.to_numpy()), c * (1 - s.swing.to_numpy()), c
    if kind == "range": hi, lo = H.high.rolling(24, min_periods=20).max().shift(1).reindex(at), H.low.rolling(24, min_periods=20).min().shift(1).reindex(at)
    else: w = {"day": 13, "europe": 6, "asia": 7}[kind]; hi, lo = H.high.rolling(w, min_periods=w - 1).max().shift(1).reindex(at), H.low.rolling(w, min_periods=w - 1).min().shift(1).reindex(at)
    return hi.to_numpy(), lo.to_numpy(), c
def coin(a):
    c, jobs, seed, LIM = a; t0, M = minutes.load(c, "spot"); M = orders.flip(M, seed * 1000 + fast.COINS.index(c)) if seed else M; o, h, l, cl = (M[k] for k in ("open", "high", "low", "close")); H = hours(t0, M); S = state(H); d0 = t0.normalize(); day0 = int((t0 - d0) / pd.Timedelta("1min")); days = (day0 + len(o)) // 1440 + 5; out = {}
    if not S.ratio.notna().any(): return c, out, None
    for name, j in jobs.items():
        at = H.index[(H.index >= A) & (H.index <= Z + pd.Timedelta("23h")) & (H.index.hour.isin(j["at"]))]; up, dn, ce = levels(j["levels"], H, S, at); q = S.ratio.shift(1).reindex(at); lim = LIM.reindex(at - pd.Timedelta("1h"))
        ok = {"all": q.notna(), "calm": q < lim.lo.to_numpy(), "agitated": q > lim.hi.to_numpy()}[j["set"]].to_numpy() & np.isfinite(up) & (up > dn); up = np.where(ok, up, np.nan); i = ((at - t0) / pd.Timedelta("1min")).astype(int).to_numpy()
        until = i - at.hour.to_numpy() * 60 + 1440 if j.get("day end") else i * 0
        T, G, K = orders.sim(o, h, l, cl, i, up, dn, ce, j["valid"] * 60, j["hold"] * 60, j["way"], j.get("far", 2.), j.get("late", 0), day0, days, j.get("cost", fast.COST), until, j.get("rest", 0.)); out[name] = (t0, T, G, K, d0)
    return c, out, S.ratio.notna().resample("D").max()
def limit():
    f = minutes.DIR / "ratio_limits.pkl"
    if not f.exists():
        with ProcessPoolExecutor(4) as ex: R = pd.concat(dict(zip(minutes.coins(), ex.map(ratio, minutes.coins()))), axis=1)
        pd.DataFrame({"lo": limits(R, .2), "hi": limits(R, .8)}).to_pickle(f)
    return pd.read_pickle(f)
def run(jobs, seed=0, save=None):
    L = limit()
    with ProcessPoolExecutor(4) as ex: got = [g for g in ex.map(coin, [(c, jobs, seed, L) for c in minutes.coins()]) if g[2] is not None]
    live = pd.DataFrame({c: s for c, _, s in got}).reindex(DAYS).fillna(False).astype(bool); res, daily, trades = {}, {}, {}
    for n in jobs: res[n], daily[n], trades[n] = orders.judge({c: o[n] for c, o, _ in got}, live, n)
    if save: (HERE / save).write_text(json.dumps(res, indent=1, default=float) + "\n")
    return res, daily, trades
F4 = list(range(0, 24, 4)); J = {}
for lv in ("swing", "range"):
    for hold in (24, 72):
        for s in ("calm", "all", "agitated"): J[f"{lv} hold {hold}h follow {s}"] = {"at": F4, "levels": lv, "valid": 4, "hold": hold, "way": 1, "set": s}
        J[f"{lv} hold {hold}h against agitated"] = {"at": F4, "levels": lv, "valid": 4, "hold": hold, "way": -1, "set": "agitated"}
for kind, at, valid in (("day", 13, 7), ("europe", 13, 7), ("asia", 7, 6)):
    for s in ("all", "calm"): J[f"open {kind} follow {s}"] = {"at": [at], "levels": kind, "valid": valid, "hold": 24, "way": 1, "set": s, "day end": True}
if __name__ == "__main__":
    seed = 1 if "flip" in sys.argv else 0; t = time.time(); r, _, _ = run({**J, **{k + " LATE": {**j, "late": 60} for k, j in J.items()}}, seed, "states_flip.json" if seed else "states.json")
    print("variant | trades | right | win/loss | gross bps | net bps | fill bps | sharpe gross | sharpe | t | one hour late: net bps, sharpe | years | with the bot")
    for k in J: v, w = r[k], r[k + " LATE"]; print(k, "|", line(v), "|", w["after costs"], w["sharpe"], "|", *v["sharpe by year"].values(), "|", v["beside the bot"]["correlation, 7 days"])
    print(round(time.time() - t), "s")
