---
backtest: 074-01.b1.g2_calm-downtrend-relief-fade_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: falling calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.1758 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.06923 | above 0 | yes |
| Lowest Sharpe, one window left out | -0.1755 | above 0 | no |
| Calmar | 0.03087 | above 0.75 | no |
| Trades per day | 0.1315 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.224 % |
| Yearly return | +1.5 % (over 5.08 years) |
| Days in a position | 26 % of the days of the regime |
| Mean daily return, on days in a position | 4.27 bps |
| Days of the regime | 25 % of the coins' days |
| Periods of the regime | 209 |

- Decided by: failed: Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/replay_night9_fallcalmfade_run/common/backtests/074-01.b1.g2_calm-downtrend-relief-fade_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
