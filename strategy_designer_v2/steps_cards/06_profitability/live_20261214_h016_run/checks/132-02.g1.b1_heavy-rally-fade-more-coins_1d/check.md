---
backtest: 132-02.g1.b1_heavy-rally-fade-more-coins_1d
data: LTC, ETH, ZEC, AAVE, GRT, DOGE, ALGO, BTC, AVAX, ATOM, INJ, CRV as LTCUSD, ETHUSD, ZECUSD, AAVEUSD, GRTUSD, DOGEUSD, ALGOUSD, BTCUSD, AVAXUSD, ATOMUSD, INJUSD, CRVUSD; 1d bars; windows research_2016, data use 2
regime: choppy agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.5131 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.6957 | above 0 | no |
| Lowest Sharpe, one window left out | 0.1158 | above 0 | yes |
| Calmar | 0.4762 | above 0.75 | no |
| Trades per day | 0.03187 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.617 % |
| Yearly return | +5.5 % (over 2.84 years) |
| Days in a position | 6 % of the days of the regime |
| Mean daily return, on days in a position | 25.76 bps |
| Days of the regime | 6 % of the coins' days |
| Periods of the regime | 83 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/live_20261214_h016_run/backtests/132-02.g1.b1_heavy-rally-fade-more-coins_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
