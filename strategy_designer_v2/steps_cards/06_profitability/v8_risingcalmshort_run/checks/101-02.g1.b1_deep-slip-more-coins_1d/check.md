---
backtest: 101-02.g1.b1_deep-slip-more-coins_1d
data: XRP, ATOM, ZEC, LDO, GRT, DOGE, XMR, FIL, ADA, BTC, TRX, NEAR as XRPUSD, ATOMUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, XMRUSD, FILUSD, ADAUSD, BTCUSD, TRXUSD, NEARUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.8216 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.742 | above 0 | no |
| Lowest Sharpe, one window left out | -0.9872 | above 0 | no |
| Calmar | -0.528 | above 0.75 | no |
| Trades per day | 0.2713 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 3.204 % |
| Yearly return | -49.9 % (over 3.96 years) |
| Days in a position | 90 % of the days of the regime |
| Mean daily return, on days in a position | -15.33 bps |
| Days of the regime | 11 % of the coins' days |
| Periods of the regime | 96 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/v8_risingcalmshort_run/backtests/101-02.g1.b1_deep-slip-more-coins_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
