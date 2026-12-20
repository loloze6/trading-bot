"""Iteration 18: churn and span. Walk-forward held sets of today's rules (brief order) and C1: how many strategies
stay from one step to the next; C1 against today on later starts (windows 13-32, 17-32, 21-32 at one scale).

  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/iter18_churn.py

Why this cannot leak: at each step k every input is read on windows 1..k, the weights run on window k+1 only.
"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import binom
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame as F  # noqa: E402
import iter6_rules_both_ways as I6, iter7_pool as I7, iter12_min_degree as I12  # noqa: E402
import combine as cb  # noqa: E402


def step(k):
    F.clear(); WE, WJ = frozenset(range(1, k + 1)), frozenset([k + 1])
    admP, boxesP = I6.admitted(I6.PAY, WE, ("paying",)); T = I12.build(admP, boxesP, WE)
    adm, boxes = I6.admitted(I6.WIDE, WE, ("paying", "confirmed")); lo, _, _, _ = I12.degree_orders(adm, boxes, WE); C = I12.build(lo, boxes, WE)
    return k, {"T": T, "C1": C}, {"T": I7.on(F.portfolio(T), WJ), "C1": I7.on(F.portfolio(C), WJ)}


if __name__ == "__main__":
    H, S = {}, {}
    with ProcessPoolExecutor(3) as ex:
        for k, held, ser in ex.map(step, range(8, 32)):
            H[k] = held
            for n, s in ser.items():
                S.setdefault(n, []).append(s)
    S = {n: pd.concat(v).sort_index() for n, v in S.items()}; res = {"churn": {}, "span": {}}
    for n in ("T", "C1"):
        kept, wchange = [], []
        for k in range(9, 32):
            a, b = set(H[k - 1][n]), set(H[k][n]); kept.append(len(a & b) / len(a))
            wa, wb = H[k - 1][n], H[k][n]; wchange.append(0.5 * sum(abs(wa.get(x, 0) / sum(wa.values()) - wb.get(x, 0) / sum(wb.values())) for x in a | b))
        res["churn"][n] = {"share of held strategies kept from one step to the next, mean / min": [round(float(np.mean(kept)), 3), round(float(np.min(kept)), 3)],
                           "share of the money moved per step (half the sum of absolute weight changes), mean / max": [round(float(np.mean(wchange)), 3), round(float(np.max(wchange)), 3)],
                           "strategies ever held": len({x for k in H for x in H[k][n]})}
    for start in (9, 13, 17, 21, 25):
        Wp = frozenset(range(start, 33)); t, c = I7.on(S["T"], Wp), I7.on(S["C1"], Wp); won, nw = I7.windows_won(t, c, Wp)
        res["span"][f"{start}-32"] = {"today": I7.at20(t), "C1": I7.at20(c), "C1 windows won": f"{won} of {nw}", "luck": round(float(binom.sf(won - 1, nw, 0.5)), 3)}
    print(json.dumps(res, indent=1))
    (Path(__file__).resolve().parent / "iter18_churn.json").write_text(json.dumps(res, indent=1))
