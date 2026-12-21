"""Iteration 10: walk-forward. For k = 8..31, every rule input read on windows 1..k, window k+1 run; out-of-sample
series = windows 9..32 joined.

  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/iter10_walk_forward.py

Why this cannot leak: at each step the books, boxes, box t, correlations, bets and covariances are read on windows
1..k only and the weights run on window k+1 only; the kind and step 5's answer on the common record are whole-record
verdicts, alike for all rules (the one input not split, as in every test since 2026-12-04).
"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame as F  # noqa: E402
import iter3_one_bet as I3  # noqa: E402
import iter4_weights as I4  # noqa: E402
import iter6_rules_both_ways as I6  # noqa: E402
import iter7_pool as I7  # noqa: E402
import iter8_four_splits as I8  # noqa: E402
import combine as cb  # noqa: E402

N_RANDOM = 20


def step(k):
    WE, WJ = frozenset(range(1, k + 1)), frozenset([k + 1])
    adm, boxes = I6.admitted(I6.PAY, WE, ("paying",))
    T = I8.chosen_of(adm, boxes, WE)
    W = {"T": cb.rule5({x: boxes[x] for x in T})[0]}
    for h in ("EQ", "IV", "ERC"):
        W[h] = I8.weights(T, boxes, h, WE)
    W["N4"] = cb.rule5({x: boxes[x] for x in adm})[0]
    D = I3.distance(adm, boxes, WE); G = I3.clusters(adm, D, "complete"); idx = {x: i for i, x in enumerate(adm)}
    W["K-medoid"] = I3.fill(G, boxes, "medoid", D, idx)
    rng = np.random.default_rng(1000 + k)
    for i in range(N_RANDOM):
        c = I8.chosen_of(list(rng.permutation(adm)), boxes, WE); W[f"R{i}"] = cb.rule5({x: boxes[x] for x in c})[0]
    out = {n: I7.on(F.portfolio(w), WJ) for n, w in W.items()}
    info = {"k": k, "admitted": len(adm), "T books": len(T), "bets": len(G)}
    return k, out, info


if __name__ == "__main__":
    ks = list(range(8, 32))
    series, infos = {}, []
    with ProcessPoolExecutor(4) as ex:
        for k, out, info in ex.map(step, ks):
            infos.append(info); print(info, flush=True)
            for n, s in out.items():
                series.setdefault(n, []).append(s)
    S = {n: pd.concat(v).sort_index() for n, v in series.items()}
    res = {"steps": infos}
    parts = {"9-32": frozenset(range(9, 33)), "9-18": frozenset(range(9, 19)), "19-32": frozenset(range(19, 33))}
    for n in ["T", "EQ", "IV", "ERC", "N4", "K-medoid"] + [f"R{i}" for i in range(N_RANDOM)]:
        r = {}
        for p, Wp in parts.items():
            d = I7.on(S[n], Wp); r[p] = {"at20": I7.at20(d), "sharpe": round(cb.sharpe(d), 3)}
            if n != "T":
                r[p]["won vs T"] = "%d of %d" % I7.windows_won(I7.on(S["T"], Wp), d, Wp)
        res[n] = r
    for p in parts:
        R = np.array([res[f"R{i}"][p]["at20"] for i in range(N_RANDOM)])
        res[f"random orders {p}"] = {"10/50/90": [round(float(np.percentile(R, q)), 4) for q in (10, 50, 90)]}
        for n in ("T", "N4", "K-medoid"):
            res[n][p]["percentile among random"] = round(float((R < res[n][p]["at20"]).mean()), 2)
    pd.DataFrame(S).to_csv(Path(__file__).resolve().parent.parent.parent.parent.parent / "dummy.csv") if False else None
    (Path(__file__).resolve().parent / "iter10_walk_forward.json").write_text(json.dumps(res, indent=1, default=str))
    for n in ["T", "EQ", "IV", "ERC", "N4", "K-medoid"]:
        print(n, json.dumps(res[n]))
    for p in parts:
        print("random", p, res[f"random orders {p}"])
