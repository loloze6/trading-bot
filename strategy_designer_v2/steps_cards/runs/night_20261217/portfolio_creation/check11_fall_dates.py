"""Check of iteration 11's reading: where is the worst fall of T, IV and ERC (walk-forward, brief order) over windows
9-32 at one scale, and does it straddle windows 18-19?

  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/check11_fall_dates.py

Why this cannot leak: the walk-forward series of iteration 10 (each window run with weights read on the windows before).
"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame as F  # noqa: E402
import iter6_rules_both_ways as I6, iter7_pool as I7, iter8_four_splits as I8  # noqa: E402
import combine as cb  # noqa: E402


def step(k):
    WE, WJ = frozenset(range(1, k + 1)), frozenset([k + 1])
    adm, boxes = I6.admitted(I6.PAY, WE, ("paying",)); T = I8.chosen_of(adm, boxes, WE)
    return {h: I7.on(F.portfolio(I8.weights(T, boxes, h, WE)), WJ) for h in ("R5", "IV", "ERC")}


def fall(d):
    a = F.up.at_fall(d); x = (1 + d * a["scale"]).cumprod(); dd = 1 - x / x.cummax()
    trough = dd.idxmax(); peak = x[:trough].idxmax(); wd = F.day_window()
    return {"scale": a["scale"], "at20": a["yearly"], "peak": str(peak.date()), "trough": str(trough.date()),
            "peak window": int(wd[peak]), "trough window": int(wd[trough]), "fall unscaled": round(F.up.worst_fall(d), 4)}


if __name__ == "__main__":
    with ProcessPoolExecutor(4) as ex:
        res = list(ex.map(step, range(8, 32)))
    out = {}
    for h in ("R5", "IV", "ERC"):
        d = pd.concat([r[h] for r in res]).sort_index(); out[h] = fall(d); print(h, out[h], flush=True)
    (Path(__file__).resolve().parent / "check11_fall_dates.json").write_text(json.dumps(out, indent=1))
