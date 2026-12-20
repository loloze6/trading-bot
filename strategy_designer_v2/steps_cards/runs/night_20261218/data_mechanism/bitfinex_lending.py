"""Stage (d), series #38: Bitfinex's dollar lending rate, the price of leverage (record:
runs/NIGHT_20261218_DATA_MECHANISM_RUN.md).

History: Bitfinex's public daily candles of the 30-day dollar loan (`candles/trade:1D:fUSD:p30/hist`), from its first
day: first and last day, the days missing. Quality: no second source of this rate exists; what is measured is whether it
moves with leverage demand on our market: its weekly mean against the mean daily funding of the 19 portfolio coins
(local_data's funding files: Binance's stand-in before 2025-12-10, Kraken's after), 2020 on: the correlation of levels
and of weekly changes (information, no pass or fail: it is a series of its own, not a stand-in).

  VENV_PYTHON -I .../bitfinex_lending.py      -> bitfinex_lending.json   (public endpoint, no key)
Why this cannot leak: it reads published past rates; no decision reads it.
"""
import json, time, urllib.request
from pathlib import Path
import pandas as pd
HERE = Path(__file__).resolve().parent
BOT = HERE.parents[4] / "trading-bot"
FINAL = {"XLMUSD", "SOLUSD", "UNIUSD", "LINKUSD", "SHIBUSD"}
url = "https://api-pub.bitfinex.com/v2/candles/trade:1D:fUSD:p30/hist?limit=10000&sort=1&start=1451606400000"
with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "research-data-check/1.0"}), timeout=60) as r:
    d = json.load(r)
f = pd.Series({pd.Timestamp(x[0], unit="ms"): x[2] for x in d}).sort_index()     # [time, open, close, high, low, vol]
days = pd.date_range(f.index[0], f.index[-1], freq="D")
coins = [c for c in json.loads((BOT / "portfolios/v8_24coins/portfolio.json").read_text())["coins"] if c not in FINAL]
fund = pd.concat([pd.read_csv(BOT / f"local_data/krakenfutures_{c}_funding_1h.csv", parse_dates=["timestamp"])
                  .set_index("timestamp")["funding_rate"].resample("D").mean() * 24 for c in coins], axis=1).mean(axis=1)
w = pd.concat({"fusd": f.resample("W").mean(), "fund": fund.resample("W").mean()}, axis=1).dropna()["2020-01":]
res = {"first": str(f.index[0].date()), "last": str(f.index[-1].date()), "days": len(f),
       "missing_days": len(days) - len(f), "median_rate_a_year_pct": {str(y): round(float(v.median() * 365 * 100), 1)
                                                                       for y, v in f.groupby(f.index.year)},
       "weeks": len(w), "weekly_level_corr_with_funding": round(float(w.corr().iloc[0, 1]), 3),
       "weekly_change_corr_with_funding": round(float(w.diff().corr().iloc[0, 1]), 3)}
print(res)
(HERE / "bitfinex_lending.json").write_text(json.dumps(res, indent=1))
