---
backtest: 133-04.b2_down-volume-share-five-day-fall_1d
data: XRP, ATOM, ZEC, LDO, GRT, DOGE, XMR, FIL, ADA, BTC, TRX, NEAR as XRPUSD, ATOMUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, XMRUSD, FILUSD, ADAUSD, BTCUSD, TRXUSD, NEARUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.2968 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.218 | above 0 | no |
| Lowest Sharpe, one window left out | -0.5684 | above 0 | no |
| Calmar | -0.1506 | above 0.75 | no |
| Trades per day | 0.07148 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.466 % |
| Yearly return | -3.0 % (over 3.96 years) |
| Days in a position | 20 % of the days of the regime |
| Mean daily return, on days in a position | -3.64 bps |
| Days of the regime | 11 % of the coins' days |
| Periods of the regime | 96 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/v8_risingcalmshort_run/backtests/133-04.b2_down-volume-share-five-day-fall_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
