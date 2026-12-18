---
backtest: 134-01_hourly-leaders-among-coins-stay-ahead_1h
data: LTC, ETH, XMR, INJ, FIL, DOGE, ATOM, LDO, BTC, XRP, AAVE, TRX as LTCUSD, ETHUSD, XMRUSD, INJUSD, FILUSD, DOGEUSD, ATOMUSD, LDOUSD, BTCUSD, XRPUSD, AAVEUSD, TRXUSD; 1h bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.2788 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.35 | above 0 | no |
| Lowest Sharpe, one window left out | -0.3123 | above 0 | no |
| Calmar | -0.07224 | above 0.75 | no |
| Trades per day | 0.000124 | at least 0.01 | no |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.012 % |
| Yearly return | -0.1 % (over 10.59 years) |
| Days in a position | 0 % of the days of the regime |
| Mean daily return, on days in a position | -194.59 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 265 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar; Trades per day
Record: `steps_cards/04_backtest/market_trial3_run/backtests/134-01_hourly-leaders-among-coins-stay-ahead_1h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
