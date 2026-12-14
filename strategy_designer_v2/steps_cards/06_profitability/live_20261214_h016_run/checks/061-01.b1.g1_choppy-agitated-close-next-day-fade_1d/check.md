---
backtest: 061-01.b1.g1_choppy-agitated-close-next-day-fade_1d
data: LTC, ETH, ZEC, AAVE, GRT, DOGE, ALGO, BTC, AVAX, ATOM, INJ, CRV as LTCUSD, ETHUSD, ZECUSD, AAVEUSD, GRTUSD, DOGEUSD, ALGOUSD, BTCUSD, AVAXUSD, ATOMUSD, INJUSD, CRVUSD; 1d bars; windows research_2016, data use 2
regime: choppy agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.807 | above 0 | no |
| Sharpe minus holding's Sharpe | -2.016 | above 0 | no |
| Lowest Sharpe, one window left out | -1.026 | above 0 | no |
| Calmar | -0.4373 | above 0.75 | no |
| Trades per day | 0.4374 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.917 % |
| Yearly return | -31.3 % (over 2.84 years) |
| Days in a position | 72 % of the days of the regime |
| Mean daily return, on days in a position | -11.20 bps |
| Days of the regime | 6 % of the coins' days |
| Periods of the regime | 83 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/live_20261214_h016_run/backtests/061-01.b1.g1_choppy-agitated-close-next-day-fade_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
