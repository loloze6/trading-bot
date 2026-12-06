---
backtest: 031-01.g1.g1.d2_midweek-fall-near-yearly-low_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.5105 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.4443 | above 0 | no |
| Lowest Sharpe, one window left out | 0.3311 | above 0 | yes |
| Calmar | 0.2656 | above 0.75 | no |
| Trades per day | 0.1042 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.507 % |
| Yearly return | +4.6 % (over 10.59 years) |
| Days in a position | 21 % of the days of the regime |
| Mean daily return, on days in a position | 6.43 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 411 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/night6_yearlow_run/common/backtests/031-01.g1.g1.d2_midweek-fall-near-yearly-low_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
