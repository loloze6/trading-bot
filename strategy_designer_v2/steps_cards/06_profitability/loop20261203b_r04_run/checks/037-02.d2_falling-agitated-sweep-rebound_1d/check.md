---
backtest: 037-02.d2_falling-agitated-sweep-rebound_1d
data: XRP, ALGO, ZEC, INJ, GRT, DOGE, XMR, BCH, DOT, TRX, ADA, LTC as XRPUSD, ALGOUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, XMRUSD, BCHUSD, DOTUSD, TRXUSD, ADAUSD, LTCUSD; 1d bars; windows research_2016, data use 2
regime: falling agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.1371 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.5744 | above 0 | no |
| Lowest Sharpe, one window left out | -0.08773 | above 0 | no |
| Calmar | 0.01592 | above 0.75 | no |
| Trades per day | 0.3777 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.226 % |
| Yearly return | +0.5 % (over 2.66 years) |
| Days in a position | 66 % of the days of the regime |
| Mean daily return, on days in a position | 1.32 bps |
| Days of the regime | 11 % of the coins' days |
| Periods of the regime | 80 |

- Decided by: failed: Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/loop20261203b_r04_run/backtests/037-02.d2_falling-agitated-sweep-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
