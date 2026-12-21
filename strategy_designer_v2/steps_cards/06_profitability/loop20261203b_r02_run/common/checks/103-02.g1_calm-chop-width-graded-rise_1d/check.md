---
backtest: 103-02.g1_calm-chop-width-graded-rise_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: choppy calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.3539 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.06419 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.1754 | above 0 | yes |
| Calmar | 0.04232 | above 0.75 | no |
| Trades per day | 0.3087 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 3.017 % |
| Yearly return | +2.6 % (over 5.04 years) |
| Days in a position | 78 % of the days of the regime |
| Mean daily return, on days in a position | 7.19 bps |
| Days of the regime | 12 % of the coins' days |
| Periods of the regime | 263 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/loop20261203b_r02_run/common/backtests/103-02.g1_calm-chop-width-graded-rise_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
