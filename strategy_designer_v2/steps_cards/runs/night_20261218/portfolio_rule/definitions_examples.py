"""Stage 1 of the portfolio-rule night: the real examples of the definitions card (common/distinct_bets.md).

  /home/user/venv/bin/python runs/night_20261218/portfolio_rule/definitions_examples.py

Reads the common records (25 portfolio coins, all 32 windows) through session 1's frame (cached per coin-day).
Why this cannot leak: descriptive, on finished records; it chooses nothing.
"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "night_20261217" / "portfolio_creation"))
import frame as F, mis as M  # noqa: E402
import combine as cb  # noqa: E402
sys.path.insert(0, str(HERE.parents[1] / "night_20261217" / "portfolio_creation"))
import iter4_weights as I4  # noqa: E402

W = F.W_ALL
out = {}
# 1. a pair: the paying and an earlier confirmed version of the weekend idea 026-04
a = "retest_weekend_run__026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d1_heavy-weekend-extends-week_1h"
b = "retest_weekend_run__026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins_1h"
keys = F.pool(("paying", "confirmed"))
boxes, losing = F.boxes_and_losing(keys, W)


def pair(a, b):
    sh = set(boxes.get(a, [])) & set(boxes.get(b, []))
    n, c = F.corr_days(a, b, {p for p, _ in sh}, W) if sh else (0, float("nan"))
    j = pd.concat([F.portfolio({a: 1.0}), F.portfolio({b: 1.0})], axis=1).fillna(0.0)
    jj = pd.concat([F.portfolio({a: 1.0}), F.portfolio({b: 1.0})], axis=1, join="inner").dropna()
    return {"a": a, "b": b, "boxes a": [" ".join(x) for x in boxes.get(a, [])], "boxes b": [" ".join(x) for x in boxes.get(b, [])],
            "shared": [" ".join(x) for x in sh], "days of the shared boxes in common": n, "correlation in size there": None if c != c else round(float(c), 3),
            "plain correlation, all calendar days (flat = 0)": round(float(abs(j.corr().iloc[0, 1])), 3),
            "plain correlation, days both have a return": round(float(abs(jj.corr().iloc[0, 1])), 3), "days both": len(jj)}


out["pair 026-04"] = pair(a, b)
# 2. today's set (v24) and C2's set built today (all windows, the register's kinds)
v24 = [x["key"] for x in json.loads((F.up.PORTFOLIOS / "v24" / "portfolio.json").read_text())["books"]]


def admitted(kinds):
    adm = [k for k in keys if F.ROWS[k]["kind"] in kinds and k in boxes and F.step5(k) == "confirmed" and k not in losing]
    return sorted(adm, key=lambda k: (F.ROWS[k].get("made_utc", ""), k))


def graph(adm):
    n = len(adm); C = np.zeros((n, n)); R = np.zeros((n, n), bool); S = np.zeros((n, n), bool)
    for i in range(n):
        for j in range(i + 1, n):
            sh = set(boxes[adm[i]]) & set(boxes[adm[j]])
            if sh:
                m, c = F.corr_days(adm[i], adm[j], {p for p, _ in sh}, W)
                if m >= cb.MIN_DAYS and c == c:
                    C[i, j] = C[j, i] = c; S[i, j] = S[j, i] = True
                    R[i, j] = R[j, i] = c >= cb.RELATED
    return C, R, S


def pairs_inside(keys_held, adm, C, S):
    idx = [adm.index(k) for k in keys_held]
    vals = [C[i, j] for x, i in enumerate(idx) for j in idx[x + 1:] if S[i, j]]
    return {"pairs": len(idx) * (len(idx) - 1) // 2, "pairs compared (a shared box, 365 days)": len(vals),
            "largest correlation among them": round(max(vals), 3) if vals else None, "mean": round(float(np.mean(vals)), 3) if vals else None,
            "sum": round(float(np.sum(vals)), 3)}


adm_w = admitted(("paying", "confirmed")); C, R, S = graph(adm_w)
out["admitted, paying + Calmar-only (register kinds, all windows)"] = len(adm_w)
out["relations (pairs that are the same bet)"] = int(R.sum() // 2)
out["v24 inside"] = pairs_inside([k for k in v24 if k in adm_w], adm_w, C, S)
out["v24 in admitted"] = sum(k in adm_w for k in v24)
st = np.where(R, C, 0).sum(axis=1)
held, opt = M.largest_independent_set(R, st)
H = [adm_w[i] for i in held]
out["largest set size (session 1's tie-break)"] = len(H); out["optimal"] = opt
out["largest set inside"] = pairs_inside(H, adm_w, C, S)
# 3. a share of the portfolio's risk: ERC against rule 5 on the largest set
X = pd.concat({k: F.portfolio({k: 1.0}) for k in H}, axis=1).fillna(0.0)
Sig = X.cov().to_numpy()
w5 = cb.rule5({k: boxes[k] for k in H})[0]; w5 = np.array([w5[k] for k in H]); w5 = w5 / w5.sum()
we = I4.erc(Sig)


def shares(w):
    m = w * (Sig @ w); return m / m.sum()


s5, se = shares(w5), shares(we)
o = np.argsort(-s5)
out["risk shares"] = {"rule 5: largest / smallest share": [round(float(s5.max()), 3), round(float(s5.min()), 3)],
                      "rule 5: top 3": [(F.short(H[i]), round(float(w5[i]), 3), round(float(s5[i]), 3)) for i in o[:3]],
                      "ERC: largest / smallest share": [round(float(se.max()), 4), round(float(se.min()), 4)],
                      "ERC: largest weights": [(F.short(H[i]), round(float(we[i]), 3), round(float(se[i]), 3)) for i in np.argsort(-we)[:3]],
                      "ERC: smallest weight": [(F.short(H[i]), round(float(we[i]), 3)) for i in np.argsort(we)[:1]]}
print(json.dumps(out, indent=1)); (HERE / "definitions_examples.json").write_text(json.dumps(out, indent=1))
