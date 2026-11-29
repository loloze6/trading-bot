---
backtest: 022-04_signal-weights-carry-forward.b1_nearness-power-turns-around.g1_range-expansion-precedes-rises.d3_range-expansion-ten-day-rise_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.319 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.2877 | above 0 | yes |
| Mean daily return, on days in a position | 0.00224 | at least 0.0005 | yes |
| Lowest Sharpe, one window left out | 1.185 | above 0 | yes |
| Calmar | 1.113 | above 0.75 | yes |
| Trades per day | 0.1503 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.280 % |
| Yearly return | +61.6 % (over 10.59 years) |
| Days in a position | 70 % of the coins' days |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/retest_learned_run/common/backtests/022-04_signal-weights-carry-forward.b1_nearness-power-turns-around.g1_range-expansion-precedes-rises.d3_range-expansion-ten-day-rise_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
