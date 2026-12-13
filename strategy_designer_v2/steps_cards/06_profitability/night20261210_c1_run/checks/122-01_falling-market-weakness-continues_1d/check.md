---
backtest: 122-01_falling-market-weakness-continues_1d
data: XRP, ADA, ZEC, INJ, FIL, DOGE, BTC, AVAX, TRX, BCH, LTC, ETH as XRPUSD, ADAUSD, ZECUSD, INJUSD, FILUSD, DOGEUSD, BTCUSD, AVAXUSD, TRXUSD, BCHUSD, LTCUSD, ETHUSD; 1d bars; windows research_2016, data use 2
regime: falling
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.1443 | above 0 | no |
| Sharpe minus holding's Sharpe | -0.3909 | above 0 | no |
| Lowest Sharpe, one window left out | -0.2768 | above 0 | no |
| Calmar | -0.151 | above 0.75 | no |
| Trades per day | 0.2418 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.112 % |
| Yearly return | -13.1 % (over 6.99 years) |
| Days in a position | 79 % of the days of the regime |
| Mean daily return, on days in a position | -2.01 bps |
| Days of the regime | 42 % of the coins' days |
| Periods of the regime | 230 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night20261210_c1_run/backtests/122-01_falling-market-weakness-continues_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
