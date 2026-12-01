---
backtest: 077-01.b1_choppy-agitated-width-graded-rebound_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: choppy agitated
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.477 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.4151 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.195 | above 0 | yes |
| Calmar | 1.403 | above 0.75 | yes |
| Trades per day | 0.1522 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.527 % |
| Yearly return | +47.6 % (over 3.6 years) |
| Days in a position | 29 % of the days of the regime |
| Mean daily return, on days in a position | 40.54 bps |
| Days of the regime | 7 % of the coins' days |
| Periods of the regime | 135 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/replay_night9_fallcalmwide_run/common/backtests/077-01.b1_choppy-agitated-width-graded-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
