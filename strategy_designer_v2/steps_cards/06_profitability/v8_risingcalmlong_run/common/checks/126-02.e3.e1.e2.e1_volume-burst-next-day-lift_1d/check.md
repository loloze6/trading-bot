---
backtest: 126-02.e3.e1.e2.e1_volume-burst-next-day-lift_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: rising calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.869 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.4429 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.72 | above 0 | yes |
| Calmar | 3.695 | above 0.75 | yes |
| Trades per day | 0.1533 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.827 % |
| Yearly return | +80.9 % (over 4.79 years) |
| Days in a position | 27 % of the days of the regime |
| Mean daily return, on days in a position | 65.39 bps |
| Days of the regime | 11 % of the coins' days |
| Periods of the regime | 180 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/common/backtests/126-02.e3.e1.e2.e1_volume-burst-next-day-lift_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
