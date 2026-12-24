"""Checker, after fact_choice.py: if being ALIVE in 2026 gives only 3 of the 25 euros, does being LARGE in 2026 give the rest? Our coins were picked in 2026 among large coins; a coin is large then partly because it rose.
  CACHE=DIR VENV_PYTHON -W ignore fact_choice2.py   -> fact_choice2.json
The coins that are NOT ours, ranked by money traded from June to August 2026, whole group (no draw), each against coins alike at the time, neither ours nor in the group. Beside: the same ranking made in the last quarter of 2021 (known then: must give about 0).
Written before: a gap of 12 euros or more in 2022-24 for the large of 2026, and about 0 for the large of 2021 = the choice by size of today explains half or more. Under 6 = it does not.
Prices alone. Engine's coin-days taken as given; and a rule fitted to nothing (held above its 20-day mean, sized to a 2 % day), on every perpetual.   Why this can't leak: the group of 2026 uses the future on purpose, to measure what that is worth."""
import json; from pathlib import Path
import numpy as np, pandas as pd
import fact_choice as F
C, OURS = F.C, F.OURS; T = F.table(); TQ = {q: t.set_index("coin") for q, t in T.groupby("q")}; K = pd.read_csv(C / "choice/all_coins_quarters.csv.gz"); K = K[K.state != "not finished"]; DQ = K.groupby("q").days_of_quarter.max(); Gr = K.pivot(index="q", columns="coin", values="gross"); cl, M = F.raw(); g = np.random.default_rng(2)
r1 = cl.pct_change(fill_method=None); x = (((cl > cl.rolling(20).mean()) * (.02 / r1.rolling(30, min_periods=20).std()).clip(upper=1)).shift(1) * r1.clip(-.99, 5)).fillna(0)
E = pd.DataFrame({q: x.loc[q:str((pd.Timestamp(q) + pd.Timedelta(days=int(DQ[q]) - 1)).date())].sum().where(pd.Series(1., TQ[q].index).reindex(x.columns).notna()) for q in Gr.index}).T
def gap(S, H, f):
    r = []
    for q in H.index:
        if not f(q): continue
        h = H.loc[q].dropna(); t = TQ[q][TQ[q].index.isin(h.index)]
        for c, al in F.alike(t, [s for s in S if s in h.index], set(S) | set(OURS)).items():
            if al: r.append((q, c, h[c], h[al].mean(), DQ[q]))
    d = pd.DataFrame(r, columns=["q", "c", "o", "a", "d"]); X = (d.o - d.a).to_numpy(); w = d.d.to_numpy(); by = [np.flatnonzero(d.c.to_numpy() == c) for c in d.c.unique()]; e = [365e3 * X[i].sum() / w[i].sum() for _ in range(1000) for i in [np.concatenate([by[j] for j in g.integers(0, len(by), len(by))])]]
    return {"gap, error over coins": [round(365e3 * X.sum() / w.sum(), 1), round(float(np.std(e)), 1)], "theirs, alike": [round(365e3 * float(d[k].sum() / w.sum()), 1) for k in ("o", "a")], "coins, coin-quarters": [d.c.nunique(), len(d)]}
O = {}
for n, a, b in (("large in June to August 2026", "2026-06-01", "2026-08-31"), ("large in the last quarter of 2021", "2021-10-01", "2021-12-31")):
    s = M.loc[a:b].sum().sort_values(ascending=False); s = [c for c in s.index if c not in F.STOCKS]; O[f"places of ours, {n}"] = sorted(s.index(c) + 1 for c in OURS if c in s)
    for top in (60, 100, 150):
        S = [c for c in s[:top] if c not in OURS]
        for nm, H in (("the bot's daily strategies", Gr), ("a rule fitted to nothing", E)): O[f"{n}, first {top}: {nm}"] = {p: gap(S, H, f) for p, f in (("2022-24", lambda q: q < "2025"), ("2025-26", lambda q: q >= "2025"))}
O["ours, for comparison: a rule fitted to nothing"] = gap(OURS, E, lambda q: q < "2025")
for k, v in O.items(): print(k, json.dumps(v))
Path(__file__).with_suffix(".json").write_text(json.dumps(O, indent=1) + "\n")
# ADDED AFTER the control failed (the large of 2021 also gain on their alike coins): is part of "what is left" a thing visible at the time, "already large before 2022"? Our coins that were among the 60 (100) most traded of late 2021, against alike coins that were too; and against alike coins that were not.
s = M.loc["2021-10-01":"2021-12-31"].sum().sort_values(ascending=False); s = [c for c in s.index if c not in F.STOCKS]; O2 = {}
def gap2(S, pool, H, when, **k):
    r = []
    for q in H.index:
        if not when(q): continue
        h = H.loc[q].dropna(); t = TQ[q][TQ[q].index.isin(h.index) & (TQ[q].index.isin(pool) | TQ[q].index.isin(S))]
        for c, al in F.alike(t, [z for z in S if z in h.index], OURS, **k).items():
            if al: r.append((q, c, h[c], h[al].mean(), DQ[q]))
    d = pd.DataFrame(r, columns=["q", "c", "o", "a", "d"]); W = d.assign(x=d.o - d.a); X = W.pivot(index="q", columns="c", values="x").fillna(0).to_numpy(); D = W.pivot(index="q", columns="c", values="d").fillna(0).to_numpy(); e = [365e3 * X[np.ix_(i, j)].sum() / D[np.ix_(i, j)].sum() for _ in range(600) for i, j in [(g.integers(0, len(X), len(X)), g.integers(0, X.shape[1], X.shape[1]))]]
    return {"gap, error over coins and quarters": [round(365e3 * X.sum() / D.sum(), 1), round(float(np.std(e)), 1)], "ours, alike": [round(365e3 * float(d[k].sum() / d.d.sum()), 1) for k in ("o", "a")], "coins, coin-quarters": [d.c.nunique(), len(d)]}
