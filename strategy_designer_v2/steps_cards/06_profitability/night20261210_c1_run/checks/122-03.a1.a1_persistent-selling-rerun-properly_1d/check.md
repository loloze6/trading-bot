---
backtest: 122-03.a1.a1_persistent-selling-rerun-properly_1d
data: XRP, ADA, ZEC, INJ, FIL, DOGE, BTC, AVAX, TRX, BCH, LTC, ETH as XRPUSD, ADAUSD, ZECUSD, INJUSD, FILUSD, DOGEUSD, BTCUSD, AVAXUSD, TRXUSD, BCHUSD, LTCUSD, ETHUSD; 1d bars; windows research_2016, data use 2
regime: falling
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0 | above 0 | no |
| Sharpe minus holding's Sharpe | -0.2467 | above 0 | no |
| Lowest Sharpe, one window left out | 0 | above 0 | no |
| Calmar | 0 | above 0.75 | no |
| Trades per day | 0 | at least 0.01 | no |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.000 % |
| Yearly return | +0.0 % (over 6.99 years) |
| Days in a position | 0 % of the days of the regime |
| Mean daily return, on days in a position | 0.00 bps |
| Days of the regime | 42 % of the coins' days |
| Periods of the regime | 230 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar; Trades per day
Record: `steps_cards/04_backtest/night20261210_c1_run/backtests/122-03.a1.a1_persistent-selling-rerun-properly_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
