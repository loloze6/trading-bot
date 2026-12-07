---
backtest: 110-01.e1_aged-falling-agitated-rebound_1d
data: LTC, AVAX, ZEC, LDO, GRT, DOGE, ALGO, AAVE, ADA, CRV, BTC, XRP as LTCUSD, AVAXUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, ALGOUSD, AAVEUSD, ADAUSD, CRVUSD, BTCUSD, XRPUSD; 1d bars; windows research_2016, data use 2
regime: falling agitated
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.7878 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.05361 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.6475 | above 0 | yes |
| Calmar | 0.8379 | above 0.75 | yes |
| Trades per day | 0.08367 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.956 % |
| Yearly return | +33.1 % (over 2.22 years) |
| Days in a position | 97 % of the days of the regime |
| Mean daily return, on days in a position | 12.58 bps |
| Days of the regime | 10 % of the coins' days |
| Periods of the regime | 60 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/loop20261206_r04_run/backtests/110-01.e1_aged-falling-agitated-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
