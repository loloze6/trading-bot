---
backtest: 059-01.b1.b1.d1.b1_choppy-calm-rise-three-weeks_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: choppy calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.6288 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.4501 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.357 | above 0 | yes |
| Calmar | 0.3354 | above 0.75 | no |
| Trades per day | 0.1458 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 3.452 % |
| Yearly return | +22.0 % (over 4.3 years) |
| Days in a position | 82 % of the days of the regime |
| Mean daily return, on days in a position | 13.81 bps |
| Days of the regime | 12 % of the coins' days |
| Periods of the regime | 194 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/replay_night8_choppyagitated_run/common/backtests/059-01.b1.b1.d1.b1_choppy-calm-rise-three-weeks_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
