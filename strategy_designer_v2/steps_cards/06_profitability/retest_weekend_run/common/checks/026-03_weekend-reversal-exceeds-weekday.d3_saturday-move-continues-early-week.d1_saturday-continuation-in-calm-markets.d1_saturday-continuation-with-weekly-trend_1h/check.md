---
backtest: 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.8527 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.01216 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.7643 | above 0 | yes |
| Calmar | 0.4959 | above 0.75 | no |
| Trades per day | 0.08707 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.471 % |
| Yearly return | +7.5 % (over 10.26 years) |
| Days in a position | 14 % of the days of the regime |
| Mean daily return, on days in a position | 15.01 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 391 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/retest_weekend_run/common/backtests/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
