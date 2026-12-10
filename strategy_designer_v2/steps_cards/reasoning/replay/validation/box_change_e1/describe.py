"""E1 described on all years (the bar's measure on every day), and combine's own step 11 measures (update.measure)
for today's rules, E1 chosen on 2016-2021 and E1 on all years, on the same 122 inputs. Not a verdict.
    VENV_PYTHON reasoning/replay/validation/box_change_e1/describe.py"""
import json, sys, warnings
from pathlib import Path
warnings.filterwarnings("ignore")
H = Path(__file__).resolve().parent
ST = H.parents[3]
sys.path[:0] = [str(ST / "reasoning/replay/helper"), str(ST / "reasoning/replay/helper/parts"), str(ST / "common"),
                str(ST / "reasoning/judge/helper")]
import replay as rp, admission as ad, portfolio_book as pb  # noqa: E402
spec = json.loads((H / "e1.json").read_text())
rows = {r["key"]: r for r in json.loads((ad.cb.REG / "books.json").read_text())}
out = {}
for name, before in (("2016_2021", "2022-01-01"), ("all_years", "2100-01-01")):
    s = {**spec, "setting": {**spec["setting"], "before": before}, "chosen_on": ["2016-01-01", "2099-12-31"]}
    r = ad.replay(s, [None])                       # the part called directly (check_spec passes: before - 1 day <= end)
    out[name] = r
today = out["2016_2021"]["today"]["weights"]
by = {"2016_2021": out["2016_2021"]["by_setting"]["None"], "all_years": out["all_years"]["by_setting"]["None"]}
# the judge's rows, all years and from 2022 (the same frame as replay.py), each against today's rules
spec22 = {**spec}
judge = {}
for name, p in by.items():
    rows_, v, joined = rp.judge_rows(spec22, {"None": p}, [None], {"weights": today})
    judge[name] = {"rows": rows_, "verdict": v, "joined": joined}
# combine's own measures for a version (step 11)
meas = {"today_rules": ad.up.measure(today, rows)}
for name, p in by.items():
    meas[f"e1_{name}"] = ad.up.measure(p["weights"], rows)
res = {"note": "description, not a verdict; base = today's rules on the 122 candidates of v8",
       "today_weights": {pb.short(k): round(v, 4) for k, v in today.items()},
       "e1": {n: {"weights": {pb.short(k): round(v, 4) for k, v in p["weights"].items()}, "entered": p["entered"],
                  "left": p["left"], "facts": p["facts"]} for n, p in by.items()},
       "judge": judge, "step11_measures": meas}
(H / "describe.result.json").write_text(json.dumps(res, indent=1, default=str) + "\n")
print("done")
