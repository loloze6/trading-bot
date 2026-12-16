---
backtest: 133-02_up-versus-down-day-volume_1d
data: XRP, ATOM, ZEC, CRV, FIL, DOGE, ETH, BTC, BCH, AVAX, LDO, INJ as XRPUSD, ATOMUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, BTCUSD, BCHUSD, AVAXUSD, LDOUSD, INJUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 2.141 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.3199 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.945 | above 0 | yes |
| Calmar | 5.825 | above 0.75 | yes |
| Trades per day | 0.2509 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.552 % |
| Yearly return | +153.3 % (over 3.83 years) |
| Days in a position | 59 % of the days of the regime |
| Mean daily return, on days in a position | 48.62 bps |
| Days of the regime | 12 % of the coins' days |
| Periods of the regime | 109 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/backtests/133-02_up-versus-down-day-volume_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
