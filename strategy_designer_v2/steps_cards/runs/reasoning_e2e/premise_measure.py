"""The premise test (2026-12-16, the operator: "Ok"): do the strategies the judge says reduce the cause make v8
stronger? Each added to the live v8 alone, measured by the existing judge's frame (`reasoning/judge`: the return at the
accepted fall, each portfolio sized again): (1) with today's weighting rule (rule 5), (2) the marginal addition (a small
weight on top, the held strategies unchanged: the review's point 7); each on all years and on 2016-2021 (non-final
coins). Portfolio creation's question, measured here as evidence for the workflow's premise.
  VENV runs/reasoning_e2e/premise_measure.py OUT.jsonl KEY [KEY ...]"""
import copy, json, sys
from pathlib import Path
import pandas as pd
STEPS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(STEPS / "reasoning/judge/helper")); sys.path.insert(0, str(STEPS / "common"))
import judge as J, portfolio_book as pb, update as up, coins as coin_rules
END, EPS = pd.Timestamp("2021-12-31"), (0.02, 0.05)

def cut(B):
    day = B.R.index.get_level_values("day"); coin = B.R.index.get_level_values("coin").str[:-3]
    m = (day <= END) & (~coin.isin(coin_rules.FINAL))
    B.R, B.P, B.T = B.R[m], B.P[m], B.T[m]
    B.coin, B.m, B.engine, B.unit = B.coin[m], B.m[m], B.engine[m], B.unit[m]

def pts(a, b, k):
    return round(100 * (b[k] - a[k]), 2)

out = Path(sys.argv[1])
base = pb.Book(J.ACCOUNT)
keys, w0 = list(base.weights), dict(base.weights)
for k in sys.argv[2:]:
    B = copy.deepcopy(base)
    J.join_candidate(B, k)
    w5 = J.rule5(up.cells(B.rows, keys + [k]), keys + [k])
    res = {"key": k, "weight by rule 5": round(w5.get(k, 0), 4)}
    for span, BB in (("all years", B), ("2016-2021", None)):
        if BB is None:
            BB = copy.deepcopy(B); cut(BB)
        a = J.evaluate(BB, w0, None, pb, "2019-01-01" if span == "2016-2021" else None)
        r = {}
        if k in w5:
            b = J.evaluate(BB, w5, None, pb, "2019-01-01" if span == "2016-2021" else None)
            r["rule 5"] = {"gain": pts(a, b, "yearly_accepted_all"), "gain, later part": pts(a, b, "yearly_accepted_judge"),
                           "worst fall": [round(a["factors_fall"], 4), round(b["factors_fall"], 4)], "helps": not J.row_helps(b, a)}
        for e in EPS:
            b = J.evaluate(BB, {**w0, k: e}, None, pb, "2019-01-01" if span == "2016-2021" else None)
            r[f"marginal {e}"] = {"gain": pts(a, b, "yearly_accepted_all"), "gain, later part": pts(a, b, "yearly_accepted_judge"),
                                  "worst fall": [round(a["factors_fall"], 4), round(b["factors_fall"], 4)]}
        res[span] = r
    with out.open("a") as fh:
        fh.write(json.dumps(res) + "\n")
    print(k.split("__")[1][:50], json.dumps({s: {m: v["gain"] for m, v in res[s].items()} for s in ("all years", "2016-2021")}))
