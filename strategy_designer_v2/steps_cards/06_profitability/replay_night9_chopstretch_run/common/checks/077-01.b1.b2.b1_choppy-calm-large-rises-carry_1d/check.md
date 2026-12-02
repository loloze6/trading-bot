---
backtest: 077-01.b1.b2.b1_choppy-calm-large-rises-carry_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: choppy calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.778 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.5994 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.5223 | above 0 | yes |
| Calmar | 0.8272 | above 0.75 | yes |
| Trades per day | 0.05791 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.551 % |
| Yearly return | +20.7 % (over 4.3 years) |
| Days in a position | 20 % of the days of the regime |
| Mean daily return, on days in a position | 31.43 bps |
| Days of the regime | 12 % of the coins' days |
| Periods of the regime | 194 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/replay_night9_chopstretch_run/common/backtests/077-01.b1.b2.b1_choppy-calm-large-rises-carry_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