other = [c for c in s if c not in OURS]
for p, f in (("2022-24", lambda q: q < "2025"), ("2025-26", lambda q: q >= "2025")):
    for top in (60, 100):
        S = [c for c in OURS if c in s[:top]]; I = [c for c in s[:top] if c not in OURS]; N = [c for c in cl if c not in OURS and c not in s[:top]]
        for nm, pool in (("alike coins that were too", I), ("alike coins that were not", N)):
            for k in (2., 3.): O2[f"{p}, ours among the first {top} of late 2021 against {nm}, factor {k:g}"] = gap2(S, pool, Gr, f, f=k)
    O2[f"{p}, ours NOT among the first 60 of late 2021, any alike coin"] = gap2([c for c in OURS if c not in s[:60]], list(cl), Gr, f)
for k, v in O2.items(): print(k, json.dumps(v))
Path(__file__).with_suffix(".json").write_text(json.dumps(O | {"added after": O2}, indent=1) + "\n")
# LAST, one cleaner form of the same idea, every coin of ours, no cut to choose: alike = close money in the quarter before AND close money over the 12 (24) months before AND close history. And net, for the share.
Nt = K.pivot(index="q", columns="coin", values="net"); O3 = {}; LM = {m: {q: np.log((M.loc[pd.Timestamp(q) - pd.DateOffset(months=m):pd.Timestamp(q) - F.D1].fillna(0).mean()).clip(lower=1)) for q in Gr.index} for m in (12, 24)}
def longm(H, m, when, fac=2.):
    r = []; miss = 0
    for q in H.index:
        if not when(q): continue
        h = H.loc[q].dropna(); t = TQ[q][TQ[q].index.isin(h.index)]; c = t[~t.index.isin(OURS)]; a = np.log(c.money); b = np.log(c.age.clip(1, 1095)); l = LM[m][q]
        for s_ in OURS:
            if s_ not in t.index: continue
            d = [np.abs(a - np.log(t.money[s_])), np.abs(b - np.log(min(t.age[s_], 1095))), np.abs(l.reindex(c.index) - l[s_])]; ok = (d[0] <= np.log(fac)) & (d[1] <= np.log(fac)) & (d[2] <= np.log(fac)); k = sum(z ** 2 for z in d)[ok].nsmallest(3).index
            if len(k): r.append((q, s_, h[s_], h[k].mean(), DQ[q]))
            else: miss += 1
    d = pd.DataFrame(r, columns=["q", "c", "o", "a", "d"]); X = d.assign(x=d.o - d.a).pivot(index="q", columns="c", values="x").fillna(0).to_numpy(); D = d.pivot(index="q", columns="c", values="d").fillna(0).to_numpy(); e = [365e3 * X[np.ix_(i, j)].sum() / D[np.ix_(i, j)].sum() for _ in range(600) for i, j in [(g.integers(0, len(X), len(X)), g.integers(0, X.shape[1], X.shape[1]))]]
    return {"gap, error": [round(365e3 * X.sum() / D.sum(), 1), round(float(np.std(e)), 1)], "ours, alike": [round(365e3 * float(d[k].sum() / d.d.sum()), 1) for k in ("o", "a")], "coin-quarters, unmatched": [len(d), miss]}
for p, f in (("2022-24", lambda q: q < "2025"), ("2025-26", lambda q: q >= "2025")):
    for m in (12, 24):
        for fac in (2., 3.): O3[f"{p}, money over {m} months too, factor {fac:g}"] = {"prices alone": longm(Gr, m, f, fac), "net": longm(Nt, m, f, fac)}
    S = [c for c in OURS if c in s[:60]]; O3[f"{p}, ours among the first 60 of late 2021, any alike coin"] = {"prices alone": gap2(S, list(cl), Gr, f), "net": gap2(S, list(cl), Nt, f)}; O3[f"{p}, the same against alike coins that were too"] = {"net": gap2(S, [c for c in s[:60] if c not in OURS], Nt, f)}
for k, v in O3.items(): print(k, json.dumps(v))
Path(__file__).with_suffix(".json").write_text(json.dumps(O | {"added after": O2, "money over a longer past": O3}, indent=1) + "\n")
# how many of the three nearest by the longer match, taken among EVERY perpetual, did the engine run?
def ran(m, when, fac=2.):
    a_ = b_ = 0
    for q in Gr.index:
        if not when(q): continue
        t = TQ[q]; c = t[~t.index.isin(OURS)]; l = LM[m][q]
        for z in OURS:
            if z not in t.index: continue
            d = [np.abs(np.log(c.money) - np.log(t.money[z])), np.abs(np.log(c.age.clip(1, 1095)) - np.log(min(t.age[z], 1095))), np.abs(l.reindex(c.index) - l[z])]; ok = (d[0] <= np.log(fac)) & (d[1] <= np.log(fac)) & (d[2] <= np.log(fac)); k = sum(v ** 2 for v in d)[ok].nsmallest(3).index; b_ += len(k); a_ += sum(x_ in Gr.columns and pd.notna(Gr.at[q, x_]) for x_ in k)
    return round(100 * a_ / b_)
O4 = {f"{p}, {m} months": ran(m, f) for p, f in (("2022-24", lambda q: q < "2025"), ("2025-26", lambda q: q >= "2025")) for m in (12, 24)}; print("nearest that the engine ran, of 100", O4)
Path(__file__).with_suffix(".json").write_text(json.dumps(O | {"added after": O2, "money over a longer past": O3, "nearest by the longer match that the engine ran, of 100": O4}, indent=1) + "\n")
