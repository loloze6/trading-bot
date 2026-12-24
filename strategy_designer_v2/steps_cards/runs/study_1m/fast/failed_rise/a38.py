"""Dig 10: is A38 about new highs, or about the last three days? Written after who.py's check: for ALL first highs, held or not, the coin's own days 4 to 8 are -1 bps in the hard years: A38's -150 (held) and +98 (failed) cancel.   VENV_PYTHON a38.py   -> a38.json
why.py's twin had the same 20-DAY gain, not the same last 3 days. Here, for each coin that HELD, the twin of the same day with no 20-day high in the last 5 days and the closest own move over the last THREE days (kept if within 2 points). Same for FAILED. Own part, next 5 days, hard years and others.
READING: if the twins turn as the held coins do (same sign in the hard years, by 2 errors, and the difference under 1 error), A38 is a short turn back of any coin that has just risen: not the high. If the twins stay near 0 and the difference keeps 2 errors, the high matters, but only for coins that rose after it. Else: not told; A38 goes down to "seen once, selection in it".
Beside: every coin, any day (one vote a day): the rank link of its own last 3 days with its own next 5, by year.
EXPECTED: not told: errors of 70 to 100 bps."""
import json; from look import *
HARD = (2022, 2025, 2026); vote = lambda s: s.groupby(level=0).mean(); f = lambda v: f"{1e4 * v.mean():+.0f} ({v.mean() / err(v):+.1f}; {len(v)})"; R = []; LK = {}
for c, m, a, z in times(*data()).values():
    W, co = moves(c, m); own = W[5].sub(co[5], axis=0); p = c.ffill(); g3 = p / p.shift(3) - 1; g3 = g3.sub(g3.where(m).mean(axis=1), axis=0); rec = (c > c.shift(1).rolling(20, min_periods=20).max()).rolling(5, min_periods=1).max() == 1; F, G, _ = events(c, m)
    for n, E in (("HELD", G), ("FAILED", F)):
        for t, q in E[a:z].stack()[lambda s: s].index:
            k = m.columns[(m.loc[t] & ~rec.loc[t] & g3.loc[t].notna() & own.loc[t].notna()).to_numpy()]; d = (g3.loc[t, k] - g3.at[t, q]).abs()
            if len(k) and np.isfinite(own.at[t, q]) and d.min() <= .02: R.append((n, t, own.at[t, q], own.at[t, d.idxmin()], g3.at[t, q]))
    x, y = g3.where(m & own.notna())[a:z].rank(axis=1), own.where(m & g3.notna())[a:z].rank(axis=1); l = x.corrwith(y, axis=1)[m[a:z].sum(axis=1) >= 8]; LK[a] = l
T = pd.DataFrame(R, columns="n t own twin g3".split()).set_index("t"); L = pd.concat(LK.values()).dropna(); O = {}
for n, g in T.groupby("n"):
    for k, i in (("hard", g.index.year.isin(HARD)), ("others", ~g.index.year.isin(HARD))): h = g[i]; O[f"{n}, {k}"] = {"own last 3 days, %": round(100 * float(h.g3.mean()), 1), "the coin": f(vote(h.own)), "its twin": f(vote(h.twin)), "difference": f(vote(h.own - h.twin))}
O["any coin, any day: own last 3 days with own next 5"] = {str(y): f"{v.mean():+.3f} ({v.mean() / err(v):+.1f})" for y, v in L.groupby(L.index.year)} | {k: f"{v.mean():+.3f} ({v.mean() / err(v):+.1f})" for k, v in (("hard", L[L.index.year.isin(HARD)]), ("others", L[~L.index.year.isin(HARD)]))}
s = json.dumps(O, indent=0); print(s); (HERE / "a38.json").write_text(s + "\n")
# added after the first print (one more cut, counted): the held coins that have no twin, those whose last three days are the extreme ones
R = []
for c, m, a, z in times(*data()).values():
    W, co = moves(c, m); own = W[5].sub(co[5], axis=0); p = c.ffill(); g3 = p / p.shift(3) - 1; g3 = g3.sub(g3.where(m).mean(axis=1), axis=0); _, G, _ = events(c, m); R.append(pd.concat([own.where(G)[a:z].stack(), g3.where(G)[a:z].stack()], axis=1, keys=["own", "g3"]).dropna())
T = pd.concat(R); y = T.index.get_level_values(0).year.isin(HARD); O["held, by how far it had run beside the others in the 3 days"] = {f"{k}, {n}": f(vote(T.own[i & w])) for k, i in (("hard", y), ("others", ~y)) for n, w in (("under 10 %", T.g3 < .1), ("over 10 %", T.g3 >= .1))}
s = json.dumps(O, indent=0); print(json.dumps(O["held, by how far it had run beside the others in the 3 days"], indent=0)); (HERE / "a38.json").write_text(s + "\n")
