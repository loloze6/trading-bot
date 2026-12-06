---
backtest: 107-01_light-retest-heavy-low-shrink_1d
data: LTC, ALGO, ZEC, AAVE, GRT, DOGE, XRP, ATOM, TRX, INJ, ETH, XMR as LTCUSD, ALGOUSD, ZECUSD, AAVEUSD, GRTUSD, DOGEUSD, XRPUSD, ATOMUSD, TRXUSD, INJUSD, ETHUSD, XMRUSD; 1d bars; windows research_2016, data use 2
regime: choppy agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.2515 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.8764 | above 0 | no |
| Lowest Sharpe, one window left out | -0.1849 | above 0 | no |
| Calmar | 0.148 | above 0.75 | no |
| Trades per day | 0.01231 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.442 % |
| Yearly return | +1.8 % (over 3.32 years) |
| Days in a position | 4 % of the days of the regime |
| Mean daily return, on days in a position | 15.33 bps |
| Days of the regime | 8 % of the coins' days |
| Periods of the regime | 92 |

- Decided by: failed: Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/loop20261203b_r07_run/backtests/107-01_light-retest-heavy-low-shrink_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
