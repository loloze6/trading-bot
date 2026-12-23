"""Crossing 8 again, a MEASURE, on direction 5's fills: does a waiting purchase gain more when the perpetual was cheaper than spot at the time the order was PLACED?
  STUDY_CACHE=/root/study_cache VENV_PYTHON crossing8_fills.py   -> crossing8_fills.json    (first limits/fetch_minutes.py choose and choose_perp)
Asked by the study session; written and committed before the run (2026-12-24). No variant, nothing chosen, days to 2021 only.
THE FILLS: direction 5's candidate `C k4 half` (limits/c_falls.py), unchanged: every hour a purchase waits 60 minutes at 4 usual hourly moves under the close; out at a limit once half the way back is
  won, else at market after 4 hours. Coins 90 days after their first minute, as in limits/book.py.
THE HALVES: the coin's Binance premium, average of the 4 hours that end at the hour's close where the order is placed: under 0 = CHEAP, 0 or over = not. (Not at the fill: it would know the fall.)
THE REASON is crossing8.py's, but weaker here, said before: the order is placed BEFORE the fall, so the gap says that sellers with borrowed money were already in a hurry, not that they made this fall.
SHOWN: orders and share filled; fills, weeks; gain a fill before costs (and after); one hour late; right; by year; the difference and its spread by drawing the weeks again (2,000 draws); between coins filled from the
  same hour's orders; what is left once the order's distance (4 usual moves: larger in agitated times) is taken out; without the 1, 3, 5 best weeks of each half.
THE MARKS, the same as before: at least 40 bps, 5 draws of 100 or fewer on the other side of 0, the same sign in 2020 and 2021, on Binance's spot minutes AND on its perpetual's minutes. On both of direction 5's
  fills (a tick beyond; 20 bps beyond), since its bar asks both. If all hold, the gap is the first improvement to try after that candidate's own reading, with its own count.
EXPECTED: the same way, smaller; about even odds to pass 40 bps, since a fill gains 98 bps on average.
AND 2019, on Deribit's gap (BTC and ETH, from 2019-05): how many falls and fills there were, and the smallest true difference that many could show (2.5 times its error: seen 4 times in 5).
Why this can't leak: the gap is that of closed hours when the order is placed; the simulator walks forward from there; minutes files stop at 2021-12 (asserted by sim.load)."""
import json, sys, numpy as np, pandas as pd, wave1 as w; from concurrent.futures import ProcessPoolExecutor
F = w.HERE.parent; sys.path[:0] = [str(F / "limits"), str(F / "size"), str(F / "scales/share")]; import sim, c_falls
fast = w.fast; bps = lambda x: round(1e4 * float(x), 1)
def gaps(): b, d = w.load("binance"), w.load("deribit"); r = lambda x: x.rolling(4, min_periods=3).mean(); return {"binance": r(sum(b["premium", k] for k in ("open", "high", "low", "close")) / 4), "deribit": r(d["close"] / d["index"] - 1)}
def one(j):
    folder, c = j; a = sim.load(c, folder); O = c_falls.rule(a, *c_falls.V["k4 half"]); O = O[O.i >= a["first"] + 90 * 1440].reset_index(drop=True); O["hour"] = pd.to_datetime((a["t0"] + O.i) * 60, unit="s").dt.floor("h"); O["dist"] = 1 - O.lim / a["c"][O.i]; O["coin"] = c; out = {}
    for n, thr, late in (("tick", 0., 0), ("20 bps", 20e-4, 0), ("tick, late", 0., 60), ("20 bps, late", 20e-4, 60)): k = sim.walk(a, O.assign(i=O.i + late, x=O.x + late)[lambda q: q.i < len(a["c"]) - 1], thr); out[n] = k.assign(filled=k.em >= 0)[["hour", "coin", "dist", "filled", "g", "fee"]]
    return out
def spread(T, n=2000):
    A = T.groupby(["wk", "cheap"]).g.agg(["size", "sum"]).unstack(fill_value=0); c = [list(A.columns).index(i) for i in (("size", False), ("size", True), ("sum", False), ("sum", True))]; A = A.to_numpy(float); r = np.random.default_rng(0); B = np.array([A[r.integers(0, len(A), len(A))].sum(0) for _ in range(n)])[:, c]; ok = (B[:, 0] > 0) & (B[:, 1] > 0); B = B[ok]; return 1e4 * (B[:, 3] / B[:, 1] - B[:, 2] / B[:, 0])
