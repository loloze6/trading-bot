---
backtest: 039-01.d1_falling-agitated-forced-selling-rebound_1d
data: XRP, ALGO, ZEC, INJ, GRT, DOGE, XMR, BCH, DOT, TRX, ADA, LTC as XRPUSD, ALGOUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, XMRUSD, BCHUSD, DOTUSD, TRXUSD, ADAUSD, LTCUSD; 1d bars; windows research_2016, data use 2
regime: falling agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.2673 | above 0 | no |
| Sharpe minus holding's Sharpe | -0.9788 | above 0 | no |
| Lowest Sharpe, one window left out | -0.4742 | above 0 | no |
| Calmar | -0.2091 | above 0.75 | no |
| Trades per day | 0.3888 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.508 % |
| Yearly return | -11.2 % (over 2.66 years) |
| Days in a position | 68 % of the days of the regime |
| Mean daily return, on days in a position | -3.10 bps |
| Days of the regime | 11 % of the coins' days |
| Periods of the regime | 80 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/loop20261203b_r04_run/backtests/039-01.d1_falling-agitated-forced-selling-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
