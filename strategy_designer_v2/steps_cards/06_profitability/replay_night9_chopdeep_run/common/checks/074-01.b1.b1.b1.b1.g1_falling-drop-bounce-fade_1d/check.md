---
backtest: 074-01.b1.b1.b1.b1.g1_falling-drop-bounce-fade_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: falling
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.5859 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.1319 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.3575 | above 0 | yes |
| Calmar | 0.4691 | above 0.75 | no |
| Trades per day | 0.03077 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.538 % |
| Yearly return | +5.7 % (over 7.04 years) |
| Days in a position | 6 % of the days of the regime |
| Mean daily return, on days in a position | 26.61 bps |
| Days of the regime | 45 % of the coins' days |
| Periods of the regime | 362 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/replay_night9_chopdeep_run/common/backtests/074-01.b1.b1.b1.b1.g1_falling-drop-bounce-fade_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
