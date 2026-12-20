---
backtest: 140-01.b1.d3_rising-market-heavy-up-momentum_4h
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 4h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: rising
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.382 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.2683 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.269 | above 0 | yes |
| Calmar | 1.374 | above 0.75 | yes |
| Trades per day | 0.272 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.240 % |
| Yearly return | +34.8 % (over 8.15 years) |
| Days in a position | 26 % of the days of the regime |
| Mean daily return, on days in a position | 34.66 bps |
| Days of the regime | 30 % of the coins' days |
| Periods of the regime | 348 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/n1217_fast4h_run/common/backtests/140-01.b1.d3_rising-market-heavy-up-momentum_4h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
