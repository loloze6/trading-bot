---
backtest: 135-02_choppy-agitated-two-day-rise-reversal_1d
data: XRP, TRX, XMR, CRV, GRT, DOGE, FIL, AVAX, ALGO, NEAR, LTC, ADA as XRPUSD, TRXUSD, XMRUSD, CRVUSD, GRTUSD, DOGEUSD, FILUSD, AVAXUSD, ALGOUSD, NEARUSD, LTCUSD, ADAUSD; 1d bars; windows research_2016, data use 2
regime: choppy agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.8213 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.434 | above 0 | no |
| Lowest Sharpe, one window left out | -0.9739 | above 0 | no |
| Calmar | -0.7104 | above 0.75 | no |
| Trades per day | 0.2112 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 6.127 % |
| Yearly return | -77.6 % (over 3.04 years) |
| Days in a position | 88 % of the days of the regime |
| Mean daily return, on days in a position | -30.06 bps |
| Days of the regime | 7 % of the coins' days |
| Periods of the regime | 86 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/v8coins_direction_run/backtests/135-02_choppy-agitated-two-day-rise-reversal_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
