"""Dig 5: does the link hang on one detail of its definition? Asked by the study session (2026-12-24): dig `rise` built its own version and sees nothing at 24 h.   VENV_PYTHON definitions.py 2023 2024 | 2023 2024 2025 2026   -> definitions_<last year>.json, .md     (2025 on only after frozen.py)
FIVE DETAILS, every combination (2 x 3 x 3 x 2 x 3 = 108): the hour's average or its last row | own habit of 15, 30, 60 days | coins averaged, weighted by their money within 1 % (the last 30 days'), or the middle coin | divided by its own deviation or not |
  own last moves of the average coin: left in, the last 24 h taken out, or 1, 4, 24 and 120 h taken out (inside each year).      BASE = depth/: average, 30 days, coins averaged, divided, four moves out. RISE = average, 30 days, coins averaged, divided, moves LEFT IN, then its rank over 180 days.
Read against the average coin's next 24 h and 120 h in usual moves, by year. ERRORS two ways for the base and rise: blocks of days redrawn (mine), and the signal slid in time inside the year (rise's).
MARK, before the result: the link HANGS ON NO DETAIL if, at 24 h, 9 combinations in 10 are under 0 in 2023 and in 2024 and changing any ONE detail of the base keeps at least half of it in each year. Else: the detail is named, and the link is told as "with that detail only".
EXPECTED: the detail is the last moves: the only one that differs from rise's."""
import itertools, json, sys
from common import *
from observe import out, lk
Y = sys.argv[1:]; END = Y[-1] + ("-08-31" if Y[-1] == "2026" else "-12-31") + " 23:00"
if int(Y[-1]) > 2024: assert (HERE / "frozen.json").exists(), "frozen.py first"
M = R.M; O1, O2, O3, O4, O5 = ("hour's average", "last row"), (15, 30, 60), ("coins averaged", "weighted by money", "middle coin"), ("divided", "not divided"), ("moves left in", "24 h out", "four moves out"); BASE = ("hour's average", 30, "coins averaged", "divided", "four moves out")
if int(Y[-1]) > 2024: B = {c: raw(c) for c in COINS}; at, after = prices()
else: B = {c: pd.read_pickle(M.D / f"book_{c}.pkl") for c in COINS}; at, after, _ = M.load()
ix = at.index; col = lambda k, l: pd.DataFrame({c: b[k][l].where(b["n"].squeeze() >= 30) for c, b in B.items()}).reindex(ix).astype(float); I = {n: (col(k, -1) - col(k, 1)) / (col(k, -1) + col(k, 1)) for n, k in (("hour's average", "mean"), ("last row", "last"))}; money = (col("mean", -1) + col("mean", 1)).rolling(720, min_periods=360).mean()
av = lambda x: x.mean(axis=1).where(x.notna().sum(axis=1) >= 8); vol = M.swing(at); L = pd.DataFrame({h: av(l) for h, l in zip(M.HZ, M.lasts(at, vol))}); F = {h: av(M.ahead(after, vol, h)) for h in (24, 120)}
def outy(y, X):
    o = pd.Series(np.nan, y.index)
    for a in Y: i = y.index.year == int(a); A = np.c_[np.ones(i.sum()), X[i].to_numpy()]; v = y[i].to_numpy(); ok = np.isfinite(v) & np.isfinite(A).all(1); b = np.linalg.lstsq(A[ok], v[ok], rcond=None)[0]; o[i] = np.where(ok, v - np.nan_to_num(A) @ b, np.nan)
    return o
def make(src, days, how, div, mv):
    n = 24 * days; x = I[src] - I[src].rolling(n, min_periods=n // 2).mean()
    if div == "divided": x = (x / x.rolling(n, min_periods=n // 2).std()).clip(-3, 3)
    few = x.notna().sum(axis=1) >= 8; m = x.mean(axis=1) if how == "coins averaged" else x.median(axis=1) if how == "middle coin" else (x * money).sum(axis=1) / money.where(x.notna()).sum(axis=1); m = m.where(few); return m if mv == "moves left in" else outy(m, L[[24]] if mv == "24 h out" else L)
def slid(s, f, n=300):
    j = pd.concat([s, f], axis=1).dropna().to_numpy(); c = np.corrcoef(j.T)[0, 1]; r = np.random.default_rng(0); e = np.std([np.corrcoef(np.roll(j[:, 0], int(k * len(j))), j[:, 1])[0, 1] for k in r.uniform(.05, .95, n)]); return [round(float(c), 3), round(float(c / e), 1)]
if __name__ == "__main__":
    G = {d: {h: {a: lk(s[a], F[h][a], h, n=200) for a in Y} for h in F} for d in itertools.product(O1, O2, O3, O4, O5) for s in [make(*d)]}; g = lambda v: f"{v[0]:+.3f} ({v[1]:+.1f})"; md = [f"| one detail changed | " + " | ".join(f"{h} h, {a}" for h in F for a in Y) + " |", "|" + "---|" * (1 + 2 * len(Y))]; one = [BASE] + [tuple(v if i == j else b for j, b in enumerate(BASE)) for i, O in enumerate((O1, O2, O3, O4, O5)) for v in O if v != BASE[i]]
    for d in one: md.append("| " + ("BASE" if d == BASE else str(next(v for v, b in zip(d, BASE) if v != b))) + " | " + " | ".join(g(G[d][h][a]) for h in F for a in Y) + " |")
    rise = make(*BASE[:4], "moves left in").rolling(4320, min_periods=1440).rank(pct=True) * 2 - 1; md.append("| rise's (moves in, rank over 180 days) | " + " | ".join(g(lk(rise[a], F[h][a], h)) for h in F for a in Y) + " |"); b = make(*BASE); md += [f"| {n}, errors by sliding | " + " | ".join(g(slid(s[a], F[h][a])) for h in F for a in Y) + " |" for n, s in (("BASE", b), ("moves left in", make(*BASE[:4], "moves left in")), ("rise's", rise))]
    x = make(*BASE[:4], "moves left in"); md += ["", "The bare signal against the last moves: " + json.dumps({a: {h: round(float(x[a].corr(L[h][a])), 2) for h in L} for a in Y}), "The last moves against the next 24 h: " + json.dumps({a: {h: round(float(F[24][a].corr(L[h][a])), 2) for h in L} for a in Y})]
    low = {h: {a: round(float(np.mean([v[h][a][0] < 0 for v in G.values()])), 2) for a in Y} for h in F}; two = {h: {a: round(float(np.mean([v[h][a][1] <= -2 for v in G.values()])), 2) for a in Y} for h in F}; by = {str(o): {a: round(float(np.median([v[24][a][0] for d, v in G.items() if d[i] == o])), 3) for a in Y} for i, O in enumerate((O1, O2, O3, O4, O5)) for o in O}
    ok = all(low[24][a] >= .9 and all(G[d][24][a][0] <= G[BASE][24][a][0] / 2 for d in one) for a in ("2023", "2024")); md += ["", f"108 combinations, share under 0: {low}; share beyond 2 errors under 0: {two}", f"Middle link at 24 h with each choice: {by}", f"HANGS ON NO DETAIL: {ok}"]; print("\n".join(md)); (HERE / f"definitions_{Y[-1]}.md").write_text("\n".join(md) + "\n"); (HERE / f"definitions_{Y[-1]}.json").write_text(json.dumps({"all": {" | ".join(map(str, d)): v for d, v in G.items()}, "ok": ok}) + "\n")
