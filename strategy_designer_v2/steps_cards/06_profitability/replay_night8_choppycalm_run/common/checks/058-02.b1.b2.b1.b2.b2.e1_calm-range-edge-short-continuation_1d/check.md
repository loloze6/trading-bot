---
backtest: 058-02.b1.b2.b1.b2.b2.e1_calm-range-edge-short-continuation_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.157 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.8132 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.004 | above 0 | yes |
| Calmar | 1.279 | above 0.75 | yes |
| Trades per day | 0.6134 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.456 % |
| Yearly return | +54.8 % (over 6.89 years) |
| Days in a position | 98 % of the days of the regime |
| Mean daily return, on days in a position | 15.22 bps |
| Days of the regime | 47 % of the coins' days |
| Periods of the regime | 275 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/replay_night8_choppycalm_run/common/backtests/058-02.b1.b2.b1.b2.b2.e1_calm-range-edge-short-continuation_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
