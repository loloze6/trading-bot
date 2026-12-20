"""Iteration 34: honest frame, four splits, ERC against rule 5 on 20 C2-like paths (wider pool at the split, fewest
relations first with random ties), paired.

  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/iter34_honest_erc_splits.py

Why this cannot leak: as iteration 32 (step 6 on research days of the estimation windows; everything else on the
estimation windows of the common records; judged on the other windows).
"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame as F  # noqa: E402
import iter3_one_bet as I3, iter7_pool as I7, iter8_four_splits as I8, iter27_wf_step6 as I27, iter28_wf_step6_research as I28, iter32_honest_splits as I32  # noqa: E402
import combine as cb  # noqa: E402

N = 20


def split(sname):
    F.clear(); WE, WJ = I7.SPLITS[sname]
    s6 = {x: I32.step6_on(x, WE) for x in I28.UNIVERSE}
    wide = {x for x, (o, c) in s6.items() if o}
    adm, boxes = I27.admitted(I28.UNIVERSE, WE, wide)
    D = I3.distance(adm, boxes, WE); R = D <= 1 - cb.RELATED + 1e-12; np.fill_diagonal(R, False); deg = R.sum(axis=1)
    rng = np.random.default_rng(13000); a5, ae, s5, se, won = [], [], [], [], [0, 0]
    for i in range(N):
        tie = rng.random(len(adm)); t = I8.chosen_of([adm[j] for j in sorted(range(len(adm)), key=lambda j: (deg[j], tie[j]))], boxes, WE)
        d5 = I7.on(F.portfolio(I8.weights(t, boxes, "R5", WE)), WJ); de = I7.on(F.portfolio(I8.weights(t, boxes, "ERC", WE)), WJ)
        a5.append(I7.at20(d5)); ae.append(I7.at20(de)); s5.append(cb.sharpe(d5)); se.append(cb.sharpe(de))
        w, n = I7.windows_won(d5, de, WJ); won[0] += w; won[1] += n
    a5, ae = np.array(a5), np.array(ae)
    return sname, {"rule 5 10/50/90": [round(float(np.percentile(a5, q)), 4) for q in (10, 50, 90)],
                   "ERC 10/50/90": [round(float(np.percentile(ae, q)), 4) for q in (10, 50, 90)],
                   "paths where ERC is above": f"{int((ae > a5).sum())} of {N}", "mean difference": round(float((ae - a5).mean()), 4),
                   "Sharpe above": int((np.array(se) > np.array(s5)).sum()), "ERC windows won, pooled": f"{won[0]} of {won[1]}"}


if __name__ == "__main__":
    res = {}
    with ProcessPoolExecutor(2) as ex:
        for sname, r in ex.map(split, list(I7.SPLITS)):
            res[sname] = r; print(sname, json.dumps(r), flush=True)
    (Path(__file__).resolve().parent / "iter34_honest_erc_splits.json").write_text(json.dumps(res, indent=1))
