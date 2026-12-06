---
backtest: 063-01.d2.e1.e1.e1.e1.e2_calm-ten-day-rise-continuation_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: rising calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.256 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.3834 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.8838 | above 0 | yes |
| Calmar | 1.301 | above 0.75 | yes |
| Trades per day | 0.345 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.948 % |
| Yearly return | +73.0 % (over 3.93 years) |
| Days in a position | 96 % of the days of the regime |
| Mean daily return, on days in a position | 20.15 bps |
| Days of the regime | 11 % of the coins' days |
| Periods of the regime | 139 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/loop20261203b_r05_run/common/backtests/063-01.d2.e1.e1.e1.e1.e2_calm-ten-day-rise-continuation_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
