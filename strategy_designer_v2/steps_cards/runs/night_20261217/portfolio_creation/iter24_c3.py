"""Iteration 24: C3, the exact form of the migration. Rule 4 keeps the strategies already held that are still admitted
(if two of them became related, the largest unrelated subset of them), then adds the largest set of admitted
strategies unrelated to those kept and to each other (mis.py); rule 5. Walk-forward from today's set at the first step;
and on the four splits, with today's set on the estimation windows as the held set.

  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/iter24_c3.py

Why this cannot leak: at each step k every input is read on windows 1..k (the previous held set was read on 1..k-1),
the weights run on window k+1 only; on a split, every input on the estimation windows, judged on the others.
"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import binom
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame as F  # noqa: E402
import iter3_one_bet as I3, iter6_rules_both_ways as I6, iter7_pool as I7, iter12_min_degree as I12, mis as M  # noqa: E402
import combine as cb  # noqa: E402


def c3(held_before, WE):
    adm, boxes = I6.admitted(I6.WIDE, WE, ("paying", "confirmed"))
    D = I3.distance(adm, boxes, WE); R = D <= 1 - cb.RELATED + 1e-12; np.fill_diagonal(R, False); st = np.where(R, 1 - D, 0).sum(axis=1)
    inc = [i for i, x in enumerate(adm) if x in set(held_before)]
    keep = [inc[j] for j in M.largest_independent_set(R[np.ix_(inc, inc)], st[inc])[0]] if inc else []
    rest = [i for i in range(len(adm)) if i not in set(keep) and not R[i, keep].any()]
    add = [rest[j] for j in M.largest_independent_set(R[np.ix_(rest, rest)], st[rest])[0]] if rest else []
    held = [adm[i] for i in keep + add]
    return cb.rule5({x: boxes[x] for x in held})[0], len(keep), len(add)


def today(WE):
    admP, boxesP = I6.admitted(I6.PAY, WE, ("paying",)); return I12.build(admP, boxesP, WE)


if __name__ == "__main__":
    res = {"walk-forward": {}, "splits": {}}
    held, S, T, info, H = None, [], [], [], {}
    for k in range(8, 32):
        F.clear(); WE, WJ = frozenset(range(1, k + 1)), frozenset([k + 1])
        t = today(WE); T.append(I7.on(F.portfolio(t), WJ))
        w, nk, na = c3(list(t) if held is None else held, WE); held = list(w); H[k] = w
        S.append(I7.on(F.portfolio(w), WJ)); info.append((nk, na)); print(k, len(w), nk, na, flush=True)
    S, T = pd.concat(S).sort_index(), pd.concat(T).sort_index()
    kept = [len(set(H[k - 1]) & set(H[k])) / len(H[k - 1]) for k in range(9, 32)]
    res["walk-forward"]["churn"] = {"kept per step, mean / lowest": [round(float(np.mean(kept)), 3), round(float(min(kept)), 3)],
                                    "held mean": round(float(np.mean([len(H[k]) for k in H])), 1), "ever held": len({x for k in H for x in H[k]})}
    for p, Wp in {"9-32": frozenset(range(9, 33)), "9-18": frozenset(range(9, 19)), "19-32": frozenset(range(19, 33))}.items():
        d, t = I7.on(S, Wp), I7.on(T, Wp); won, nw = I7.windows_won(t, d, Wp)
        res["walk-forward"][p] = {"today": I7.at20(t), "C3": I7.at20(d), "won": f"{won} of {nw}", "luck": round(float(binom.sf(won - 1, nw, 0.5)), 3),
                                  "sharpe today / C3": [round(cb.sharpe(t), 3), round(cb.sharpe(d), 3)]}
    for sname, (WE, WJ) in I7.SPLITS.items():
        F.clear(); t = today(WE); w, nk, na = c3(list(t), WE)
        dt, dc = I7.on(F.portfolio(t), WJ), I7.on(F.portfolio(w), WJ); won, nw = I7.windows_won(dt, dc, WJ)
        res["splits"][sname] = {"today": I7.at20(dt), "C3": I7.at20(dc), "won": f"{won} of {nw}", "luck": round(float(binom.sf(won - 1, nw, 0.5)), 3),
                                "kept / added": [nk, na], "sharpe today / C3": [round(cb.sharpe(dt), 3), round(cb.sharpe(dc), 3)]}
    print(json.dumps(res, indent=1)); (Path(__file__).resolve().parent / "iter24_c3.json").write_text(json.dumps(res, indent=1))
