"""Measure: does a candidate of another kind of idea help v9 more? (runs/MEASURE_IDEA_KIND_HELP_RUN.md). Read only.
Same 114 candidates, same 17 rolling cuts 12..28 and same construction as measure_box_then_fit/measure.py (each
candidate added alone to v9 at its rule-5 weight). Per candidate and cut: help after the cut (windows t+1..32) and its
correlation with v9 on windows 1..t. Kind = information + source of return, read from its config by
common/idea_category.py (as measure_help_box_kind_fit). Groups compared: not "price, trend" (37) against "price, trend"
(77); information other than price alone (10) against price alone (104); and the candidate's kind's share among v9's
own strategies (rare against common kind).
Luck: shuffle the label across the 114 candidates 2,000 times (the same shuffle for every cut).
Why this cannot leak: the correlation at cut t reads only windows 1..t; the help reads only windows after t; kinds are
read from configs; finished records read after the fact; nothing written here is read by a step, a rule or a run.
Writes per_candidate_cut.csv, results.json."""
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
import idea_category as IC  # noqa: E402

rng = np.random.default_rng(20261204)
rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
PORT = up.PORTFOLIOS
C = pd.read_csv(RUNS / "measure_help_box_kind_fit" / "candidates.csv")
C["kind"] = C.information + ", " + C.source
p9 = json.loads((PORT / "v9" / "portfolio.json").read_text())
w9 = {b["key"]: b["weight"] for b in p9["books"]}


def category(k):
    run, pid = k.split("__", 1)
    f = STEPS / "03_test_plan" / run / "plans" / f"{pid}_config.json"
    if not f.exists():  # a rerun run has no plans of its own: the same plan id in the run it reran
        f = sorted((STEPS / "03_test_plan").glob(f"*/plans/{pid}_config.json"))[0]
    c = IC.read_category(f)
    return f"{c['information']}, {c['source_of_return']}"


V9 = pd.Series({k: category(k) for k in w9})
share9 = V9.value_counts(normalize=True)
C["kind_share_in_v9"] = C.kind.map(share9).fillna(0.0)

# construction of measure_box_then_fit/measure.py, unchanged
c9 = A.contributions(w9, rows)
wday = c9.groupby("day").w.first()
d9 = cb.portfolio(w9, rows, up.COMMON)[0]
crowd9 = {}
for b in p9["books"]:
    for x in b["boxes"]:
        crowd9[x] = crowd9.get(x, 0) + 1
cells = pd.read_csv(PORT / "v11" / "boxes.csv")
R9, OWN = {}, {}
for k in C.key:
    mine = cells[(cells.key == k) & (cells.in_boxes == True)]  # noqa: E712
    bxs = [f"{p} {s}" for p, s in zip(mine.regime, mine.box_side)]
    crowd = dict(crowd9)
    for b in bxs:
        crowd[b] = crowd.get(b, 0) + 1
    wts = {bk["key"]: 1 / max(crowd[x] for x in bk["boxes"]) for bk in p9["books"]}
    wts[k] = 1 / max(crowd[x] for x in bxs)
    R9[k] = cb.portfolio(wts, rows, up.COMMON)[0]
    from common_read import cr  # noqa: E402
    OWN[k] = cr(k).ret.groupby(level="day").mean().dropna()
sr = lambda x: float(x.mean() / x.std() * np.sqrt(365))
win = lambda s: wday.reindex(s.index)


def corr(k, t):
    end = d9[win(d9) > t].index.min()
    j = pd.concat([OWN[k][OWN[k].index < end], d9[d9.index < end]], axis=1, join="inner").dropna()
    return j.corr().iloc[0, 1] if len(j) > 30 else np.nan


per = []
for t in range(12, 29):
    base = sr(d9[win(d9) > t])
    for k in C.key:
        per.append({"cut": t, "key": k, "after": sr(R9[k][win(R9[k]) > t]) - base, "corr": corr(k, t)})
    print(t, flush=True)
P = pd.DataFrame(per).merge(C[["key", "main_box", "kind", "information", "kind_share_in_v9"]], on="key")
P.to_csv(OUT / "per_candidate_cut.csv", index=False)
H = P.pivot(index="key", columns="cut", values="after").loc[C.key].to_numpy()  # 114 x 17
Q = P.pivot(index="key", columns="cut", values="corr").loc[C.key].to_numpy()
# help relative to the candidate's own box at that cut (the box's mean removed): kind beside box
Hb = H - pd.DataFrame(H).groupby(C.main_box.values).transform("mean").to_numpy()


def stats(mask):
    g, r = H[mask], H[~mask]
    return {"n": int(mask.sum()), "mean_help": round(float(g.mean()), 4), "rest_mean_help": round(float(r.mean()), 4),
            "share_helping": round(float((g > 0).mean()), 3), "rest_share_helping": round(float((r > 0).mean()), 3),
            "corr_with_v9": round(float(np.nanmedian(Q[mask])), 3), "rest_corr_with_v9": round(float(np.nanmedian(Q[~mask])), 3),
            "cuts_group_above_rest": int((g.mean(0) > r.mean(0)).sum()),
            "within_box_diff": round(float(Hb[mask].mean() - Hb[~mask].mean()), 4)}


def luck(mask, M=H):
    obs = M[mask].mean() - M[~mask].mean()
    sh = np.array([(lambda m: M[m].mean() - M[~m].mean())(rng.permutation(mask)) for _ in range(2000)])
    return {"diff": round(float(obs), 4), "luck_one_sided": round(float((sh >= obs - 1e-12).mean()), 4),
            "shuffle_sd": round(float(sh.std()), 4),
            "smallest_detectable_diff": round(float(2.8 * sh.std()), 4)}  # 80 % power, 5 % two-sided


res = {"v9_kinds": V9.value_counts().to_dict(), "groups": {}}
for name, mask in {"not price-trend (vs price-trend)": (C.kind != "price, trend").to_numpy(),
                   "more than price (vs price alone)": (C.information != "price").to_numpy(),
                   "kind absent from v9 (vs present)": (C.kind_share_in_v9 == 0).to_numpy(),
                   "kind rare in v9: share under 20 % (vs 20 % or more)": (C.kind_share_in_v9 < 0.2).to_numpy()}.items():
    res["groups"][name] = {**stats(mask), "luck": luck(mask), "luck_within_box": luck(mask, Hb)}
# distance in kind as a number: rank correlation of the kind's share in v9 with the mean help over the cuts
from scipy.stats import spearmanr  # noqa: E402
rho = spearmanr(C.kind_share_in_v9, H.mean(1))[0]
shr = np.array([spearmanr(rng.permutation(C.kind_share_in_v9.to_numpy()), H.mean(1))[0] for _ in range(2000)])
res["rho_kind_share_vs_help"] = {"rho": round(float(rho), 3), "luck_two_sided": round(float((np.abs(shr) >= abs(rho) - 1e-12).mean()), 4)}
res["by_kind"] = (pd.DataFrame({"kind": C.kind, "share_in_v9": C.kind_share_in_v9, "help": H.mean(1), "pos": (H > 0).mean(1)})
                  .groupby("kind").agg(n=("help", "size"), share_in_v9=("share_in_v9", "first"), mean_help=("help", "mean"),
                                       share_helping=("pos", "mean")).round(3).sort_values("n", ascending=False).reset_index().to_dict("records"))
json.dump(res, open(OUT / "results.json", "w"), indent=1, default=str)
print(json.dumps(res, indent=1))
