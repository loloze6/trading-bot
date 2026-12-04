---
backtest: 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.8481 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.2371 | above 0 | no |
| Lowest Sharpe, one window left out | 0.7774 | above 0 | yes |
| Calmar | 0.7912 | above 0.75 | yes |
| Trades per day | 0.05743 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.414 % |
| Yearly return | +6.6 % (over 10.59 years) |
| Days in a position | 10 % of the days of the regime |
| Mean daily return, on days in a position | 17.76 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 465 |

- Decided by: failed: Sharpe minus holding's Sharpe
Record: `steps_cards/04_backtest/brief_absorption_run/common/backtests/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
