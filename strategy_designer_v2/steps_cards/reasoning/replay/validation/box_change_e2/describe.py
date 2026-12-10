"""Change E2, after the replay (e2.result.json): (1) the bar read on all years (a description, not a verdict: it reads
the judge part), its portfolio judged in the same frame; (2) step 11's measures (`update.measure`, what update.py
writes to measures.json) for today's rules, E2 on 2016-2021 and E2 on all years, on the same inputs.

    VENV_PYTHON reasoning/replay/validation/box_change_e2/describe.py
"""
import json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[3]
sys.path[:0] = [str(STEPS / "reasoning/replay/helper"), str(STEPS / "reasoning/replay/helper/parts"), str(STEPS / "common")]
import replay as rp  # noqa: E402
import admission as ad  # noqa: E402
import portfolio_book as pb  # noqa: E402

res = json.loads((HERE / "e2.result.json").read_text())
spec = res["replay"]
rows = {r["key"]: r for r in json.loads((ad.cb.REG / "books.json").read_text())}

# (1) the bar on all years: the part called directly (the frame refuses a rule chosen on the judge part)
all_spec = {**spec, "setting": {**spec["setting"], "before": "2100-01-01"}, "chosen_on": ["2016-01-01", "2099-12-31"]}
out = ad.replay(all_spec, [None])
p = out["by_setting"]["None"]
judge, verdict, joined = rp.judge_rows(spec, out["by_setting"], [None], out.get("today"))
(HERE / "e2_all_years.result.json").write_text(json.dumps(
    {"replay": all_spec, "note": "a description: the bar reads every year, the judge part included; not a verdict",
     "inputs": out["inputs"], "entered": p["entered"], "left": p["left"], "weights": p["weights"],
     "facts": p["facts"], "judge": judge, "verdict_if_it_were_one": verdict, "joined": joined}, indent=1, default=str) + "\n")

# (2) step 11's measures, each portfolio on the same inputs (the common records)
full = lambda w: {k if "__" in k else next(x for x in rows if pb.short(x) == k): v for k, v in w.items()}
ports = {"today's rules": out["today"]["weights"], "E2 on 2016-2021": res["by_setting"]["None"]["weights"],
         "E2 on all years": p["weights"]}
m = {}
for name, w in ports.items():
    x = ad.up.measure(full(w), rows)
    m[name] = {"strategies": len(w), **x}
(HERE / "e2_measures.json").write_text(json.dumps(m, indent=1, default=str) + "\n")
print(json.dumps({"all_years_left": p["left"], "all_years_entered": p["entered"], "verdict": verdict}, default=str))
