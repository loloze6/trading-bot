---
backtest: 059-01.b1.b1.d1.b1.b1.d1.d2_range-break-rise-continues_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: choppy calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.7687 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.5901 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.5103 | above 0 | yes |
| Calmar | 0.5745 | above 0.75 | no |
| Trades per day | 0.138 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 3.155 % |
| Yearly return | +32.9 % (over 4.3 years) |
| Days in a position | 72 % of the days of the regime |
| Mean daily return, on days in a position | 17.72 bps |
| Days of the regime | 12 % of the coins' days |
| Periods of the regime | 194 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/replay_night8_choppyagitated_run/common/backtests/059-01.b1.b1.d1.b1.b1.d1.d2_range-break-rise-continues_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
