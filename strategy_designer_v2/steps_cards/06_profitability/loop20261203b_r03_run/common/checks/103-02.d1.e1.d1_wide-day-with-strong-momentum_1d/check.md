---
backtest: 103-02.d1.e1.d1_wide-day-with-strong-momentum_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: rising agitated
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.199 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.4206 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.9351 | above 0 | yes |
| Calmar | 1.235 | above 0.75 | yes |
| Trades per day | 0.483 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.819 % |
| Yearly return | +42.9 % (over 5.87 years) |
| Days in a position | 99 % of the days of the regime |
| Mean daily return, on days in a position | 11.52 bps |
| Days of the regime | 15 % of the coins' days |
| Periods of the regime | 182 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/loop20261203b_r03_run/common/backtests/103-02.d1.e1.d1_wide-day-with-strong-momentum_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
