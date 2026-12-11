---
backtest: 127-03.e1_stretched-rise-volume-burst-continues_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: rising
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.568 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.5403 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.442 | above 0 | yes |
| Calmar | 1.228 | above 0.75 | yes |
| Trades per day | 0.06851 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.885 % |
| Yearly return | +64.7 % (over 8.26 years) |
| Days in a position | 36 % of the days of the regime |
| Mean daily return, on days in a position | 43.03 bps |
| Days of the regime | 32 % of the coins' days |
| Periods of the regime | 356 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/night20261210_c2a_run/common/backtests/127-03.e1_stretched-rise-volume-burst-continues_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
