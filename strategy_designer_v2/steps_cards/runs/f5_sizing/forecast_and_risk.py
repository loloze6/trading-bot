"""F5 (sizing), measured on v8's common records (the 25 portfolio coins, research windows): per strategy, the forecast's
average absolute value and spread, the allocation, and whether its volatility targeting is respected (realised
volatility of its daily returns while in a position, against target x |forecast| / 10). Then the portfolio: its daily
volatility, its money in use and its largest exposure on one coin. Writes forecast_and_risk.json here.

  VENV_PYTHON forecast_and_risk.py
"""
import json, math
from pathlib import Path
import numpy as np, pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
TARGET = 0.382099                     # every v8 config's sizing target_annual_vol (portfolios/v8_20coins on master)
v8 = json.loads((STEPS / "orchestration/combine/portfolios/v8/portfolio.json").read_text())
out, frames = {"strategies": []}, []
for b in v8["books"]:
    run, i = b["key"].split("__", 1)
    d = pd.read_csv(STEPS / "04_backtest" / run / "common/backtests" / i / "chart_bars.csv.gz")
    d["ret"] = d.groupby(["coin", "window"]).value.pct_change()
    d["alloc"] = d["forecast"] / 10                                 # the unsized signal on the allocation scale
    held = d[d.position.abs() > 1e-9]
    act = d[d.forecast.abs() > 1e-9]
    per_year = {"1h": 8760, "4h": 2190}.get(i.rsplit("_", 1)[-1], 365)
    nxt = d.groupby(["coin", "window"]).ret.shift(-1)              # the return earned by the position held at this close
    # the forecast a held position was opened on: a forecast fires, the position is held its holding period
    carried = d.forecast.where(d.forecast.abs() > 1e-9).groupby([d.coin, d.window]).ffill()
    h = d.assign(next=nxt, carried=carried)[d.position.abs() > 1e-9].dropna(subset=["next"])
    realised = h.next.std() * math.sqrt(per_year)
    expected = TARGET * (h.carried.abs() / 10).clip(upper=2).mean()
    out["strategies"].append({
        "book": i[:60], "weight": b["weight"], "coin_days": len(d),
        "share_of_days_active": round(len(act) / len(d), 3),
        "mean_abs_forecast_all_days": round(d.forecast.abs().mean(), 2),
        "mean_abs_forecast_active_days": round(act.forecast.abs().mean(), 2),
        "std_forecast_active_days": round(act.forecast.std(), 2),
        "max_abs_forecast": round(d.forecast.abs().max(), 2),
        "mean_abs_position_held_days": round(held.position.abs().mean(), 3),
        "realised_annual_vol_held": round(realised, 3),
        "expected_annual_vol_held": round(expected, 3),
        "realised_over_expected": round(realised / expected, 2) if expected else None})
    frames.append(d.assign(w=b["weight"], book=i)[["book", "coin", "timestamp", "w", "position", "ret"]])
a = pd.concat(frames)
a["wpos"] = a.w * a.position.abs()
per_coin_day = a.groupby(["timestamp", "coin"]).wpos.sum()           # the coin's slice: sum of weight x |position|
n = a.coin.nunique()
day = per_coin_day.groupby(level="timestamp").sum() / n             # gross money in use, share of the account
out["portfolio"] = {"coins": n, "money_in_use_mean": round(day.mean(), 3), "money_in_use_p99": round(day.quantile(.99), 3),
                    "money_in_use_max": round(day.max(), 3),
                    "one_coin_slice_max": round(per_coin_day.max(), 3),
                    "one_coin_share_of_account_max": round(per_coin_day.max() / n, 3)}
import sys
sys.path.insert(0, str(STEPS / "orchestration/combine/helper"))
import combine as cb
rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
ret, _ = cb.per_coin({b["key"]: b["weight"] for b in v8["books"]}, rows, "common")
pday = ret.groupby(level="day").mean()
out["portfolio"].update({"daily_vol": round(pday.std(), 5), "annual_vol": round(pday.std() * math.sqrt(365), 4),
                         "days": len(pday)})
(HERE / "forecast_and_risk.json").write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps(out, indent=1))
