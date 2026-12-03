---
backtest: 025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.9528 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.02257 | above 0 | yes |
| Mean daily return, on days in a position | 0.001075 | at least 0.0005 | yes |
| Lowest Sharpe, one window left out | 0.7672 | above 0 | yes |
| Calmar | 0.6033 | above 0.75 | no |
| Trades per day | 0.2344 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.620 % |
| Yearly return | +28.0 % (over 10.59 years) |
| Days in a position | 75 % of the coins' days |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/night4_fallingbounce_run/common/backtests/025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
