"""Amendment 2 (option recent: the direction's need and supply read on the most recent half of the windows), on v9
(the base of the loop-aim's 114-candidate table, night_loop_aim/q2c_candidates.csv). Three readings of a box's money
left: today (every window up to the cut), the rule (the most recent half of them, rounded down), the operator's example
(the last 14). (a) At the cut (window 18): each reading against the candidates' gains on windows 19-32, by box (the
box's mean gain; 8 boxes hold candidates) and by candidate (its main box's score); the box each ranks first.
(b) Rolling cuts t = 12..28: the boxes' order by each reading at t against their candidates' mean Sharpe gain on the
windows after t (each candidate added alone to v9 at its rule-5 weight, as the table); and the premise: the money
left at t against the money left on t+1..t+4 (12 boxes). Read only; writes a2_direction.json, a2_rolling.csv.
Why this cannot leak: finished records read after the fact; a reading at a cut uses only windows up to the cut.
The main box of a candidate is the table's (its presence over the whole period): the same for every reading.

Ran on commit 7080e434551 (branch night-test-admission-sharpe-direction), which held the option `recent` (`analyse_portfolio.recent_half`); on the operator's decision (2026-12-04) both options were rejected and their code not brought
(runs/NIGHT_20261204_INTEGRATION_RUN.md), so this script runs only from a checkout of that commit.
"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
OUT = Path(__file__).resolve().parent
STEPS = OUT.parents[1]
sys.path.insert(0, str(STEPS / "common"))
sys.path.insert(0, str(STEPS / "orchestration" / "combine" / "helper"))
sys.path.insert(0, str(STEPS / "orchestration" / "portfolio_analysis" / "helper"))
import combine as cb, update as up, analyse_portfolio as A  # noqa: E402

rng = np.random.default_rng(20261204)
rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
PORT = up.PORTFOLIOS
p9 = json.loads((PORT / "v9" / "portfolio.json").read_text())
w9 = {b["key"]: b["weight"] for b in p9["books"]}
c9 = A.contributions(w9, rows)
wday = c9.groupby("day").w.first()
cat = {k: A.category_of(rows[k]) for k in w9}
for q in A.QUESTIONS:
    c9[q] = c9.key.map(lambda k: cat[k].get(q, "") or "none")
hcd = A.holding_by_coin_day(w9, rows, c9, wday, [])
ALL = sorted(int(w) for w in c9.w.unique())
L = pd.read_csv(STEPS / "runs" / "night_loop_aim" / "q2c_candidates.csv")


def money_left(windows):
    need, sup, _ = A.money(hcd, c9, windows)
    return {f"{p} {s}": need[(p, s)] - sup[(p, s)] for (p, s) in need}


def readings(t):
    upto = [w for w in ALL if w <= t]
    return {"today (every window)": upto, "rule (recent half)": A.recent_half(upto), "example (last 14)": upto[-14:]}


def spearman(x, y):
    x, y = pd.Series(x, dtype=float), pd.Series(y, dtype=float)
    ok = x.notna() & y.notna(); x, y = x[ok].rank(), y[ok].rank()
    if len(x) < 3 or x.std() == 0:
        return {"n": int(len(x)), "rho": None, "luck": None}
    r = float(np.corrcoef(x, y)[0, 1])
    perm = np.array([np.corrcoef(rng.permutation(x.to_numpy()), y.to_numpy())[0, 1] for _ in range(2000)])
    return {"n": int(len(x)), "rho": round(r, 3), "luck": round(float((perm >= r).mean()), 4)}


# (a) at the cut
res = {"cut": {}, "windows": ALL}
for name, wins in readings(18).items():
    ml = money_left(wins)
    L["s"] = L.main_box.map(ml)
    byb = L.groupby("main_box").agg(score=("s", "first"), n=("key", "size"), sharpe_h2=("gain_sharpe_h2", "mean"),
                                    yearly20_h2=("gain_yearly20_h2", "mean"),
                                    raise_sharpe_h2=("gain_sharpe_h2", lambda s: int((s > 0).sum())))
    first = max(ml, key=ml.get)
    first_held = byb.score.idxmax()
    res["cut"][name] = {"windows_read": f"w{wins[0]}-w{wins[-1]}", "money_left": {k: round(v, 2) for k, v in sorted(ml.items(), key=lambda x: -x[1])},
                        "first_box": first, "first_box_holding_candidates": first_held,
                        "its_candidates_on_19_32": byb.loc[first_held].round(4).to_dict(),
                        "by_box": byb.round(4).reset_index().to_dict("records"),
                        "box_level": {g: spearman(byb.score, byb[g]) for g in ("sharpe_h2", "yearly20_h2")},
                        "candidate_level": {g: spearman(L.s, L[f"gain_{g}"]) for g in ("sharpe_h2", "yearly20_h2")}}
    print(name, res["cut"][name]["windows_read"], first, res["cut"][name]["box_level"], res["cut"][name]["candidate_level"], flush=True)

# (b) rolling cuts: each candidate's daily return added alone to v9 (the table's weights), read once
crowd9 = {}
for b in p9["books"]:
    for x in b["boxes"]:
        crowd9[x] = crowd9.get(x, 0) + 1
cells = pd.read_csv(PORT / "v11" / "boxes.csv")
d9 = cb.portfolio(w9, rows, up.COMMON)[0]
R9 = {}
for k in L.key:
    mine = cells[(cells.key == k) & (cells.in_boxes == True)]  # noqa: E712
    bxs = [f"{p} {s}" for p, s in zip(mine.regime, mine.box_side)]
    crowd = dict(crowd9)
    for b in bxs:
        crowd[b] = crowd.get(b, 0) + 1
    wts = {bk["key"]: 1 / max(crowd[x] for x in bk["boxes"]) for bk in p9["books"]}
    wts[k] = 1 / max(crowd[x] for x in bxs)
    R9[k] = cb.portfolio(wts, rows, up.COMMON)[0]
sr = lambda x: float(x.mean() / x.std() * np.sqrt(365))
wd9 = wday.reindex(d9.index)
roll = []
for t in range(12, 29):
    after = wd9 > t
    gain = {k: sr(d[wday.reindex(d.index) > t]) - sr(d9[after]) for k, d in R9.items()}
    L["g"] = L.key.map(gain)
    nxt = money_left([w for w in ALL if t < w <= t + 4])
    for name, wins in readings(t).items():
        ml = money_left(wins)
        L["s"] = L.main_box.map(ml)
        byb = L.groupby("main_box").agg(score=("s", "first"), g=("g", "mean"))
        box = spearman(byb.score, byb.g); cand = spearman(L.s, L.g)
        prem = spearman(pd.Series(ml), pd.Series(nxt).reindex(pd.Series(ml).index))
        roll.append({"cut": t, "reading": name, "windows_read": f"w{wins[0]}-w{wins[-1]}", "first_box": max(ml, key=ml.get),
                     "first_held_box": byb.score.idxmax(), "its_mean_sharpe_gain_after": round(float(byb.g[byb.score.idxmax()]), 4),
                     "best_held_box_after": byb.g.idxmax(),
                     "rho_box": box["rho"], "luck_box": box["luck"], "rho_candidate": cand["rho"], "luck_candidate": cand["luck"],
                     "rho_premise_next4": prem["rho"], "luck_premise": prem["luck"]})
    print(t, [(r["reading"][:5], r["rho_box"], r["rho_premise_next4"], r["first_held_box"]) for r in roll[-3:]], flush=True)
Rl = pd.DataFrame(roll)
Rl.to_csv(OUT / "a2_rolling.csv", index=False)
res["rolling"] = Rl.groupby("reading").agg(cuts=("cut", "size"), mean_rho_box=("rho_box", "mean"),
                                          cuts_rho_box_above_0=("rho_box", lambda s: int((s > 0).sum())),
                                          mean_rho_candidate=("rho_candidate", "mean"),
                                          cuts_rho_candidate_above_0=("rho_candidate", lambda s: int((s > 0).sum())),
                                          mean_rho_premise=("rho_premise_next4", "mean"),
                                          cuts_premise_above_0=("rho_premise_next4", lambda s: int((s > 0).sum())),
                                          first_box_hits_best=("first_held_box", lambda s: None),
                                          mean_gain_of_first_held_box=("its_mean_sharpe_gain_after", "mean")).round(3).reset_index().to_dict("records")
for r in res["rolling"]:
    sub = Rl[Rl.reading == r["reading"]]
    r["first_box_hits_best"] = f"{int((sub.first_held_box == sub.best_held_box_after).sum())} of {len(sub)}"
json.dump(res, open(OUT / "a2_direction.json", "w"), indent=1, default=str)
print(json.dumps(res["rolling"], indent=1))