def look(K, L, G):
    z = G.stack().rename("z"); put = lambda k: k.join(z, on=["hour", "coin"]).dropna(subset=["z"]).assign(cheap=lambda q: q.z < 0, wk=lambda q: q.hour.dt.to_period("W"), y=lambda q: q.hour.dt.year); A = put(K); T = A[A.filled]; Q = put(L); Q = Q[Q.filled]; o = {"from": str(A.hour.min().date())}
    for k, m in (("cheap", True), ("not", False)): t, a, q = T[T.cheap == m], A[A.cheap == m], Q[Q.cheap == m]; o[k] = {"orders": len(a), "filled %": round(100 * len(t) / len(a), 2), "fills": len(t), "weeks": int(t.wk.nunique()), "gain, bps": bps(t.g.mean()), "after costs": bps((t.g - t.fee).mean()), "one hour late": bps(q.g.mean()), "right": round(100 * float((t.g > 0).mean()), 1), "by year": {int(y): [bps(v.g.mean()), len(v)] for y, v in t.groupby("y")}, "order's distance, bps": bps(t.dist.mean())}
    d = o["cheap"]["gain, bps"] - o["not"]["gain, bps"]; s = spread(T); o["difference"], o["5 and 95 of 100"], o["other side of 0, of 100"] = round(d, 1), [round(float(v)) for v in np.quantile(s, [.05, .95])], round(100 * float((np.sign(s) != np.sign(d)).mean()), 1)
    P = T.groupby(["hour", "cheap"]).g.agg(["mean", "size"]).unstack().dropna(); n = P["size"].min(axis=1); o["same hour"] = [bps(((P["mean", True] - P["mean", False]) * n).sum() / n.sum()), len(P)] if len(P) else None
    o["once the distance is out"] = bps(np.linalg.lstsq(np.column_stack([np.ones(len(T)), T.cheap, T.dist]), T.g, rcond=None)[0][1]); W = T.groupby(["cheap", "wk"]).g.agg(["size", "sum"]); m = lambda c, n: (lambda v: bps(v["sum"].sum() / v["size"].sum()))(W.loc[c].sort_values("sum", ascending=False).iloc[n:]); o["without the best weeks: cheap, not"] = {n: [m(True, n), m(False, n)] for n in (1, 3, 5)}; return o, T
if __name__ == "__main__":
    G, R, ok = gaps(), {}, []
    for folder, nm in (("choose", "spot minutes"), ("choose_perp", "perpetual minutes")):
        cs_ = [c for c in fast.COINS if (sim.CACHE / folder / f"{c}.npz").exists()]
        with ProcessPoolExecutor(4) as ex: got = list(ex.map(one, [(folder, c) for c in cs_]))
        D = {n: pd.concat([g[n] for g in got], ignore_index=True) for n in got[0]}; print(nm, len(cs_), "coins; all fills, a tick, gain bps", bps(D["tick"][D["tick"].filled].g.mean()), "(limits/results.jsonl: 98.1 on spot minutes, all years)", flush=True)
        for f in ("tick", "20 bps"):
            o, T = look(D[f], D[f + ", late"], G["binance"]); y = {k: o["cheap"]["by year"][k][0] - o["not"]["by year"][k][0] for k in (2020, 2021)}; o["difference by year"] = {k: round(v, 1) for k, v in y.items()}; o["PASSES"] = bool(abs(o["difference"]) >= 40 and o["other side of 0, of 100"] <= 5 and len({np.sign(v) for v in y.values()} | {np.sign(o["difference"])}) == 1); ok.append((o["PASSES"], np.sign(o["difference"]))); R[f"{nm}, {f}"] = o; print(nm, f, json.dumps(o), "\n", flush=True)
        if folder == "choose": o, T = look(D["tick"], D["tick, late"], G["deribit"]); R["deribit, BTC and ETH, tick"] = o; print("deribit", json.dumps(o), "\n"); fills = T
    R["ALL MARKS HOLD"] = all(a for a, _ in ok) and len({s for _, s in ok}) == 1; print("ALL MARKS HOLD:", R["ALL MARKS HOLD"])
    import crossing8 as c8; px = fast.panel("1h", coins=["BTC", "ETH"]); x, Dd, f = c8.pieces(px); q = f(G["deribit"].reindex(px["close"].index)); T = pd.DataFrame({"s": x.stack(), "z": q.stack(), "g": Dd["gain"].stack()}).dropna(); T = T[T.s > 0].reset_index(); T.columns = ["hour", "coin", "s", "z", "g"]; T["cheap"], T["wk"], T["y"] = T.z < 0, T.hour.dt.to_period("W"), T.hour.dt.year
    for n, S in (("falls of size/falls.py", T), ("fills of k4 half", fills)):
        for yr, v in S.groupby("y"): s = spread(v) if v.cheap.nunique() == 2 else np.array([np.nan]); R[f"deribit {yr}, {n}"] = o = {"cheap: cases, weeks": [int(v.cheap.sum()), int(v[v.cheap].wk.nunique())], "not": [int((~v.cheap).sum()), int(v[~v.cheap].wk.nunique())], "difference": bps(v[v.cheap].g.mean() - v[~v.cheap].g.mean()), "its error": round(float(np.std(s)), 1), "smallest difference it could show": round(2.5 * float(np.std(s)))}; print(yr, n, o)
    (w.HERE / "crossing8_fills.json").write_text(json.dumps(R, indent=0) + "\n")
