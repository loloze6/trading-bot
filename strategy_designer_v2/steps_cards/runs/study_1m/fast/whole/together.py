"""The parts of work 19 put together: how many answers turned, which way, by group, bar and number of missing windows.   VENV_PYTHON -W ignore runs/study_1m/fast/whole/together.py   -> whole/together.csv
Each part's file is read as it is; a record in two files counts once (the last). "then, today's check": the old record's step 6 measures without `avg_daily_return_min`, which today's check no longer asks: a turn that is only this is not the missing windows' doing.
Why this can't leak: answers already given; nothing chosen."""
import json, sys
from pathlib import Path
import pandas as pd
H = Path(__file__).resolve().parent; S = H.parents[3]; J = pd.read_csv(H / "jobs.csv").set_index("key"); R = {}
N = lambda c: c.lower().replace("minus", "less")
for f in sorted(H.glob("*.csv")):
    if f.stem in ("jobs", "together") or "_" in f.stem: continue
    d = pd.read_csv(f); d.columns = [N(c) for c in d.columns]
    for r in d.to_dict("records"):
        if r["key"] not in J.index: print("not in jobs:", f.name, r["key"]); continue
        g = lambda *n: next((r[x] for x in n if x in r and pd.notna(r[x])), None)
        R[r["key"]] = {"part": f.stem, "asked": r["asked"], "present": r["present"], **{f"{s} {w}": g(f"{s} {w}") for s in ("step5", "t", "step6", "sharpe", "calmar", "less holding") for w in ("then", "now")}}
T = pd.DataFrame(R).T; T.index.name = "key"; T = T.join(J[["group", "bar", "in", "missing"]]); T["in"] = T["in"].fillna("")
old = {}
for k in T.index:
    run, i = k.split("__", 1); m = json.loads((S / "orchestration/common_record" / run / f"{i}.json").read_text())["step6"]["measures"]; m = [x for x in m if x["measure"] != "avg_daily_return_min"]
    old[k] = ("profitable enough" if all(x["passed"] for x in m) else "not profitable enough", " ".join(x["measure"] for x in m if not x["passed"]))
T["step6 then, today's check"] = [old[k][0] for k in T.index]; T["failed then"] = [old[k][1] for k in T.index]
T["turn 5"] = (T["step5 then"] != T["step5 now"]); T["turn 6"] = T["step6 then, today's check"] != T["step6 now"]; both = lambda w5, w6: (T[w5] == "confirmed") & (T[w6] == "profitable enough")
T["both then"] = both("step5 then", "step6 then, today's check"); T["both now"] = both("step5 now", "step6 now"); T["many missing"] = pd.cut(T.missing.astype(int), [0, 20, 60, 400], labels=["1 to 20", "21 to 60", "over 60"])
T.sort_values(["group", "missing"], ascending=[True, False]).to_csv(H / "together.csv")
print(len(T), "of", len(J), "made; complete", int((T.asked == T.present).sum())); a = {"turn 5": "sum", "turn 6": "sum", "both then": "sum", "both now": "sum", "asked": "size"}
for c in ("group", "bar", "many missing"): print(T.groupby(c, observed=True).agg(a).to_string(), "\n")
print("word of step 6 changed only by the check:", int((T["step6 then"] != T["step6 then, today's check"]).sum()))
for n, q in (("lost both", T["both then"] & ~T["both now"]), ("gained both", ~T["both then"] & T["both now"])):
    print("\n" + n); print(T[q][["group", "bar", "in", "missing", "t then", "t now", "sharpe then", "sharpe now", "calmar then", "calmar now", "step5 now", "step6 now"]].rename(index=lambda k: k[-60:]).to_string())
