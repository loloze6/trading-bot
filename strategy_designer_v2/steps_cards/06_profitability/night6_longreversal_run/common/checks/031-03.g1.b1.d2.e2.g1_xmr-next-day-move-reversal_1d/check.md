---
backtest: 031-03.g1.b1.d2.e2.g1_xmr-next-day-move-reversal_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.2756 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.307 | above 0 | no |
| Mean daily return, on days in a position | -0.0002192 | at least 0.0005 | no |
| Lowest Sharpe, one window left out | -0.4092 | above 0 | no |
| Calmar | -0.1454 | above 0.75 | no |
| Trades per day | 0.8301 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.516 % |
| Yearly return | -11.5 % (over 10.59 years) |
| Days in a position | 100 % of the coins' days |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Mean daily return, on days in a position; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night6_longreversal_run/common/backtests/031-03.g1.b1.d2.e2.g1_xmr-next-day-move-reversal_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
