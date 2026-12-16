---
backtest: 130-02_aged-calm-uptrend-gives-back_1d
data: XRP, ATOM, ZEC, LDO, GRT, DOGE, XMR, FIL, ADA, BTC, TRX, NEAR as XRPUSD, ATOMUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, XMRUSD, FILUSD, ADAUSD, BTCUSD, TRXUSD, NEARUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -1.515 | above 0 | no |
| Sharpe minus holding's Sharpe | -2.587 | above 0 | no |
| Lowest Sharpe, one window left out | -1.804 | above 0 | no |
| Calmar | -0.7605 | above 0.75 | no |
| Trades per day | 0.1196 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 3.827 % |
| Yearly return | -75.0 % (over 3.02 years) |
| Days in a position | 92 % of the days of the regime |
| Mean daily return, on days in a position | -32.87 bps |
| Days of the regime | 12 % of the coins' days |
| Periods of the regime | 67 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/v8_risingcalmshort_run/backtests/130-02_aged-calm-uptrend-gives-back_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
