---
backtest: 032-02.b1_choppy-downside-break-one-day-rebound_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: choppy
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.757 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.1592 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.6717 | above 0 | yes |
| Calmar | 0.7271 | above 0.75 | no |
| Trades per day | 0.01994 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.291 % |
| Yearly return | +4.1 % (over 7.83 years) |
| Days in a position | 4 % of the days of the regime |
| Mean daily return, on days in a position | 29.95 bps |
| Days of the regime | 23 % of the coins' days |
| Periods of the regime | 439 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/replay_night7_rangefail_run/common/backtests/032-02.b1_choppy-downside-break-one-day-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
