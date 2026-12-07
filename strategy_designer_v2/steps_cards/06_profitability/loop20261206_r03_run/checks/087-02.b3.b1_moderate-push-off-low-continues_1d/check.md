---
backtest: 087-02.b3.b1_moderate-push-off-low-continues_1d
data: BCH, ATOM, ZEC, LDO, FIL, DOGE, NEAR, CRV, ETH, GRT, AVAX, BTC as BCHUSD, ATOMUSD, ZECUSD, LDOUSD, FILUSD, DOGEUSD, NEARUSD, CRVUSD, ETHUSD, GRTUSD, AVAXUSD, BTCUSD; 1d bars; windows research_2016, data use 2
regime: rising agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.8597 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.4342 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.5088 | above 0 | yes |
| Calmar | 0.5572 | above 0.75 | no |
| Trades per day | 0.4234 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.704 % |
| Yearly return | +25.6 % (over 4.78 years) |
| Days in a position | 84 % of the days of the regime |
| Mean daily return, on days in a position | 9.10 bps |
| Days of the regime | 16 % of the coins' days |
| Periods of the regime | 102 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/loop20261206_r03_run/backtests/087-02.b3.b1_moderate-push-off-low-continues_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
