---
backtest: 064-01.b1_volume-shrink-rises-more-coins_1d
data: BCH, ATOM, ZEC, LDO, FIL, DOGE, NEAR, CRV, ETH, GRT, AVAX, BTC as BCHUSD, ATOMUSD, ZECUSD, LDOUSD, FILUSD, DOGEUSD, NEARUSD, CRVUSD, ETHUSD, GRTUSD, AVAXUSD, BTCUSD; 1d bars; windows research_2016, data use 2
regime: rising agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.9474 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.373 | above 0 | no |
| Lowest Sharpe, one window left out | -1.126 | above 0 | no |
| Calmar | -0.3758 | above 0.75 | no |
| Trades per day | 0.2575 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.797 % |
| Yearly return | -31.9 % (over 4.78 years) |
| Days in a position | 99 % of the days of the regime |
| Mean daily return, on days in a position | -9.03 bps |
| Days of the regime | 16 % of the coins' days |
| Periods of the regime | 102 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/loop20261206_r03_run/backtests/064-01.b1_volume-shrink-rises-more-coins_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
