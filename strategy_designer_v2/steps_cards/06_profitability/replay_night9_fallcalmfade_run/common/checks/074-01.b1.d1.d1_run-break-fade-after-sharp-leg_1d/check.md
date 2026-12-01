---
backtest: 074-01.b1.d1.d1_run-break-fade-after-sharp-leg_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: falling
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.2363 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.2178 | above 0 | no |
| Lowest Sharpe, one window left out | -0.07219 | above 0 | no |
| Calmar | 0.06156 | above 0.75 | no |
| Trades per day | 0.08186 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.590 % |
| Yearly return | +2.1 % (over 7.04 years) |
| Days in a position | 16 % of the days of the regime |
| Mean daily return, on days in a position | 4.43 bps |
| Days of the regime | 45 % of the coins' days |
| Periods of the regime | 362 |

- Decided by: failed: Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/replay_night9_fallcalmfade_run/common/backtests/074-01.b1.d1.d1_run-break-fade-after-sharp-leg_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
