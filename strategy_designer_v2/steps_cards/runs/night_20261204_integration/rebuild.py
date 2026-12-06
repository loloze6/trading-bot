"""Rebuild a portfolio version from its own candidates by rules 1 to 5 (update.select), measure it (step 11,
update.measure) and analyse it (analyse_portfolio.analyse), written under OUT/<version>/ (never in combine/portfolios
or portfolio_analysis/<v>/). No option: the same script runs on the code before the integration (the working branch
`ccr-6624e33e-aakrpv` at 7f105b2602e) and after it, for the proof (NIGHT_20261204_INTEGRATION_RUN.md).

  VENV_PYTHON runs/night_20261204_integration/rebuild.py OUT v8 v13

Why this cannot leak: finished records read after the fact; no decision reads what it writes.
"""
import argparse, json, sys
from pathlib import Path

STEPS = Path(__file__).resolve().parents[2]
for p in ("orchestration/combine/helper", "orchestration/portfolio_analysis/helper"):
    sys.path.insert(0, str(STEPS / p))
import update as up, combine as cb, analyse_portfolio as A  # noqa: E402

a = argparse.ArgumentParser()
a.add_argument("out"); a.add_argument("versions", nargs="+")
args = a.parse_args()
shown = getattr(up.bx, "for_file", lambda t: t)        # since fix (1) the rows are unrounded and rounded for the file
rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
for v in args.versions:
    out = Path(args.out) / v; out.mkdir(parents=True, exist_ok=True)
    keys = json.loads((up.PORTFOLIOS / v / "portfolio.json").read_text())["candidates"]
    c, weights, boxes, crowd, log = up.select(keys, rows)
    shown(c).to_csv(out / "boxes.csv", index=False)     # as update.build writes it
    p = {"version": v, "records": "common", "candidates": list(keys), "rules": up.RULES,
         "books": [{"key": k, "weight": round(w, 4), "boxes": [f"{q} {s}" for q, s in boxes[k]]}
                   for k, w in sorted(weights.items(), key=lambda x: (-x[1], x[0]))],
         "box_counts": {f"{q} {s}": n for (q, s), n in sorted(crowd.items())}, "left_out": log}
    (out / "portfolio.json").write_text(json.dumps(p, indent=1))
    m = {"portfolio_coins": up.measure(weights, rows),
         "ready_rule": f"ready when this version's Sharpe after costs is above {up.HOLDING} (common/data_use.md, step 11)"}
    m["ready"] = m["portfolio_coins"].pop("ready")
    m["portfolio_coins"].pop("above_0", None)            # since fix (1): step 12's verdict, not in the file
    (out / "measures.json").write_text(json.dumps(m, indent=1))
    pv = {**p, "books": [{"key": b["key"], "weight": b["weight"]} for b in p["books"]]}
    A.version = lambda _v, steps=STEPS, pv=pv: (pv, rows, {b["key"]: b["weight"] for b in pv["books"]})
    A.analyse(v, out_dir=out / "analysis")
    print(f"{v}: {len(weights)} books; Sharpe {m['portfolio_coins']['this version']['sharpe']}", flush=True)
