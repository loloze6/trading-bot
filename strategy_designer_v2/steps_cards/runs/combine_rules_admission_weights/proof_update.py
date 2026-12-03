"""Proof, after the operator's go (2026-12-02: changes 1 and 2 kept, change 3 parked): step 10 itself, `update.update()`,
on a COPY of orchestration/combine/portfolios/ (the real one untouched), with the register as on the branch.
Expected: v8 built because the rules changed (the list is v7's), its 15 strategies and weights those of proof.json's
"changes 1+2 (rule 5 fixed)", Sharpe 2.161, worst fall 6.57 %, +80.07 % at a 20 % fall; a second call writes nothing.

  VENV_PYTHON runs/combine_rules_admission_weights/proof_update.py COPY_DIR
"""
import json, shutil, sys
from pathlib import Path
STEPS = Path(__file__).resolve().parents[2]; OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(STEPS / "orchestration" / "combine" / "helper"))
import update as up  # noqa: E402

copy = Path(sys.argv[1]) / "portfolios"
shutil.rmtree(copy, ignore_errors=True); shutil.copytree(up.PORTFOLIOS, copy)
up.PORTFOLIOS = copy
first = up.update()
name, m = first
p = json.loads((copy / name / "portfolio.json").read_text())
want = json.loads((OUT / "proof.json").read_text())["changes 1+2 (rule 5 fixed)"]
got = {b["key"]: b["weight"] for b in p["books"]}
v = m["portfolio_coins"]["this version"]
second = up.update()
res = {"first_call": name, "candidates": len(p["candidates"]), "rules": p["rules"],
       "same_strategies": set(got) == set(want["weights_rule5"]),
       "largest_weight_difference": max(abs(got[k] - want["weights_rule5"][k]) for k in got),
       "sharpe": v["sharpe"], "worst_fall": v["worst_fall"], "at_20pct_fall": v[up.AT_FALL], "ready": m["ready"],
       "holding": m["portfolio_coins"][up.HOLDING]["sharpe"],
       "index_line": [l for l in (copy / "INDEX.md").read_text().splitlines() if l.startswith(f"| {name} |")],
       "second_call": list(second), "left_out": p["left_out"]}
(OUT / "proof_update.json").write_text(json.dumps(res, indent=1))
print(json.dumps({k: res[k] for k in res if k != "left_out"}, indent=1))
