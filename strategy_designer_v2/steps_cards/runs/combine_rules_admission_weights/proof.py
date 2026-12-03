"""Proof of COMBINE_RULES_ADMISSION_WEIGHTS_RUN.md: the new rules on a fixed input (v7's 122 candidates, the register
as on the branch), in memory; nothing written in orchestration/combine/portfolios/ or orchestration/portfolio_analysis/.

  VENV_PYTHON runs/combine_rules_admission_weights/proof.py

Portfolios: v7 (its stored strategies and weights, rule 5 fixed); "changes 1+2" (update.select on the 122, rule 5
fixed); "v8" (the same strategies, rule 5 with its risk factor: changes 1+2+3); "v7 + change 3" (v7's strategies and
weights, with the risk factor). Each: step 11's measures (update.measure), its windows (analyse_portfolio.periods,
weak by step 6's bars), the falling-market windows (fixed from v7's periods.csv: holding below -10 %), each window's
return at the portfolio's own whole-period 20 %-fall scale, the windows beating v7 at equal risk.
Why this cannot leak: finished records read after the fact; the risk factor of a day reads only earlier days.
"""
import json, sys
from pathlib import Path
import numpy as np
import pandas as pd

STEPS = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(STEPS / "orchestration" / "portfolio_analysis" / "helper"))
import analyse_portfolio as A  # noqa: E402
cb, up = A.cb, A.up

v7 = json.loads((STEPS / "orchestration/combine/portfolios/v7/portfolio.json").read_text())
keys = v7["candidates"]
rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
assert all(k in rows for k in keys), "a v7 candidate left the register"
per7 = pd.read_csv(STEPS / "orchestration/portfolio_analysis/v7/periods.csv")
FALLING = sorted(int(w) for w in per7[per7.holding_return < -0.10].window)
bars = A.rule_bars()

print("cells of the 122 ...", flush=True)
cells = up.cells(rows, keys)
c, w12, boxes12, crowd12, log12 = up.select(keys, rows, up.bx.DATA, cells)
w7 = {b["key"]: b["weight"] for b in v7["books"]}

PORT = {"v7": (w7, False), "changes 1+2 (rule 5 fixed)": (w12, False), "v8 (changes 1+2+3)": (w12, True),
        "v7 + change 3": (w7, True)}
res, win = {}, {}
for name, (w, risk) in PORT.items():
    print(name, "...", flush=True)
    m = up.measure(w, rows, risk=risk)
    daily_w, F = up.applied(w, rows, up.COMMON, risk)
    day, _ = cb.portfolio(daily_w, rows, up.COMMON)
    hold = up.holding(w, rows)
    c_ = A.contributions(daily_w, rows)
    wday = c_.groupby("day").w.first()
    d = pd.DataFrame({"day": day.index, "ret": day.to_numpy(), "w": wday.reindex(day.index).to_numpy()})
    per = A.periods(d, hold, bars)
    scale = m["this version"][up.AT_FALL]["scale"]
    eq = {int(x): float(np.prod(1 + scale * g.ret.to_numpy()) - 1) for x, g in d.groupby("w")}
    win[name] = eq
    res[name] = {"strategies": len(w), "weights_rule5": {k: round(x, 4) for k, x in sorted(w.items(), key=lambda t: (-t[1], t[0]))},
                 "measures": m["this version"], "holding": m[up.HOLDING]["sharpe"], "ready": m["ready"],
                 "weak": [int(x["window"]) for x in per if x["weak"]],
                 "falling_mean_at_equal_risk": round(float(np.mean([eq[x] for x in FALLING])), 4),
                 "others_mean_at_equal_risk": round(float(np.mean([v for x, v in eq.items() if x not in FALLING])), 4),
                 "windows_below_0_at_equal_risk": sum(v < 0 for v in eq.values())}
    if risk:
        res[name]["mean_weight_by_day"] = {k: round(float(s.mean()), 4) for k, s in daily_w.items()}
        res[name]["weights_sum_by_day"] = {"min": round(float(sum(daily_w.values()).min()), 6),
                                           "max": round(float(sum(daily_w.values()).max()), 6), "rule5": round(sum(w.values()), 6)}
for name in res:
    res[name]["windows_beating_v7_at_equal_risk"] = sum(win[name][x] > win["v7"][x] for x in win["v7"]) if name != "v7" else None

# check: v7 rebuilt from its stored weights gives its published measures
pub = json.loads((STEPS / "orchestration/combine/portfolios/v7/measures.json").read_text())["portfolio_coins"]["this version"]
res["check_v7"] = {"sharpe_published": pub["sharpe"], "sharpe_here": res["v7"]["measures"]["sharpe"],
                   "weak_published": [int(x) for x in per7[per7.weak].window], "weak_here": res["v7"]["weak"]}
res["falling_windows"] = FALLING
res["changes_1_2"] = {"admitted_before_rule4": None, "left_out": log12, "boxes": {k: [f"{p} {s}" for p, s in b] for k, b in boxes12.items()},
                      "box_counts": {f"{p} {s}": n for (p, s), n in sorted(crowd12.items())}}
(OUT / "proof.json").write_text(json.dumps(res, indent=1, default=str))
pd.DataFrame(win).rename_axis("window").to_csv(OUT / "windows.csv", float_format="%.5f")
print(json.dumps({k: {x: v[x] for x in ("strategies", "weak", "windows_beating_v7_at_equal_risk")} | {"m": {x: v["measures"][x] for x in ("sharpe", "worst_fall", up.AT_FALL)}}
                  for k, v in res.items() if "measures" in v}, indent=1, default=str))
