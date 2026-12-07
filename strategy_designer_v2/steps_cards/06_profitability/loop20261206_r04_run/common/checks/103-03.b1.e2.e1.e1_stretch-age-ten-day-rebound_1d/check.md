---
backtest: 103-03.b1.e2.e1.e1_stretch-age-ten-day-rebound_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: falling agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.5703 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.03153 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.3224 | above 0 | yes |
| Calmar | 0.3428 | above 0.75 | no |
| Trades per day | 0.07345 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 3.246 % |
| Yearly return | +18.8 % (over 2.93 years) |
| Days in a position | 98 % of the days of the regime |
| Mean daily return, on days in a position | 9.90 bps |
| Days of the regime | 12 % of the coins' days |
| Periods of the regime | 107 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/loop20261206_r04_run/common/backtests/103-03.b1.e2.e1.e1_stretch-age-ten-day-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
