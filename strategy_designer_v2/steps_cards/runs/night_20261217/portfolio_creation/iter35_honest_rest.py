"""Iteration 35: honest frame (step 6 at step k on research records cut at the step's date), walk-forward: today's
rules, C2, C3 (incumbency from today's set, exact), no rule 4 (paying_k, rule 5 on all), C2 without the box exclusion.

  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/iter35_honest_rest.py

Why this cannot leak: as iteration 29; C3's previous held set was itself read on windows 1..k-1.
"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import binom
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame as F  # noqa: E402
import iter3_one_bet as I3, iter6_rules_both_ways as I6, iter7_pool as I7, iter12_min_degree as I12, iter27_wf_step6 as I27, iter28_wf_step6_research as I28, mis as M  # noqa: E402
import combine as cb  # noqa: E402


def graph(adm, boxes, WE):
    D = I3.distance(adm, boxes, WE); R = D <= 1 - cb.RELATED + 1e-12; np.fill_diagonal(R, False); return R, np.where(R, 1 - D, 0).sum(axis=1)


def admitted_nb(keys, WE, kinds):
    boxes, _ = F.boxes_and_losing(keys, WE)
    adm = [k for k in keys if k in kinds and k in boxes and F.step5(k) == "confirmed"]
    return sorted(adm, key=lambda k: (F.ROWS[k].get("made_utc", ""), k)), boxes


if __name__ == "__main__":
    S, held_c3, N = {}, None, {}
    for k in range(8, 32):
        F.clear(); WE, WJ = frozenset(range(1, k + 1)), frozenset([k + 1])
        dw = F.day_window(); cutoff = dw[dw <= k].index.max()
        s6 = {x: I28.step6_cut(x, cutoff) for x in I28.UNIVERSE}
        pay = {x for x, (o, c) in s6.items() if o and c}; wide = {x for x, (o, c) in s6.items() if o}
        admA, boxesA = I27.admitted(I28.UNIVERSE, WE, pay); tA = I12.build(admA, boxesA, WE)
        admB, boxesB = I27.admitted(I28.UNIVERSE, WE, wide); R, st = graph(admB, boxesB, WE)
        W = {"today": tA, "C2": cb.rule5({x: boxesB[x] for x in [admB[i] for i in M.largest_independent_set(R, st)[0]]})[0],
             "no rule 4": cb.rule5({x: boxesA[x] for x in admA})[0]}
        prev = list(tA) if held_c3 is None else held_c3
        inc = [i for i, x in enumerate(admB) if x in set(prev)]
        keep = [inc[j] for j in M.largest_independent_set(R[np.ix_(inc, inc)], st[inc])[0]] if inc else []
        rest = [i for i in range(len(admB)) if i not in set(keep) and not R[i, keep].any()]
        add = [rest[j] for j in M.largest_independent_set(R[np.ix_(rest, rest)], st[rest])[0]] if rest else []
        held_c3 = [admB[i] for i in keep + add]; W["C3"] = cb.rule5({x: boxesB[x] for x in held_c3})[0]
        admN, boxesN = admitted_nb(I28.UNIVERSE, WE, wide); Rn, stn = graph(admN, boxesN, WE)
        W["C2 without box exclusion"] = cb.rule5({x: boxesN[x] for x in [admN[i] for i in M.largest_independent_set(Rn, stn)[0]]})[0]
        for n, w in W.items():
            S.setdefault(n, []).append(I7.on(F.portfolio(w), WJ)); N.setdefault(n, []).append(len(w))
        print(k, {n: len(w) for n, w in W.items()}, flush=True)
    S = {n: pd.concat(v).sort_index() for n, v in S.items()}; res = {"held mean": {n: round(float(np.mean(v)), 1) for n, v in N.items()}}
    for p, Wp in {"9-32": frozenset(range(9, 33)), "9-18": frozenset(range(9, 19)), "19-32": frozenset(range(19, 33))}.items():
        r = {}
        for n, s in S.items():
            d = I7.on(s, Wp); r[n] = {"at20": I7.at20(d), "sharpe": round(cb.sharpe(d), 3)}
            if n != "today":
                won, nw = I7.windows_won(I7.on(S["today"], Wp), d, Wp); r[n].update({"won vs today": f"{won} of {nw}", "luck": round(float(binom.sf(won - 1, nw, 0.5)), 3)})
        res[p] = r
    print(json.dumps(res, indent=1)); (Path(__file__).resolve().parent / "iter35_honest_rest.json").write_text(json.dumps(res, indent=1))
