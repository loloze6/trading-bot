---
backtest: 133-03_thinner-hours-larger-reversal_1h
data: LTC, ADA, XMR, CRV, FIL, DOGE, AVAX, ATOM, NEAR, GRT, XRP, TRX as LTCUSD, ADAUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, AVAXUSD, ATOMUSD, NEARUSD, GRTUSD, XRPUSD, TRXUSD; 1h bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -2.259 | above 0 | no |
| Sharpe minus holding's Sharpe | -3.199 | above 0 | no |
| Lowest Sharpe, one window left out | -2.409 | above 0 | no |
| Calmar | -0.5262 | above 0.75 | no |
| Trades per day | 8.402 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.615 % |
| Yearly return | -52.6 % (over 10.58 years) |
| Days in a position | 99 % of the days of the regime |
| Mean daily return, on days in a position | -19.31 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 240 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1217_hour_run/backtests/133-03_thinner-hours-larger-reversal_1h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
