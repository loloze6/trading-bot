---
backtest: 134-01.g1.b1.g1.d1.d1_sharper-fall-larger-slide_1d
data: XRP, TRX, XMR, CRV, GRT, DOGE, FIL, AVAX, ALGO, NEAR, LTC, ADA as XRPUSD, TRXUSD, XMRUSD, CRVUSD, GRTUSD, DOGEUSD, FILUSD, AVAXUSD, ALGOUSD, NEARUSD, LTCUSD, ADAUSD; 1d bars; windows research_2016, data use 2
regime: falling calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.5205 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.5328 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.2488 | above 0 | yes |
| Calmar | 0.1971 | above 0.75 | no |
| Trades per day | 0.02877 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.613 % |
| Yearly return | +12.0 % (over 5.25 years) |
| Days in a position | 23 % of the days of the regime |
| Mean daily return, on days in a position | 18.90 bps |
| Days of the regime | 29 % of the coins' days |
| Periods of the regime | 154 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/v8coins_direction_run/backtests/134-01.g1.b1.g1.d1.d1_sharper-fall-larger-slide_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
