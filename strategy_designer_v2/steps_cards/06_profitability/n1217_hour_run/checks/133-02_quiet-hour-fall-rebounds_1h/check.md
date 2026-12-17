---
backtest: 133-02_quiet-hour-fall-rebounds_1h
data: LTC, ADA, XMR, CRV, FIL, DOGE, AVAX, ATOM, NEAR, GRT, XRP, TRX as LTCUSD, ADAUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, AVAXUSD, ATOMUSD, NEARUSD, GRTUSD, XRPUSD, TRXUSD; 1h bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.9491 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.889 | above 0 | no |
| Lowest Sharpe, one window left out | -1.14 | above 0 | no |
| Calmar | -0.3615 | above 0.75 | no |
| Trades per day | 3.886 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.040 % |
| Yearly return | -36.1 % (over 10.58 years) |
| Days in a position | 97 % of the days of the regime |
| Mean daily return, on days in a position | -10.44 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 240 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1217_hour_run/backtests/133-02_quiet-hour-fall-rebounds_1h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
