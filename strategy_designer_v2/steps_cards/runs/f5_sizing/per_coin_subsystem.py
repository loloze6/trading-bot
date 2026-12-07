"""F5, the operator's design (2026-12-07): each coin's money at 2 % a day; the combined forecast per coin at an average
absolute 10; a portfolio factor for the correlation only. Measured on v8's common records: per coin, the daily volatility of
its combined return (sum over strategies of weight x the strategy's return), the combined forecast (sum of weight x
forecast) and its average absolute value over all days and over the days it is not 0; the portfolio's daily volatility.

  VENV_PYTHON per_coin_subsystem.py
"""
import json, math, sys
from pathlib import Path
import pandas as pd

STEPS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(STEPS / "orchestration/combine/helper"))
import combine as cb
v8 = json.loads((STEPS / "orchestration/combine/portfolios/v8/portfolio.json").read_text())
rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
ret, _ = cb.per_coin({b["key"]: b["weight"] for b in v8["books"]}, rows, "common")    # per coin-day, rule 6
coin_vol = ret.groupby(level="coin").std()
fc = []
for b in v8["books"]:
    run, i = b["key"].split("__", 1)
    d = pd.read_csv(STEPS / "04_backtest" / run / "common/backtests" / i / "chart_bars.csv.gz",
                    usecols=["coin", "timestamp", "forecast"])
    d["day"] = pd.to_datetime(d.timestamp).dt.normalize()
    d = d.groupby(["coin", "day"]).forecast.last()
    fc.append(d * b["weight"])
F = pd.concat(fc, axis=1).fillna(0).sum(axis=1)
day = ret.groupby(level="day").mean()
out = {"coin_daily_vol_median": round(coin_vol.median(), 5), "coin_daily_vol_range": [round(coin_vol.min(), 5), round(coin_vol.max(), 5)],
       "combined_forecast_mean_abs_all_days": round(F.abs().mean(), 3),
       "combined_forecast_mean_abs_nonzero_days": round(F[F.abs() > 1e-9].abs().mean(), 3),
       "share_of_coin_days_with_a_forecast": round((F.abs() > 1e-9).mean(), 3),
       "portfolio_daily_vol": round(day.std(), 5),
       "mean_coin_vol_over_portfolio_vol": round(coin_vol.mean() / day.std(), 2)}
(Path(__file__).resolve().parent / "per_coin_subsystem.json").write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps(out, indent=1))
