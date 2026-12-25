"""Dig 18, pull: would test 3's joined records (made 22-23 December, now gone) have had holes for want of dates? A count, no backtest.   STUDY_CACHE=/root/study_cache VENV_PYTHON -W ignore pull/test3_count.py   -> pull/tables/test3_count.csv
42 strategies (v28's 36, v8's 15, 9 shared), the 24 live coins, windows 1 to 32: the engine's own rule (common_record.coin_windows, the plan's warm-up) on the joined price files. Its answer is the one the records were run by: run, or left out with a reason. A reason "the dates were not fetched" is the hole looked for.
Why this can't leak: reads the dates of the price files only."""
import os, sys, warnings; warnings.filterwarnings("ignore"); os.environ["PRICE_SERIES"] = "joined"; sys.argv = ["complete.py", "joined"]
import json; from collections import Counter; from pathlib import Path; import pandas as pd; sys.path.insert(0, str(Path(__file__).resolve().parent)); import complete as C
assert C.cn.PRICE_SERIES == "joined"; S = C.jo.STEPS; V = S / "orchestration/combine/portfolios"; b = {v: {x["key"] for x in json.loads((V / v / "portfolio.json").read_text())["books"]} for v in ("v8", "v28")}; coins = [c[:-3] for c in json.loads((V / "v28/path_to_live.json").read_text())["2"]["live_coins"]]; assert len(coins) == 24 and len(b["v8"] | b["v28"]) == 42; R = []
for k in sorted(b["v8"] | b["v28"]):
    r = C.ROWS[k]; z = C.reasons(r, coins)
    for c in coins:
        keep, left = z[c]; why = {i: str(t).split(":")[0] for t, l in left.items() for i in l}
        for i in range(1, 33): R.append((k, r["bar"], c, i, "2016-21" if C.W[i - 1]["test"]["end"] <= "2021-12-31" else "2022-26", "run" if i in keep else why.get(i, "NO REASON")))
R = pd.DataFrame(R, columns="strategy bar coin window years answer".split()); assert len(R) == 42 * 24 * 32; g = R.groupby(["years", "bar", "answer"]).size().unstack("answer").fillna(0).astype(int); g.to_csv(C.HERE / "tables/test3_count.csv"); print(g.to_string()); print(R.groupby(["years", "answer"]).size().to_string())
R.to_csv("/root/pull/test3_runs.csv.gz", index=False); q = R[R.answer.str.contains("not fetched") | (R.answer == "NO REASON")]; print("for want of dates or no reason:", len(q)); print(q.groupby(["years", "coin", "bar", "window"]).size().head(40).to_string())
