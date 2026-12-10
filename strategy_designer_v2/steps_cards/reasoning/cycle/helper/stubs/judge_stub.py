"""Stub of reasoning/judge/helper/judge.py CHANGE.json --out RESULT.json."""
import json, sys
from _stub import FIX, COST, arg, log, put
change, out = sys.argv[1], arg("--out")
t = out.rsplit("/", 1)[-1][:-5]
log("judge", t)
put(out, {"change": json.load(open(change)), "rows": [], "verdict": FIX.get("judge", {}).get(t, "does not help"), "decided_by": "stub",
          "cost": COST})
