---
backtest: 087-02.b2_scaled-rise-continues-five-days_1d
data: BCH, ATOM, ZEC, LDO, FIL, DOGE, NEAR, CRV, ETH, GRT, AVAX, BTC as BCHUSD, ATOMUSD, ZECUSD, LDOUSD, FILUSD, DOGEUSD, NEARUSD, CRVUSD, ETHUSD, GRTUSD, AVAXUSD, BTCUSD; 1d bars; windows research_2016, data use 2
regime: rising agitated
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.05 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.6241 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.736 | above 0 | yes |
| Calmar | 0.7682 | above 0.75 | yes |
| Trades per day | 0.2547 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.105 % |
| Yearly return | +40.8 % (over 4.78 years) |
| Days in a position | 69 % of the days of the regime |
| Mean daily return, on days in a position | 16.67 bps |
| Days of the regime | 16 % of the coins' days |
| Periods of the regime | 102 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/loop20261206_r03_run/backtests/087-02.b2_scaled-rise-continues-five-days_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
