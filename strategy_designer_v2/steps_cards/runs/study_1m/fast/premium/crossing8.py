"""Crossing 8, a MEASURE: do the falls forced by borrowed money come back more than the falls that were wanted?  VENV_PYTHON crossing8.py -> crossing8.json
Written and committed before the run (2026-12-24). No trade chosen, no level searched, days to 2021 only.
THE FALLS: direction 8's candidate, size/falls.py, unchanged: every 4 hours, a coin that fell over 24 hours while its swing is in the largest fifth; a piece of size |m| is bought and held 24 hours.
THE REASON: a trader with borrowed money who must sell sells the perpetual, at any price, so it falls UNDER spot; once they are out nobody is left to sell and the price comes back.
  A fall sold by owners who want out shows on spot first: the perpetual is not cheap, and the news may be right. EXPECTED: the falls with a cheap perpetual gain more.
THE TWO HALVES, one natural line each, fixed here:
  gap       the coin's Binance premium, average of the 4 hours that end at the decision: under 0 (perpetual cheaper than spot) = CHEAP; 0 or over = not. From 2020-01
  funding   the last 24 hours of the coin's funding: under its own average of 30 days = CHEAP (the longs were cleared out); over = not. From 2020-02. (Its sign is not used: it is almost always positive)
  deribit   the same as gap for the falls of BTC and ETH only, with Deribit's perpetual against its index, from 2019-05: the only look at a year before 2020
SHOWN by half: pieces, weeks they fall in, average gain of a dollar bought (weighted by the piece's size; from the next bar, 24 hours; before the 19 bps in and out), one bar late, share of
  gains, by year; the average fall and agitation (a cheap half that only fell deeper says nothing new); the difference, its spread by drawing the weeks again (2,000 draws), the
  difference between pieces of the SAME moment (does the gap pick the coin, or only the day?), and the difference left once the fall's depth and the agitation are taken out by a straight line.
THE DIFFERENCE IS LARGE if, for gap or funding: at least 40 bps, 5 draws of 100 or fewer on the other side of 0, the same sign in 2020 and 2021 and on Binance's prices. Then it
  becomes ONE variant, sent to the study session before it is judged; if not, crossing 8 is closed for this candidate. Two looks: one of the two may pass by luck 1 time in 10.
Why this can't leak: the gap and the funding are those of closed hours at the decision; the gain starts at the next bar."""
import json, sys, numpy as np, pandas as pd, wave1 as w; F = w.HERE.parent; sys.path[:0] = [str(F / "size"), str(F / "scales/share")]
import falls, candles; fast = w.fast; R = {}
def pieces(p1):
    C = p1["close"]; a = C.pct_change(fill_method=None).abs(); u = a.rolling(720, min_periods=600).mean(); q = a.rolling(24, min_periods=20).mean() / u; m = (C / C.shift(24) - 1) / (u * 24 ** .5); x = falls.signal(C, hold=1); f = lambda z: z[z.index.hour % 4 == 3].pipe(lambda v: v.set_axis(v.index - pd.Timedelta("3h")))
    c4 = falls.four(p1)["close"].ffill(); g = c4.shift(-6) / c4 - 1; late = c4.shift(-7) / c4.shift(-1) - 1; return x, {"gain": g, "late": late, "depth": f(-m), "agitation": f(q)}, f
