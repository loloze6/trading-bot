"""Change E2: the judge's numbers on three periods (2016-2021, the days the bar chose on; from 2022; all years), today's
rules against E2, as `judge.evaluate` computes them (the same book, the same size from the all-years fall, the same
accepted fall), with the 2016-2021 span added (the designer, 2026-12-10, asked after the run).

    VENV_PYTHON reasoning/replay/validation/box_change_e2/periods.py
"""
import json, sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[3]
sys.path[:0] = [str(STEPS / "reasoning/judge/helper"), str(STEPS / "common")]
import judge as jg  # noqa: E402
import portfolio_book as pb  # noqa: E402

res = json.loads((HERE / "e2.result.json").read_text())
split = pd.Timestamp(res["judge_from"])
B = pb.Book(jg.ACCOUNT, pb.LIVE)
dec = res["by_setting"]["None"]["decisions"]
held = lambda col: {d["strategy"]: d["key"] for d in dec if d[col] == "in"}     # full keys (short names can repeat)
ports = {"today's rules": res["judge"][0]["weights"], "E2": res["judge"][1]["weights"]}
full = {**held("today"), **held("replayed")}
need = {full[s] for w in ports.values() for s in w} - set(B.R.columns)
for k in sorted(need):
    jg.join_candidate(B, k)
out = {}
for name, ws in ports.items():
    w = {full[s]: v for s, v in ws.items()}
    m0 = B.m
    day = B.daily(w, None)
    size = pb.ACCEPTED / (2 * B.factors_fall(w, None))
    B.m = m0 * (size / B.file["size"])
    try:
        acc = B.daily(w, None)
    finally:
        B.m = m0
    row = {"size": round(size, 4)}
    for span, sel in (("2016-2021", day.index < split), ("from 2022", day.index >= split), ("all years", day.index == day.index)):
        m = pb.measures(day[sel])
        row[span] = {"return_at_accepted_fall": pb.measures(acc[sel])["yearly"], "calmar": m["calmar"],
                     "worst_fall": m["worst_fall"], "sharpe": m["sharpe"], "yearly": m["yearly"]}
    out[name] = row
(HERE / "e2_periods.json").write_text(json.dumps(out, indent=1) + "\n")
for name, row in out.items():
    print(name, json.dumps(row))
