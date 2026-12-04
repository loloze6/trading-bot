"""Measures (2) and (3): the portfolios rebuilt by rules 1 to 5 from the same candidates, today's convention (the stored
v8 and v11, rebuilt identically: proof_default.md) against (c) and (c)+(a) (versions/<variant>/<v>/); and the
direction's twelve boxes and its ranking with the failed tries (target_box.ranking, the tries read tonight).

  VENV_PYTHON runs/night_test_entry_day_box/compare.py        writes compare.json
Why this cannot leak: finished records read after the fact.
"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; STEPS = HERE.parents[1]
for p in ("orchestration/combine/helper", "orchestration/portfolio_analysis/helper", "common"):
    sys.path.insert(0, str(STEPS / p))
import update as up, target_box as TB, analyse_portfolio as A  # noqa: E402
failed = TB.failed_tries()
out = {"failed_tries": {f"{p} {s}": n for (p, s), n in failed.items()}}
for v in ("v8", "v11"):
    src = {"today": (up.PORTFOLIOS / v, STEPS / "orchestration/portfolio_analysis" / v)}
    for var in ("entry_day", "entry_day_split"):
        src[var] = (HERE / "versions" / var / v, HERE / "versions" / var / v / "analysis")
    o = {}
    for name, (pf, an) in src.items():
        p = json.loads((pf / "portfolio.json").read_text()); m = json.loads((pf / "measures.json").read_text())["portfolio_coins"]["this version"]
        per = pd.read_csv(an / "periods.csv")
        yearly = per.groupby("year")["return"].apply(lambda r: float(np.prod(1 + r) - 1)).round(4).to_dict()
        d = json.loads((an / "direction.json").read_text())
        rank = TB.ranking(d["table"], failed)
        c = pd.read_csv(an / "contributions.csv.gz")
        groups = (100 * c.groupby("group").contribution.sum()).round(2).to_dict()
        o[name] = {"books": {b["key"]: b["weight"] for b in p["books"]}, "sharpe": m["sharpe"], "yearly": m["yearly"],
                   "worst_fall": m["worst_fall"], "at_20pct_fall": m["at_worst_fall_20pct"], "by_year": yearly,
                   "weak_windows": [int(w) for w in per.window[per.weak]],
                   "direction_box": [d["regime"], d["side"]], "money_table": d["table"], "ranking": rank,
                   "groups_points": groups}
    for name in ("entry_day", "entry_day_split"):
        o[name]["out"] = sorted(set(o["today"]["books"]) - set(o[name]["books"]))
        o[name]["in"] = sorted(set(o[name]["books"]) - set(o["today"]["books"]))
    out[v] = o
    for name, x in o.items():
        print(v, name, len(x["books"]), x["sharpe"], x["yearly"], x["worst_fall"], x["at_20pct_fall"], x["direction_box"], x["ranking"][0]["regime"], x["ranking"][0]["side"], x.get("out"), x.get("in"))
(HERE / "compare.json").write_text(json.dumps(out, indent=1, default=str))
