---
backtest: 107-01_climax-volume-fade-rebound_1d
data: BTC, TRX, XMR, AAVE, FIL, DOGE, GRT, ATOM, LTC, DOT, BCH, ALGO as BTCUSD, TRXUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, GRTUSD, ATOMUSD, LTCUSD, DOTUSD, BCHUSD, ALGOUSD; 1d bars; windows research_2016, data use 2
regime: falling agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -1.115 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.518 | above 0 | no |
| Lowest Sharpe, one window left out | -1.319 | above 0 | no |
| Calmar | -0.4132 | above 0.75 | no |
| Trades per day | 0.07562 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.419 % |
| Yearly return | -28.8 % (over 2.81 years) |
| Days in a position | 25 % of the days of the regime |
| Mean daily return, on days in a position | -33.40 bps |
| Days of the regime | 11 % of the coins' days |
| Periods of the regime | 80 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/loop20261203b_r09_run/backtests/107-01_climax-volume-fade-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
