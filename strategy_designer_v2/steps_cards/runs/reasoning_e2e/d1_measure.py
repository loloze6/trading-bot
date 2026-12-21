"""D1's test (runs/REASONING_E2E_NIGHT_RUN.md): for each paying register book not held in v8, with a common record,
(a) the judge's measure on the layer's window (2016-2021, non-final coins) with and without it, and (b) its own result
in the explore half's three deepest falls of v8 (the judge's list). Does (b) >= 0 tell the ones that help?
  VENV runs/reasoning_e2e/d1_measure.py SHARD NSHARDS OUT.jsonl"""
import copy, json, sys
from pathlib import Path
import numpy as np, pandas as pd
STEPS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(STEPS / "reasoning/judge/helper")); sys.path.insert(0, str(STEPS / "common"))
import judge as J, portfolio_book as pb, update as up, coins as coin_rules
END = pd.Timestamp("2021-12-31")
FALLS = [("2016-06-16", "2016-06-22"), ("2017-01-04", "2017-01-11"), ("2017-03-16", "2017-03-18")]

def cut(B):
    day = B.R.index.get_level_values("day"); coin = B.R.index.get_level_values("coin").str[:-3]
    m = (day <= END) & (~coin.isin(coin_rules.FINAL))
    B.R, B.P, B.T = B.R[m], B.P[m], B.T[m]
    B.coin, B.m, B.engine, B.unit = B.coin[m], B.m[m], B.engine[m], B.unit[m]

def in_falls(B, key):
    r = B.R[key].dropna()
    r = r[r.index.get_level_values("day") <= END]
    d = r.groupby(level="day").mean()
    return [round(100 * float(d[(d.index > pd.Timestamp(a)) & (d.index <= pd.Timestamp(b))].sum()), 2) for a, b in FALLS]

shard, n, out = int(sys.argv[1]), int(sys.argv[2]), Path(sys.argv[3])
base = pb.Book(J.ACCOUNT)
keys, w0 = list(base.weights), dict(base.weights)
done = {json.loads(l)["key"] for l in out.read_text().splitlines()} if out.exists() else set()
B0 = copy.deepcopy(base); cut(B0)
a = J.evaluate(B0, w0, None, pb, "2019-01-01")
for i, (k, row) in enumerate(sorted(base.rows.items())):
    if i % n != shard or k in keys or k in done or row.get("kind") != "paying":
        continue
    try:
        B = copy.deepcopy(base)
        J.join_candidate(B, k)
        w = J.rule5(up.cells(B.rows, keys + [k]), keys + [k])
        if k not in w:
            res = {"key": k, "note": "no box: no weight"}
        else:
            cut(B)
            b = J.evaluate(B, w, None, pb, "2019-01-01")
            res = {"key": k, "falls": in_falls(B, k), "gain": round(100 * (b["yearly_accepted_all"] - a["yearly_accepted_all"]), 2),
                   "gain_2019_21": round(100 * (b["yearly_accepted_judge"] - a["yearly_accepted_judge"]), 2),
                   "fall": [a["factors_fall"], b["factors_fall"]], "helps": not J.row_helps(b, a)}
    except SystemExit as e:
        res = {"key": k, "note": str(e)}
    except Exception as e:
        res = {"key": k, "note": f"error: {e}"}
    with out.open("a") as fh:
        fh.write(json.dumps(res) + "\n")
