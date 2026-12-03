---
backtest: 077-02.e1_deep-down-day-close-rebounds_1d
data: XRP, ALGO, ZEC, INJ, GRT, DOGE, XMR, BCH, DOT, TRX, ADA, LTC as XRPUSD, ALGOUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, XMRUSD, BCHUSD, DOTUSD, TRXUSD, ADAUSD, LTCUSD; 1d bars; windows research_2016, data use 2
regime: falling agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.2457 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.4657 | above 0 | no |
| Lowest Sharpe, one window left out | 0.01966 | above 0 | yes |
| Calmar | 0.1128 | above 0.75 | no |
| Trades per day | 0.3243 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.193 % |
| Yearly return | +3.1 % (over 2.66 years) |
| Days in a position | 72 % of the days of the regime |
| Mean daily return, on days in a position | 2.14 bps |
| Days of the regime | 11 % of the coins' days |
| Periods of the regime | 80 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/loop20261203b_r04_run/backtests/077-02.e1_deep-down-day-close-rebounds_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
