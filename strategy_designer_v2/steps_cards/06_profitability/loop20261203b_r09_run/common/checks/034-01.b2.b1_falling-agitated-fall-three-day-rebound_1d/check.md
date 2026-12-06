---
backtest: 034-01.b2.b1_falling-agitated-fall-three-day-rebound_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: falling agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.8425 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.292 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.6203 | above 0 | yes |
| Calmar | 0.6426 | above 0.75 | no |
| Trades per day | 0.4933 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.786 % |
| Yearly return | +25.9 % (over 3.26 years) |
| Days in a position | 85 % of the days of the regime |
| Mean daily return, on days in a position | 9.27 bps |
| Days of the regime | 11 % of the coins' days |
| Periods of the regime | 166 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/loop20261203b_r09_run/common/backtests/034-01.b2.b1_falling-agitated-fall-three-day-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
