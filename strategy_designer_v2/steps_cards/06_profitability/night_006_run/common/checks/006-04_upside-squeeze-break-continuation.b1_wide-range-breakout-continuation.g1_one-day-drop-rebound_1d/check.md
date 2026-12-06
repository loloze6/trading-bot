---
backtest: 006-04_upside-squeeze-break-continuation.b1_wide-range-breakout-continuation.g1_one-day-drop-rebound_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.5498 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.5354 | above 0 | no |
| Lowest Sharpe, one window left out | 0.4448 | above 0 | yes |
| Calmar | 0.2135 | above 0.75 | no |
| Trades per day | 0.4043 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.411 % |
| Yearly return | +11.8 % (over 10.59 years) |
| Days in a position | 70 % of the days of the regime |
| Mean daily return, on days in a position | 5.82 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 465 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/night_006_run/common/backtests/006-04_upside-squeeze-break-continuation.b1_wide-range-breakout-continuation.g1_one-day-drop-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
