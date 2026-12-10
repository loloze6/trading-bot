"""Stub of reasoning/challenge/helper/challenge.py --campaign C --hypothesis T."""
from _stub import ROOT, FIX, COST, arg, log, put
c, t = arg("--campaign"), arg("--hypothesis")
log("challenge", t)
ch = dict({"decision": "keep", "checklist": {"sample": "ok"}, "principles": [], "redo": None},
          **FIX.get("challenges", {}).get(t, {}))
put(ROOT / "challenge" / f"{c}_run" / f"{t}.json", dict(ch, hypothesis=t, cost=COST))
