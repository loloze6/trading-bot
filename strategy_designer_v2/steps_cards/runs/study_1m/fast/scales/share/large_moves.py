"""Which moves will be large? The expected size of a coin's next move over 1, 4 or 24 hours, known at each hour's close.
  import large_moves as lm;  S = lm.expected(px, 4)      px: an hourly panel (fast.panel("1h") or candles.panel("1h")); S: hour x coin, expected |move| over the next 4 hours, a fraction (0.01 = 1 %)
                             B = lm.largest(S)           True where S is in the largest fifth of the last year's forecasts (all coins)
  VENV_PYTHON large_moves.py [test]   -> ../large_moves.json : how well it ranks, days 2018-01-01 to 2021-12-31, Binance and Kraken spot
RULES, written before any result (2026-12-24 Paris). Four forecasts, no other, each explained in one line:
  usual   the coin's average hourly |move| over the last 30 days
  recent  the same over the last 24 hours
  clock   `usual` x how this hour of this weekday usually compares (all coins, past only)
  all     a straight line in logs on the average |move| of the last 1, 4, 24, 168 and 720 hours (each first divided by its clock), then x the clock of the hours to come. Fitted
          on all coins together, again each 1 January, on the hours before it, their outcomes over; nothing before 2018 is judged
- Shown for each: rank correlation with the real |move|; how many of the really largest fifth fall in its largest fifth (chance: 20 of 100); the average |move| there and
  everywhere; and from it how often one must be right to pay 19 bps (in and out).
- Useful if `all` finds 35 of 100 or more at 4 hours on both venues. Expected: about 40; recent size is the best known regularity of prices.
- One forecast is handed over: `all`, whatever the table says of the others, unless `usual`, `recent` or `clock` beats it at all three horizons on Binance.
It says nothing of the direction. Why this can't leak: at the hour stamped t (its start) it uses closes to t + 1h; the line and the clock are fitted on hours whose outcome was
known before the year (clock: before the month) they serve; `largest` compares with forecasts made before. `test` changes the future and checks that nothing before it moves."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parents[1]), str(HERE)]
W = [1, 4, 24, 168, 720]
def clock(a):
    """hour of the week (0 = Monday 00:00) -> how large its |move| is beside the average, by month served; from the months before it (at least 3), all coins."""
    q = (a / a.rolling(720, min_periods=600).mean()).clip(upper=10); h = pd.Series(a.index.dayofweek * 24 + a.index.hour, a.index); m = a.index.to_period("M")
    s = q.sum(axis=1).groupby([m, h]).sum().unstack().fillna(0).cumsum().shift(1); n = q.count(axis=1).groupby([m, h]).sum().unstack().fillna(0).cumsum().shift(1)
    k = (s / n.where(n > 0)).where(n.min(axis=1) >= 10); k = k.div(k.mean(axis=1), axis=0); return k
def at(k, idx): r = k.index.get_indexer(idx.to_period("M")); v = np.where(r >= 0, k.to_numpy()[r, idx.dayofweek * 24 + idx.hour], np.nan); return pd.Series(v, idx)
def ahead(k, idx, h):
    """average clock of the h hours after each hour, read in the table of the current month (known now)"""
    return pd.concat([pd.Series(k.to_numpy()[k.index.get_indexer(idx.to_period("M")), (idx.dayofweek * 24 + idx.hour + j) % 168], idx) ** 2 for j in range(1, h + 1)], axis=1).mean(axis=1) ** .5
def forecasts(px, h, names=("usual", "recent", "clock", "all")):
    C = px["close"]; a = C.pct_change(fill_method=None).abs(); u = a.rolling(720, min_periods=600).mean(); k = clock(a); up = ahead(k, a.index, h); out = {}; root = h ** .5
    if "usual" in names: out["usual"] = u * root
    if "recent" in names: out["recent"] = a.rolling(24, min_periods=20).mean().where(u.notna()) * root
    if "clock" in names: out["clock"] = u.mul(up, axis=0) * root
    if "all" in names:
        d = a.div(at(k, a.index), axis=0); X = [np.log(d.rolling(w, min_periods=max(1, int(w * .8))).mean() + 2e-4) for w in W]; ok = u.notna() & up.notna().to_numpy()[:, None]
        for x in X: ok &= x.notna()
        y = (C.shift(-h) / C - 1).abs(); tgt = np.log(y.div(up, axis=0) + 2e-4 * root); S = pd.DataFrame(np.nan, C.index, C.columns)
        for yr in sorted(set(C.index.year)):
            tr = ok & tgt.notna() & (C.index < pd.Timestamp(f"{yr}-01-01") - pd.Timedelta(hours=h + 1))[:, None]; te = ok & (C.index.year == yr)[:, None]
            if tr.sum().sum() < 5000 or not te.any().any(): continue
            A = np.column_stack([np.ones(int(tr.sum().sum()))] + [x.to_numpy()[tr.to_numpy()] for x in X]); b = np.linalg.lstsq(A, tgt.to_numpy()[tr.to_numpy()], rcond=None)[0]
            fit = np.exp(A @ b); c = float(y.div(up, axis=0).to_numpy()[tr.to_numpy()].mean() / fit.mean()); B = np.column_stack([np.ones(int(te.sum().sum()))] + [x.to_numpy()[te.to_numpy()] for x in X])
            v = S.to_numpy(copy=True); v[te.to_numpy()] = c * np.exp(B @ b); S = pd.DataFrame(v, C.index, C.columns)
        out["all"] = S.mul(up, axis=0)
    return out
def expected(px, h): return forecasts(px, h, ("all",))["all"]
def largest(S, share=.2):
    q = {}
    for m in S.index.to_period("M").unique():
        z = S[m.start_time - pd.Timedelta("365D"):m.start_time - pd.Timedelta("1h")].stack(); q[m] = z.quantile(1 - share) if len(z) > 2000 else np.nan
    return S.gt(pd.Series(S.index.to_period("M").map(q), S.index).astype(float), axis=0)
def score(S, y, a="2018"):
    s, z = S[a:].stack(), y[a:].stack(); i = s.dropna().index.intersection(z.dropna().index); s, z = s[i], z[i]; big = z >= z.quantile(.8); f = largest(S)[a:].stack().reindex(i); right = lambda m: round(50 + 100 * 9.5e-4 / m, 1)
    return {"cases": len(i), "rank correlation": round(float(s.rank().corr(z.rank())), 3), "largest fifth found, of 100": round(100 * float(big[s >= s.quantile(.8)].mean()), 1), "live fifth: share of hours %": round(100 * float(f.mean()), 1), "live fifth: truly largest, of 100": round(100 * float(big[f].mean()), 1),
            "move everywhere %": round(100 * float(z.mean()), 2), "move there %": round(100 * float(z[f].mean()), 2), "right needed everywhere": right(z.mean()), "right needed there": right(z[f].mean())}
if __name__ == "__main__":
    import candles, fast
    if sys.argv[1:] == ["test"]:
        p = candles.panel("1h", ["BTC", "ETH", "LTC", "XRP", "ADA"]); C = p["close"]; z = pd.Timestamp("2020-07-10 05:00"); Q = C.copy(); rng = np.random.default_rng(0); Q[z + pd.Timedelta("1h"):] *= np.exp(rng.normal(0, .05, Q[z + pd.Timedelta("1h"):].shape))
        for h in (1, 4, 24):
            A, B = (forecasts({"close": c}, h) for c in (C, Q))
            for n in A: assert A[n][:z].equals(B[n][:z]) and not A[n][z:].equals(B[n][z:]), (h, n)
            assert largest(A["all"])[:z].equals(largest(B["all"])[:z])
        print("changing every price after an hour changes no forecast up to it: ok"); sys.exit()
    out = {}
    for v, src in (("Binance", candles.panel), ("Kraken", fast.panel)):
        px = src("1h"); px["close"] = C = px["close"]["2016":]
        for h in (1, 4, 24):
            y = (C.shift(-h) / C - 1).abs(); F = forecasts(px, h)
            keep = F["all"].notna()     # the four judged on the same hours
            for n, S in F.items(): out[f"{v} {h}h {n}"] = o = score(S.where(keep), y); print(f"{v} {h}h {n}", *o.values(), sep=" | ", flush=True)
    (HERE.parent / "large_moves.json").write_text(json.dumps(out, indent=1) + "\n")
