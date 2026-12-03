"""REPLAY_FOLLOWUP, the pandas exposure: the places that join daily series side by side (concat axis=1, inner joins,
index unions and intersections), run on fixed inputs; their outputs written to OUT.json, to be compared between two
interpreters (the pinned venv, pandas 2.3.3; the system Python, pandas 3.0.5).
  PYTHON exposure.py OUT.json
A: combine's rules 1 to 5 on v6's 133 candidates (update.select: the box reader, rule 4's inner join of daily returns)
   and update.measure on v6's stored weights (combine.per_coin's join, coin_days' union, holding's intersection);
B: the register's book returns (book_returns.book_returns, the same side-by-side join as step 6's) on 12 v6 candidates'
   common records (their chart files); C: ideas_similarities_check.compare on 10 pairs of register books' daily returns.
D: the portfolio's analysis of v6, written to OUT_analysis/."""
import json, sys
from pathlib import Path
import pandas as pd
STEPS = Path(__file__).resolve().parents[2]
for p in ("orchestration/combine/helper", "orchestration/portfolio_analysis/helper", "orchestration/ideas_similarities_check/helper"):
    sys.path.insert(0, str(STEPS / p))
import update as up, combine as cb  # noqa: E402
import book_returns as BR  # noqa: E402
import ideas_similarities_check as ISC  # noqa: E402
import analyse_portfolio as A  # noqa: E402
out = Path(sys.argv[1])
res = {"pandas": pd.__version__}
p6 = json.loads((up.PORTFOLIOS / "v6" / "portfolio.json").read_text())
rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
_, weights, boxes, crowd, log = up.select(p6["candidates"], rows)
res["A_select"] = {"weights": {k: round(w, 12) for k, w in sorted(weights.items())}, "left_out": sorted(log)}
res["A_measure_v6"] = up.measure({b["key"]: b["weight"] for b in p6["books"]}, rows)
res["B_book_returns"] = {}
for k in p6["candidates"][:12]:
    br = BR.book_returns(up.record_dir(rows[k]), "1d")
    res["B_book_returns"][k] = {"rows": len(br), "book_sum": round(float(br.book.sum()), 12), "hold_sum": round(float(br.hold.sum()), 12)}
daily = {k: (lambda s: s.set_axis(pd.to_datetime(s.index)))(cb.daily(k)) for k in p6["candidates"][:11]}
ks = list(daily)
res["C_compare"] = {f"{a} | {b}": str(ISC.compare(daily[a], daily[b], 24)) for a, b in zip(ks, ks[1:])}
out.write_text(json.dumps(res, indent=1, default=str) + "\n")
A.FUNC = out.parent
A.analyse("v6", out_dir=out.with_name(out.stem + "_analysis"))
print("written", out)