def table(px, name):
    x, D, f = pieces(px); C = px["close"]; ix, co = C.index, C.columns; b, d = w.load("binance"), w.load("deribit"); P = (sum(b["premium", k] for k in ("open", "high", "low", "close")) / 4).reindex(index=ix, columns=co).rolling(4, min_periods=3).mean()
    K = w.signals({"close": C})["fund"][1]; q = d["close"] / d["index"] - 1; q = q.rolling(4, min_periods=3).mean().reindex(index=ix, columns=co)
    for n, z in (("gap", P), ("funding", K - K.rolling(720, min_periods=480).mean()), ("deribit", q)):
        s = f(z).reindex(x.index); T = pd.DataFrame({"size": x.stack(), "z": s.stack(), **{k: v.reindex(index=x.index, columns=co).stack() for k, v in D.items()}}).dropna(); T = T[(T["size"] > 0)]; T["cheap"] = T.z < 0; t = T.index.get_level_values(0); T["wk"], T["y"] = t.to_period("W"), t.year
        mean = lambda v, k="gain": 1e4 * float((v[k] * v["size"]).sum() / v["size"].sum()) if len(v) else np.nan; o = {"from": str(t.min().date())}
        for k, v in (("cheap", T[T.cheap]), ("not", T[~T.cheap])): o[k] = {"pieces": len(v), "weeks": int(v.wk.nunique()), "gain, bps": round(mean(v), 1), "one bar late": round(mean(v, "late"), 1), "up, of 100": round(100 * float((v.gain > 0).mean()), 1), "by year": {int(y): round(mean(g), 1) for y, g in v.groupby("y")}, "average fall, usual moves": round(float(v.depth.mean()), 2), "agitation": round(float(v.agitation.mean()), 2), "gap or funding there, bps": round(1e4 * float(f(z).reindex(x.index).stack().reindex(v.index).mean()), 1)}
        W = T.assign(s=T["size"], g=T.gain * T["size"]).groupby(["wk", "cheap"])[["s", "g"]].sum().unstack(fill_value=0); A = W.to_numpy(); c = [list(W.columns).index(i) for i in (("s", False), ("s", True), ("g", False), ("g", True))]; rng = np.random.default_rng(0); B = np.array([A[rng.integers(0, len(A), len(A))].sum(0) for _ in range(2000)])[:, c]; dr = 1e4 * (B[:, 3] / B[:, 1] - B[:, 2] / B[:, 0]); dr = dr[np.isfinite(dr)]; diff = o["cheap"]["gain, bps"] - o["not"]["gain, bps"]
        o["difference"], o["5 and 95 of 100"], o["draws on the other side of 0, of 100"] = round(diff, 1), [round(float(v)) for v in np.quantile(dr, [.05, .95])], round(100 * float((np.sign(dr) != np.sign(diff)).mean()), 1)
        M = T.groupby(level=0).filter(lambda v: v.cheap.nunique() == 2); g = M.groupby(level=0).apply(lambda v: pd.Series({"d": mean(v[v.cheap]) - mean(v[~v.cheap]), "s": v["size"].sum()})) if len(M) else None; o["same moment"] = [round(float((g.d * g.s).sum() / g.s.sum()), 1), len(g)] if g is not None else None
        X = np.column_stack([np.ones(len(T)), T.cheap, T.depth.clip(upper=5), T.agitation]); r = np.sqrt(T["size"].to_numpy()); o["once depth and agitation are out"] = round(1e4 * float(np.linalg.lstsq(X * r[:, None], T.gain.to_numpy() * r, rcond=None)[0][1]), 1); R[f"{name} {n}"] = o; print(name, n, json.dumps(o), "\n", flush=True)
if __name__ == "__main__":
    table(fast.panel("1h"), "Kraken"); table(candles.panel("1h"), "Binance")
    for n in ("gap", "funding"):
        a, b = R[f"Kraken {n}"], R[f"Binance {n}"]; s = np.sign(a["difference"]); ys = [a["cheap"]["by year"].get(y, np.nan) - a["not"]["by year"].get(y, np.nan) for y in (2020, 2021)]; big = abs(a["difference"]) >= 40 and a["draws on the other side of 0, of 100"] <= 5 and all(np.sign(v) == s for v in ys) and np.sign(b["difference"]) == s; R[n + ": LARGE"] = bool(big); print(n, "by year", [round(float(v), 1) for v in ys], "LARGE" if big else "not large")
    (w.HERE / "crossing8.json").write_text(json.dumps(R, indent=0) + "\n")
