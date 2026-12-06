---
backtest: 103-01.e1_aged-agitated-decline-ten-day-rebound_1d
data: BTC, TRX, XMR, AAVE, FIL, DOGE, GRT, ATOM, LTC, DOT, BCH, ALGO as BTCUSD, TRXUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, GRTUSD, ATOMUSD, LTCUSD, DOTUSD, BCHUSD, ALGOUSD; 1d bars; windows research_2016, data use 2
regime: falling agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.2278 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.2765 | above 0 | yes |
| Lowest Sharpe, one window left out | -0.2017 | above 0 | no |
| Calmar | -0.05424 | above 0.75 | no |
| Trades per day | 0.06972 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 3.280 % |
| Yearly return | -4.0 % (over 2.37 years) |
| Days in a position | 99 % of the days of the regime |
| Mean daily return, on days in a position | 3.93 bps |
| Days of the regime | 13 % of the coins' days |
| Periods of the regime | 52 |

- Decided by: failed: Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/loop20261203b_r09_run/backtests/103-01.e1_aged-agitated-decline-ten-day-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
