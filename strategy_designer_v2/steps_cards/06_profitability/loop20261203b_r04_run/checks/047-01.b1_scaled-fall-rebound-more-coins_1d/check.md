---
backtest: 047-01.b1_scaled-fall-rebound-more-coins_1d
data: XRP, ALGO, ZEC, INJ, GRT, DOGE, XMR, BCH, DOT, TRX, ADA, LTC as XRPUSD, ALGOUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, XMRUSD, BCHUSD, DOTUSD, TRXUSD, ADAUSD, LTCUSD; 1d bars; windows research_2016, data use 2
regime: falling agitated
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.152 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.4406 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.9469 | above 0 | yes |
| Calmar | 1.899 | above 0.75 | yes |
| Trades per day | 0.4965 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.860 % |
| Yearly return | +41.6 % (over 2.66 years) |
| Days in a position | 84 % of the days of the regime |
| Mean daily return, on days in a position | 13.30 bps |
| Days of the regime | 11 % of the coins' days |
| Periods of the regime | 80 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/loop20261203b_r04_run/backtests/047-01.b1_scaled-fall-rebound-more-coins_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
