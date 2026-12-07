---
backtest: 107-01.b1.b1_red-day-lower-shadow-rebound_1d
data: BCH, ATOM, ZEC, LDO, FIL, DOGE, NEAR, CRV, ETH, GRT, AVAX, BTC as BCHUSD, ATOMUSD, ZECUSD, LDOUSD, FILUSD, DOGEUSD, NEARUSD, CRVUSD, ETHUSD, GRTUSD, AVAXUSD, BTCUSD; 1d bars; windows research_2016, data use 2
regime: rising agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.2645 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.161 | above 0 | no |
| Lowest Sharpe, one window left out | -0.05578 | above 0 | no |
| Calmar | 0.04653 | above 0.75 | no |
| Trades per day | 0.495 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.076 % |
| Yearly return | +2.7 % (over 4.78 years) |
| Days in a position | 87 % of the days of the regime |
| Mean daily return, on days in a position | 3.29 bps |
| Days of the regime | 16 % of the coins' days |
| Periods of the regime | 102 |

- Decided by: failed: Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/loop20261206_r03_run/backtests/107-01.b1.b1_red-day-lower-shadow-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
