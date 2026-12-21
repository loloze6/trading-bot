---
backtest: 103-01.g2.d1.e1.e1_calm-chop-wide-low-close-lift_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: choppy calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.5918 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.3021 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.3931 | above 0 | yes |
| Calmar | 0.3047 | above 0.75 | no |
| Trades per day | 0.7607 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.588 % |
| Yearly return | +18.6 % (over 5.04 years) |
| Days in a position | 94 % of the days of the regime |
| Mean daily return, on days in a position | 8.50 bps |
| Days of the regime | 12 % of the coins' days |
| Periods of the regime | 263 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/loop20261203b_r10_run/common/backtests/103-01.g2.d1.e1.e1_calm-chop-wide-low-close-lift_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
