"""Stage 1, second part: (a) how many same-bet pairs a plain correlation (all calendar days) would miss; a pair that
shows it; (b) the tie-break "the set whose strategies move together least" solved exactly, its time and its value
against session 1's tie-break, on the set built today (all windows, the register's kinds).

  /home/user/venv/bin/python runs/night_20261218/portfolio_rule/definitions_examples2.py
Why this cannot leak: descriptive, on finished records; it chooses nothing.
"""
import json, sys, time
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parents[1] / "night_20261217" / "portfolio_creation"))
import definitions_examples as D  # noqa: E402  (runs its own part once; cached)
import frame as F, mis as M  # noqa: E402
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix

adm, C, R, S = D.adm_w, D.C, D.R, D.S
X = pd.concat({k: F.portfolio({k: 1.0}) for k in adm}, axis=1).fillna(0.0)
P = X.corr().abs().to_numpy()
iu = np.triu_indices(len(adm), 1)
rel = R[iu]; plain = P[iu]
out = {"same-bet pairs": int(rel.sum()), "of them, plain correlation under 0.6": int((plain[rel] < 0.6).sum()),
       "pairs a plain correlation calls the same bet": int((plain >= 0.6).sum())}
i = int(np.argmax(np.where(rel, C[iu] - plain, -9)))
a, b = adm[iu[0][i]], adm[iu[1][i]]
out["the pair with the largest gap"] = D.pair(a, b)
# a pair sharing a box, measured, not the same bet
m = S[iu] & ~rel
j = int(np.argmin(np.abs(np.where(m, C[iu], 9) - 0.3)))
out["a pair sharing a box, not the same bet"] = D.pair(adm[iu[0][j]], adm[iu[1][j]])


def least_together(R, C, S):
    """Max size, then among the largest the least sum of correlations over the held pairs that share a box."""
    n = len(R); edges = [(x, y) for x in range(n) for y in range(x + 1, n) if R[x, y]]
    A = lil_matrix((len(edges), n))
    for r, (x, y) in enumerate(edges):
        A[r, x] = 1; A[r, y] = 1
    res = milp(-np.ones(n), constraints=[LinearConstraint(A.tocsr(), -np.inf, 1)], integrality=np.ones(n), bounds=Bounds(0, 1))
    size = int(round(-res.fun))
    pr = [(x, y) for x in range(n) for y in range(x + 1, n) if S[x, y] and not R[x, y]]
    nv = n + len(pr)
    c = np.r_[np.zeros(n), [C[x, y] for x, y in pr]]
    A2 = lil_matrix((len(edges) + len(pr) + 1, nv))
    for r, (x, y) in enumerate(edges):
        A2[r, x] = 1; A2[r, y] = 1
    for r, (x, y) in enumerate(pr):                       # y_xy >= x + y - 1
        A2[len(edges) + r, x] = 1; A2[len(edges) + r, y] = 1; A2[len(edges) + r, n + r] = -1
    A2[len(edges) + len(pr), :n] = 1
    lo = np.r_[-np.inf * np.ones(len(edges)), -np.inf * np.ones(len(pr)), size]
    hi = np.r_[np.ones(len(edges)), np.ones(len(pr)), size]
    res2 = milp(c, constraints=[LinearConstraint(A2.tocsr(), lo, hi)], integrality=np.r_[np.ones(n), np.zeros(len(pr))],
                bounds=Bounds(0, 1), options={"time_limit": 300})
    x = np.round(res2.x[:n]).astype(int)
    return [k for k in range(n) if x[k]], res2.status, len(pr)


t0 = time.time(); H, status, npairs = least_together(R, C, S)
out["least together: size, status (0 = optimal), seconds, pairs in the objective"] = [len(H), int(status), round(time.time() - t0, 1), npairs]
out["least together inside"] = D.pairs_inside([adm[k] for k in H], adm, C, S)
out["session 1's tie-break inside"] = D.out["largest set inside"]
out["shared with session 1's set"] = len(set(adm[k] for k in H) & set(D.H))
print(json.dumps(out, indent=1)); (HERE / "definitions_examples2.json").write_text(json.dumps(out, indent=1))
