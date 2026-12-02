---
backtest: 059-01.b1.b1.d2_choppy-calm-rise-up-month_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: choppy calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.9816 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.803 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.6675 | above 0 | yes |
| Calmar | 0.8567 | above 0.75 | yes |
| Trades per day | 0.1437 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 3.016 % |
| Yearly return | +49.7 % (over 4.3 years) |
| Days in a position | 65 % of the days of the regime |
| Mean daily return, on days in a position | 23.83 bps |
| Days of the regime | 12 % of the coins' days |
| Periods of the regime | 194 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/replay_night8_choppyagitated_run/common/backtests/059-01.b1.b1.d2_choppy-calm-rise-up-month_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
