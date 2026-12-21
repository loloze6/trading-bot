"""Iteration 37: the admission's lookahead made solid. Walk-forward (k = 8..31), on two universes: U (the 197 books with
a research chart) and U8 (v8's era: v8's 122 candidates and A2's books, all made before v8, with a research chart).
Today's rules with the register's kinds and with step 6 at step k; C2 (rule 5, ERC) with step 6 at step k; and the
same without step 5's common-record filter. Daily series saved, read by period: 2018-21 (w9-18), 2022-25 (w19-30,
seen by the verdicts), 2026 (w31-32, seen by no verdict).

  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/iter37_lookahead_solid.py

Why this cannot leak: as iteration 29 for the honest variants (step 6 at step k on research records cut at the step's
date; everything else on common windows 1..k; weights run on window k+1); the register-kind variants carry the
whole-record verdict on purpose, as the reference.
"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame as F  # noqa: E402
import iter3_one_bet as I3, iter7_pool as I7, iter8_four_splits as I8, iter12_min_degree as I12, iter27_wf_step6 as I27, iter28_wf_step6_research as I28, mis as M  # noqa: E402
import combine as cb  # noqa: E402

HERE = Path(__file__).resolve().parent
U = list(I28.UNIVERSE)
P8 = json.loads((F.up.PORTFOLIOS / "v8" / "portfolio.json").read_text())
L8 = set(P8["candidates"]); A2 = set(F.pool(("confirmed",)))
U8 = [k for k in U if k in L8 or k in A2]
PAY_REG = {k for k in U if F.ROWS[k]["kind"] == "paying"}


def admitted(keys, WE, kinds, step5=True):
    boxes, losing = F.boxes_and_losing(keys, WE)
    adm = [k for k in keys if k in kinds and k in boxes and (not step5 or F.step5(k) == "confirmed") and k not in losing]
    return sorted(adm, key=lambda k: (F.ROWS[k].get("made_utc", ""), k)), boxes


def largest_set(adm, boxes, WE):
    D = I3.distance(adm, boxes, WE); R = D <= 1 - cb.RELATED + 1e-12; np.fill_diagonal(R, False); st = np.where(R, 1 - D, 0).sum(axis=1)
    return [adm[i] for i in M.largest_independent_set(R, st)[0]]


def step(k):
    F.clear(); WE, WJ = frozenset(range(1, k + 1)), frozenset([k + 1])
    dw = F.day_window(); cutoff = dw[dw <= k].index.max()
    s6 = {x: I28.step6_cut(x, cutoff) for x in U}
    pay_k = {x for x, (o, c) in s6.items() if o and c}; wide_k = {x for x, (o, c) in s6.items() if o}
    out = {}
    for uname, uni, pay_reg in (("U", U, PAY_REG), ("U8", U8, PAY_REG & L8)):
        a, b = admitted(uni, WE, pay_reg); out[(uname, "today, register kinds")] = cb.rule5({x: b[x] for x in I8.chosen_of(a, b, WE)})[0]
        a, b = admitted(uni, WE, pay_k); out[(uname, "today, honest")] = cb.rule5({x: b[x] for x in I8.chosen_of(a, b, WE)})[0]
        a, b = admitted(uni, WE, wide_k); h = largest_set(a, b, WE)
        out[(uname, "C2, honest")] = I8.weights(h, b, "R5", WE); out[(uname, "C2+ERC, honest")] = I8.weights(h, b, "ERC", WE)
        if uname == "U":
            a, b = admitted(uni, WE, pay_k, step5=False); out[(uname, "today, honest, no step 5 filter")] = cb.rule5({x: b[x] for x in I8.chosen_of(a, b, WE)})[0]
            a, b = admitted(uni, WE, wide_k, step5=False); out[(uname, "C2, honest, no step 5 filter")] = I8.weights(largest_set(a, b, WE), b, "R5", WE)
    return k, {key: I7.on(F.portfolio(w), WJ) for key, w in out.items()}, {str(key): len(w) for key, w in out.items()}


if __name__ == "__main__":
    print("U", len(U), "U8", len(U8), flush=True)
    S, N = {}, {}
    with ProcessPoolExecutor(3) as ex:
        for k, ser, n in ex.map(step, range(8, 32)):
            print(k, n, flush=True)
            for key, s in ser.items():
                S.setdefault(key, []).append(s)
            for key, v in n.items():
                N.setdefault(key, []).append(v)
    S = {key: pd.concat(v).sort_index() for key, v in S.items()}
    pd.DataFrame({" | ".join(key): s for key, s in S.items()}).to_csv(HERE / "iter37_daily.csv.gz")
    parts = {"9-32 (2018-26)": range(9, 33), "9-18 (2018-21)": range(9, 19), "19-30 (2022-25, seen by the verdicts)": range(19, 31),
             "31-32 (2026, seen by no verdict)": range(31, 33)}
    res = {"sizes": {"U": len(U), "U8": len(U8)}, "held mean": {key: round(float(np.mean(v)), 1) for key, v in N.items()}}
    for p, Wr in parts.items():
        Wp = frozenset(Wr); res[p] = {" | ".join(key): {"at20": I7.at20(I7.on(s, Wp)), "sharpe": round(cb.sharpe(I7.on(s, Wp)), 3),
                                                       "yearly unscaled": round(float((1 + I7.on(s, Wp)).prod() ** (365 / len(I7.on(s, Wp))) - 1), 4)} for key, s in S.items()}
    print(json.dumps(res, indent=1)); (HERE / "iter37_lookahead_solid.json").write_text(json.dumps(res, indent=1))
