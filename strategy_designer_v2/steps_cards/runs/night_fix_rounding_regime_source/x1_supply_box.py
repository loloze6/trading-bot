"""X1 (NIGHT_FIX_ROUNDING_REGIME_SOURCE_RUN.md), to name, not to fix: with fix (2) the need reads the coin's daily
regime; the supply keeps each book's own reading (contribution.md). On v11's books: how many contributions (book,
coin, day) sit in a box whose regime differs from the coin's daily regime at the previous close, by bar size, and the
supply's points on them.

  VENV_PYTHON runs/night_fix_rounding_regime_source/x1_supply_box.py      writes x1_supply_box.json
Why this cannot leak: finished records read after the fact.
"""
import json, sys
from pathlib import Path
import pandas as pd
HERE = Path(__file__).resolve().parent; STEPS = HERE.parents[1]
for p in ("orchestration/combine/helper", "orchestration/portfolio_analysis/helper", "common"):
    sys.path.insert(0, str(STEPS / p))
import update as up, analyse_portfolio as A, boxes as bx  # noqa: E402

_, rows, weights = A.version("v11")
c = A.contributions(weights, rows)
c["bar"] = c.key.str.rsplit("_", n=1).str[-1]
c["daily"] = None
for coin, g in c.groupby("coin"):
    c.loc[g.index, "daily"] = bx.daily_regimes(coin, g.day - pd.Timedelta(days=1))
inbox = c[~c.group.isin([A.NO_BOX, A.NO_POSITION])]
inbox = inbox.assign(differs=inbox.regime.astype(str) != inbox.daily.astype(str))
out = {}
for bar, g in inbox.groupby("bar"):
    out[bar] = {"contributions_in_a_box": len(g), "whose_regime_differs_from_the_daily": int(g.differs.sum()),
                "share": round(float(g.differs.mean()), 4),
                "supply_points_on_them": round(float(100 * g.contribution[g.differs].sum()), 2),
                "supply_points_in_boxes": round(float(100 * g.contribution.sum()), 2)}
(HERE / "x1_supply_box.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))
