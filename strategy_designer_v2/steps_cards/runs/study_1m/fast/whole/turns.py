"""Work 19: what changed, then and now, in the records a part made again.   VENV_PYTHON whole/turns.py PART [GROUPS]   -> whole/PART_turns.csv, a table printed
Each measure of step 6 against its line, then and now; `why` = the measures not passed. Reads the old result (~/whole/old) and the new one (the copy it was made in; checked: made later, all windows in, the same t as PART.csv). Decides nothing."""
import csv, json, sys
from pathlib import Path
H = Path(__file__).resolve().parent; X = Path.home() / "whole"; L = [X / c / "strategy_designer_v2/steps_cards/orchestration/common_record" for c in ("lean", "repo")]; part, groups = sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "123"
J = {r["key"]: r for r in csv.DictReader((H / "jobs.csv").open())}; NAME = {"sharpe_min": "sharpe", "sharpe_vs_hold_min": "minus holding", "avg_daily_return_min": "daily gain", "leave_one_window_out_sharpe_min": "one window out", "calmar_min": "calmar", "trade_frequency_min": "trades a day"}; out = []
for r in csv.DictReader((H / f"{part}.csv").open()):
    if r["group"] not in groups: continue
    run, i = r["key"].split("__", 1); A = json.loads((X / "old" / r["key"] / "result.json").read_text()); B = max((json.loads(p.read_text()) for c in L if (p := c / run / f"{i}.json").exists()), key=lambda d: d["made_utc"]); assert B["made_utc"] > A["made_utc"] and B["windows_run"] >= int(r["present"]) and abs(B["step5"]["statistic"] - float(r["t now"])) < 1e-3, r["key"]; j = J[r["key"]]; row = {"group": r["group"], "in": j["in"], "bar": r["bar"], "idea": i, "asked": int(r["asked"]), "missing": int(r["asked"]) - int(r["present before"]), "complete": r["complete"], "same days": r["same days"]}
    for w, R in (("then", A), ("now", B)):
        M = {m["measure"]: m for m in R["step6"]["measures"]}; row |= {f"step5 {w}": R["step5"]["status"], f"t {w}": R["step5"]["statistic"], f"step6 {w}": R["step6"]["status"]} | {f"{n} {w}": M[k]["value"] if k in M else None for k, n in NAME.items()} | {f"why {w}": ", ".join(NAME.get(k, k) for k, m in M.items() if not m["passed"])}
        row |= {f"line {NAME[k]} {w}": m.get("threshold") for k, m in M.items() if k in NAME}
    row["step5 turned"], row["step6 turned"], row["reason changed"] = A["step5"]["status"] != B["step5"]["status"], A["step6"]["status"] != B["step6"]["status"], row["why then"] != row["why now"]
    row["from the daily gain line alone"] = row["why then"] == "daily gain" and row["why now"] == ""; out.append(row)
cols = list(dict.fromkeys(k for r in out for k in r))
with (H / f"{part}_turns.csv").open("w", newline="") as g: w = csv.DictWriter(g, cols); w.writeheader(); w.writerows([{k: round(v, 4) if isinstance(v, float) else v for k, v in r.items()} for r in out])
f = lambda v: "-" if v is None else f"{v:.2f}"
print("| Idea | Bar | In | Missing | Step 5 | t | Step 6 | Sharpe | Minus holding | One window out | Calmar | Not passed |\n|" + "---|" * 12)
for r in out: s = lambda n: f"{f(r[n + ' then'])} > {f(r[n + ' now'])}"; w = lambda n: r[n + " now"] if not r[n + " turned"] else f"**{r[n + ' then']} > {r[n + ' now']}**"; print("|", " | ".join([r["idea"].split("_")[0].split(".")[0] + " " + r["idea"].split("_")[-2], r["bar"], r["in"] or "-", f"{r['missing']} of {r['asked']}", w("step5"), s("t"), w("step6"), s("sharpe"), s("minus holding"), s("one window out"), s("calmar"), f"{r['why then'] or 'none'} > {r['why now'] or 'none'}" if r["reason changed"] else r["why now"] or "none"]), "|")
print(len(out), "records; step 5 turned", sum(r["step5 turned"] for r in out), "; step 6 turned", sum(r["step6 turned"] for r in out), "; from the daily gain line alone", sum(r["from the daily gain line alone"] for r in out))
