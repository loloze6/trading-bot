---
backtest: 048-06_falling-agitated-down-week-rebound_1d
data: XRP, ALGO, ZEC, INJ, GRT, DOGE, XMR, BCH, DOT, TRX, ADA, LTC as XRPUSD, ALGOUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, XMRUSD, BCHUSD, DOTUSD, TRXUSD, ADAUSD, LTCUSD; 1d bars; windows research_2016, data use 2
regime: falling agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.7157 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.004256 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.4225 | above 0 | yes |
| Calmar | 0.7275 | above 0.75 | no |
| Trades per day | 0.3407 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.252 % |
| Yearly return | +15.4 % (over 2.66 years) |
| Days in a position | 59 % of the days of the regime |
| Mean daily return, on days in a position | 7.90 bps |
| Days of the regime | 11 % of the coins' days |
| Periods of the regime | 80 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/loop20261203b_r04_run/backtests/048-06_falling-agitated-down-week-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
