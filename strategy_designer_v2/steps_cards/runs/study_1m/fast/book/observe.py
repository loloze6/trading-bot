"""Dig 5, first look inside the order book's link, every year apart (rule 19: observation, 2023-01 to 2026-08; proves nothing alone).   VENV_PYTHON observe.py test | read   -> observe.json, observe.md      Runs after frozen.py.
The market's view m (common.py) against the average coin's next move in usual moves; own last moves (1, 4, 24, 120 h) taken out inside each year; errors from blocks of days redrawn. A cell: link (errors from 0).
Questions, fixed before 2025-26 is seen, each with what I expect:
 1 DISTANCE  the money within 0.2, 1, 2, 5 %, and the rings alone (1 to 2 %, 2 to 5 %). Expect: near the price only (5 % gave little on 2023-24).
 2 SIDE      buyers' money and sellers' money apart, each against its own 30 days (logarithm), then both weighed together; and all the money, both sides. On 2023-24 the two sides weighed about the same.
 3 BEFORE OR AFTER  the average coin's path from 120 h before to 120 h after the hours where m is in its top and its bottom tenth of the year.
 4 WHY       what is left of the link once a cause is known beside: a) the last moves alone (base) b) the hurried side's buying, 4, 24, 120 h (makers who have sold to hurried buyers want to buy back: their buying money rises, and a push by hurried buyers comes back) c) funding d) the swing. The one that shrinks the link is a cause.
 5 WHEN      the 24-hour link by: hours of the day (4 blocks), working days or not, after a fall / nothing / a rise of the last 24 h (thirds), calm / middle / agitated, thin / thick book, much money just traded with a fall (flush) or a rise.
Counting: the number of cells beyond 2 errors, beside what 40 random slides of m along time give (the same cells)."""
import json, sys
from common import *
from numpy.linalg import lstsq
M = R.M; av = lambda x: x.mean(axis=1).where(x.notna().sum(axis=1) >= 8); unusual = lambda s: ((s - s.rolling(720, min_periods=360).mean()).pipe(lambda d: d / d.rolling(720, min_periods=360).std())).clip(-3, 3); Y = [str(y) for y in YEARS]
def out(y, X):       # y less what X explains, inside each year
    r = pd.Series(np.nan, y.index)
    for a in Y:
        i = y.index.year == int(a); A = np.c_[np.ones(i.sum()), X[i].to_numpy()]; v = y[i].to_numpy(); ok = np.isfinite(v) & np.isfinite(A).all(1)
        if ok.sum() > 500: b = lstsq(A[ok], v[ok], rcond=None)[0]; r[i] = np.where(ok, v - np.nan_to_num(A) @ b, np.nan)
    return r
def lk(s, f, h, w=None, n=300):
    if w is not None: s = s.where(w)
    q = M.link(s.to_frame("m"), f.to_frame("m"), h, n); return q and [round(q[0], 3), q[2]]
def years(s, f, h, w=None, n=300): return {a: lk(s[a], f[a], h, None if w is None else w[a], n) for a in Y}
def load():
    B = {c: raw(c) for c in COINS}; at, after = prices(); g = lambda l: pd.DataFrame({c: b["mean"][l].where(b["n"].squeeze() >= 30) for c, b in B.items()}).reindex(IDX).astype(float); W = {l: g(l) for l in (-5, -2, -1, -.2, .2, 1, 2, 5)}; P = {c: pd.read_pickle(D / f"price_{c}.pkl") for c in COINS}; to = lambda k: pd.DataFrame({c: P[c][k].groupby(P[c].index.ceil("h")).sum(min_count=1) for c in COINS}).reindex(IDX); return at, after, W, to("money"), to("bought")
