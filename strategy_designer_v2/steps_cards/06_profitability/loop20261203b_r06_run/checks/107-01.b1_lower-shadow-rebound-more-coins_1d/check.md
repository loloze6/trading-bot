---
backtest: 107-01.b1_lower-shadow-rebound-more-coins_1d
data: LTC, ALGO, XMR, CRV, GRT, DOGE, TRX, ADA, XRP, ZEC, INJ, AAVE as LTCUSD, ALGOUSD, XMRUSD, CRVUSD, GRTUSD, DOGEUSD, TRXUSD, ADAUSD, XRPUSD, ZECUSD, INJUSD, AAVEUSD; 1d bars; windows research_2016, data use 2
regime: rising agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.6233 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.1908 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.2331 | above 0 | yes |
| Calmar | 0.4357 | above 0.75 | no |
| Trades per day | 0.6951 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.339 % |
| Yearly return | +19.7 % (over 4.01 years) |
| Days in a position | 98 % of the days of the regime |
| Mean daily return, on days in a position | 7.76 bps |
| Days of the regime | 16 % of the coins' days |
| Periods of the regime | 95 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/loop20261203b_r06_run/backtests/107-01.b1_lower-shadow-rebound-more-coins_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
