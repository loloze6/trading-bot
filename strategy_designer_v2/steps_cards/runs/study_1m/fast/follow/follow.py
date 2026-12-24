"""Dig 13, `follow`: after Binance moves, where are Kraken Futures' best prices, how long until they are there, and what could be TAKEN after fees?   VENV_PYTHON follow/follow.py -> follow/follow.json, follow.md, taken.csv.gz
Written before any Kraken price was put beside a move (2026-12-24). A measure of the past: no rule, no order.
THE MOVES: moves.json. t = the Binance trade that completes the move, s its way, D its size (from the price in force at t - w). BINANCE = the middle seen through its trades.
HABIT b = middle of (log Kraken's middle - log Binance's), each 100 ms from the start of the window (100 s, 120 s before t) to t - w; 20 s of it at least as stamped (19 with the shift of a second), else the move is left out. KRAKEN'S PLACE = Kraken's middle, less b.
1 HOW FAR at t + d, d = 0, 0.5, 1, 2, 5, 10, 30, 60 s: share of D done by Kraken's place, from Binance's price at t - w (0 = not moved, 100 = there). Middle move, and the slowest tenth.
2 HOW LONG: first moment from t - w on when Kraken's place has done half, nine tenths of D; counted from t (under 0: before Binance's move was complete). Not there after 60 s: counted as 60. Middle, and one in ten slower.
3 TAKEN: at t + d, d = 1, 2, 5, 10 s (0.5 shown), buy at Kraken's lowest selling price shown then (sell at the highest buying price if s is down), 5 bps of fee; out 10, 60, 300 s after the entry at the other side's best price shown, 5 bps. Net bps on the dollars put in; a dollar TRADED earns half of it. Size = the smaller of the two sizes shown, in dollars.
  ALL moves; and SEEN BEHIND: only where Binance's price at t, plus b, stands 10 bps or more beyond the price to be paid at t + d: what someone who sees both would choose. 4 delays x 3 ways out x 4 sizes x 7 coins x 2 = 672 cells: many; so the reading is by coin and X at d = 2 s, out at 60 s, fixed now as THE LINE; the rest is shown.
  (Column "middle move" added after the first look, 2026-12-24 about 22:15 Paris: in a crash or a thin minute the rebuilt book has holes of a few tenths of a second, since an order resting from before the files begin is not known; 5 such moves of 736 pulled the average down by up to 80 bps. The average stays the mark.)
MARK, fixed now: something is there to be taken on a coin if THE LINE, seen behind or all, is over 0 by 2 errors, in at least 2 of the 3 years, and still over 0 by 2 errors with Kraken's times 1 second earlier and 1 second later.
WEIGHTS: a cell's calm and agitated moves count as they come in a year: days (0.8, 0.2) x moves a day of that kind (counts.json). ERROR: the moves of one day are one reading.
MONEY: net bps x the dollars that pass a day = moves a day x share taken x the size, never more than the account: 540, 10,000, 100,000 USD, one bet at a time. USD a day.
CLOCKS: everything three times: Kraken as stamped, its times 1 s earlier (we see it later in its life: x = -1) and 1 s later.   A move is thrown away if under 95 of 100 of the trades of its window (20 or more) are at the best price rebuilt, and counted.
Why this can't leak: b, D and s use what was before t; prices paid are those shown at the time written; the way out is by the clock."""
import json, sys
from multiprocessing import Pool
import numpy as np, pandas as pd
import data as D
DS, TAKE, OUT, SH = (0, .5, 1, 2, 5, 10, 30, 60), (.5, 1, 2, 5, 10), (10, 60, 300), (0, -1, 1)
def at(t, x): return np.searchsorted(t, x, side="right") - 1
def one(m):
    c, t, w, s = m["coin"], m["t"], m["w"] * 1000, m["way"]; fs = [D.D / f"mv_{c}_{m['X']}_{t}_{i}.pkl.gz" for i in range(len(D.PIECES(c)))]
    if not all(f.exists() for f in fs): return None
    P = [D.load(f)[:2] for f in fs]
    if any(len(q[0]) < 5 for q in P): return m | {"events": sum(len(X["orders"]) for _, X in P), "good": 0, "checked": 0, "why": "no book"}
    g, n = (sum(v) for v in zip(*(D.check(B, X, X["start"] + 30000 if i == 0 else X["start"] + 15000) for i, (B, X) in enumerate(P)))); r = m | {"events": sum(len(X["orders"]) for _, X in P), "good": g, "checked": n}
    b = D.trades(c, m["day"]); i0, i1 = np.searchsorted(b[:, 0], [t - 200000, t + 1]); bt, bp = D.middle(b[i0:i1]); p0, p1 = bp[at(bt, t - w)], bp[at(bt, t)]; r["D"] = 1e4 * s * np.log(p1 / p0); B = P[0][0]
    if len(B) < 20 or any(len(q[0]) < 5 for q in P): return r | {"why": "no book"}
    for x in SH:
        k = B[:, 0] + 1000 * x; mid = np.log((B[:, 1] + B[:, 3]) / 2); a = max(k[0] + 20000, bt[0]); G = np.arange(a, t - w, 100.)
        if len(G) < 185: return r | {"why": "no habit"}
        h = np.median(mid[at(k, G)] - np.log(bp[at(bt, G)])); done = lambda q: 100 * s * (mid[at(k, q)] - h - np.log(p0)) / (r["D"] / 1e4); r |= {f"far {d}|{x}": float(done(t + 1000 * d)) for d in DS}; j = np.arange(at(k, t - w), at(k, t + 60000) + 1); v = 100 * s * (mid[j] - h - np.log(p0)) / (r["D"] / 1e4)
        for q in (50, 90): z = np.flatnonzero(v >= q); r[f"long {q}|{x}"] = float((max(k[j[z[0]]], t - w) - t) / 1000) if len(z) else 60.
        for d in TAKE:
            i = at(k, t + 1000 * d); pay, sz = (B[i, 3], B[i, 4]) if s > 0 else (B[i, 1], B[i, 2]); r[f"edge {d}|{x}"] = float(1e4 * s * (np.log(p1) + h - np.log(pay)))
            for o in OUT:
                T = t + 1000 * (d + o); Bo = next((q for q, _ in P[::-1] if q[0, 0] + 1000 * x + (15000 if len(P) > 1 and q is P[-1][0] else 0) <= T <= q[-1, 0] + 1000 * x + 5000), None)
                if Bo is None: r[f"net {d}|{o}|{x}"] = np.nan; continue
                e = at(Bo[:, 0] + 1000 * x, T); get, sg = (Bo[e, 1], Bo[e, 2]) if s > 0 else (Bo[e, 3], Bo[e, 4]); r[f"net {d}|{o}|{x}"] = float(1e4 * s * np.log(get / pay) - 10); r[f"usd {d}|{o}|{x}"] = float(min(sz * pay, sg * get))
    return r | {"why": ""}
