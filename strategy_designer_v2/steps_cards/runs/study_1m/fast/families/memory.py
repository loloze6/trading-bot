"""Dig 15, families: does a FAMILY's past say something of its next year?   VENV_PYTHON families/memory.py first | later   -> families/tables/*.csv
WRITTEN AND COMMITTED BEFORE ANY FIGURE OF GAIN, with the list (families.csv, from the rules).
"first" READS NOTHING AFTER 2024-12-31. The families were noticed on 2025-26 (B11, B12): "later" is run after, and is marked so.
JUDGE: the 573 daily ideas ever tried, failures in (B13's), the four final coins out. All were written in November and December 2026 by writers who knew 2018 to 2025: a family that did well could receive more ideas: counted by brief (their order of writing), first ideas and children.
GAIN of an idea a day = average over its coins of the position held at midnight x the coin's move from 01:00 to 01:00 UTC (one hour late), less each coin's and year's own cost on what is traded (9.5 bps before 2022), less 2.37 bps a day on longs. A FAMILY's day = the average of its ideas running that day, each idea one voice, at its own size.
SCORE of a stretch = yearly Sharpe of the family's days in it (needs no scale chosen with later years).
LINK: a family's score over the last 6, 12, 24 months before 1 January with its score over the year that begins; one vote a family-year; years 2019 to 2024 (24 months: 2020 to 2024). MAIN, ONE ONLY: 12 months, all ideas, both scores LESS THE YEAR'S AVERAGE over families (weights by family can only use what differs between families). Beside: 6 and 24 months; not less the average; first ideas only; one voice a brief; without "other".
ERROR: years left out one by one (6 years); and names of families dealt again, the same deal all years (720 deals) and another each year (10,000).
IT PASSES IF the link is over 2 errors AND over 95 of 100 deals of both kinds. Else: no variant.
HOW MANY SEPARATE FAMILIES: from the links of their days two by two: (sum of parts)^2 / sum of parts^2 of the main axes.
WHAT LUCK GIVES: weeks drawn again whole (all families together, so their links stay; a family's constant quality stays, its memory goes), 1,000 times: the link expected if families are only good or bad for ever.
MONEY: each year the two families with the best last 12 months against the two worst, next year's score and bps.
"later": the same with 2025 and 2026 (to 30 August; ideas that stop at the end of 2025 leave it); and the split of 2025-26, follows less buys a fall and widest less narrowest, against 20 months of weeks drawn from 2018-24, 2,000 times.
BESIDE: the hourly and 4-hour ideas as two more families, their own net (costs in, not late).
EXPECTED: link to 2024 about +0.1, error 0.25: does not pass. Separate families: 3. The split of 2025-26: as wide by luck 1 time in 5.
Why this can't leak: positions are those held at midnight, gains begin an hour after; a score uses only days before 1 January."""
import sys, json, itertools, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
from pathlib import Path
HERE = Path(__file__).resolve().parent; FA = HERE.parent; sys.path[:0] = [str(FA), str(FA / "calm")]; import fast, look1 as L; T = HERE / "tables"
MODE = sys.argv[1]; END = pd.Timestamp("2024-12-31" if MODE == "first" else "2026-08-30"); sh = lambda x: float(x.mean() / x.std() * 365 ** .5) if len(x) > 20 and x.std() > 0 else np.nan
def gains():
    f = Path.home() / f"fade_cache/family_gains_{MODE}.pkl"
    if f.exists(): return pd.read_pickle(f)
    C = pd.read_pickle(Path.home() / "fade_cache/ideas_side_coin.pkl"); h = pd.concat([fast.panel("1h")["close"], fast.panel("1h", observe=True)["close"]["2022":]]); h = h[~h.index.duplicated()]; a = h[h.index.hour == 0].pipe(lambda z: z.set_axis(z.index.normalize())); m = (a.shift(-1) / a - 1).clip(-.9, 3)[:END]; K = L.cost(); o = {}
    for k, p in C.items():
        p = p[[c for c in p if c in m]][:END]; q = p.fillna(0); r = m.reindex(p.index)[p.columns]; co = pd.DataFrame({c: [K.loc[c, y] if y >= 2022 and c in K.index else 9.5 for y in p.index.year] for c in p}, p.index); live = p.notna() & r.notna(); g = (q * r - q.diff().abs().fillna(q.abs()) * co * 1e-4 - q.clip(lower=0) * .000237).where(live); o[k] = 1e4 * g.mean(axis=1)
    o = pd.DataFrame(o); pd.to_pickle(o, f); return o
