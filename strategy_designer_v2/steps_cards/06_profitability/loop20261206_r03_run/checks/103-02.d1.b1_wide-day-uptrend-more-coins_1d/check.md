---
backtest: 103-02.d1.b1_wide-day-uptrend-more-coins_1d
data: BCH, ATOM, ZEC, LDO, FIL, DOGE, NEAR, CRV, ETH, GRT, AVAX, BTC as BCHUSD, ATOMUSD, ZECUSD, LDOUSD, FILUSD, DOGEUSD, NEARUSD, CRVUSD, ETHUSD, GRTUSD, AVAXUSD, BTCUSD; 1d bars; windows research_2016, data use 2
regime: rising agitated
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.028 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.6025 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.6967 | above 0 | yes |
| Calmar | 0.8577 | above 0.75 | yes |
| Trades per day | 0.3351 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.852 % |
| Yearly return | +35.2 % (over 4.78 years) |
| Days in a position | 71 % of the days of the regime |
| Mean daily return, on days in a position | 13.99 bps |
| Days of the regime | 16 % of the coins' days |
| Periods of the regime | 102 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/loop20261206_r03_run/backtests/103-02.d1.b1_wide-day-uptrend-more-coins_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
