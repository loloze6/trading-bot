"""Direction 11, the measure: after Binance's price has moved, how far behind is Kraken Futures, and what is left for a bot that needs one full minute?
  STUDY_CACHE=DIR VENV_PYTHON measure.py    -> measure.json     (first: fetch_lag.py perp, trade, mark)
Written and committed before the run (2026-12-24). No rule, no trade chosen. Days 2022-03-25 to 2024-12-31 (rule 6); nothing from 2025 is on the disk.
CORRECTED after a first run (2026-12-24), the marks unchanged: T was the OPEN of the first later minute with a volume. candle_open.py shows that on Kraken Futures the open is the close of the candle before
  (100 of 100 minutes), an old trade: it made entering look 4 to 34 bps too good. T is now that minute's CLOSE: its last trade, a trade made after the decision (up to a minute later than the first one).
THE THREE PRICES, by minute: B = Binance's perpetual, close; M = Kraken Futures' MARK, close (made from quotes); T = Kraken's first TRADE after the decision: the close of the first later minute that has a
  volume (corrected, above). The last trade BEFORE the decision is never used as a price: it can be hours old. (Its distance is shown once, to say how large the trap is.)
AN EVENT: at the close of minute t, B has moved by x over the last 1, 5 or 15 minutes; |x| from 10 to 20, 20 to 40, 40 to 80, 80 to 160, 160 bps or more. Every minute counts; what follows is signed by the move.
SHOWN by length, size and year:
  behind   how far M is behind B at t: B / M less its usual (average of the 24 hours before the move)
  first    M's move in the first minute (t to t+1): what a bot that needs a minute misses
  left     M's move from t+1 to t+2, +3, +6, +16, +61 (1, 2, 5, 15, 60 minutes); and B's own over the same: if B goes on as much, it is the market going on, not Kraken being late
  had      the same end (M at +61, +16, +6) but entered at T, the first trade from minute t+2 on; and the minutes waited for it
- and by HOW FAR BEHIND Kraken is (5 to 10, 10 to 20, 20 to 40, 40 to 80, 80 bps or more), whatever the move: the lag itself; by coin, and by thirds of the coins' traded value on Kraken in the year.
- Errors: by day (all the events of a day, all coins, are one draw).
THE ANSWER, fixed now. THERE IS SOMETHING if in 2024 at least one cell (move or behind) with 100 events on 30 days or more has 15 bps or more left after one full minute, at the mark AND entered at T, within
  60 minutes, each at least 3 errors above 0, and its neighbour in size has the same sign and at least half as much. About 100 numbers are looked at: 3 errors and a neighbour, not 2.
  If not: said, and the subject stops there. If 2022 or 2023 had it and 2024 not: it is gone, and it stops too.
- EXPECTED: Kraken's mark follows within the minute on large coins in all years; on small ones a few bps are left in 2022, under 5 in 2024. Most likely answer: nothing to take.
WHY LEARNING GOT 1.13 AT THE MARK AND 0.46 AT THE FIRST TRADE: at each hour's close, the minutes to the next trade and that trade's distance to the mark OF ITS OWN MINUTE, in size, and signed by the last
  hour's move of B: a trade on the far side of the quotes, or the price that has moved while waiting?
Why this can't leak: x, the usual gap and `behind` use closed minutes to t; everything after is only what is measured."""
import json, sys, time, numpy as np, pandas as pd; from pathlib import Path; from concurrent.futures import ProcessPoolExecutor
HERE = Path(__file__).resolve().parent; import os; C = Path(os.environ.get("STUDY_CACHE", "/root/study_cache")) / "min"; A, Z = (int(pd.Timestamp(x).timestamp()) // 60 for x in ("2022-03-24", "2025-01-01")); N = Z - A; K = (1, 2, 5, 15, 60)
SIZE, FAR, YEAR = [10, 20, 40, 80, 160, 1e9], [5, 10, 20, 40, 80, 1e9], (pd.to_datetime((A + np.arange(N)) * 60, unit="s").year).to_numpy(); DAY = np.arange(N) // 1440
def grid(f, k):
    z = np.load(f); t = z["t"] - A; m = (t >= 0) & (t < N); assert t.max() < N, "rows from 2025"; g = np.full(N, np.nan); q = k if k in z.files else {"o": "open", "c": "close", "v": "volume"}[k]; g[t[m]] = z[q][m]; return g
def ahead(x, k): r = np.full(N, np.nan); r[:N - k] = x[k:]; return r
def one(c):
    b = np.log(grid(C / "lag_perp" / f"{'1000PEPE' if c == 'PEPE' else c}.npz", "c")); m = np.log(grid(C / "lag_mark" / f"{c}.npz", "c")); o, v, tc = (grid(C / "lag_trade" / f"{c}.npz", k) for k in ("o", "v", "c")); on = np.nan_to_num(v) > 0
    if c == "PEPE": b = b - np.log(1000)
    nx = np.where(on, np.arange(N), N); nx = np.minimum.accumulate(nx[::-1])[::-1]; lo = np.append(np.log(np.where(on, tc, np.nan)), np.nan); gap = pd.Series(b - m); us = gap.rolling(1440, min_periods=720).mean().to_numpy(); at = np.full(N, N); at[:N - 2] = nx[2:]; T = lo[at]; wait = np.where(at < N, at - np.arange(N) - 1, np.nan)
    after = {"first": ahead(m, 1) - m, **{f"left {k}": ahead(m, 1 + k) - ahead(m, 1) for k in K}, **{f"B {k}": ahead(b, 1 + k) - ahead(b, 1) for k in K}, **{f"had {k}": np.where(wait <= k, ahead(m, 1 + k) - T, np.nan) for k in (5, 15, 60)}}; ok = np.isfinite(m) & np.isfinite(b); R = []
    def add(kind, h, s, size, edges, far):
        for i in range(len(edges) - 1):
            q = ok & (size >= edges[i] * 1e-4) & (size < edges[i + 1] * 1e-4) & np.isfinite(far)
            j = np.flatnonzero(q)
            if not len(j): continue
            d = pd.DataFrame({"day": DAY[j], "n": 1.0, "behind": (s * far)[j], "wait": wait[j]} | {k: (s[j] * x[j]) for k, x in after.items()}); d["has"] = np.isfinite(d["had 60"]) * 1.0; d["has15"] = np.isfinite(d["had 15"]) * 1.0; d["has5"] = np.isfinite(d["had 5"]) * 1.0
            R.append(d.fillna(0).groupby("day").sum().reset_index().assign(coin=c, kind=kind, h=h, size=i))
    for h in (1, 5, 15): x = b - np.concatenate([np.full(h, np.nan), b[:-h]]); u = np.concatenate([np.full(h, np.nan), us[:-h]]); add("move", h, np.sign(x), np.abs(x), SIZE, gap.to_numpy() - u)
    u = np.concatenate([np.full(15, np.nan), us[:-15]]); f = gap.to_numpy() - u; add("behind", 0, np.sign(f), np.abs(f), FAR, f)
    r1, r2 = np.diff(b, prepend=np.nan), np.diff(m, prepend=np.nan); y = {}
    for yr in (2022, 2023, 2024):
        q = YEAR == yr; k = np.isfinite(r1) & np.isfinite(r2) & q
        if k.sum() < 50000: continue
        cc = lambda e: round(float(np.corrcoef(r1[k & np.isfinite(ahead(r2, e))], ahead(r2, e)[k & np.isfinite(ahead(r2, e))])[0, 1]), 2); H = np.flatnonzero(q & (np.arange(N) % 60 == 59) & ok & (at < N)); H = H[H > 60]; e = at[H]; e = np.where(e < N, e, N - 1); far = lo[e] - m[np.maximum(e - 1, 0)]; own = lo[e] - m[e]; s = np.sign(b[H] - b[H - 60]); last = pd.Series(np.where(on, tc, np.nan)).ffill().to_numpy()
        y[yr] = {"minutes with a trade, of 100": round(100 * float(on[q].mean()), 1), "traded value a day, USD": float(np.nansum((v * tc)[q]) / q.sum() * 1440), "minute moves, B with M same minute, next": [cc(0), cc(1)], "minutes to the first trade: middle, average": [float(np.median(wait[H])), round(float(wait[H].mean()), 1)],
                 "first trade from the mark of its minute, size bps": round(1e4 * float(np.nanmedian(np.abs(own))), 1), "the same, signed by the last hour's move": round(1e4 * float(np.nanmean(s * own)), 2), "mark's move while waiting, signed": round(1e4 * float(np.nanmean(s * (m[e] - m[H]))), 2), "THE TRAP: last trade before, from the mark, size bps": round(1e4 * float(np.nanmean(np.abs(np.log(last[H]) - m[H]))), 1)}
    return c, pd.concat(R, ignore_index=True), y
def cell(d):
    n = d.n.sum(); o = {"events": int(n), "days": int(d.day.nunique()), "behind": 1e4 * d.behind.sum() / n}; g = d.groupby("day").sum(numeric_only=True)
    for k in [c for c in d.columns if c.split()[0] in ("first", "left", "B", "had")]:
        w = g[{"had 60": "has", "had 15": "has15", "had 5": "has5"}.get(k, "n")]; W = w.sum(); a = g[k].sum() / W if W else np.nan; e = ((g[k] - a * w) ** 2).sum() ** .5 / W if W else np.nan; o[k] = [round(1e4 * a, 1), round(1e4 * e, 1)]
    o["behind"] = round(o["behind"], 1); o["wait"] = round(d.wait.sum() / n, 1); return o
if __name__ == "__main__":
    import fast_coins as fc
    have = [c for c in fc.COINS if all((C / f / g).exists() for f, g in (("lag_perp", f"{'1000PEPE' if c == 'PEPE' else c}.npz"), ("lag_mark", f"{c}.npz"), ("lag_trade", f"{c}.npz")))]; print(len(have), "coins", *have, flush=True)
    with ProcessPoolExecutor(3) as ex: G = list(ex.map(one, have))
    Y = {c: y for c, _, y in G}; D = pd.concat([d for _, d, _ in G], ignore_index=True); D["year"] = YEAR[np.minimum(D.day * 1440, N - 1)]; R = {"coins": Y, "cells": {}}
    E = lambda kind, i: (lambda e: f"{e[i]:.0f}+" if e[i + 1] > 1e8 else f"{e[i]:.0f}-{e[i + 1]:.0f}")(SIZE if kind == "move" else FAR); third = {}
    for yr in (2022, 2023, 2024): s = pd.Series({c: Y[c][yr]["traded value a day, USD"] for c in Y if yr in Y[c]}).sort_values(ascending=False); third |= {(c, yr): ("large", "middle", "small")[min(2, 3 * i // len(s))] for i, c in enumerate(s.index)}
    D["third"] = [third.get(k, "?") for k in zip(D.coin, D.year)]; big = []
    for (kind, h, yr, i), d in D.groupby(["kind", "h", "year", "size"]): R["cells"][f"{kind} {h} {yr} {E(kind, i)}"] = cell(d) | {"_": [kind, int(h), int(yr), int(i)]}
    show = lambda ks: print(pd.DataFrame({k: {a: (f"{v[0]}±{v[1]}" if isinstance(v, list) and len(v) == 2 else v) for a, v in R["cells"][k].items() if a not in ("_", "B 1", "B 2", "left 2", "B 5")} for k in ks}).T.to_string(), flush=True)
    show(list(R["cells"])); at = {tuple(v["_"]): v for v in R["cells"].values()}
    for q, v in at.items():
        for k in K:
            hk = max(k, 5); L, Hd = v[f"left {k}"], v[f"had {hk}"] if hk in (5, 15, 60) else None; nb = [at[p][f"left {k}"][0] for p in ((*q[:3], q[3] - 1), (*q[:3], q[3] + 1)) if p in at]
            if v["events"] >= 100 and v["days"] >= 30 and L[0] >= 15 and L[0] >= 3 * L[1] and Hd and Hd[0] >= 15 and Hd[0] >= 3 * Hd[1] and any(x >= L[0] / 2 for x in nb): big.append((*q, k, L, Hd))
    print("\nCells that pass every mark, by year:", {y: [b for b in big if b[2] == y] for y in (2022, 2023, 2024)}); R["pass"] = [list(b[:5]) + [b[5], b[6]] for b in big]; R["ANSWER"] = "something" if any(b[2] == 2024 for b in big) else "nothing in 2024"; print("ANSWER:", R["ANSWER"])
    R["thirds"] = {f"{kind} {h} {yr} {E(kind, i)} {t}": cell(d) for (kind, h, yr, i, t), d in D[((D.kind == "behind") | (D.h == 5)) & (D["size"] >= 1)].groupby(["kind", "h", "year", "size", "third"])}; print("\nBy traded value: events, behind, left 5, left 60, had 60"); [print(k, v["events"], v["behind"], v["left 5"], v["left 60"], v["had 60"]) for k, v in R["thirds"].items() if v["events"] >= 100]
    print("\nBy coin"); print(pd.DataFrame({f"{c} {y}": v for c, q in Y.items() for y, v in q.items()}).T.to_string()); R["by coin, behind 20 bps or more"] = {f"{c} {y}": (lambda v: [v["events"], v["left 5"], v["left 60"], v["had 60"]])(cell(d)) for (c, y), d in D[(D.kind == "behind") & (D["size"] >= 2)].groupby(["coin", "year"])}
    (HERE / "measure.json").write_text(json.dumps(R, indent=0, default=float) + "\n")
