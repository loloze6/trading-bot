---
backtest: 017-05_settlement-move-reverses-after.d1_settlement-fall-recovers-over-day.d2_settlement-fall-recovers-after-runup.b1_settlement-fall-recovery-more-coins_1h
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.9623 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.0921 | above 0 | no |
| Mean daily return, on days in a position | 0.001421 | at least 0.0005 | yes |
| Lowest Sharpe, one window left out | 0.8665 | above 0 | yes |
| Calmar | 0.53 | above 0.75 | no |
| Trades per day | 0.574 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.332 % |
| Yearly return | +23.7 % (over 10.59 years) |
| Days in a position | 47 % of the coins' days |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/retest_settlement_run/common/backtests/017-05_settlement-move-reverses-after.d1_settlement-fall-recovers-over-day.d2_settlement-fall-recovers-after-runup.b1_settlement-fall-recovery-more-coins_1h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
