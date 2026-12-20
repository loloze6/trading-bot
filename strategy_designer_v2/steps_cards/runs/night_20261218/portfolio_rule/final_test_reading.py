"""Stage 5's reading: the two versions of the final test on the final group (ICP, CVX, QNT, MANA), side by side:
Sharpe, yearly, worst fall, holding, the yearly return at a 20 % worst fall, window by window (each version at its own
scale over the whole span) with the luck of a coin toss, and by year.
  VENV_PYTHON runs/night_20261218/portfolio_rule/final_test_reading.py
Why this cannot leak: it reads the finished final records after the test; it chooses nothing."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import binom
HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[2]
sys.path.insert(0, str(STEPS / "orchestration" / "combine" / "helper"))
import combine as cb, update as up  # noqa: E402

G = "final_ICP-CVX-QNT-MANA"
rec = json.loads((STEPS / "orchestration" / "combine" / "final_tests" / f"{G}.json").read_text())
rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
out, series = {"group": G, "status": rec["status"]}, {}
for v in rec["versions"]:
    w = rec["by_version"][v]["books"]
    d, _ = cb.portfolio(w, rows, G)
    hold = up.holding(w, rows, G)
    same = d.index.intersection(hold.index); d, hold = d.loc[same], hold.loc[same]
    series[v] = d
    a = up.at_fall(d)
    out[v] = {"strategies": len(w), "days": len(d), "from": f"{d.index.min():%Y-%m-%d}", "to": f"{d.index.max():%Y-%m-%d}",
              **{k: x for k, x in cb.stats(d).items() if k in ("sharpe", "yearly", "worst_fall")},
              "holding_sharpe": cb.stats(hold)["sharpe"], "at_20pct": a,
              "by_year_sharpe": {str(y): round(float(cb.sharpe(g)), 2) for y, g in d.groupby(d.index.year)}}
# windows: the common windows (research_2016.json); each version at its own scale over the whole span
wins = json.loads((STEPS / "04_backtest" / "windows" / "research_2016.json").read_text())
wl = wins["windows"] if isinstance(wins, dict) else wins
def window_of(day):
    for i, x in enumerate(wl, 1):
        s, e = pd.Timestamp(x["test"]["start"]), pd.Timestamp(x["test"]["end"])
        if s <= day <= e:
            return i
    return None
a, b = rec["versions"]
ka, kb = up.at_fall(series[a])["scale"], up.at_fall(series[b])["scale"]
wa = (1 + ka * series[a]).groupby([window_of(x) for x in series[a].index]).prod() - 1
wb = (1 + kb * series[b]).groupby([window_of(x) for x in series[b].index]).prod() - 1
j = wa.index.intersection(wb.index); won = int((wb[j] > wa[j]).sum())
out["windows"] = {"of": len(j), f"{b} above {a}": won, "luck": round(float(binom.sf(won - 1, len(j), 0.5)), 3),
                  "by_window": {int(k): [round(float(wa[k]), 4), round(float(wb[k]), 4)] for k in j}}
print(json.dumps(out, indent=1, default=str)); (HERE / "final_test_reading.json").write_text(json.dumps(out, indent=1, default=str))
