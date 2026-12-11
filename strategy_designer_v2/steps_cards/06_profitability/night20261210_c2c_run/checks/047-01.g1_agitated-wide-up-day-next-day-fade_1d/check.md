---
backtest: 047-01.g1_agitated-wide-up-day-next-day-fade_1d
data: BTC, NEAR, XMR, CRV, GRT, DOGE, AAVE, AVAX, ZEC, ATOM, INJ, ADA as BTCUSD, NEARUSD, XMRUSD, CRVUSD, GRTUSD, DOGEUSD, AAVEUSD, AVAXUSD, ZECUSD, ATOMUSD, INJUSD, ADAUSD; 1d bars; windows research_2016, data use 2
regime: falling agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.4711 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.299 | above 0 | no |
| Lowest Sharpe, one window left out | -0.8944 | above 0 | no |
| Calmar | -0.3388 | above 0.75 | no |
| Trades per day | 0.4104 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.162 % |
| Yearly return | -12.1 % (over 2.36 years) |
| Days in a position | 72 % of the days of the regime |
| Mean daily return, on days in a position | -3.97 bps |
| Days of the regime | 10 % of the coins' days |
| Periods of the regime | 85 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night20261210_c2c_run/backtests/047-01.g1_agitated-wide-up-day-next-day-fade_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
