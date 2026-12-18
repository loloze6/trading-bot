---
backtest: 134-01.g1.g1.g1.b1.b1.d1_sharpest-unrecovered-fall-continues_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: falling calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.5102 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.3347 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.2704 | above 0 | yes |
| Calmar | 0.2229 | above 0.75 | no |
| Trades per day | 0.04207 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.247 % |
| Yearly return | +9.8 % (over 5.65 years) |
| Days in a position | 23 % of the days of the regime |
| Mean daily return, on days in a position | 14.55 bps |
| Days of the regime | 26 % of the coins' days |
| Periods of the regime | 282 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/v8coins_direction_run/common/backtests/134-01.g1.g1.g1.b1.b1.d1_sharpest-unrecovered-fall-continues_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
