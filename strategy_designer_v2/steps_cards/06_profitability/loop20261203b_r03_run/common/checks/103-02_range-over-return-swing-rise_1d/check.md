---
backtest: 103-02_range-over-return-swing-rise_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: rising agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.827 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.04876 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.5987 | above 0 | yes |
| Calmar | 0.6162 | above 0.75 | no |
| Trades per day | 0.5679 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.269 % |
| Yearly return | +30.3 % (over 5.87 years) |
| Days in a position | 99 % of the days of the regime |
| Mean daily return, on days in a position | 9.89 bps |
| Days of the regime | 15 % of the coins' days |
| Periods of the regime | 182 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/loop20261203b_r03_run/common/backtests/103-02_range-over-return-swing-rise_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
