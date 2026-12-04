"""Rebuild a portfolio version from its own candidates by rules 1 to 5 (update.select), measure it (step 11,
update.measure) and analyse it (analyse_portfolio.analyse), written under OUT/<version>/ (never in combine/portfolios
or portfolio_analysis/<v>/). Options (the amendments tested, NIGHT_TEST_ENTRY_DAY_BOX_RUN.md): --entry-day (c),
--split-no-box (a); none given: today's convention, and the code is called exactly as before (so the same script
runs on the code before the change, for the proof).

  VENV_PYTHON runs/night_test_entry_day_box/rebuild.py OUT v8 v11 [--entry-day] [--split-no-box]

Why this cannot leak: finished records read after the fact; no decision reads what it writes.

Ran on commit 48b066d7436 (branch night-test-entry-day-box), which held the options `entry_day` (c) and `split_no_box` (a); on the operator's decision (2026-12-04) (c) was rejected and its code not brought; (a) became the standard (no option)
(runs/NIGHT_20261204_INTEGRATION_RUN.md), so this script runs only from a checkout of that commit.
"""
import argparse, json, sys
from pathlib import Path

STEPS = Path(__file__).resolve().parents[2]
for p in ("orchestration/combine/helper", "orchestration/portfolio_analysis/helper"):
    sys.path.insert(0, str(STEPS / p))
import update as up, combine as cb, analyse_portfolio as A  # noqa: E402

a = argparse.ArgumentParser()
a.add_argument("out"); a.add_argument("versions", nargs="+")
a.add_argument("--entry-day", action="store_true"); a.add_argument("--split-no-box", action="store_true")
args = a.parse_args()
sel_kw = {"entry_day": True} if args.entry_day else {}
an_kw = {**({"entry_day": True} if args.entry_day else {}), **({"split_no_box": True} if args.split_no_box else {})}
rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
for v in args.versions:
    out = Path(args.out) / v; out.mkdir(parents=True, exist_ok=True)
    stored = json.loads((up.PORTFOLIOS / v / "portfolio.json").read_text())
    keys = stored["candidates"]
    c, weights, boxes, crowd, log = up.select(keys, rows, **sel_kw)
    c.to_csv(out / "boxes.csv", index=False)          # large: not committed (rebuilt by this script)
    p = {"version": v, "records": "common", "candidates": list(keys), "rules": up.RULES,
         "books": [{"key": k, "weight": round(w, 4), "boxes": [f"{q} {s}" for q, s in boxes[k]]}
                   for k, w in sorted(weights.items(), key=lambda x: (-x[1], x[0]))],
         "box_counts": {f"{q} {s}": n for (q, s), n in sorted(crowd.items())}, "left_out": log}
    (out / "portfolio.json").write_text(json.dumps(p, indent=1))
    m = {"portfolio_coins": up.measure(weights, rows),
         "ready_rule": f"ready when this version's Sharpe after costs is above {up.HOLDING} (common/data_use.md, step 11)"}
    m["ready"] = m["portfolio_coins"].pop("ready")
    (out / "measures.json").write_text(json.dumps(m, indent=1))
    pv = {**p, "books": [{"key": b["key"], "weight": b["weight"]} for b in p["books"]]}
    A.version = lambda _v, steps=STEPS, pv=pv: (pv, rows, {b["key"]: b["weight"] for b in pv["books"]})
    A.analyse(v, out_dir=out / "analysis", **an_kw)
    print(f"{v}: {len(weights)} books; Sharpe {m['portfolio_coins']['this version']['sharpe']}", flush=True)
