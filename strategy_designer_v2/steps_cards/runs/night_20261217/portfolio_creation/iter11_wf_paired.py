"""Iteration 11: walk-forward paired over 21 paths (brief order + 20 random orders at every step): rule 5 against EQ,
IV, ERC on the same books; K-split; the medoid's days in a position against its bet's.

  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/iter11_wf_paired.py

Why this cannot leak: at each step k every input is read on windows 1..k and the weights run on window k+1 only; the
kind and step 5's answer on the common record are whole-record verdicts, alike for all.
"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame as F  # noqa: E402
import iter3_one_bet as I3  # noqa: E402
import iter6_rules_both_ways as I6  # noqa: E402
import iter7_pool as I7  # noqa: E402
import iter8_four_splits as I8  # noqa: E402
import combine as cb  # noqa: E402

N = 21
HOW = ("R5", "EQ", "IV", "ERC")


def days_in_position(k, WE):
    b = F.frame(k); b = b[b.w.isin(WE) & b.ret.notna()]
    return float((b.prev_position.abs() > 1e-9).mean())


def step(k):
    WE, WJ = frozenset(range(1, k + 1)), frozenset([k + 1])
    adm, boxes = I6.admitted(I6.PAY, WE, ("paying",))
    rng = np.random.default_rng(1000 + k)
    orders = [list(adm)] + [list(rng.permutation(adm)) for _ in range(N - 1)]
    out = {}
    for i, o in enumerate(orders):
        c = I8.chosen_of(o, boxes, WE)
        for h in HOW:
            out[(i, h)] = I7.on(F.portfolio(I8.weights(c, boxes, h, WE)), WJ)
    D = I3.distance(adm, boxes, WE); G = I3.clusters(adm, D, "complete"); idx = {x: i for i, x in enumerate(adm)}
    out[("K-split", "R5")] = I7.on(F.portfolio(I3.fill(G, boxes, "split")), WJ)
    med = []
    for g in G:
        if len(g) >= 3:
            m = max(g, key=lambda x: (np.mean([1 - D[idx[x], idx[o]] for o in g if o != x]), x))
            e = {x: days_in_position(x, WE) for x in g}
            med.append({"size": len(g), "medoid": e[m], "bet median": float(np.median(list(e.values()))),
                        "medoid rank (1 = most exposed)": int(sorted(e.values(), reverse=True).index(e[m]) + 1)})
    return k, out, med


if __name__ == "__main__":
    ks = list(range(8, 32)); S, MED = {}, {}
    with ProcessPoolExecutor(4) as ex:
        for k, out, med in ex.map(step, ks):
            MED[k] = med; print(k, "done", flush=True)
            for key, s in out.items():
                S.setdefault(key, []).append(s)
    S = {key: pd.concat(v).sort_index() for key, v in S.items()}
    parts = {"9-32": frozenset(range(9, 33)), "9-18": frozenset(range(9, 19)), "19-32": frozenset(range(19, 33))}
    res = {}
    for p, Wp in parts.items():
        rows = []
        for i in range(N):
            r = {h: I7.at20(I7.on(S[(i, h)], Wp)) for h in HOW}
            r.update({h + " sharpe": cb.sharpe(I7.on(S[(i, h)], Wp)) for h in HOW})
            for h in HOW[1:]:
                r[h + " won"], r["n"] = I7.windows_won(I7.on(S[(i, "R5")], Wp), I7.on(S[(i, h)], Wp), Wp)
            rows.append(r)
        R = pd.DataFrame(rows)
        s = {"R5 brief": R.R5[0], "R5 paths 10/50/90": [round(float(np.percentile(R.R5, q)), 4) for q in (10, 50, 90)]}
        for h in HOW[1:]:
            s[h] = {"paths above R5": f"{int((R[h] > R.R5).sum())} of {N}", "mean difference": round(float((R[h] - R.R5).mean()), 4),
                    "Sharpe above": int((R[h + ' sharpe'] > R['R5 sharpe']).sum()), "windows won pooled": f"{int(R[h + ' won'].sum())} of {int(R.n.sum())}"}
        ks_ = I7.at20(I7.on(S[("K-split", "R5")], Wp))
        s["K-split"] = {"at20": ks_, "percentile among R5 paths": round(float((R.R5 < ks_).mean()), 2)}
        res[p] = s; print(p, json.dumps(s, default=str), flush=True)
    allm = pd.DataFrame([m for v in MED.values() for m in v])
    res["medoid exposure"] = {"bets of 3 or more, over the 24 steps": len(allm), "medoid above its bet's median days in a position": int((allm.medoid > allm["bet median"]).sum()),
                              "medoid is the most exposed member": int((allm["medoid rank (1 = most exposed)"] == 1).sum()),
                              "mean medoid / mean bet median": [round(float(allm.medoid.mean()), 3), round(float(allm["bet median"].mean()), 3)]}
    print(res["medoid exposure"])
    (Path(__file__).resolve().parent / "iter11_wf_paired.json").write_text(json.dumps(res, indent=1, default=str))
