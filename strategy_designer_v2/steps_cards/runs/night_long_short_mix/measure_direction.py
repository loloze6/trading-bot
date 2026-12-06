"""Night long/short mix, question B (runs/NIGHT_LONG_SHORT_MIX_RUN.md): v8's direction read box by box.

  /home/user/venv/bin/python runs/night_long_short_mix/measure_direction.py

The direction's own numbers (need, supply, score: portfolio_analysis/v8/direction.json; the failed tries and the
ranked score: common/target_box.py, read now with v8's candidates) and, beside them for reading only: the coins' mean
return in the box, the money a perfect long or a perfect short would have taken (each coin-day's rise, or fall, counted
as a contribution is: divided by the day's coins), the need on the falling windows only, v8's strategies placed there.
Writes direction_boxes.csv beside it.
Why this cannot leak: reads finished records after the fact; a coin-day's box is the regime at the previous close.
"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd

STEPS = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
for p in ("orchestration/combine/helper", "orchestration/portfolio_analysis/helper", "common"):
    sys.path.insert(0, str(STEPS / p))
import update as up, analyse_portfolio as A, target_box as TB  # noqa: E402
from regime import REGIMES  # noqa: E402

V = "v8"
d = json.loads((STEPS / "orchestration/portfolio_analysis" / V / "direction.json").read_text())
port = json.loads((STEPS / "orchestration/combine/portfolios" / V / "portfolio.json").read_text())
failed = TB.failed_tries(STEPS, candidates=port["candidates"])
rank = {(r["regime"], r["side"]): r for r in TB.ranking(d["table"], failed)}

p, rows, weights = A.version(V)
c = A.contributions(weights, rows)
wday = c.groupby("day").w.first()
hcd = A.holding_by_coin_day(weights, rows, c, wday, [])
per = A.periods(pd.DataFrame({"day": wday.index, "ret": 0.0, "w": wday.to_numpy()}), up.holding(weights, rows), A.rule_bars())
falling = {x["window"] for x in per if x["holding_return"] is not None and x["holding_return"] < -0.10}
n = c.groupby("day").coin.nunique()
h = hcd[hcd.regime.notna()].copy()
h["x"] = 100 * h.hold / h.day.map(n)
out = []
for reg in REGIMES:
    hr = h[h.regime == reg]
    for s in ("long", "short"):
        sign = 1 if s == "long" else -1
        r = rank[(reg, s)]
        out.append({"box": f"{reg} {s}", "need": r["need"], "supply": r["supply"], "score": r["score"],
                    "failed_tries": r["failed"], "ranked": r["ranked"],
                    "coin_days": len(hr), "coins_mean_bps_day": round(1e4 * hr.hold.mean(), 1),
                    "up_days_share": round(float((hr.hold > 0).mean()), 3),
                    "perfect_side_points": round(float(hr.x.clip(lower=0).sum() if s == "long" else (-hr.x).clip(lower=0).sum()), 1),
                    "need_falling_windows": round(sign * float(hr[hr.w.isin(falling)].x.sum()), 1),
                    "need_other_windows": round(sign * float(hr[~hr.w.isin(falling)].x.sum()), 1),
                    "supply_falling_windows": round(float(100 * c[(c.group == f"{reg} {s}") & c.w.isin(falling)].contribution.sum()), 1),
                    "v8_strategies_placed": port["box_counts"].get(f"{reg} {s}", 0)})
D = pd.DataFrame(out).sort_values("ranked", ascending=False)
D.to_csv(OUT / "direction_boxes.csv", index=False)
print("falling windows:", sorted(falling)); print(D.to_string())
