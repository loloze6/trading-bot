"""Crossing 5: WHEN should the bot enter? Moves under about 4 hours partly come back (direction 1): if the price has just run our way, wait for the return before entering.
  VENV_PYTHON when_to_enter.py test | run      -> when_to_enter.json, when_to_enter_daily.csv.gz
THE TRADES: bot_exits.py's (the 77 strategies the replay held, 2018-09 to 2021-12, on Binance's minutes); their exits and sizes stay their own. Usual move of n hours = the average hourly |move| of
the last 720 hours x root n. RULES, written before any result of this file; the commit gives the hour:
  1 enter 4 h later  if the last 4 hours went OUR WAY by at least 1 usual move          2 enter 1 h later  the same on the last hour
  3 leave 4 h later  if the last 4 hours went AGAINST us by at least 1 usual move        4 rules 1 and 3 together
- A trade that its strategy closes before the delayed entry is never made. A strategy that turns side leaves the old side at once. Nothing else changes, no new trade is paid.
- Judged like bot_exits.py: the difference of the daily returns, each divided by its own swing. PASSES if t at least 3.3 (63 variants before, these 4: 67), above 0 in 3 of the 4 years 2018 to 2021, and still
  above 0 with every fill an hour late.
- Shown first, a measure: the price after the bot's entries, by what the last 4 hours did; and the distance to 2 % a day.
- Expected: small. Finding 5 says the price goes on 6 bps in the hour after a decision, and waiting costs that; most daily strategies buy after falls, so few entries come after a run our way. t between
  -1 and 1.5; if one helps, rule 3 (stops showed that the price comes back after going against us).
Why this can't leak: the last move and the usual move are read from prices at or before the decision's minute; the wait is fixed there and then. `test` changes the future and no earlier position moves."""
import json, sys, warnings; warnings.filterwarnings("ignore")
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent), str(HERE)]
import bot_exits as be
RULES = {"as they are": {}, "enter 4 h later after a run our way": {"in": 4}, "enter 1 h later after a run our way": {"in": 1}, "leave 4 h later after a move against": {"out": 4}, "both, 4 h": {"in": 4, "out": 4}}
def moves(O, n):
    """at each hour's start: the last n hours' move in usual moves, from the opens known then"""
    P = pd.Series(O[::60]); a = P.pct_change(fill_method=None).abs().rolling(720, min_periods=600).mean(); return ((P / P.shift(n) - 1) / (a * n ** .5)).to_numpy()
def shifted(m, p, O, r):
    """(minutes, positions) with the delays of rule r"""
    s = np.sign(p); hold = {}; t, q = [], []; k = np.flatnonzero(np.diff(np.r_[0, s]) != 0); wait = -1; keep = None; Z = {n: moves(O, n) for n in set(r.values())}; first = set(k.tolist())
    for i in range(len(m)):
        x = m[i]
        if wait >= 0 and wait <= x:                     # a delayed entry falls due before or at this decision
            if wait < x: t.append(wait); q.append(p[i - 1])
            wait = -1
        if keep is not None and keep[0] <= x:
            if s[i] == 0 or i in first: t.append(keep[0]); q.append(0.0)
            keep = None
        if i in first:
            h = x // 60; old = s[i - 1] if i else 0
            if s[i] == 0:
                wait = -1
                if q and q[-1] != 0 and "out" in r and h < len(Z[r["out"]]) and old * Z[r["out"]][h] <= -1: keep = (x + r["out"] * 60, q[-1]); continue
            else:
                keep = None
                if "in" in r and h < len(Z[r["in"]]) and s[i] * Z[r["in"]][h] >= 1: wait = x + r["in"] * 60; t.append(x); q.append(0.0); continue
        if wait >= 0 or keep is not None: continue
        t.append(x); q.append(p[i])
    if wait >= 0: t.append(wait); q.append(p[-1])
    if keep is not None: t.append(keep[0]); q.append(0.0)
    t, q = np.array(t), np.array(q); a = np.argsort(t, kind="stable"); t, q = t[a], q[a]; last = np.r_[t[1:] != t[:-1], True]; return t[last], q[last]
