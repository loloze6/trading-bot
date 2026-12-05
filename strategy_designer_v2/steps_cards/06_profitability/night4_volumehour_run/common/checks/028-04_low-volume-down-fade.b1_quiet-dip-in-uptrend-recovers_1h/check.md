---
backtest: 028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.4205 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.6798 | above 0 | no |
| Lowest Sharpe, one window left out | 0.2926 | above 0 | yes |
| Calmar | 0.09633 | above 0.75 | no |
| Trades per day | 1.264 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.881 % |
| Yearly return | +5.8 % (over 10.59 years) |
| Days in a position | 43 % of the days of the regime |
| Mean daily return, on days in a position | 4.54 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 291 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/night4_volumehour_run/common/backtests/028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
