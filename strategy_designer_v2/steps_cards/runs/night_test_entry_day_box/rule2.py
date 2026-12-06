"""Measure (1): rule 2 per box with and without option (c), on the candidates of v8 and v11 (their common records).
Writes cells_today.csv, cells_entry_day.csv (boxes.csv rows, each candidate) and rule2.json: per version, the candidates
whose rule 2 answer (step 5 confirmed on the common record, and a return above 0 in each box rule 1 places it in)
changes, with each box's return before and after; and every placed box whose sign changes.

  VENV_PYTHON runs/night_test_entry_day_box/rule2.py
Why this cannot leak: finished records read after the fact.

Ran on commit 48b066d7436 (branch night-test-entry-day-box), which held the option `entry_day` (c); on the operator's decision (2026-12-04) (c) was rejected and its code not brought
(runs/NIGHT_20261204_INTEGRATION_RUN.md), so this script runs only from a checkout of that commit.
"""
import json, sys
from pathlib import Path
import pandas as pd
HERE = Path(__file__).resolve().parent; STEPS = HERE.parents[1]
sys.path.insert(0, str(STEPS / "orchestration/combine/helper"))
import update as up, combine as cb  # noqa: E402
rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
cand = {v: json.loads((up.PORTFOLIOS / v / "portfolio.json").read_text())["candidates"] for v in ("v8", "v11")}
keys = sorted(set(cand["v8"]) | set(cand["v11"]))
C = {}
for name, on in (("today", False), ("entry_day", True)):
    f = HERE / f"cells_{name}.csv.gz"
    if f.exists():
        C[name] = pd.read_csv(f)
    else:
        C[name] = up.cells(rows, keys, entry_day=on); C[name].to_csv(f, index=False, compression={"method": "gzip", "mtime": 0})
    print(name, "cells", len(C[name]), flush=True)


def answer(c, k):
    s5 = cb.common_step5(rows[k])
    ib = c[(c.key == k) & (c.in_boxes == True)]  # noqa: E712
    boxes = {f"{p} {s}": r for p, s, r in zip(ib.regime, ib.box_side, ib["return"])}
    if not boxes:
        return "no box", s5, boxes
    if s5 != "confirmed":
        return f"step 5 {s5}", s5, boxes
    return ("passes" if all(r > 0 for r in boxes.values()) else "loses in a box"), s5, boxes


out = {}
for v, ks in cand.items():
    ch, signs = [], []
    for k in ks:
        a0, s5, b0 = answer(C["today"], k); a1, _, b1 = answer(C["entry_day"], k)
        for bname in sorted(set(b0) | set(b1)):
            r0, r1 = b0.get(bname), b1.get(bname)
            if (r0 is None) != (r1 is None) or (r0 is not None and (r0 > 0) != (r1 > 0)):
                signs.append({"key": k, "box": bname, "today": r0, "entry_day": r1, "step5": s5})
        if a0 != a1 or set(b0) != set(b1):
            ch.append({"key": k, "today": a0, "entry_day": a1, "boxes_today": b0, "boxes_entry_day": b1, "step5": s5})
    passes = lambda name: sorted(k for k in ks if answer(C[name], k)[0] == "passes")
    out[v] = {"candidates": len(ks), "pass_today": len(passes("today")), "pass_entry_day": len(passes("entry_day")),
              "changed": ch, "box_sign_or_place_changes": signs}
    print(v, out[v]["pass_today"], "->", out[v]["pass_entry_day"], "changed", len(ch), flush=True)
# the size of the move: every placed box's mean daily return, today against with (c) (a candidate's own box)
m = C["today"].merge(C["entry_day"], on=["key", "regime", "box_side"], suffixes=("_today", "_entry"))
m = m[m.in_boxes_today == True]  # noqa: E712
out["placed_boxes"] = {"n": int(len(m)), "mean_return_today": float(m.return_today.mean()), "mean_return_entry": float(m.return_entry.mean()),
                       "median_change": float((m.return_entry - m.return_today).median()),
                       "days_today": int(m.days_today.sum()), "days_entry": int(m.days_entry.sum())}
(HERE / "rule2.json").write_text(json.dumps(out, indent=1, default=str))
print(json.dumps(out["placed_boxes"], indent=1))
