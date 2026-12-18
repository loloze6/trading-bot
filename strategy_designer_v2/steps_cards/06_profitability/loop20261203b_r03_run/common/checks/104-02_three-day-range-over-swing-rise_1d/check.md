---
backtest: 104-02_three-day-range-over-swing-rise_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: rising agitated
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.9156 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.1373 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.6661 | above 0 | yes |
| Calmar | 0.7654 | above 0.75 | yes |
| Trades per day | 0.4314 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.059 % |
| Yearly return | +32.7 % (over 5.87 years) |
| Days in a position | 99 % of the days of the regime |
| Mean daily return, on days in a position | 9.93 bps |
| Days of the regime | 15 % of the coins' days |
| Periods of the regime | 182 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/loop20261203b_r03_run/common/backtests/104-02_three-day-range-over-swing-rise_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