def features(at, after, W, money, bought):
    imb = lambda b, a: (b - a) / (b + a); vol = M.swing(at); S = {f"within {l} %": av(unusual(imb(W[-l], W[l]))) for l in (.2, 1, 2, 5)}; S["ring 1 to 2 %"] = av(unusual(imb(W[-2] - W[-1], W[2] - W[1]))); S["ring 2 to 5 %"] = av(unusual(imb(W[-5] - W[-2], W[5] - W[2]))); S["buyers' money"], S["sellers' money"], S["all the money"] = (av(unusual(np.log(x))) for x in (W[-1], W[1], W[-1] + W[1]))
    F = {h: av(M.ahead(after, vol, h)) for h in (1, 4, 24, 120)}; L = pd.DataFrame({h: av(l) for h, l in zip(M.HZ, M.lasts(at, vol))}); T = pd.DataFrame({h: av((bought.rolling(h, min_periods=h // 2 + 1).sum() / money.rolling(h, min_periods=h // 2 + 1).sum() - .5).pipe(lambda x: unusual(x))) for h in (4, 24, 120)}); fu = fast.cs.funding(pd.date_range(IDX[0].normalize(), IDX[-1].normalize()), COINS); fu.index.name = None; fu = av(fu.shift(1)).reindex(IDX.normalize()).set_axis(IDX); sw = av(np.log(vol)); mv = av(np.log(money.rolling(24, min_periods=12).sum()).pipe(unusual)); return S, F, L, T, fu, sw, mv
def cells(S, F, L, T, fu, sw, mv, n=300):
    C = {}; q = S["within 1 %"]
    for k, s in S.items(): e = out(s, L); C[f"1 {k}, 24 h" if "money" not in k else f"2 {k}, 24 h"] = years(e, F[24], 24, n=n); C[f"1 {k}, 120 h" if "money" not in k else f"2 {k}, 120 h"] = years(e, F[120], 120, n=n)
    for k, a, b in (("buyers', sellers' known", "buyers' money", "sellers' money"), ("sellers', buyers' known", "sellers' money", "buyers' money"), ("5 %, 1 % known", "within 5 %", "within 1 %"), ("1 %, 5 % known", "within 1 %", "within 5 %")): C[f"2 {k}, 24 h"] = years(out(S[a], pd.concat([L, S[b]], axis=1)), F[24], 24, n=n)
    for k, X in {"last moves (base)": L, "+ hurried buying": pd.concat([L, T], axis=1), "+ funding": pd.concat([L, fu], axis=1), "+ swing": pd.concat([L, sw], axis=1), "+ all": pd.concat([L, T, fu, sw], axis=1)}.items():
        for h in (24, 120): C[f"4 {k}, {h} h"] = years(out(q, X), F[h], h, n=n)
    for h in T: C[f"4 hurried buying of {h} h itself, 24 h"] = years(out(T[h], L), F[24], 24, n=n)
    e = out(q, L); hr = pd.Series(IDX.hour, IDX); wd = pd.Series(IDX.dayofweek, IDX); third = lambda s: s.groupby(s.index.year).rank(pct=True); a, v, t = third(L[24]), third(sw), third(S["all the money"]); big = third(mv) > 2 / 3
    W = {f"hours {i} to {i + 6} UTC": hr // 6 == i // 6 for i in (0, 6, 12, 18)} | {"working days": wd < 5, "week-ends": wd >= 5, "after a fall": a < 1 / 3, "after nothing": a.between(1 / 3, 2 / 3), "after a rise": a > 2 / 3, "calm": v < 1 / 3, "middle swing": v.between(1 / 3, 2 / 3), "agitated": v > 2 / 3, "thin book": t < 1 / 3, "thick book": t > 2 / 3, "much traded, falling": big & (L[24] < 0), "much traded, rising": big & (L[24] > 0)}
    for k, w in W.items(): C[f"5 {k}, 24 h"] = years(e, F[24], 24, w, n=n)
    return C
def path(q, at):
    lp = np.log(at); r = av(lp.diff()); o = {}; J = (-120, -72, -24, -12, -4, -1, 0, 1, 4, 12, 24, 72, 120)
    for a in Y:
        s, x = q[a], r - r[a].mean(); c = x.fillna(0).cumsum(); k = s.rank(pct=True)
        for n, w in (("most buyers' money", k > .9), ("least", k < .1)): i = s.index[w]; o[f"{a} {n}"] = {j: round(1e4 * float(np.nanmean(c.reindex(i + pd.Timedelta(hours=j)).to_numpy() - c.reindex(i).to_numpy())), 0) for j in J}
    return o
count = lambda C: sum(bool(v) and abs(v[1]) >= 2 for c in C.values() for v in c.values())
def read():
    assert (HERE / "frozen.json").exists(), "frozen.py first"; d = load(); f = features(*d); C = cells(*f); S = f[0]; r = np.random.default_rng(0); sl = []
    for i in range(40):       # 40 slides; the whole set of book signals slides together, prices stay
        k = int(r.integers(1000, len(IDX) - 1000)); G = {n: pd.Series(np.roll(s.to_numpy(), k), IDX) for n, s in S.items()}; sl.append(count(cells(G, *f[1:], n=60)))
    P = path(S["within 1 %"], d[0]); o = {"cells": C, "path of the average coin, bps, usual drift of the year out": P, "cells beyond 2 errors": count(C), "of": sum(bool(v) for c in C.values() for v in c.values()), "same, 40 slides: middle, 95 of 100, most": [float(np.median(sl)), float(np.percentile(sl, 95)), max(sl)]}; (HERE / "observe.json").write_text(json.dumps(o, indent=0) + "\n")
    g = lambda v: f"{v[0]:+.3f} ({v[1]:+.1f})" if v else ""; md = ["| | 2023 | 2024 | 2025 | 2026 |", "|---|---|---|---|---|"] + [f"| {k} | " + " | ".join(g(c[a]) for a in Y) + " |" for k, c in C.items()]; J = list(next(iter(P.values()))); md += ["", "| average coin, bps | " + " | ".join(f"{j} h" for j in J) + " |", "|" + "---|" * (len(J) + 1)] + [f"| {k} | " + " | ".join(f"{v[j]:.0f}" for j in J) + " |" for k, v in P.items()] + ["", f"Cells beyond 2 errors: {o['cells beyond 2 errors']} of {o['of']}; random slides: {o['same, 40 slides: middle, 95 of 100, most']}"]; (HERE / "observe.md").write_text("\n".join(md) + "\n"); print("\n".join(md))
def test():
    r = np.random.default_rng(1); e = pd.Series(r.normal(0, 1, len(IDX)), IDX); f = e.rolling(24).sum().shift(-24) / 24 ** .5; L = pd.DataFrame({1: e, 24: e.rolling(24).sum()}); s = e.shift(-1).fillna(0) * .5 + pd.Series(r.normal(0, 1, len(IDX)), IDX); print("knows the next hour:", years(out(s, L), f, 24)); print("nothing:", years(out(pd.Series(r.normal(0, 1, len(IDX)), IDX), L), f, 24)); print("copies the last day, last moves out:", years(out(e.rolling(24).sum() + r.normal(0, 1, len(IDX)), L), f, 24))
if __name__ == "__main__": {"test": test, "read": read}[sys.argv[1]]()
