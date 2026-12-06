---
backtest: 077-02_falling-agitated-deep-close-rebound_1d
data: XRP, ALGO, ZEC, INJ, GRT, DOGE, XMR, BCH, DOT, TRX, ADA, LTC as XRPUSD, ALGOUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, XMRUSD, BCHUSD, DOTUSD, TRXUSD, ADAUSD, LTCUSD; 1d bars; windows research_2016, data use 2
regime: falling agitated
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.869 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.1576 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.6805 | above 0 | yes |
| Calmar | 1.213 | above 0.75 | yes |
| Trades per day | 0.3609 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.573 % |
| Yearly return | +24.1 % (over 2.66 years) |
| Days in a position | 100 % of the days of the regime |
| Mean daily return, on days in a position | 7.19 bps |
| Days of the regime | 11 % of the coins' days |
| Periods of the regime | 80 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/loop20261203b_r04_run/backtests/077-02_falling-agitated-deep-close-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
