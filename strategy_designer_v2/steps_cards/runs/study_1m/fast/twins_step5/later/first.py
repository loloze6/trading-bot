"""Does the t say something on FIRST ideas and nothing on their children? The free check, before any new draw (asked by the study session, 2026-12-25, after checker C's lead: A's link 0.78 on 47 first, 0.06 on 289 grown).   VENV_PYTHON later/first.py   -> first.json
READ BEFORE THIS WAS WRITTEN: checker C's two links, and the idea files' headers (no figure by the classes below).
THREE KINDS, by common/idea_created_from.md and the idea file's own `source:` line, not by the id alone:
  brief   = no step in the id's chain (002-04) and the file names no backtest as its source: written from a brief.
  pattern = no step in the id's chain, but `source:` names a backtest (line 7.g or 7.e found it in another idea's record): a new number, GROWN all the same: it was seen on the same years.
  child   = one or more steps in the chain (002-04.d1): written by a step 7 line from its parent.
  "First by the id" = brief + pattern: checker C's class (45 here, 47 there). 31 of these 45 are patterns: only 14 are written from a brief.
THE EXPLANATION TO TEST (the study session): a child is chosen on the same years as its parent, so all children have a good t; their t has less spread, hence no link. Told: the spread (standard deviation) of A in each kind; the link as it is; the link AT EQUAL SPREAD, two ways: (1) the grown books weighted so that their A falls in five equal slices of the first ones' A as the first ones' does; (2) the usual correction of a link for a narrower range. If (1) and (2) stay near 0 the spread does not explain it.
IS THE GAP LUCK: families drawn again 1,000 times for the difference of the two links; and the label "first by the id" dealt at random to as many books, drawn and recorded apart, 2,000 times: how often a gap as large. The lead was found by looking, so both flatter it.
AND: if being chosen on the same years were the reason, the patterns would be like the children, and only `brief` would carry a link.
Weights and outcome as in reading.py (sample.csv). Under 15 books a link is told with its number and no mark.
EXPECTED, before: spread of A about the same in all (1.6 first, 1.5 grown): it does not explain. Link of the patterns +0.7, like the lead: so "not chosen on the same years" is not the reason either. The gap comes less than 1 time in 100 by dealt labels.
Counted: one check on books already read; nothing here is a result on new books.
Why this can't leak: reads sample.csv (measures to 2021-12-31, outcome after) and the ideas' headers."""
import sys; from reading import *; import subprocess
def kinds(keys):
    I = {}
    for f in subprocess.run(["git", "ls-files", "02_ideation", "07*"], cwd=S, capture_output=True, text=True).stdout.split("\n"):
        if "/ideas/" in f and f.endswith(".md"): p = Path(f); I.setdefault(p.stem, []).append(p)
    def one(k):
        run, i = k.split("__", 1); i = i.rsplit("_", 1)[0]
        if re.search(r"\.[a-z]\d+(?=[_.]|$)", i): return "child"
        c = [p for p in I.get(i, []) if run in p.parts] or I.get(i, [])
        if not c: return "unknown"
        t = (S / c[0]).read_text().split("---")[1]; m = re.search(r"^source: (.*)$", t, re.M); return "pattern" if (m and "backtest" in m[1]) or "source-idea:" in t else "brief"
    return [one(k) for k in keys]
def lk(q, w=None):
    x, y, w = q.A.to_numpy(float), q["later net"].to_numpy(float), (q.weight.to_numpy(float) if w is None else w); k = ~(np.isnan(x) | np.isnan(y)) & (w > 0); return wcorr(wrank(x[k], w[k]), wrank(y[k], w[k]), w[k]) if k.sum() > 4 else np.nan
def sd(q): w = q.weight; m = np.average(q.A, weights=w); return float(np.sqrt(np.average((q.A - m) ** 2, weights=w))), float(m)
def equal(g, f):      # grown books weighted to the first ones' A, five slices
    e = np.quantile(f.A, [.2, .4, .6, .8]); a, b = np.digitize(f.A, e), np.digitize(g.A, e); w = g.weight.to_numpy(float).copy()
    for s in range(5): k = b == s; w[k] *= (f.weight.to_numpy()[a == s].sum() / f.weight.sum()) / (w[k].sum() / g.weight.sum()) if k.any() else 1
    return w, np.bincount(b, minlength=5).tolist()
def firsts():
    d = pd.read_csv(L / "sample.csv"); d["kind"] = kinds(d.key); d = d[d.A.notna() & d["later net"].notna()].reset_index(drop=True); O = {}; rg = np.random.default_rng(0)
    for nm, D in (("every book (weights of the reading)", d), ("drawn alone", d[d.half == "drawn"].reset_index(drop=True)), ("recorded alone", d[d.half == "recorded"].reset_index(drop=True))):
        f, g = D[D.kind.isin(["brief", "pattern"])], D[D.kind == "child"]; o = {}
        for k, q in (("first by the id", f), ("brief", D[D.kind == "brief"]), ("pattern", D[D.kind == "pattern"]), ("child", g)): s, m = sd(q); B = []; fs = [np.flatnonzero(q.family == z) for z in q.family.unique()]; [B.append(lk(q.iloc[np.concatenate([fs[i] for i in rg.integers(0, len(fs), len(fs))])])) for _ in range(500)]; o[k] = {"books": len(q), "families": len(fs), "mean A": round(m, 2), "spread of A": round(s, 2), "link": round(lk(q), 2), "error by family": round(float(np.nanstd(B)), 2), "past Sharpe's link": round(link(q["past Sharpe"].to_numpy(float), q["later net"].to_numpy(float), q.weight.to_numpy(float)), 2), "own t's link": round(link(q.own.to_numpy(float), q["later net"].to_numpy(float), q.weight.to_numpy(float)), 2)}
        w, n = equal(g, f); r, u = lk(g), sd(f)[0] / sd(g)[0]; o["child at the first ones' spread"] = {"by weights": round(lk(g, w), 2), "children in the five slices": n, "by the correction": round(float(r * u / np.sqrt(1 + r * r * (u * u - 1))), 2)}
        gap = lk(f) - lk(g); fs = [np.flatnonzero(D.family == z) for z in D.family.unique()]; F = D.kind.isin(["brief", "pattern"]).to_numpy(); B = []
        for _ in range(1000): ix = np.concatenate([fs[i] for i in rg.integers(0, len(fs), len(fs))]); q = D.iloc[ix]; h = F[ix]; B.append(lk(q[h]) - lk(q[~h]))
        P = []
        for _ in range(2000):
            h = np.zeros(len(D), bool)
            for z in D.half.unique(): j = np.flatnonzero(D.half == z); h[rg.permutation(j)[:F[j].sum()]] = True
            P.append(lk(D[h]) - lk(D[~h]))
        o["gap first less child"] = {"gap": round(gap, 2), "error by family": round(float(np.nanstd(B)), 2), "labels dealt at random: as large, share": float(np.mean(np.array(P) >= gap))}; O[nm] = o
    O["kinds"] = pd.crosstab(d.kind, d.half).to_dict(); s = json.dumps(O, indent=1); (L / "first.json").write_text(s + "\n"); print(s)
if __name__ == "__main__": firsts()
# Changed after the first run (told in RUN.md): the chain is read anywhere in the id, so that N2-04.e1 is a child.
