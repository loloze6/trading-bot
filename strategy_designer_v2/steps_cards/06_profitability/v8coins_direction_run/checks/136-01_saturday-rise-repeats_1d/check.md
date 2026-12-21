---
backtest: 136-01_saturday-rise-repeats_1d
data: XRP, TRX, XMR, CRV, GRT, DOGE, FIL, AVAX, ALGO, NEAR, LTC, ADA as XRPUSD, TRXUSD, XMRUSD, CRVUSD, GRTUSD, DOGEUSD, FILUSD, AVAXUSD, ALGOUSD, NEARUSD, LTCUSD, ADAUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.1373 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.7014 | above 0 | no |
| Lowest Sharpe, one window left out | -0.05765 | above 0 | no |
| Calmar | 0.06763 | above 0.75 | no |
| Trades per day | 0.0774 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.174 % |
| Yearly return | +0.4 % (over 10.58 years) |
| Days in a position | 16 % of the days of the regime |
| Mean daily return, on days in a position | 0.80 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 230 |

- Decided by: failed: Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/v8coins_direction_run/backtests/136-01_saturday-rise-repeats_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
