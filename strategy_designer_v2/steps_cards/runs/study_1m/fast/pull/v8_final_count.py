"""Dig 18, pull: are the records of v8's final test (2-3 December 2026, spot prices, 7 coins, that group is spent) whole by today's rule? A count, no backtest, no gain read.   STUDY_CACHE=/root/study_cache VENV_PYTHON -W ignore pull/v8_final_count.py   -> pull/tables/v8_final_count.csv
Asked: common_record.coin_windows today (the plan's own warm-up, today's price files). Present and the reasons of that time: each record's committed run.md (its window tables' first column and its "left out" and "not run" lines).   Why this can't leak: counts names of windows."""
import os, sys, re, warnings; warnings.filterwarnings("ignore"); os.environ["PRICE_SERIES"] = "spot"; sys.argv = ["complete.py", "spot"]
import json; from pathlib import Path; import pandas as pd; sys.path.insert(0, str(Path(__file__).resolve().parent)); import complete as C
S = C.jo.STEPS; G = "final_XLM-SOL-DASH-UNI-LINK-FET-SHIB"; coins = "XLM SOL DASH UNI LINK FET SHIB".split(); assert not set(coins) & {"ICP", "CVX", "QNT", "MANA"}; R = []; no = []
for b in json.loads((S / "orchestration/combine/portfolios/v8/portfolio.json").read_text())["books"]:
    r = C.ROWS[b["key"]]; f = S / "04_backtest" / r["run"] / G / "backtests" / r["id"] / "run.md"
    if not f.exists(): no.append(b["key"]); continue
    z = C.reasons(r, coins); P = re.split(r"(?m)^- (?=[A-Z0-9]+USD: )", f.read_text())[1:]; T = {p.split("USD:")[0]: p for p in P}
    for c in coins:
        t = T.get(c, ""); ran = {int(x) for x in re.findall(r"(?m)^\| w(\d+) \|", t)}; then = {}; h = t.split("\n")[0]
        for ws, why in re.findall(r"((?:w\d+(?:, )?)+) \(([^)]*)\)", h):
            for x in re.findall(r"w(\d+)", ws): then[int(x)] = re.sub(r"\d+", "N", why.split(":")[0]) + (" (" + why.split(": ")[1] + ")" if ": " in why else "")
        for x, why in re.findall(r"(?m)^- w(\d+) not run: ([^\n]*)", t): then[int(x)] = "not run: " + why[:80]
        for i in range(1, 33): keep = i in z[c][0]; R.append((b["key"], r["bar"], c, i, "2016-21" if C.W[i - 1]["test"]["end"] <= "2021-12-31" else "2022-26", keep, i in ran, then.get(i, "nothing said")))
R = pd.DataFrame(R, columns="strategy bar coin window years asked present then".split()); R["state"] = ["present" if p and a else "present, not asked today" if p else "ABSENT WITHOUT A REASON" if a else "absent, valid reason" for a, p in zip(R.asked, R.present)]; R.to_csv(C.HERE / "tables/v8_final_count.csv", index=False)
print("strategies", R.strategy.nunique(), "without a record", no); print(R.groupby(["years", "state"]).size().unstack().fillna(0).astype(int).to_string()); q = R[R.state.str.startswith("ABSENT")]; print(q.groupby(["then", "years", "bar"]).size().to_string()); print(q.groupby(["coin", "years"]).size().unstack().fillna(0).astype(int).to_string()); print("strategies touched", q.strategy.nunique(), "| windows", q.groupby(["coin", "window"]).size().to_dict())
