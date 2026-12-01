---
backtest: 067-02.b1.b1.d3_calm-choppy-month-rise-continues_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: choppy calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.05 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.8715 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.8492 | above 0 | yes |
| Calmar | 1.634 | above 0.75 | yes |
| Trades per day | 0.3671 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.949 % |
| Yearly return | +54.7 % (over 4.3 years) |
| Days in a position | 96 % of the days of the regime |
| Mean daily return, on days in a position | 16.95 bps |
| Days of the regime | 12 % of the coins' days |
| Periods of the regime | 194 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/replay_night9_chopmonth_run/common/backtests/067-02.b1.b1.d3_calm-choppy-month-rise-continues_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
