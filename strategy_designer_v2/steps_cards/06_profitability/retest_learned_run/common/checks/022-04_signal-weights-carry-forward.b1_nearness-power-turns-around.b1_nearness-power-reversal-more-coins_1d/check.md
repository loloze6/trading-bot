---
backtest: 022-04_signal-weights-carry-forward.b1_nearness-power-turns-around.b1_nearness-power-reversal-more-coins_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.091 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.2682 | above 0 | yes |
| Mean daily return, on days in a position | 0.0008478 | at least 0.0005 | yes |
| Lowest Sharpe, one window left out | 0.9319 | above 0 | yes |
| Calmar | 0.8732 | above 0.75 | yes |
| Trades per day | 0.2177 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.383 % |
| Yearly return | +28.9 % (over 7.61 years) |
| Days in a position | 93 % of the coins' days |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/retest_learned_run/common/backtests/022-04_signal-weights-carry-forward.b1_nearness-power-turns-around.b1_nearness-power-reversal-more-coins_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
