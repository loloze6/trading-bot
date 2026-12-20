"""The designer's question 2 (03:15 UTC): the gap between the final coins (+8 to +12 % at a 20 % fall) and the research
coins (+41 to +60 %): how much is the coins, how much the dates? The two final-test versions on the 25 research coins
over the final test's own dates (2021-01-02 to 2026-08-31), as built (in sample) and honest (the judge's walk-forward
series, the same dates); beside them the final coins and the research coins' whole span.
  VENV_PYTHON runs/night_20261218/portfolio_rule/q2_like_for_like.py
Why this cannot leak: it reads finished records and series after the fact; it chooses nothing."""
import json, sys
from pathlib import Path
import pandas as pd
HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[2]
sys.path.insert(0, str(STEPS / "orchestration" / "combine" / "helper"))
import combine as cb, update as up  # noqa: E402
G = "final_ICP-CVX-QNT-MANA"
A, B = pd.Timestamp("2021-01-02"), pd.Timestamp("2026-08-31")
rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
honest = pd.read_csv(HERE / "stage4_parts.daily.csv.gz", index_col=0, parse_dates=True)
names = {"a1218_today": "today", "a1218_distinct_bets": "distinct_bets"}


def fig(d):
    d = d.dropna(); a = up.at_fall(d)
    return {"sharpe": round(float(cb.sharpe(d)), 2), "at_20pct": a["yearly"] if a else None, "days": len(d)}


out = {}
for v, rule in names.items():
    w = {b["key"]: b["weight"] for b in json.loads((cb.FUNC / "portfolios" / v / "portfolio.json").read_text())["books"]}
    fin, _ = cb.portfolio(w, rows, G)
    com, _ = cb.portfolio(w, rows, up.COMMON)
    hfin = up.holding(w, rows, G); hcom = up.holding(w, rows, up.COMMON)
    h = honest[rule]
    out[v] = {"final coins, 2021-01 to 2026-08 (as built)": fig(fin[(fin.index >= A) & (fin.index <= B)]),
              "research coins, 2021-01 to 2026-08, as built (in sample)": fig(com[(com.index >= A) & (com.index <= B)]),
              "research coins, 2021-01 to 2026-08, honest (walk-forward)": fig(h[(h.index >= A) & (h.index <= B)]),
              "research coins, 2018-04 to 2026-08, honest": fig(h),
              "research coins, 2016 to 2026, as built": fig(com),
              "holding: final coins / research coins, 2021-01 to 2026-08 (Sharpe)":
                  [round(float(cb.sharpe(hfin[(hfin.index >= A) & (hfin.index <= B)])), 2), round(float(cb.sharpe(hcom[(hcom.index >= A) & (hcom.index <= B)])), 2)]}
print(json.dumps(out, indent=1)); (HERE / "q2_like_for_like.json").write_text(json.dumps(out, indent=1))
