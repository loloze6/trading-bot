---
backtest: 132-02.g1.g1_close-at-high-next-day-fade_1d
data: LTC, ETH, ZEC, AAVE, GRT, DOGE, ALGO, BTC, AVAX, ATOM, INJ, CRV as LTCUSD, ETHUSD, ZECUSD, AAVEUSD, GRTUSD, DOGEUSD, ALGOUSD, BTCUSD, AVAXUSD, ATOMUSD, INJUSD, CRVUSD; 1d bars; windows research_2016, data use 2
regime: choppy agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.9749 | above 0 | no |
| Sharpe minus holding's Sharpe | -2.184 | above 0 | no |
| Lowest Sharpe, one window left out | -1.248 | above 0 | no |
| Calmar | -0.6329 | above 0.75 | no |
| Trades per day | 0.7903 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 3.068 % |
| Yearly return | -58.4 % (over 2.84 years) |
| Days in a position | 99 % of the days of the regime |
| Mean daily return, on days in a position | -15.81 bps |
| Days of the regime | 6 % of the coins' days |
| Periods of the regime | 83 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/live_20261214_h016_run/backtests/132-02.g1.g1_close-at-high-next-day-fade_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
