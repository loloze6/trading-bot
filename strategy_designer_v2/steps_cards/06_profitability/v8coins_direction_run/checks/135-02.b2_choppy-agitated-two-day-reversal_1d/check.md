---
backtest: 135-02.b2_choppy-agitated-two-day-reversal_1d
data: XRP, TRX, XMR, CRV, GRT, DOGE, FIL, AVAX, ALGO, NEAR, LTC, ADA as XRPUSD, TRXUSD, XMRUSD, CRVUSD, GRTUSD, DOGEUSD, FILUSD, AVAXUSD, ALGOUSD, NEARUSD, LTCUSD, ADAUSD; 1d bars; windows research_2016, data use 2
regime: choppy agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.1346 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.4785 | above 0 | no |
| Lowest Sharpe, one window left out | -0.2523 | above 0 | no |
| Calmar | -0.1453 | above 0.75 | no |
| Trades per day | 0.293 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 3.509 % |
| Yearly return | -11.3 % (over 3.04 years) |
| Days in a position | 98 % of the days of the regime |
| Mean daily return, on days in a position | 2.54 bps |
| Days of the regime | 7 % of the coins' days |
| Periods of the regime | 86 |

- Decided by: failed: Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/v8coins_direction_run/backtests/135-02.b2_choppy-agitated-two-day-reversal_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
