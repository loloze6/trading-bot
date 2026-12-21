---
backtest: 135-01_rising-market-shock-next-rise_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: rising
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.126 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.09899 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.943 | above 0 | yes |
| Calmar | 0.6626 | above 0.75 | no |
| Trades per day | 0.5871 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.359 % |
| Yearly return | +29.5 % (over 8.26 years) |
| Days in a position | 99 % of the days of the regime |
| Mean daily return, on days in a position | 8.06 bps |
| Days of the regime | 32 % of the coins' days |
| Periods of the regime | 356 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/n1217_model_run/common/backtests/135-01_rising-market-shock-next-rise_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
