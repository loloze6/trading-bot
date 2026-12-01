---
backtest: 041-03_agitated-fall-drop-vs-range-rebound_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: falling agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.3183 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.3425 | above 0 | no |
| Lowest Sharpe, one window left out | 0.1158 | above 0 | yes |
| Calmar | 0.1135 | above 0.75 | no |
| Trades per day | 0.413 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.535 % |
| Yearly return | +5.2 % (over 3.19 years) |
| Days in a position | 71 % of the days of the regime |
| Mean daily return, on days in a position | 3.60 bps |
| Days of the regime | 11 % of the coins' days |
| Periods of the regime | 138 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/replay_night7_steadydecline_run/common/backtests/041-03_agitated-fall-drop-vs-range-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
