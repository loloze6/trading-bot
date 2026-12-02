---
backtest: 043-01_falling-agitated-intraday-drop-rebound_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: falling agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.4329 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.2279 | above 0 | no |
| Lowest Sharpe, one window left out | 0.2402 | above 0 | yes |
| Calmar | 0.2027 | above 0.75 | no |
| Trades per day | 0.4111 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.498 % |
| Yearly return | +8.7 % (over 3.19 years) |
| Days in a position | 70 % of the days of the regime |
| Mean daily return, on days in a position | 4.83 bps |
| Days of the regime | 11 % of the coins' days |
| Periods of the regime | 138 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/replay_night7_chopreversal_run/common/backtests/043-01_falling-agitated-intraday-drop-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