def link(S, L_, ys, less=True):
    """votes, link, error by years left out, share of deals as high (same all years, each year)"""
    A = pd.DataFrame({y: S[(L_, y)] for y in ys}); B = pd.DataFrame({y: S[(0, y)] for y in ys})
    if less: A, B = A - A.mean(), B - B.mean()
    r = lambda a, b: np.corrcoef(a.ravel()[np.isfinite(a.ravel()) & np.isfinite(b.ravel())], b.ravel()[np.isfinite(a.ravel()) & np.isfinite(b.ravel())])[0, 1]
    a, b = A.to_numpy(), B.to_numpy(); u = r(a, b); n = len(ys); j = np.array([r(np.delete(a, i, 1), np.delete(b, i, 1)) for i in range(n)]); e = ((n - 1) / n * ((j - j.mean()) ** 2).sum()) ** .5; same = np.mean([r(a, b[list(q)]) >= u - 1e-12 for q in itertools.permutations(range(len(a)))]); rng = np.random.default_rng(0); each = np.mean([r(a, np.stack([b[rng.permutation(len(b)), i] for i in range(n)], 1)) >= u for _ in range(10000 if less else 2000)]); return int(np.isfinite(a + b).sum()), u, e, 100 * same, 100 * each
def scores(F, ys):
    S = {}
    for y in ys:
        t = pd.Timestamp(f"{y}-01-01"); S[(0, y)] = F[t:t + pd.Timedelta("365D")][lambda z: z.index.year == y].apply(lambda x: sh(x.dropna()))
        for m in (6, 12, 24): s = F[t - pd.DateOffset(months=m):t - pd.Timedelta("1D")]; S[(m, y)] = s.apply(lambda x: sh(x.dropna()) if x.notna().sum() >= 27 * m else np.nan)
    return S
