"""Measure: what explains a candidate's help to v9 on windows 19-32: its box, its kind of idea, its fit (correlation
with v9 on windows 1-18, with its own Sharpe there). Read only: q2c_candidates.csv (night_loop_aim) and each plan's
category record. Why this cannot leak: every explaining factor is read on windows 1-18 or from the config; the help is
read on 19-32; nothing here is read by a step or a rule. Writes candidates.csv, results.json."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import spearmanr
HERE = Path(__file__).resolve().parent; STEPS = HERE.parents[1]
sys.path.insert(0, str(STEPS / "common"))
import idea_category as IC  # noqa: E402
C = pd.read_csv(STEPS / "runs/night_loop_aim/q2c_candidates.csv")
cats = []
for k in C.key:
    run, pid = k.split("__", 1)
    f = STEPS / "03_test_plan" / run / "plans" / f"{pid}_config.json"
    if not f.exists():  # a rerun run (paying_rerun_run) has no plans of its own: the same plan id in the run it reran
        f = sorted((STEPS / "03_test_plan").glob(f"*/plans/{pid}_config.json"))[0]
    cats.append(IC.read_category(f))
K = pd.DataFrame(cats)
C["information"], C["source"], C["method"] = K.information.values, K.source_of_return.values, K.method.values
C["kind"] = C.information + " | " + C.source
y = C.gain_sharpe_h2.values; n = len(y)

def pooled(s):  # values with one candidate pooled as "other"
    vc = s.value_counts(); return s.where(s.map(vc) > 1, "other")
def design(cols):
    X = [np.ones(n)]
    for c in cols:
        if c in ("corr_h1", "sharpe_h1_y"): X.append(C[c].values)
        else: X.extend(pd.get_dummies(pooled(C[c]), drop_first=True).values.astype(float).T)
    return np.column_stack(X)
def r2(X, yy=y):
    b, *_ = np.linalg.lstsq(X, yy, rcond=None); res = yy - X @ b
    r = 1 - res @ res / ((yy - yy.mean()) @ (yy - yy.mean())); p = X.shape[1] - 1
    return r, 1 - (1 - r) * (n - 1) / (n - p - 1), p
FACT = {"box": ["main_box"], "kind (information + source)": ["kind"], "information": ["information"],
        "source of return": ["source"], "method": ["method"], "fit (correlation 1-18)": ["corr_h1"],
        "fit + own Sharpe 1-18": ["corr_h1", "sharpe_h1_y"]}
rng = np.random.default_rng(0); res = {"n": n, "alone": {}}
for name, cols in FACT.items():
    X = design(cols); r, ra, p = r2(X)
    idx = [rng.permutation(n) for _ in range(2000)]
    luck = np.mean([r2(X[i])[1] >= ra for i in idx])  # shuffle the factor's rows against the help
    res["alone"][name] = {"values": int(pooled(C[cols[0]]).nunique()) if cols[0] not in ("corr_h1",) else None,
                          "params": p, "R2": round(r, 3), "adjR2": round(ra, 3), "luck": round(float(luck), 4)}
full = ["main_box", "kind", "corr_h1", "sharpe_h1_y"]; rf, raf, pf = r2(design(full))
res["together"] = {"R2": round(rf, 3), "adjR2": round(raf, 3), "params": pf, "unique": {}}
for name, drop in {"box": ["main_box"], "kind": ["kind"], "fit + own Sharpe": ["corr_h1", "sharpe_h1_y"]}.items():
    r, ra, _ = r2(design([c for c in full if c not in drop]))
    X = design(full); res["together"]["unique"][name] = {"R2_lost": round(rf - r, 3), "adjR2_lost": round(raf - ra, 3)}
for name, sub in {"box + kind": ["main_box", "kind"], "fit + own Sharpe + box": ["corr_h1", "sharpe_h1_y", "main_box"],
                  "fit + own Sharpe + kind": ["corr_h1", "sharpe_h1_y", "kind"]}.items():
    r, ra, p = r2(design(sub)); res["together"][name] = {"R2": round(r, 3), "adjR2": round(ra, 3), "params": p}
yr = pd.Series(y).rank().values
res["on_ranks"] = {}
for name, cols in {"box": ["main_box"], "kind": ["kind"], "fit + own Sharpe": ["corr_h1", "sharpe_h1_y"], "together": ["main_box", "kind", "corr_h1", "sharpe_h1_y"]}.items():
    X = design(cols); r, ra, p = r2(X, yr)
    res["on_ranks"][name] = {"R2": round(r, 3), "adjR2": round(ra, 3), "luck": round(float(np.mean([r2(X[rng.permutation(n)], yr)[1] >= ra for _ in range(2000)])), 4)}
res["spearman"] = {c: round(float(spearmanr(C[c], y).correlation), 3) for c in ("corr_h1", "sharpe_h1_y", "margin_h1")}
res["spearman_luck"] = {c: round(float(np.mean([abs(spearmanr(rng.permutation(C[c].values), y).correlation) >= abs(res["spearman"][c]) for _ in range(2000)])), 4) for c in ("corr_h1", "sharpe_h1_y")}
# does the box or the kind carry fit? correlation 1-18 by box and by kind
res["corr_by_box"] = C.groupby("main_box").agg(n=("key", "size"), corr_h1=("corr_h1", "median"), gain=("gain_sharpe_h2", "mean")).round(3).reset_index().to_dict("records")
res["by_kind"] = C.assign(kind=pooled(C.kind)).groupby("kind").agg(n=("key", "size"), corr_h1=("corr_h1", "median"), gain=("gain_sharpe_h2", "mean"), pos=("gain_sharpe_h2", lambda g: int((g > 0).sum()))).round(3).reset_index().sort_values("n", ascending=False).to_dict("records")
q = pd.qcut(C.corr_h1, 4, labels=["lowest", "low", "high", "highest"])
res["by_corr_quarter"] = C.groupby(q, observed=True).agg(n=("key", "size"), corr_lo=("corr_h1", "min"), corr_hi=("corr_h1", "max"), gain=("gain_sharpe_h2", "mean"), pos=("gain_sharpe_h2", lambda g: int((g > 0).sum()))).round(3).reset_index().to_dict("records")
C[["key", "main_box", "information", "source", "method", "corr_h1", "sharpe_h1_y", "gain_sharpe_h2"]].to_csv(HERE / "candidates.csv", index=False)
json.dump(res, open(HERE / "results.json", "w"), indent=1, default=str); print(json.dumps(res, indent=1, default=str))
# the side alone (long or short), and the coefficients of fit + own Sharpe alone and with the box
C["side"] = C.main_box.str.split().str[-1]
X = design(["side"]); r, ra, p = r2(X)
res["side_alone"] = {"R2": round(r, 3), "adjR2": round(ra, 3), "luck": round(float(np.mean([r2(X[rng.permutation(n)])[1] >= ra for _ in range(2000)])), 4)}
for name, cols in {"fit + own Sharpe": ["corr_h1", "sharpe_h1_y"], "fit + own Sharpe + box": ["corr_h1", "sharpe_h1_y", "main_box"]}.items():
    b, *_ = np.linalg.lstsq(design(cols), y, rcond=None); res.setdefault("coef", {})[name] = {"corr_h1": round(b[1], 3), "sharpe_h1_y": round(b[2], 3)}
res["box_positives"] = C.groupby("main_box").gain_sharpe_h2.apply(lambda g: f"{int((g > 0).sum())} of {len(g)}").to_dict()
json.dump(res, open(HERE / "results.json", "w"), indent=1, default=str)
print(res["side_alone"], res["coef"], res["box_positives"])