def one(name):
    import sim, minutes as mi
    S = {c: x for c, x in be.series(name).items() if sim.coin(c)}; F = dict(zip(S, sim.funds(S).T)); out, seen, moved = {}, [], {}
    for k, r in RULES.items():
        N = {c: shifted(m, p, sim.coin(c)[0], r) if r else (m, p) for c, (m, p) in S.items()}
        for late in (0, 60):
            D = 0
            for c, (m, p) in N.items(): d, _ = sim.account(sim.trades(m, p, c), c, late); D = D + np.c_[d, sim.paid(d[:, 2], F[c])]
            out[k, late] = D
    for c, (m, p) in S.items():
        O = sim.coin(c)[0]; s = np.sign(p); z = moves(O, 4)
        for i in np.flatnonzero((np.diff(np.r_[0, s]) != 0)):
            x = m[i]
            if x + 1500 >= mi.N or np.isnan(O[x]): continue
            g = s[i] if s[i] != 0 else s[i - 1]; seen.append([float(s[i] != 0), abs(p[i]) if s[i] != 0 else abs(p[i - 1]), x // 1440, g * z[x // 60], *[g * (O[x + h * 60] / O[x] - 1) for h in (1, 4, 24)]])
    return name, out, seen, {c: (int(m[0]), int(m[-1])) for c, (m, p) in S.items()}
def run():
    import sim, fast
    with ProcessPoolExecutor(4) as ex: R = list(ex.map(one, be.names()))
    X = np.array([r for x in R for r in x[2]]); look = {}
    for lab, e in (("after an entry", 1), ("after an exit (the side just left)", 0)):
        for w, a, z in (("against us by 1 or more", -99, -1), ("in between", -1, 1), ("our way by 1 or more", 1, 99)):
            Y = X[(X[:, 0] == e) & (X[:, 3] > a) & (X[:, 3] <= z)]; look[f"{lab}, last 4 h {w}"] = {"cases": len(Y), **{f"{h} h, bps [mean, t]": [round(1e4 * float(u)), round(float(v), 1)] for h, (u, v) in zip((1, 4, 24), (be.wmean(Y[:, 4 + i], Y[:, 1], Y[:, 2]) for i in range(3)))}}
    live = np.zeros(sim.DAYS)
    for c in {c for r in R for c in r[3]}: a, z = min(r[3][c][0] for r in R if c in r[3]), max(r[3][c][1] for r in R if c in r[3]); live[a // 1440:z // 1440 + 1] += 1
    k = sim.DAY >= "2018-09-02"; B = {l: {v: pd.Series(((D := sum(r[1][v, l] for r in R))[:, 0] - D[:, 1] * fast.COST - D[:, 3]) / np.maximum(live, 1), sim.DAY)[k] for v in RULES} for l in (0, 60)}; out = {}
    for v in RULES:
        o = be.measures(B[0][v], None if v == "as they are" else B[0]["as they are"]); l = be.measures(B[60][v], None if v == "as they are" else B[60]["as they are"]); o["an hour late"] = l; o["distance to 2 % a day"] = fast.distance(B[0][v])
        if v != "as they are": o["passes"] = bool(o["difference: t"] >= 3.3 and l["difference: t"] > 0 and sum(q > 0 for q in o["difference by year"].values()) >= 3)
        out[v] = o; print(v, json.dumps(o))
    for a, b in look.items(): print(a, b)
    (HERE / "when_to_enter.json").write_text(json.dumps({"the price after a decision": look, "rules": out}, indent=1) + "\n"); pd.DataFrame(B[0]).to_csv(HERE / "when_to_enter_daily.csv.gz", float_format="%.6g")
def test():
    import sim
    O = np.repeat(100 * np.cumprod(1 + np.where(np.arange(2000) % 2, .01, -.0098)), 60); O[1500 * 60:] *= 1.2; m = np.array([1400, 1500, 1502, 1510, 1520]) * 60          # a run up just before hour 1500
    a = shifted(m, np.array([0, 1, 1, .5, 0.]), O, {"in": 4}); assert list(a[0] // 60) == [1400, 1500, 1504, 1510, 1520] and list(a[1]) == [0, 0, 1, .5, 0], a      # enters 4 hours later
    a = shifted(m[[0, 1, 2]], np.array([0, 1, 0.]), O, {"in": 4}); assert not a[1].any(), a                                                                          # closed before: never made
    a = shifted(m, np.array([0, -1, -1, -1, 0.]), O, {"in": 4}); assert list(a[1]) == [0, -1, -1, -1, 0], a                                                         # a short after a rise: at once
    a = shifted(m, np.array([-1, 0, 0, 0, 0.]), O, {"out": 4}); assert [int(t // 60) for t, q in zip(*a) if q == 0][0] == 1504, a                                   # the short leaves 4 hours later
    n = 0
    for name in be.names()[::9]:
        for c, (m, p) in be.series(name).items():
            if not sim.coin(c): continue
            O = sim.coin(c)[0]; cut = 1200 * 1440; Z = O.copy(); Z[cut:] *= 1.3; a, b = shifted(m, p, O, {"in": 4, "out": 4}), shifted(m, p, Z, {"in": 4, "out": 4}); i, j = a[0] < cut, b[0] < cut; assert np.array_equal(a[0][i], b[0][j]) and np.array_equal(a[1][i], b[1][j]); n += i.sum()
            e = shifted(m, p, O, {}); u, w = sim.account(sim.trades(m, p, c), c)[0], sim.account(sim.trades(*e, c), c)[0]; assert np.allclose(u, w)
    print("by hand ok; the future changed:", n, "earlier positions do not move; no rule = the same accounts")
if __name__ == "__main__": {"test": test, "run": run}[sys.argv[1]]()
