"""Iteration 22: on C2's set (wider pool, largest independent set), rule 5 against EQ, IV, ERC, walk-forward.

  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/iter22_c2_weights.py

Why this cannot leak: at each step k every input (the set, the volatilities, the covariances) is read on windows 1..k,
the weights run on window k+1 only.
"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import binom
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame as F  # noqa: E402
import iter3_one_bet as I3, iter6_rules_both_ways as I6, iter7_pool as I7, iter8_four_splits as I8, mis as M  # noqa: E402
import combine as cb  # noqa: E402


def step(k):
    F.clear(); WE, WJ = frozenset(range(1, k + 1)), frozenset([k + 1])
    adm, boxes = I6.admitted(I6.WIDE, WE, ("paying", "confirmed"))
    D = I3.distance(adm, boxes, WE); R = D <= 1 - cb.RELATED + 1e-12; np.fill_diagonal(R, False); st = np.where(R, 1 - D, 0).sum(axis=1)
    held = [adm[i] for i in M.largest_independent_set(R, st)[0]]
    return k, {h: I7.on(F.portfolio(I8.weights(held, boxes, h, WE)), WJ) for h in ("R5", "EQ", "IV", "ERC")}


if __name__ == "__main__":
    S = {}
    with ProcessPoolExecutor(2) as ex:
        for k, out in ex.map(step, range(8, 32)):
            for h, s in out.items():
                S.setdefault(h, []).append(s)
    S = {h: pd.concat(v).sort_index() for h, v in S.items()}; res = {}
    for p, Wp in {"9-32": frozenset(range(9, 33)), "9-18": frozenset(range(9, 19)), "19-32": frozenset(range(19, 33))}.items():
        r = {}
        for h in S:
            d = I7.on(S[h], Wp); r[h] = {"at20": I7.at20(d), "sharpe": round(cb.sharpe(d), 3)}
            if h != "R5":
                won, n = I7.windows_won(I7.on(S["R5"], Wp), d, Wp); r[h]["won vs R5"] = f"{won} of {n}"
        res[p] = r
    print(json.dumps(res, indent=1)); (Path(__file__).resolve().parent / "iter22_c2_weights.json").write_text(json.dumps(res, indent=1))
