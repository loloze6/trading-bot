---
backtest: 022-04_signal-weights-carry-forward.b1_nearness-power-turns-around_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.8319 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.2257 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.678 | above 0 | yes |
| Calmar | 0.5105 | above 0.75 | no |
| Trades per day | 0.2161 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.489 % |
| Yearly return | +21.7 % (over 8.93 years) |
| Days in a position | 94 % of the days of the regime |
| Mean daily return, on days in a position | 6.88 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 233 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/night3_learned_run/common/backtests/022-04_signal-weights-carry-forward.b1_nearness-power-turns-around_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
