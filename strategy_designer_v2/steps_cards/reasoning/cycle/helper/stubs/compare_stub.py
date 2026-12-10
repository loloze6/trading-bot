"""Stub of reasoning/comparison/helper/compare.py SPEC.json --out RESULT.json."""
import json, sys
from _stub import COST, arg, log, put
spec, out = sys.argv[1], arg("--out")
log("comparison", out.rsplit("/", 1)[-1][:-5])
put(out, {"spec": json.load(open(spec)), "tables": [], "test_value": 0.01, "outcome_met": 0, "cost": COST})
