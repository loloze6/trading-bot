---
backtest: 033-03.b2_rising-market-range-top-continuation_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: rising
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.663 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.6845 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.506 | above 0 | yes |
| Calmar | 2.194 | above 0.75 | yes |
| Trades per day | 0.4866 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.971 % |
| Yearly return | +74.3 % (over 8.18 years) |
| Days in a position | 100 % of the days of the regime |
| Mean daily return, on days in a position | 17.24 bps |
| Days of the regime | 31 % of the coins' days |
| Periods of the regime | 315 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/replay_night7_rangefail_run/common/backtests/033-03.b2_rising-market-range-top-continuation_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
