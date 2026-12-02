---
backtest: 077-03.d1.b1_widest-low-close-next-day-rebound_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: choppy agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.8452 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.2169 | above 0 | no |
| Lowest Sharpe, one window left out | 0.6212 | above 0 | yes |
| Calmar | 0.5843 | above 0.75 | no |
| Trades per day | 0.04632 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.169 % |
| Yearly return | +17.8 % (over 3.6 years) |
| Days in a position | 9 % of the days of the regime |
| Mean daily return, on days in a position | 54.52 bps |
| Days of the regime | 7 % of the coins' days |
| Periods of the regime | 135 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/replay_night9_fallcalmwide_run/common/backtests/077-03.d1.b1_widest-low-close-next-day-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
