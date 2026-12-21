"""Iteration 6: today's rules (pays alone, one per related set, the box exclusion) and the order-free bets, each in both
directions (inputs on 1-18 judged on 19-32; inputs on 19-32 judged on 1-18), over 101 orders of rule 4.

  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/iter6_rules_both_ways.py

Why this cannot leak: in each direction every rule input (boxes, box t, correlations, the clustering) is read on one
half only and the portfolio judged on the other; the kind and step 5's answer on the common record are whole-record
verdicts, alike for all.
"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame as F  # noqa: E402
import iter3_one_bet as I3  # noqa: E402
import combine as cb, boxes as bx  # noqa: E402

PAY, WIDE = F.pool(("paying",)), F.pool(("paying", "confirmed"))
N_ORDERS = 100


def admitted(keys, W, kinds, box_exclusion=True):
    boxes, losing = F.boxes_and_losing(keys, W)
    adm = [k for k in keys if F.ROWS[k].get("kind") in kinds and k in boxes and F.step5(k) == "confirmed"
           and (not box_exclusion or k not in losing)]
    return sorted(adm, key=lambda k: (F.ROWS[k].get("made_utc", ""), k)), boxes


def greedy(order, boxes, W):
    chosen = []
    for k in order:
        if not any((sh := set(boxes[o]) & set(boxes[k])) and F.related(o, k, {p for p, _ in sh}, W) for o in chosen):
            chosen.append(k)
    w, _ = cb.rule5({k: boxes[k] for k in chosen}); return w


def k_split_own(G, boxes):
    """Each member keeps its own boxes; a box's crowd = the bets with a member placed in it; a member's weight =
    1 / its most crowded box's crowd, split among its bet's members."""
    crowd = {}
    for i, g in enumerate(G):
        for b in {b for k in g for b in boxes[k]}:
            crowd[b] = crowd.get(b, 0) + 1
    return {k: 1 / max(crowd[b] for b in boxes[k]) / len(g) for g in G for k in g}


def at20(d, judged):
    a = F.up.at_fall(F.part(d, judged)); return a["yearly"] if a else None


if __name__ == "__main__":
    out = {}
    for est, judged, W in (("first", "second", F.W_FIRST), ("second", "first", F.W_SECOND)):
        res = {}
        for name, keys, kinds, excl in (("T today", PAY, ("paying",), True), ("W wider pool", WIDE, ("paying", "confirmed"), True),
                                        ("NB no box exclusion", PAY, ("paying",), False)):
            adm, boxes = admitted(keys, W, kinds, excl)
            rng = np.random.default_rng(20261217)
            orders = [adm] + [list(rng.permutation(adm)) for _ in range(N_ORDERS)]
            ports = [F.portfolio(greedy(o, boxes, W)) for o in orders]
            res[name] = {"admitted": len(adm), "ports": ports, "at20": [at20(p, judged) for p in ports]}
            print(est, "->", judged, name, len(adm), "admitted; brief", res[name]["at20"][0], "mean", round(float(np.mean(res[name]["at20"])), 4), flush=True)
            if name == "T today":
                N4 = F.portfolio(cb.rule5({k: boxes[k] for k in adm})[0])
                D = I3.distance(adm, boxes, W); G = I3.clusters(adm, D, "complete"); idx = {k: i for i, k in enumerate(adm)}
                single = {"N4 no rule 4": N4, "K-split": F.portfolio(I3.fill(G, boxes, "split")),
                          "K-medoid": F.portfolio(I3.fill(G, boxes, "medoid", D, idx)), "K-split-own": F.portfolio(k_split_own(G, boxes))}
                res["bets"] = {"count": len(G), "largest": sorted((len(g) for g in G), reverse=True)[:5]}
        T = res["T today"]; Ta = np.array(T["at20"], dtype=float)
        s = {"T today": {"admitted": T["admitted"], "brief order": T["at20"][0], "random mean": round(float(Ta[1:].mean()), 4),
                         "10/50/90 %": [round(float(np.percentile(Ta[1:], q)), 4) for q in (10, 50, 90)]}, "bets": res["bets"]}
        for name in ("W wider pool", "NB no box exclusion"):
            A = np.array(res[name]["at20"], dtype=float); wins = [F.against(T["ports"][i], res[name]["ports"][i], judged) for i in range(len(A))]
            s[name] = {"admitted": res[name]["admitted"], "brief order": res[name]["at20"][0], "random mean": round(float(A[1:].mean()), 4),
                       "orders where above T (same index)": f"{int((A > Ta).sum())} of {len(A)}",
                       "windows won against T, pooled": f"{sum(w[0] for w in wins)} of {sum(w[1] for w in wins)}"}
        for name, d in single.items():
            v = at20(d, judged); wins = [F.against(T["ports"][i], d, judged) for i in range(len(Ta))]
            s[name] = {"at20": v, "percentile among T's random orders": round(float((Ta[1:] < v).mean()), 2),
                       "windows won against T's 101 orders, pooled": f"{sum(w[0] for w in wins)} of {sum(w[1] for w in wins)}",
                       "whole": F.summary(d)["at_20"], "sharpe judged": F.summary(F.part(d, judged))["sharpe"]}
        out[f"inputs on {est}, judged on {judged}"] = s
        print(json.dumps(s, indent=1, default=str), flush=True)
    (Path(__file__).resolve().parent / "iter6_rules_both_ways.json").write_text(json.dumps(out, indent=1, default=str))
