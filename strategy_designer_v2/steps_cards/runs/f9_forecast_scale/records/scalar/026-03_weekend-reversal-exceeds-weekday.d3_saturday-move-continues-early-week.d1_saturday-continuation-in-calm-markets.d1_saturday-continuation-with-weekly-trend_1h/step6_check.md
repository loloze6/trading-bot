---
backtest: 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.8499 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.009322 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.7616 | above 0 | yes |
| Calmar | 0.4919 | above 0.75 | no |
| Trades per day | 0.08728 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.477 % |
| Yearly return | +7.6 % (over 10.26 years) |
| Days in a position | 14 % of the days of the regime |
| Mean daily return, on days in a position | 15.12 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 391 |

- Decided by: failed: Calmar
Record: `steps_cards/../../../../../tmp/f9/scalar/steps/04_backtest/retest_weekend_run/common/backtests/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
