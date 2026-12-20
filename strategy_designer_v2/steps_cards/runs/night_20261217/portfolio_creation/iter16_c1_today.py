"""Iteration 16: what C1 would hold if built today (every input on all 32 windows, as a version is built), beside
today's rules (= v24): the books, their kind (paying alone or only confirmed), side, boxes and weights; and which of
topic 74's strategies (runs/reasoning_e2e/premise_test.jsonl) it holds.

  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/iter16_c1_today.py

Descriptive (in sample, as every version is): nothing is judged here. Why this cannot leak: it reads finished common
records; the final coins are never read.
"""
import json, sys
from pathlib import Path
import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame as F  # noqa: E402
import iter6_rules_both_ways as I6, iter12_min_degree as I12  # noqa: E402
import combine as cb  # noqa: E402

HERE = Path(__file__).resolve().parent
if __name__ == "__main__":
    W = F.W_ALL
    adm, boxes = I6.admitted(I6.WIDE, W, ("paying", "confirmed")); lo, _, dmax, dmean = I12.degree_orders(adm, boxes, W)
    c1 = I12.build(lo, boxes, W)
    v24 = {b["key"]: b["weight"] for b in json.loads((F.up.PORTFOLIOS / "v24" / "portfolio.json").read_text())["books"]}
    rows = []
    for k, w in sorted(c1.items(), key=lambda kv: -kv[1]):
        r = F.ROWS[k]
        rows.append({"book": F.short(k), "kind": r["kind"], "side": r.get("side"), "weight": round(w, 4), "in v24": k in v24,
                     "boxes": "; ".join(f"{p} {s}" for p, s in boxes[k])})
    T = pd.DataFrame(rows); print(T.to_string()); T.to_csv(HERE / "iter16_c1_today_books.csv", index=False)
    premise = [json.loads(l)["key"] for l in (F.STEPS / "runs" / "reasoning_e2e" / "premise_test.jsonl").read_text().splitlines()]
    res = {"C1 books": len(c1), "paying alone": int((T.kind == "paying").sum()), "only confirmed": int((T.kind == "confirmed").sum()),
           "sides": T.side.value_counts().to_dict(), "v24 books also in C1": sum(k in c1 for k in v24), "v24 books": len(v24),
           "admitted (pool W, all windows)": len(adm), "relations per strategy mean/max": [round(dmean, 1), dmax],
           "topic 74's strategies (premise test, 24 rows)": {"held by C1": [F.short(k) for k in premise if k in c1],
                                                             "admitted, related to a held one": [F.short(k) for k in premise if k in adm and k not in c1],
                                                             "not admitted": len([k for k in premise if k not in adm])},
           "in sample, all windows (descriptive, not a judgement)": {"C1": F.summary(F.portfolio(c1)), "v24": F.summary(F.portfolio(v24))}}
    print(json.dumps(res, indent=1, default=str))
    (HERE / "iter16_c1_today.json").write_text(json.dumps(res, indent=1, default=str))
