---
backtest: 105-01.b1_fresh-low-rebound-more-coins_1d
data: LTC, AVAX, ZEC, LDO, GRT, DOGE, ALGO, AAVE, ADA, CRV, BTC, XRP as LTCUSD, AVAXUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, ALGOUSD, AAVEUSD, ADAUSD, CRVUSD, BTCUSD, XRPUSD; 1d bars; windows research_2016, data use 2
regime: falling agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.6129 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.06188 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.3731 | above 0 | yes |
| Calmar | 0.5322 | above 0.75 | no |
| Trades per day | 0.2393 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.740 % |
| Yearly return | +16.0 % (over 2.51 years) |
| Days in a position | 99 % of the days of the regime |
| Mean daily return, on days in a position | 5.65 bps |
| Days of the regime | 10 % of the coins' days |
| Periods of the regime | 87 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/loop20261206_r04_run/backtests/105-01.b1_fresh-low-rebound-more-coins_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