N = json.loads((D.HERE / "counts.json").read_text()); W = {"agitated": .2, "calm": .8}
def mean(R, v, c, X):
    """weighted mean and error (days as readings); R the moves of a coin and X, v a series (nan = not taken); -> mean, error, share taken, moves"""
    a = b = 0; S = []; tk = 0; tot = 0
    for k, w in W.items():
        q = R.kind == k; f = w * N[c][f"{X}|any"][k]; tot += f
        if q.sum(): u = v[q]; tk += f * u.notna().mean(); g = f / q.sum(); S.append(pd.DataFrame({"d": R.day[q], "x": u.fillna(0) * g, "n": u.notna() * g}))
    if not S: return None
    S = pd.concat(S).groupby("d").sum(); n = S.n.sum()
    if n == 0 or v.notna().sum() < 5: return None
    m = S.x.sum() / n; return [round(float(m), 1), round(float(((S.x - m * S.n) ** 2).sum() ** .5 / n), 1), round(100 * tk / tot), int(v.notna().sum())]
def main():
    M = json.loads((D.HERE / "moves.json").read_text())
    with Pool(4) as p: R = pd.DataFrame([r for r in p.imap_unordered(one, M, chunksize=4) if r])
    bad = (R.checked >= 20) & (R.good < .95 * R.checked); O = {"moves drawn": len(M), "fetched": len(R), "by coin": R.coin.value_counts().to_dict(), "thrown away, book not proven": int(bad.sum()), "left out": R.why.value_counts().to_dict(), "events, millions": round(R.events.sum() / 1e6, 1), "trades at the best price, of 100": {c: round(100 * float(g.good.sum() / g.checked.sum()), 1) for c, g in R.groupby("coin")}}; R = R[~bad & (R.why == "")].copy(); R["year"] = R.day.str[:4]; R.round(3).to_csv(D.D / "follow_rows.csv.gz", index=False); T = f"Past public data; 36 days, 12 a year; {O}\n"; f = lambda v: f"{v[0]:+.1f} ({v[1]:.1f}), {v[2]} of 100" if v else ""
    A = []
    for (c, X), g in R.groupby(["coin", "X"]):
        for lab, q in [("all", g), *[(k, g[g.kind == k]) for k in W], *list(g.groupby("year"))]:
            if len(q) < 5: continue
            A.append({"coin": c, "X": X, "of": lab, "moves": len(q), **{f"done {d} s": round(float(q[f"far {d}|0"].median())) for d in DS}, "slowest tenth, done 2 s": round(float(q["far 2|0"].quantile(.1))), **{f"{w}: middle; one in ten slower, s": f"{q[f'long {n}|0'].median():.1f}; {q[f'long {n}|0'].quantile(.9):.1f}" for n, w in ((50, "half"), (90, "nine tenths"))}})
    O["place"] = A; B = pd.DataFrame(A); tb = lambda b: "| " + " | ".join(b.columns) + " |\n|" + "---|" * b.shape[1] + "\n" + "\n".join("| " + " | ".join("" if v != v else str(v) for v in r) + " |" for r in b.itertuples(index=False)) + "\n"
    T += "\n**1, 2 Kraken's place: share of Binance's move done at t + d, of 100 (middle move), and how long, as stamped**\n\n" + tb(B[B["of"] == "all"].drop(columns="of")) + "\n**By kind of day and year, X = 20**\n\n" + tb(B[(B.X == 20) & (B["of"] != "all")][["coin", "of", "moves", "done 1 s", "done 2 s", "done 5 s", "done 10 s", "half: middle; one in ten slower, s", "nine tenths: middle; one in ten slower, s"]]); L, O["taken"], O["marks"] = [], {}, {}
    for (c, X), g in R.groupby(["coin", "X"]):
        for sel in ("all", "seen behind"):
            def val(q, d, o, x): v = q[f"net {d}|{o}|{x}"]; return v if sel == "all" else v.where(q[f"edge {d}|{x}"] >= 10)
            z = {f"{d}|{o}|{x}": mean(g, val(g, d, o, x), c, X) for d in TAKE for o in OUT for x in SH}; y = {k: mean(q, val(q, 2, 60, 0), c, X) for k, q in g.groupby("year")}; O["taken"][f"{c}|{X}|{sel}"] = z | {"years": y}; hit = lambda v: bool(v and v[0] > 2 * v[1]); O["marks"][f"{c}|{X}|{sel}"] = hit(z["2|60|0"]) and hit(z["2|60|-1"]) and hit(z["2|60|1"]) and sum(bool(v and v[0] > 0) for v in y.values()) >= 2
            sz = g["usd 2|60|0"].where(val(g, 2, 60, 0).notna()).median(); pr = sum(W[k] * N[c][f"{X}|any"][k] for k in W); v = z["2|60|0"]; usd = {a: round(v[0] / 1e4 * pr * v[2] / 100 * min(a, sz), 2) for a in (540, 10000, 100000)} if v else {}; L.append({"coin": c, "X": X, "which": sel, "THE LINE 2 s, out 60 s": f(v), "middle move; over 0, of 100": (lambda u: f"{u.median():+.1f}; {100 * (u > 0).mean():.0f} ({len(u)})" if len(u) else "")(val(g, 2, 60, 0).dropna()), "1 s": f(z["1|60|0"]), "5 s": f(z["5|60|0"]), "10 s": f(z["10|60|0"]), "out 10 s": f(z["2|10|0"]), "out 300 s": f(z["2|300|0"]), "Kraken 1 s earlier": f(z["2|60|-1"]), "1 s later": f(z["2|60|1"]), **{k: f(y.get(k)) for k in ("2024", "2025", "2026")}, "moves a day": round(pr), "size shown, USD": "" if sz != sz else round(sz), "USD a day for 540; 10,000; 100,000": "; ".join(str(v) for v in usd.values())})
    L = pd.DataFrame(L); T += "\n**3 Taken: net bps on the dollars put in, both fees and both prices paid (error), share of the moves taken**\n\n" + tb(L[L.which == "all"].drop(columns="which")) + "\n**The same, only where Kraken is seen 10 bps or more behind the price to be paid**\n\n" + tb(L[L.which != "all"].drop(columns="which")) + f"\nMARKS passed: {[k for k, v in O['marks'].items() if v]} of {len(O['marks'])}\n"; (D.HERE / "follow.json").write_text(json.dumps(O, indent=0, default=float) + "\n"); (D.HERE / "follow.md").write_text(T); print(T)
if __name__ == "__main__": main()
