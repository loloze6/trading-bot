---
backtest: 070-01.g1.d1.b1_deep-slide-run-break-fade-more-coins_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: falling calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.49 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.3834 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.07488 | above 0 | yes |
| Calmar | 0.2338 | above 0.75 | no |
| Trades per day | 0.04949 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.952 % |
| Yearly return | +7.6 % (over 5.08 years) |
| Days in a position | 10 % of the days of the regime |
| Mean daily return, on days in a position | 24.59 bps |
| Days of the regime | 25 % of the coins' days |
| Periods of the regime | 209 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/replay_night9_fallcalmfade_run/common/backtests/070-01.g1.d1.b1_deep-slide-run-break-fade-more-coins_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
