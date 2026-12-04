"""Test: the direction read on bar-picking money (runs/TEST_DIRECTION_BAR_PICKING_RUN.md). Read only.
1. Per box on v9 and v13 (every window): need, bar-picking money (against the move, with the move, the better),
   perfect picking (before costs, scale only), supply, today's money left, bar-picking money left.
2. On v9, the 114 candidates of night_loop_aim/q2c_candidates.csv: (a) at the cut (window 18), (b) rolling cuts
   t = 12..28, (c) persistence (score at t against score on t+1..t+4), for today's money left and bar-picking money left.
The bar-picking rules: on a coin-day, the previous day's close-to-close return against the coin's usual move (std of its
30 previous daily returns); against the move: long after a fall of more than 1 usual move, short after such a rise;
with the move: the mirror. Each picked bar pays the coin's round-trip cost (cost_model.yaml, round_trip_cost_bps).
Why this cannot leak: a pick reads the previous day's return and the 30 before it, all closed before the day's return
is earned; the regime is the coin's daily regime at the previous close; finished records read after the fact; a reading
at a cut uses only windows up to the cut; nothing written here is read by a step, a rule or a run.
Writes boxes_v9.csv, boxes_v13.csv, judgement.json, rolling.csv."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd, yaml
OUT = Path(__file__).resolve().parent
STEPS = OUT.parents[1]
sys.path.insert(0, str(STEPS / "common"))
sys.path.insert(0, str(STEPS / "orchestration" / "combine" / "helper"))
sys.path.insert(0, str(STEPS / "orchestration" / "portfolio_analysis" / "helper"))
import combine as cb, update as up, analyse_portfolio as A  # noqa: E402

rng = np.random.default_rng(20261204)
rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
PORT = up.PORTFOLIOS
COST = yaml.safe_load((STEPS.parents[1] / "trading-bot" / "config" / "cost_model.yaml").read_text())["round_trip_cost_bps"]
USUAL, K = 30, 1.0
BOXES = [f"{p} {s}" for p in A.REGIMES for s in A.SIDES]


def cost_of(coin):
    return COST.get(coin[:-3] + "USDT", COST["default"]) / 1e4


def setup(v):
    p = json.loads((PORT / v / "portfolio.json").read_text())
    w = {b["key"]: b["weight"] for b in p["books"]}
    c = A.contributions(w, rows)
    wday = c.groupby("day").w.first()
    hcd = A.holding_by_coin_day(w, rows, c, wday, [])
    prev, usual = [], []
    for coin, g in hcd.groupby("coin"):
        r = up.close_to_close(coin).asfreq("D")
        pr = r.shift(1)
        sd = r.rolling(USUAL, min_periods=20).std().shift(1)
        prev.append(pd.Series(pr.reindex(g.day).to_numpy(), index=g.index))
        usual.append(pd.Series(sd.reindex(g.day).to_numpy(), index=g.index))
    hcd["prev"], hcd["usual"] = pd.concat(prev), pd.concat(usual)
    hcd["cost"] = hcd.coin.map(cost_of)
    hcd["n"] = hcd.day.map(c.groupby("day").coin.nunique())
    up_move, down_move = hcd.prev > K * hcd.usual, hcd.prev < -K * hcd.usual
    for s, sg in (("long", 1), ("short", -1)):
        net = 100 * (sg * hcd.hold - hcd.cost) / hcd.n
        against, with_ = (down_move, up_move) if s == "long" else (up_move, down_move)
        hcd[f"{s}_against"] = net.where(against, 0.0)
        hcd[f"{s}_with"] = net.where(with_, 0.0)
        hcd[f"{s}_perfect"] = (100 * (sg * hcd.hold).clip(lower=0) / hcd.n)
        hcd[f"{s}_need"] = 100 * sg * hcd.hold / hcd.n
    return w, c, hcd


def table(c, hcd, windows):
    h = hcd[hcd.w.isin(windows) & hcd.regime.notna()]
    cw = c[c.w.isin(windows)]
    took = (100 * cw.contribution).groupby(cw.group).sum()
    g = h.groupby("regime")
    out = {}
    for p in A.REGIMES:
        for s in A.SIDES:
            sub = g.get_group(p) if p in g.groups else h.iloc[:0]
            a, b = float(sub[f"{s}_against"].sum()), float(sub[f"{s}_with"].sum())
            sup = float(took.get(f"{p} {s}", 0.0))
            need = float(sub[f"{s}_need"].sum())
            out[f"{p} {s}"] = {"need": need, "against": a, "with": b, "bar_picking": max(a, b),
                               "perfect": float(sub[f"{s}_perfect"].sum()), "supply": sup,
                               "money_left_today": need - sup, "money_left_bar_picking": max(a, b) - sup}
    return out


def spearman(x, y):
    x, y = pd.Series(x, dtype=float), pd.Series(y, dtype=float)
    ok = x.notna() & y.notna(); x, y = x[ok].rank(), y[ok].rank()
    if len(x) < 3 or x.std() == 0:
        return {"n": int(len(x)), "rho": None, "luck": None}
    r = float(np.corrcoef(x, y)[0, 1])
    perm = np.array([np.corrcoef(rng.permutation(x.to_numpy()), y.to_numpy())[0, 1] for _ in range(2000)])
    return {"n": int(len(x)), "rho": round(r, 3), "luck": round(float((perm >= r).mean()), 4)}


res = {"rule": {"usual_move_days": USUAL, "threshold_usual_moves": K, "cost": "round_trip_cost_bps per picked bar"}}
for v in ("v13", "v9"):
    w, c, hcd = setup(v)
    ALL = sorted(int(x) for x in c.w.unique())
    T = pd.DataFrame(table(c, hcd, ALL)).T.round(2)
    T.index.name = "box"
    T.to_csv(OUT / f"boxes_{v}.csv")
    res[v] = {"first_box_today": T.money_left_today.idxmax(), "first_box_bar_picking": T.money_left_bar_picking.idxmax(),
              "order_today_vs_bar_picking": spearman(T.money_left_today, T.money_left_bar_picking),
              "picked_share": {s: round(float((hcd[f"{s}_against"] != 0).mean()), 3) for s in A.SIDES}}
    print(v, res[v], "\n", T.to_string(), flush=True)

# v9 (the last loop above): the judgement
w9, c9, hcd9 = w, c, hcd
L = pd.read_csv(STEPS / "runs" / "night_loop_aim" / "q2c_candidates.csv")
SC = ("money_left_today", "money_left_bar_picking")


def scores(windows):
    t = table(c9, hcd9, windows)
    return {s: {b: t[b][s] for b in t} for s in SC}


res["cut"] = {}
cut = scores([x for x in ALL if x <= 18])
for s in SC:
    L["s"] = L.main_box.map(cut[s])
    byb = L.groupby("main_box").agg(score=("s", "first"), n=("key", "size"), sharpe_h2=("gain_sharpe_h2", "mean"),
                                    yearly20_h2=("gain_yearly20_h2", "mean"))
    res["cut"][s] = {"scores_w1_18": {k: round(x, 2) for k, x in sorted(cut[s].items(), key=lambda z: -z[1])},
                     "first_box": max(cut[s], key=cut[s].get), "first_box_holding_candidates": byb.score.idxmax(),
                     "by_box": byb.round(4).reset_index().to_dict("records"),
                     "box_level": {g: spearman(byb.score, byb[g]) for g in ("sharpe_h2", "yearly20_h2")},
                     "candidate_level": {g: spearman(L.s, L[f"gain_{g}"]) for g in ("sharpe_h2", "yearly20_h2")}}
    print(s, res["cut"][s]["first_box"], res["cut"][s]["box_level"], res["cut"][s]["candidate_level"], flush=True)

# rolling cuts: each candidate added alone to v9 at the table's rule-5 weights (as a2_direction.py)
p9 = json.loads((PORT / "v9" / "portfolio.json").read_text())
crowd9 = {}
for b in p9["books"]:
    for x in b["boxes"]:
        crowd9[x] = crowd9.get(x, 0) + 1
cells = pd.read_csv(PORT / "v11" / "boxes.csv")
d9 = cb.portfolio(w9, rows, up.COMMON)[0]
wday = c9.groupby("day").w.first()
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
    now, nxt = scores([x for x in ALL if x <= t]), scores([x for x in ALL if t < x <= t + 4])
    for s in SC:
        L["s"] = L.main_box.map(now[s])
        byb = L.groupby("main_box").agg(score=("s", "first"), g=("g", "mean"))
        box, cand = spearman(byb.score, byb.g), spearman(L.s, L.g)
        prem = spearman(pd.Series(now[s]), pd.Series(nxt[s]).reindex(pd.Series(now[s]).index))
        roll.append({"cut": t, "reading": s, "first_box": max(now[s], key=now[s].get),
                     "first_held_box": byb.score.idxmax(), "its_mean_sharpe_gain_after": round(float(byb.g[byb.score.idxmax()]), 4),
                     "best_held_box_after": byb.g.idxmax(), "rho_box": box["rho"], "luck_box": box["luck"],
                     "rho_candidate": cand["rho"], "rho_premise_next4": prem["rho"]})
    print(t, [(r["reading"][-6:], r["rho_box"], r["rho_premise_next4"], r["first_held_box"]) for r in roll[-2:]], flush=True)
Rl = pd.DataFrame(roll)
Rl.to_csv(OUT / "rolling.csv", index=False)
res["rolling"] = {}
for s in SC:
    sub = Rl[Rl.reading == s]
    res["rolling"][s] = {"cuts": len(sub), "mean_rho_box": round(float(sub.rho_box.mean()), 3),
                         "cuts_rho_box_above_0": int((sub.rho_box > 0).sum()),
                         "mean_rho_candidate": round(float(sub.rho_candidate.mean()), 3),
                         "first_box_hits_best": int((sub.first_held_box == sub.best_held_box_after).sum()),
                         "mean_gain_of_first_held_box": round(float(sub.its_mean_sharpe_gain_after.mean()), 4),
                         "mean_rho_premise": round(float(sub.rho_premise_next4.mean()), 3),
                         "cuts_premise_above_0": int((sub.rho_premise_next4 > 0).sum()),
                         "first_held_boxes": sub.first_held_box.value_counts().to_dict()}
json.dump(res, open(OUT / "judgement.json", "w"), indent=1, default=str)
print(json.dumps(res["rolling"], indent=1))
