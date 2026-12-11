---
backtest: 047-03.c1.b2_large-rise-fades-three-days_1d
data: BTC, NEAR, XMR, CRV, GRT, DOGE, AAVE, AVAX, ZEC, ATOM, INJ, ADA as BTCUSD, NEARUSD, XMRUSD, CRVUSD, GRTUSD, DOGEUSD, AAVEUSD, AVAXUSD, ZECUSD, ATOMUSD, INJUSD, ADAUSD; 1d bars; windows research_2016, data use 2
regime: falling agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.9947 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.823 | above 0 | no |
| Lowest Sharpe, one window left out | -1.379 | above 0 | no |
| Calmar | -0.5247 | above 0.75 | no |
| Trades per day | 0.4372 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.058 % |
| Yearly return | -37.4 % (over 2.36 years) |
| Days in a position | 88 % of the days of the regime |
| Mean daily return, on days in a position | -12.21 bps |
| Days of the regime | 10 % of the coins' days |
| Periods of the regime | 85 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night20261210_c2c_run/backtests/047-03.c1.b2_large-rise-fades-three-days_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
