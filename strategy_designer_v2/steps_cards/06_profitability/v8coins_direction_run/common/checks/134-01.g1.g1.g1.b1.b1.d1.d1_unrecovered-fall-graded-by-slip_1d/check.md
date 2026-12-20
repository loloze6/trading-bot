---
backtest: 134-01.g1.g1.g1.b1.b1.d1.d1_unrecovered-fall-graded-by-slip_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: falling calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.2814 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.1059 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.1042 | above 0 | yes |
| Calmar | 0.09225 | above 0.75 | no |
| Trades per day | 0.02336 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.788 % |
| Yearly return | +3.1 % (over 5.65 years) |
| Days in a position | 13 % of the days of the regime |
| Mean daily return, on days in a position | 9.05 bps |
| Days of the regime | 26 % of the coins' days |
| Periods of the regime | 282 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/v8coins_direction_run/common/backtests/134-01.g1.g1.g1.b1.b1.d1.d1_unrecovered-fall-graded-by-slip_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
