---
backtest: 034-01.b2.b1_falling-agitated-fall-three-day-rebound_1d
data: BTC, TRX, XMR, AAVE, FIL, DOGE, GRT, ATOM, LTC, DOT, BCH, ALGO as BTCUSD, TRXUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, GRTUSD, ATOMUSD, LTCUSD, DOTUSD, BCHUSD, ALGOUSD; 1d bars; windows research_2016, data use 2
regime: falling agitated
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.9735 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.5696 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.744 | above 0 | yes |
| Calmar | 0.9551 | above 0.75 | yes |
| Trades per day | 0.4942 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.931 % |
| Yearly return | +34.0 % (over 2.81 years) |
| Days in a position | 85 % of the days of the regime |
| Mean daily return, on days in a position | 11.64 bps |
| Days of the regime | 11 % of the coins' days |
| Periods of the regime | 80 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/loop20261203b_r09_run/backtests/034-01.b2.b1_falling-agitated-fall-three-day-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
