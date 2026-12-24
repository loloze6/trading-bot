"""Direction 17, choose: how should an idea be chosen, so that its first unseen year is good?   VENV_PYTHON choose/choose.py   -> choose/tables/choose.json, choose.md
LIMIT, first of all: every idea was written by people and models who knew all these years, and many are children of ideas read on all of them. Only the COMPARISON between rules means something, never the level. A measure: it changes no rule.
RULES AND READINGS, written and committed before any figure (asked by the study session).
- Pool: the 748 ideas ever tried that have daily bars, failures included (fade/causes.py's cache: net of 9.5 bps a side and funding, each on its own coins). At each starting year Y = 2020 to 2025: PAST = the days before Y, UNSEEN = Y. An idea counts if its past has 2 calendar
  years and 24 days with a position, and its Y has 5: the same ideas for every rule.
- (a) t of the past days' gain >= 2.      (b) the same t, once the market's line is taken out: day's gain = a + b x market + c x plain 20-day trend, fitted on the past only (25 coins, equal parts); t of a >= 2.
- (c) as (a), AND the average month when the coins FELL (their equal-part return under 0) earned above 0 and at least half of the average month when they rose. Half, because two equal averages would fail one time in two.
- (d) no choice: every idea.      (e1), (e2): the best t of each family among those (a), (b) keep. A family = the same first idea (the number before the first dot, "031-01"): 167 of them.
- ONE idea: the middle Sharpe of Y among the kept. THE BOOK, what matters: each kept idea divided by its past daily swing, averaged; the book divided by its own past swing, so the years join with weights known before: Sharpe of Y and of the 6 years joined; its worst fall at a
  yearly swing of 20 % (set after the fact); its link with the market by day; weak years (2022, 2025) and the others apart.
- IS A DIFFERENCE REAL? Each rule against (d) and each against (a): difference of the joined Sharpe, 5 to 95 of 100 from blocks of 30 days drawn again together (2,000); and the 6 yearly differences: mean, t with 5 degrees (2.6 needed for 5 in 100). REAL only if both exclude 0.
  10 comparisons are made: one in twenty passes by luck, so a lone pass near the edge is not a finding.
- LUCK CONTROL: as many ideas as (a) keeps, picked at random each year, 300 times: where (a) and (b) fall among them.
EXPECTED: (a) no better than (d) for one idea, a little for the book; (b) better in 2022 and 2025, worse in the rising years; (c) few ideas, less linked to the market, the best weak years, a lower total; (e) as good as its parent with fewer ideas. No difference larger than its error with 6 years.
Why this can't leak: every choice, line, swing and family pick reads days before Y only; the market's line uses the same day's market, known when the day is over, and is used to judge the past, never to trade Y."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent), str(HERE.parents[1])]; import fast; from cross_section import cn
T = HERE / "tables"; YS = range(2020, 2026); WEAK = (2022, 2025); NAMES = {"a": "t of 2 on the past", "b": "t of 2, market taken out", "c": "t of 2, and falling months half as good", "d": "no choice, every idea", "e1": "a, best of each family", "e2": "b, best of each family"}
def prices(): C = pd.DataFrame({c: pd.read_csv(fast.cs.LOCAL / f"kraken_{c}USD_1d.csv", usecols=["timestamp", "close"], index_col=0, parse_dates=True).close for c in cn.common_record_coins()}); C.index = pd.to_datetime(C.index).tz_localize(None).normalize(); C = C[~C.index.duplicated()].asfreq("D")["2015":"2026-08-31"]; C = C.where(C.notna().cumsum() > 90); r = C.pct_change(fill_method=None).clip(-.9, 3); p = np.sign(C / C.shift(20) - 1).shift(1); return r.mean(axis=1).fillna(0), (p * r).mean(axis=1).fillna(0)
def tval(x): return x.mean() / x.std() * len(x) ** .5 if len(x) > 2 and x.std() > 0 else 0.
def keep(past, on, m, tr):
    """one row an idea: what the rules read, past days only"""
    out = {}
    for k in past:
        x = past[k].dropna(); X = np.column_stack([np.ones(len(x)), m.reindex(x.index), tr.reindex(x.index)]); b = np.linalg.lstsq(X, x, rcond=None)[0]; e = x - X @ b; se = (e.var(ddof=3) * np.linalg.inv(X.T @ X)[0, 0]) ** .5; g = x.resample("ME").sum(); mm = m.reindex(x.index).resample("ME").sum(); u, d = g[mm > 0].mean(), g[mm <= 0].mean()
        out[k] = {"t": tval(x), "ta": b[0] / se if se > 0 else 0., "rise": u, "fall": d, "sd": x.std(), "fam": k.split("_")[0].split(".")[0]}
    return pd.DataFrame(out).T
def pick(q):
    a, b = q[q.t.astype(float) >= 2], q[q.ta.astype(float) >= 2]; c = a[(a.fall.astype(float) > 0) & (a.fall.astype(float) >= .5 * a.rise.astype(float))]; best = lambda z, col: list(z.assign(v=z[col].astype(float)).sort_values("v").groupby("fam").tail(1).index)
    return {"a": list(a.index), "b": list(b.index), "c": list(c.index), "d": list(q.index), "e1": best(a, "t"), "e2": best(b, "ta")}
def book(ks, q, Z, y):
    if not ks: return pd.Series(0., Z[str(y)].index)
    w = Z[ks] / q.sd[ks].astype(float); s = w[:str(y - 1)].mean(axis=1).std(); return w.loc[str(y)].fillna(0).mean(axis=1) / s
sh = lambda d: float(d.mean() / d.std() * 365 ** .5) if d.std() > 0 else np.nan
def fall(d): e = (1 + d * (.2 / 365 ** .5 / d.std())).cumprod(); return 100 * float((1 - e / e.cummax()).max())
if __name__ == "__main__":
    I = pd.read_pickle(Path.home() / "fade_cache/ideas_clean.pkl"); assert not any(x in k for k in I for x in ("ICPUSD", "CVXUSD")); m, tr = prices(); Z = pd.DataFrame({k: v.net for k, v in I.items()})[:"2025-12-31"].asfreq("D"); ON = pd.DataFrame({k: v.on for k, v in I.items()})[:"2025-12-31"].asfreq("D").fillna(False).astype(bool); B = {r: [] for r in NAMES}; one = {r: {} for r in NAMES}; n = {r: {} for r in NAMES}; Q = {}; rng = np.random.default_rng(0); luck = []
    for y in YS:
        p, u = Z[:str(y - 1)], Z.loc[str(y)]; ok = [k for k in Z if p[k].dropna().index.year.nunique() >= 2 and ON[k][:str(y - 1)].sum() >= 24 and ON.loc[str(y), k].sum() >= 5 and u[k].notna().sum() >= 200]; q = Q[y] = keep(p[ok], ON, m, tr); s = u[ok].mean() / u[ok].std() * 365 ** .5
        for r, ks in pick(q).items(): B[r].append(book(ks, q, Z, y)); one[r][y] = float(s[ks].median()) if ks else np.nan; n[r][y] = len(ks)
        W = Z[ok] / q.sd[ok].astype(float); past, now = W[:str(y - 1)].fillna(0).to_numpy(np.float32), W.loc[str(y)].fillna(0).to_numpy(np.float32); L = []
        for size in (n["a"][y],):
            for _ in range(300): j = rng.choice(len(ok), size, replace=False); L.append(now[:, j].mean(1) / past[:, j].mean(1).std())
        luck.append(np.array(L))
    J = {r: pd.concat(v) for r, v in B.items()}; R = {"ideas that count": {y: len(Q[y]) for y in YS}}; mk = m.reindex(J["a"].index); weak = J["a"].index.year.isin(WEAK); md = ["| Rule | Ideas kept a year | One idea: middle Sharpe | " + " | ".join(f"Book {y}" for y in YS) + " | **Book, 6 years** | Weak years; others | Worst fall at a 20 % swing | Link with the market |", "|---" * 13 + "|"]
    for r, v in J.items():
        R[r] = o = {"kept": n[r], "one idea, by year": {y: round(x, 2) for y, x in one[r].items()}, "one idea": round(float(np.nanmean(list(one[r].values()))), 2), "book by year": {y: round(sh(v[str(y)]), 2) for y in YS}, "book": round(sh(v), 2), "weak, others": [round(sh(v[weak]), 2), round(sh(v[~weak]), 2)], "worst fall %": round(fall(v), 1), "link with the market": round(float(v.corr(mk)), 2)}
        md.append(f"| ({r}) {NAMES[r]} | {'-'.join(str(f(n[r].values())) for f in (min, max))} | {o['one idea']} | " + " | ".join(str(o["book by year"][y]) for y in YS) + f" | **{o['book']}** | {o['weak, others'][0]}; {o['weak, others'][1]} | {o['worst fall %']} % | {o['link with the market']} |")
    A = np.column_stack([J[r] for r in NAMES]); ix = list(NAMES); N = len(A); D = []
    for _ in range(2000): i = (rng.integers(0, N - 30, N // 30 + 1)[:, None] + np.arange(30)).ravel()[:N]; z = A[i]; D.append(z.mean(0) / z.std(0) * 365 ** .5)
    D = np.array(D); R["differences"] = {}; md += ["\n| Difference of the book's Sharpe | 6 years joined | 5 to 95 of 100 | Yearly: mean, t (2.6 needed) | Years better, of 6 | Real |", "|---" * 6 + "|"]
    for x, y0 in [(r, "d") for r in ("a", "b", "c", "e1", "e2")] + [(r, "a") for r in ("b", "c", "e1", "e2")] + [("e2", "b")]:
        i, j = ix.index(x), ix.index(y0); lo, hi = np.percentile(D[:, i] - D[:, j], [5, 95]); yy = np.array([R[x]["book by year"][y] - R[y0]["book by year"][y] for y in YS]); t = yy.mean() / yy.std(ddof=1) * 6 ** .5; real = bool((lo > 0 or hi < 0) and abs(t) >= 2.6); R["differences"][f"{x} - {y0}"] = d = [round(R[x]["book"] - R[y0]["book"], 2), round(lo, 2), round(hi, 2), round(float(yy.mean()), 2), round(float(t), 1), int((yy > 0).sum()), real]; md.append(f"| ({x}) less ({y0}) | {d[0]} | {d[1]} to {d[2]} | {d[3]}, {d[4]} | {d[5]} | {'yes' if real else 'no'} |")
    L = np.concatenate(luck, 1); ls = L.mean(1) / L.std(1) * 365 ** .5; R["luck: as many as (a), at random: middle, 5 to 95; random picks at or above (a), (b), of 100"] = [round(float(np.median(ls)), 2), *[round(float(v), 2) for v in np.percentile(ls, [5, 95])], *[round(100 * float((ls >= sh(J[r])).mean()), 1) for r in ("a", "b")]]
    q = pd.concat({y: Q[y].assign(s=(Z.loc[str(y)][Q[y].index].mean() / Z.loc[str(y)][Q[y].index].std() * 365 ** .5)) for y in YS}); R["what the past says of the unseen year, all ideas: rank link of the Sharpe of Y with t, with t once the market is out, by year"] = {y: [round(float(g.s.astype(float).corr(g[c].astype(float), method="spearman")), 2) for c in ("t", "ta")] for y, g in q.groupby(level=0)}
    (T / "choose.md").write_text("\n".join(md) + "\n"); (T / "choose.json").write_text(json.dumps(R, indent=1, default=float) + "\n"); print("\n".join(md)); print(R["ideas that count"]); [print(k, "|", R[k]) for k in R if k.startswith(("luck", "what"))]; print({r: R[r]["one idea, by year"] for r in NAMES}, {r: n[r] for r in NAMES})