def main():
    I = pd.read_csv(HERE / "families.csv").set_index("idea"); G = gains()["2018-01-01":]; G = G[[k for k in G if k in I.index]]; fam = I.family.reindex(G.columns); br = I.brief.reindex(G.columns).astype(str); first = I["first idea"].reindex(G.columns).astype(bool); N = sorted(fam.unique()); book = lambda ks: pd.DataFrame({f: G[[k for k in ks if fam[k] == f]].mean(axis=1) for f in N}); allk = list(G.columns); F = book(allk); Y1 = [y for y in range(2018, END.year + 1)]
    V = pd.DataFrame({f: G[[k for k in allk if fam[k] == f]].T.groupby(br[[k for k in allk if fam[k] == f]]).mean().T.mean(axis=1) for f in N}); FI = book([k for k in allk if first[k]]); q = pd.to_numeric(I.brief, errors="coerce")
    c = pd.DataFrame({"ideas": fam.value_counts(), "first ideas": fam[first].value_counts(), "briefs": br.groupby(fam).nunique(), "middle brief": q.groupby(I.family).median(), **{f"of the briefs {a} to {b}": I[(q >= a) & (q <= b)].family.value_counts() for a, b in ((1, 31), (32, 63), (64, 98), (99, 140))}}).reindex(N); print(c.to_string()); c.to_csv(T / "count.csv")
    t = pd.DataFrame({str(y): {f: f"{sh(F[f][F.index.year == y].dropna()):.2f} ({365 * F[f][F.index.year == y].mean() / 100:.1f} %)" for f in N} for y in Y1}); t["all years"] = [f"{sh(F[f].dropna()):.2f}" for f in N]; print("\nSharpe, and % a year at its own size, net, an hour late\n", t.to_string()); t.to_csv(T / f"years_{MODE}.csv")
    C_ = F.corr(); w = np.linalg.eigvalsh(C_); print("\nlinks of their days\n", C_.round(2).to_string(), "\nseparate families:", round(float(w.sum() ** 2 / (w ** 2).sum()), 1)); E = (F - F.mean(axis=1).to_numpy()[:, None]); R = []; ys = list(range(2019, END.year + 1))
    for lab, B in (("all ideas", F), ("first ideas only", FI), ("one voice a brief", V), ("without other", F.drop(columns="other"))):
        S = scores(B, ys)
        for m in (12, 6, 24):
            for less in (True, False):
                if lab != "all ideas" and (m != 12 or not less): continue
                z = [y for y in ys if m < 24 or y >= 2020]; n, u, e, s1, s2 = link(S, m, z, less); R.append({"book": lab, "last months": m, "less the year's average": less, "MAIN": lab == "all ideas" and m == 12 and less, "votes": n, "link": round(u, 2), "error": round(e, 2), "errors": round(u / e, 1), "deals as high, same all years, of 100": round(s1, 1), "each year, of 100": round(s2, 1)})
    R = pd.DataFrame(R); R.to_csv(T / f"link_{MODE}.csv", index=False); print("\n", R.to_string())
    S = scores(F, ys); M = []
    for y in ys: p = S[(12, y)].dropna().sort_values(); hi, lo = p.index[-2:], p.index[:2]; g = F[F.index.year == y]; M.append({"year": y, "best two of the last 12 months": ", ".join(hi), "worst two": ", ".join(lo), "next: best, worst, Sharpe": f"{sh(g[hi].mean(axis=1).dropna()):.2f}, {sh(g[lo].mean(axis=1).dropna()):.2f}", "less the average, best, worst": f"{(S[(0, y)][hi].mean() - S[(0, y)].mean()):+.2f}, {(S[(0, y)][lo].mean() - S[(0, y)].mean()):+.2f}", "best less worst": round(S[(0, y)][hi].mean() - S[(0, y)][lo].mean(), 2)})
    M = pd.DataFrame(M); M.to_csv(T / f"money_{MODE}.csv", index=False); print("\n", M.to_string(), "\nmean best less worst", round(M["best less worst"].mean(), 2), "error", round(M["best less worst"].std() / len(M) ** .5, 2))
    rng = np.random.default_rng(1); D = F.dropna(); W = [g.to_numpy() for _, g in D.groupby(np.arange(len(D)) // 7) if len(g) == 7]; X = []
    for _ in range(1000):
        Z = pd.DataFrame(np.concatenate([W[i] for i in rng.integers(0, len(W), len(D) // 7 + 1)])[:len(D)], D.index, D.columns); s = scores(Z, ys); a, b = pd.DataFrame({y: s[(12, y)] for y in ys}), pd.DataFrame({y: s[(0, y)] for y in ys}); a, b = (a - a.mean()).to_numpy().ravel(), (b - b.mean()).to_numpy().ravel(); k = np.isfinite(a + b); X.append(np.corrcoef(a[k], b[k])[0, 1])
    print("\nlink if families are only good or bad for ever: 5, 50, 95 of 100", np.round(np.quantile(X, [.05, .5, .95]), 2))
    if MODE == "later":
        old, new = D[:"2024"], F["2025":]; Wo = [g.to_numpy() for _, g in old.groupby(np.arange(len(old)) // 7) if len(g) == 7]; sc = lambda z: pd.DataFrame(z, columns=N).apply(lambda x: sh(x.dropna())); s0 = sc(new.to_numpy()); f1 = lambda s: s["follows"] - s["buys a fall"]; f2 = lambda s: s.max() - s.min(); X = [sc(np.concatenate([Wo[i] for i in rng.integers(0, len(Wo), len(new) // 7)])) for _ in range(2000)]; a, b = np.array([f1(s) for s in X]), np.array([f2(s) for s in X]); r = {"2025-26, Sharpe": s0.round(2).to_dict(), "2018-24": sc(old.to_numpy()).round(2).to_dict(), "follows less buys a fall: seen, middle by luck, as low of 100": [round(f1(s0), 2), round(float(np.median(a)), 2), round(100 * float(np.mean(a <= f1(s0))), 1)], "widest less narrowest: seen, middle, as wide of 100": [round(f2(s0), 2), round(float(np.median(b)), 2), round(100 * float(np.mean(b >= f2(s0))), 1)]}; print("\n", json.dumps(r, indent=1)); (T / "split.json").write_text(json.dumps(r, indent=1) + "\n")
    J = pd.read_pickle(Path.home() / "fade_cache/ideas_clean.pkl"); H = {b: pd.DataFrame({k: v.net for k, v in J.items() if k.endswith("_" + b)})["2018":END].mean(axis=1) for b in ("4h", "1h")}; H = pd.DataFrame(H); print("\nhourly ideas beside, their own net, not late", {b: sum(k.endswith("_" + b) for k in J) for b in H}, "\n", pd.DataFrame({str(y): {b: round(sh(H[b][H.index.year == y].dropna()), 2) for b in H} for y in Y1}).to_string())
if __name__ == "__main__": pd.set_option("display.width", 260); pd.set_option("display.max_columns", 40); main()
