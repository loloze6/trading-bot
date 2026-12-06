---
backtest: 106-01.b2.g2.d2.d1_outsized-fall-short-rebound_1d
data: LTC, ALGO, ZEC, AAVE, GRT, DOGE, XRP, ATOM, TRX, INJ, ETH, XMR as LTCUSD, ALGOUSD, ZECUSD, AAVEUSD, GRTUSD, DOGEUSD, XRPUSD, ATOMUSD, TRXUSD, INJUSD, ETHUSD, XMRUSD; 1d bars; windows research_2016, data use 2
regime: choppy agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.9791 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.1488 | above 0 | no |
| Lowest Sharpe, one window left out | 0.7754 | above 0 | yes |
| Calmar | 0.7628 | above 0.75 | yes |
| Trades per day | 0.4785 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.473 % |
| Yearly return | +42.1 % (over 3.32 years) |
| Days in a position | 85 % of the days of the regime |
| Mean daily return, on days in a position | 15.00 bps |
| Days of the regime | 8 % of the coins' days |
| Periods of the regime | 92 |

- Decided by: failed: Sharpe minus holding's Sharpe
Record: `steps_cards/04_backtest/loop20261203b_r07_run/backtests/106-01.b2.g2.d2.d1_outsized-fall-short-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
