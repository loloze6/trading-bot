---
backtest: 135-01_choppy-agitated-two-day-fall-reversal_1d
data: XRP, TRX, XMR, CRV, GRT, DOGE, FIL, AVAX, ALGO, NEAR, LTC, ADA as XRPUSD, TRXUSD, XMRUSD, CRVUSD, GRTUSD, DOGEUSD, FILUSD, AVAXUSD, ALGOUSD, NEARUSD, LTCUSD, ADAUSD; 1d bars; windows research_2016, data use 2
regime: choppy agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.6381 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.02504 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.3022 | above 0 | yes |
| Calmar | 0.3297 | above 0.75 | no |
| Trades per day | 0.2248 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 3.515 % |
| Yearly return | +24.0 % (over 3.04 years) |
| Days in a position | 92 % of the days of the regime |
| Mean daily return, on days in a position | 12.73 bps |
| Days of the regime | 7 % of the coins' days |
| Periods of the regime | 86 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/v8coins_direction_run/backtests/135-01_choppy-agitated-two-day-fall-reversal_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
