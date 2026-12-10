"""Stub of reasoning/read_test/helper/read_test.py --campaign C --hypothesis T."""
from _stub import ROOT, FIX, COST, arg, log, put
c, t = arg("--campaign"), arg("--hypothesis")
log("read_test", t)
r = dict({"verdict": "supported", "outcome_met": 0, "reading": f"stub reading of {t}", "new_hypotheses": []},
         **FIX.get("readings", {}).get(t, {}))
for h in r["new_hypotheses"]:
    put(ROOT / "read_test" / f"{c}_run" / "hypotheses" / f"{h['id']}.json",
        dict({"parent": t.split(".")[0], "source": "reading", "status": "open"}, **h))
put(ROOT / "read_test" / f"{c}_run" / f"{t}.json",
    dict(r, hypothesis=t, new_hypotheses=[h["id"] for h in r["new_hypotheses"]], cost=COST))
