"""Stub of reasoning/diagnosis/helper/diagnose.py --campaign C [--portfolio P]."""
from _stub import ROOT, FIX, COST, arg, log, put
c = arg("--campaign"); d = ROOT / "diagnosis" / f"{c}_run"
log("diagnosis", c)
put(d / "facts.json", {"campaign": c, "portfolio": arg("--portfolio"), "facts": "stub"})
(d / "facts.md").write_text("# Facts (stub)\n")
for h in FIX["diagnosis"]:
    put(d / "hypotheses" / f"{h['id']}.json", dict({"parent": None, "source": "diagnosis", "status": "open"}, **h))
put(d / "call.json", {"prompt_sha": "stub", "cost": COST, "seconds": 0.0})
