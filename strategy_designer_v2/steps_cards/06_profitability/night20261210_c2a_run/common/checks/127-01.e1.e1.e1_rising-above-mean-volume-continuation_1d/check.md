---
backtest: 127-01.e1.e1.e1_rising-above-mean-volume-continuation_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: rising
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.812 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.7848 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.664 | above 0 | yes |
| Calmar | 1.951 | above 0.75 | yes |
| Trades per day | 0.3591 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.654 % |
| Yearly return | +68.6 % (over 8.26 years) |
| Days in a position | 66 % of the days of the regime |
| Mean daily return, on days in a position | 23.93 bps |
| Days of the regime | 32 % of the coins' days |
| Periods of the regime | 356 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/night20261210_c2a_run/common/backtests/127-01.e1.e1.e1_rising-above-mean-volume-continuation_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
