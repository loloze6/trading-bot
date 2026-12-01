---
backtest: 077-03.d1_choppy-agitated-low-close-rebound_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: choppy agitated
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.262 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.1998 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.9642 | above 0 | yes |
| Calmar | 1.035 | above 0.75 | yes |
| Trades per day | 0.3798 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.635 % |
| Yearly return | +41.3 % (over 3.6 years) |
| Days in a position | 66 % of the days of the regime |
| Mean daily return, on days in a position | 16.37 bps |
| Days of the regime | 7 % of the coins' days |
| Periods of the regime | 135 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/replay_night9_fallcalmwide_run/common/backtests/077-03.d1_choppy-agitated-low-close-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
