"""Test "box then fit" across time (runs/MEASURE_BOX_THEN_FIT_RUN.md). Read only.
At each cut t = 12..28, on the 114 candidates of night_loop_aim/q2c_candidates.csv, each added alone to v9 at its
rule-5 weight (as test_direction_bar_picking/bar_picking.py):
 - help so far = Sharpe(v9 + candidate) - Sharpe(v9) on windows 1..t; help after = the same on windows t+1..32;
 - box step: a box is allowed when its candidates' mean help so far >= the mean help so far of all 114;
 - margin = own Sharpe - corr(own, v9) x Sharpe(v9), on windows 1..t (as night_loop_aim/q2c_marginal_sharpe.py);
 - rankings: B+F (allowed boxes, top 10 by margin), (a) today's direction box (rolling.csv, money_left_today), any
   candidate, (b) margin alone top 10, (c) allowed boxes any candidate, (d) all 114; plus B+F and margin at top 20 and
   the box step with "help so far >= 0" beside.
Why this cannot leak: every score at cut t reads only days of windows 1..t; the help it is judged on reads only days of
windows after t; finished records read after the fact; nothing written here is read by a step, a rule or a run.
Writes per_cut.csv, results.json."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
OUT = Path(__file__).resolve().parent
RUNS = OUT.parent
STEPS = RUNS.parent
sys.path.insert(0, str(RUNS / "night_loop_aim"))
sys.path.insert(0, str(STEPS / "common"))
sys.path.insert(0, str(STEPS / "orchestration" / "combine" / "helper"))
sys.path.insert(0, str(STEPS / "orchestration" / "portfolio_analysis" / "helper"))
import combine as cb, update as up, analyse_portfolio as A  # noqa: E402
from common_read import cr  # noqa: E402

rng = np.random.default_rng(20261204)
rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
PORT = up.PORTFOLIOS
L = pd.read_csv(RUNS / "night_loop_aim" / "q2c_candidates.csv")[["key", "main_box", "margin_h1", "corr_h1", "gain_sharpe_h2"]]
p9 = json.loads((PORT / "v9" / "portfolio.json").read_text())
w9 = {b["key"]: b["weight"] for b in p9["books"]}
c9 = A.contributions(w9, rows)
wday = c9.groupby("day").w.first()
d9 = cb.portfolio(w9, rows, up.COMMON)[0]
# each candidate added alone to v9 (bar_picking.py's construction, unchanged)
crowd9 = {}
for b in p9["books"]:
    for x in b["boxes"]:
        crowd9[x] = crowd9.get(x, 0) + 1
cells = pd.read_csv(PORT / "v11" / "boxes.csv")
R9, OWN = {}, {}
for k in L.key:
    mine = cells[(cells.key == k) & (cells.in_boxes == True)]  # noqa: E712
    bxs = [f"{p} {s}" for p, s in zip(mine.regime, mine.box_side)]
    crowd = dict(crowd9)
    for b in bxs:
        crowd[b] = crowd.get(b, 0) + 1
    wts = {bk["key"]: 1 / max(crowd[x] for x in bk["boxes"]) for bk in p9["books"]}
    wts[k] = 1 / max(crowd[x] for x in bxs)
    R9[k] = cb.portfolio(wts, rows, up.COMMON)[0]
    OWN[k] = cr(k).ret.groupby(level="day").mean().dropna()
sr = lambda x: float(x.mean() / x.std() * np.sqrt(365))
win = lambda s: wday.reindex(s.index)


def margin(k, t):
    first = d9[win(d9) <= t].index.min()  # noqa: F841
    end = d9[win(d9) > t].index.min()
    a, p = OWN[k][OWN[k].index < end], d9[d9.index < end]
    j = pd.concat([a, p], axis=1, join="inner").dropna()
    if len(j) <= 30:
        return np.nan
    sa = j.iloc[:, 0].mean() / j.iloc[:, 0].std() * np.sqrt(365)
    return sa - j.corr().iloc[0, 1] * sr(p)


direction = pd.read_csv(RUNS / "test_direction_bar_picking" / "rolling.csv")
direction = direction[direction.reading == "money_left_today"].set_index("cut").first_held_box
# check first: at cut 18 the margin is the night loop aim's margin_h1 (its split = first day of window 19)
m18 = L.key.map(lambda k: margin(k, 18))
check = {"margin_cut18_vs_margin_h1_max_abs_diff": round(float((m18 - L.margin_h1).abs().max()), 6)}
print(check, flush=True)

per, picks = [], {}
for t in range(12, 29):
    L["so_far"] = L.key.map(lambda k: sr(R9[k][win(R9[k]) <= t]) - sr(d9[win(d9) <= t]))
    L["after"] = L.key.map(lambda k: sr(R9[k][win(R9[k]) > t]) - sr(d9[win(d9) > t]))
    L["m"] = L.key.map(lambda k: margin(k, t))
    box = L.groupby("main_box").so_far.mean()
    allowed = set(box[box >= L.so_far.mean()].index)
    allowed0 = set(box[box >= 0].index)
    inb = L[L.main_box.isin(allowed)]
    sets = {"B+F top10": inb.nlargest(10, "m"), "B+F top20": inb.nlargest(20, "m"),
            "(a) today: direction box, any": L[L.main_box == direction[t]],
            "(b) margin alone top10": L.nlargest(10, "m"), "(b) margin alone top20": L.nlargest(20, "m"),
            "(c) box alone, any": inb,
            "box>=0 then margin top10": L[L.main_box.isin(allowed0)].nlargest(10, "m"),
            "(d) random: all 114": L}
    for name, s in sets.items():
        per.append({"cut": t, "ranking": name, "n": len(s), "mean_help_after": float(s.after.mean()) if len(s) else np.nan,
                    "share_helping": float((s.after > 0).mean()) if len(s) else np.nan,
                    "allowed_boxes": "; ".join(sorted(allowed)) if "B" in name or "(c)" in name else ""})
        picks.setdefault(name, {})[t] = list(s.key)
    print(t, len(allowed), len(allowed0), {r["ranking"][:12]: round(r["mean_help_after"], 4) for r in per[-8:]}, flush=True)
    L[f"after_{t}"] = L.after
P = pd.DataFrame(per)
P.to_csv(OUT / "per_cut.csv", index=False)
A_ = {t: L[f"after_{t}"].to_numpy() for t in range(12, 29)}
rand = P[P.ranking == "(d) random: all 114"].set_index("cut").mean_help_after
res = {"check": check, "rankings": {}}
for name, g in P.groupby("ranking", sort=False):
    g = g.set_index("cut")
    obs = float(g.mean_help_after.mean())
    # luck: 2000 random draws of the same number of candidates at every cut, mean help over the cuts
    draws = np.array([np.mean([A_[t][rng.choice(114, int(g.n[t]), replace=False)].mean() for t in g.index])
                      for _ in range(2000)])
    allh = np.concatenate([L.set_index("key").loc[picks[name][t], f"after_{t}"].to_numpy() for t in g.index])
    res["rankings"][name] = {"mean_size": round(float(g.n.mean()), 1), "mean_help_after": round(obs, 4),
                             "share_helping": round(float((allh > 0).mean()), 3),
                             "cuts_beating_random": int((g.mean_help_after > rand.reindex(g.index) + 1e-12).sum()),
                             "luck": round(float((draws >= obs - 1e-12).mean()), 4)}
bf = P[P.ranking == "B+F top10"].set_index("cut").mean_help_after
for other in ("(a) today: direction box, any", "(b) margin alone top10", "(c) box alone, any", "(d) random: all 114"):
    o = P[P.ranking == other].set_index("cut").mean_help_after
    res.setdefault("B+F top10 beats, cuts of 17", {})[other] = int((bf > o + 1e-12).sum())
res["allowed_boxes_by_cut"] = P[P.ranking == "B+F top10"].set_index("cut").allowed_boxes.to_dict()
json.dump(res, open(OUT / "results.json", "w"), indent=1, default=str)
print(json.dumps(res, indent=1))
