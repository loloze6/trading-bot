---
backtest: 133-01.c1_feeble-rebound-catches-up_1d
data: XRP, TRX, XMR, CRV, GRT, DOGE, FIL, AVAX, ALGO, NEAR, LTC, ADA as XRPUSD, TRXUSD, XMRUSD, CRVUSD, GRTUSD, DOGEUSD, FILUSD, AVAXUSD, ALGOUSD, NEARUSD, LTCUSD, ADAUSD; 1d bars; windows research_2016, data use 2
regime: rising agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.1353 | above 0 | no |
| Sharpe minus holding's Sharpe | -0.7843 | above 0 | no |
| Lowest Sharpe, one window left out | -0.3496 | above 0 | no |
| Calmar | -0.08572 | above 0.75 | no |
| Trades per day | 0.02099 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.477 % |
| Yearly return | -1.6 % (over 4.3 years) |
| Days in a position | 12 % of the days of the regime |
| Mean daily return, on days in a position | -2.93 bps |
| Days of the regime | 15 % of the coins' days |
| Periods of the regime | 98 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/v8coins_direction_run/backtests/133-01.c1_feeble-rebound-catches-up_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
