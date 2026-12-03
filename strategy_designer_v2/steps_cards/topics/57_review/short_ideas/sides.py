"""Short ideas, a picture (runs/SHORT_IDEAS_PICTURE_RUN.md), question 1: every tried idea's side read from its record,
and tried / confirmed / paying / in v8 by side and by the regime its plan names. A one-off reading; no backtest.

  VENV_PYTHON topics/57_review/short_ideas/sides.py STEPS_ALL OUT_JSON

STEPS_ALL: a folder laid out as steps_cards/ whose stage folders hold every run (the working tree's, and the night's
four runs read from their branches). Reads only committed summaries: forecast_distribution.csv, step 5 and step 6
result.json, plans, ideas. The final coins are skipped."""
import json, sys
from collections import Counter, defaultdict
from pathlib import Path

import pandas as pd

STEPS = Path(sys.argv[1])
sys.path.insert(0, str(STEPS / "orchestration" / "portfolio_analysis" / "helper"))
sys.path.insert(0, str(STEPS / "common"))
import analyse_portfolio as A  # noqa: E402

FINAL = {"XLMUSD", "SOLUSD", "DASHUSD", "UNIUSD", "LINKUSD", "FETUSD", "SHIBUSD"}
SHORT_BINS = {"lt_-15", "-15_-10", "-10_-5"}       # forecast <= -5
LONG_BINS = {"5_10", "10_15", "gt_15"}              # forecast > 5


def bars_by_side(bt):
    s = l = 0
    for f in bt.glob("*/w*/forecast_distribution.csv"):
        if f.parent.parent.name in FINAL:
            continue
        d = pd.read_csv(f)
        s += int(d[d["bin"].isin(SHORT_BINS)].count_final_forecast.sum())
        l += int(d[d["bin"].isin(LONG_BINS)].count_final_forecast.sum())
    return s, l


def side_of(s, l):
    if s + l == 0:
        return "none"
    sh = s / (s + l)
    return "short" if sh >= 0.8 else "long" if sh <= 0.2 else "both"


def main():
    v8 = {b["key"] for b in json.loads((STEPS / "orchestration/combine/portfolios/v8/portfolio.json").read_text())["books"]}
    reg = {b["key"]: b for b in json.loads((STEPS / "orchestration/ideas_similarities_check/register/books.json").read_text())}
    rows = []
    for t in A.tried_ideas(STEPS):
        bt = STEPS / "04_backtest" / t["run"] / "backtests" / t["id"]
        s, l = bars_by_side(bt)
        chk = STEPS / "06_profitability" / t["run"] / "checks" / t["id"] / "result.json"
        paying = chk.exists() and json.loads(chk.read_text()).get("status") == "profitable enough"
        key = f"{t['run']}__{t['id']}"
        rows.append({"run": t["run"], "id": t["id"], "verdict": t["verdict"], "regime": t["regime"],
                     "declared_side": t["side"], "register_side": reg.get(key, {}).get("side"),
                     "short_bars": s, "long_bars": l, "short_share": round(s / (s + l), 4) if s + l else None,
                     "side": side_of(s, l), "confirmed": t["verdict"] == "confirmed", "paying": paying,
                     "in_v8": key in v8})
    Path(sys.argv[2]).write_text(json.dumps(rows, indent=0) + "\n")
    print(len(rows), Counter(r["side"] for r in rows))


if __name__ == "__main__":
    main()
