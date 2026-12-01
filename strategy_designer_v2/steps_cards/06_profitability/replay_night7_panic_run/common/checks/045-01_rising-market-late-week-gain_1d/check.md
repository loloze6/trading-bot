---
backtest: 045-01_rising-market-late-week-gain_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: rising
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.413 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.434 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.233 | above 0 | yes |
| Calmar | 1.329 | above 0.75 | yes |
| Trades per day | 0.1399 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.146 % |
| Yearly return | +33.1 % (over 8.18 years) |
| Days in a position | 33 % of the days of the regime |
| Mean daily return, on days in a position | 25.96 bps |
| Days of the regime | 31 % of the coins' days |
| Periods of the regime | 315 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/replay_night7_panic_run/common/backtests/045-01_rising-market-late-week-gain_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
