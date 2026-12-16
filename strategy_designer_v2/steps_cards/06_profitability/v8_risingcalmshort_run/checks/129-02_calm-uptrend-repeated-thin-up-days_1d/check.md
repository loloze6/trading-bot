---
backtest: 129-02_calm-uptrend-repeated-thin-up-days_1d
data: XRP, ATOM, ZEC, LDO, GRT, DOGE, XMR, FIL, ADA, BTC, TRX, NEAR as XRPUSD, ATOMUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, XMRUSD, FILUSD, ADAUSD, BTCUSD, TRXUSD, NEARUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.9263 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.847 | above 0 | no |
| Lowest Sharpe, one window left out | -1.145 | above 0 | no |
| Calmar | -0.4549 | above 0.75 | no |
| Trades per day | 0.3458 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.310 % |
| Yearly return | -39.8 % (over 3.96 years) |
| Days in a position | 86 % of the days of the regime |
| Mean daily return, on days in a position | -13.08 bps |
| Days of the regime | 11 % of the coins' days |
| Periods of the regime | 96 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/v8_risingcalmshort_run/backtests/129-02_calm-uptrend-repeated-thin-up-days_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
