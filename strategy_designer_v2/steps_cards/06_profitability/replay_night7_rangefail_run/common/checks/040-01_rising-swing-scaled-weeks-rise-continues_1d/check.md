---
backtest: 040-01_rising-swing-scaled-weeks-rise-continues_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: rising
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.676 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.6975 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.527 | above 0 | yes |
| Calmar | 1.744 | above 0.75 | yes |
| Trades per day | 0.1512 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.325 % |
| Yearly return | +90.5 % (over 8.18 years) |
| Days in a position | 82 % of the days of the regime |
| Mean daily return, on days in a position | 25.01 bps |
| Days of the regime | 31 % of the coins' days |
| Periods of the regime | 315 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/replay_night7_rangefail_run/common/backtests/040-01_rising-swing-scaled-weeks-rise-continues_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
