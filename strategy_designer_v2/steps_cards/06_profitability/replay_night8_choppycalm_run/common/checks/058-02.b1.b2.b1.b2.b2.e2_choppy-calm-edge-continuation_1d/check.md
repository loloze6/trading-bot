---
backtest: 058-02.b1.b2.b1.b2.b2.e2_choppy-calm-edge-continuation_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: choppy calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.5846 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.406 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.4063 | above 0 | yes |
| Calmar | 0.397 | above 0.75 | no |
| Trades per day | 0.5386 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.784 % |
| Yearly return | +19.0 % (over 4.3 years) |
| Days in a position | 96 % of the days of the regime |
| Mean daily return, on days in a position | 8.86 bps |
| Days of the regime | 12 % of the coins' days |
| Periods of the regime | 194 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/replay_night8_choppycalm_run/common/backtests/058-02.b1.b2.b1.b2.b2.e2_choppy-calm-edge-continuation_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
