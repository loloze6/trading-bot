---
backtest: 023-03_flatter-range-stronger-reversion.d2_monthly-return-momentum-continuation_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.133 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.101 | above 0 | yes |
| Mean daily return, on days in a position | 0.0012 | at least 0.0005 | yes |
| Lowest Sharpe, one window left out | 0.9961 | above 0 | yes |
| Calmar | 1.161 | above 0.75 | yes |
| Trades per day | 0.3704 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.017 % |
| Yearly return | +43.8 % (over 10.59 years) |
| Days in a position | 100 % of the coins' days |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/night4_range_run/common/backtests/023-03_flatter-range-stronger-reversion.d2_monthly-return-momentum-continuation_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
