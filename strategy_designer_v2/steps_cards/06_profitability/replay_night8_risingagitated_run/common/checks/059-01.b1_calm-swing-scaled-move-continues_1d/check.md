---
backtest: 059-01.b1_calm-swing-scaled-move-continues_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.9202 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.5766 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.8015 | above 0 | yes |
| Calmar | 0.8336 | above 0.75 | yes |
| Trades per day | 0.4587 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.527 % |
| Yearly return | +39.3 % (over 6.89 years) |
| Days in a position | 98 % of the days of the regime |
| Mean daily return, on days in a position | 12.46 bps |
| Days of the regime | 47 % of the coins' days |
| Periods of the regime | 275 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/replay_night8_risingagitated_run/common/backtests/059-01.b1_calm-swing-scaled-move-continues_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
