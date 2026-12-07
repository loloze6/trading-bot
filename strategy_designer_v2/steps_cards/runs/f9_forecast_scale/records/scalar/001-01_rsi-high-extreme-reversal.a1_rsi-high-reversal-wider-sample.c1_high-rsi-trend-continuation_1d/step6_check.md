---
backtest: 001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: none named: every day
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.54 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.6021 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.383 | above 0 | yes |
| Calmar | 1.569 | above 0.75 | yes |
| Trades per day | 0.2304 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.541 % |
| Yearly return | +50.8 % (over 10.59 years) |
| Days in a position | 45 % of the days of the regime |
| Mean daily return, on days in a position | 27.34 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 442 |

- Decided by: every measure passed
Record: `steps_cards/../../../../../tmp/claude-0/s/505418365687/scratchpad/f9s/scalar/steps/04_backtest/paying_rerun_run/common/backtests/001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
