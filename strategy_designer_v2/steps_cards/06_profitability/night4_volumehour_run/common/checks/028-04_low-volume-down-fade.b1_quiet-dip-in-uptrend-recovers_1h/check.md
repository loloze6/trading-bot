---
backtest: 028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.03556 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.022 | above 0 | no |
| Lowest Sharpe, one window left out | -0.1951 | above 0 | no |
| Calmar | -0.02402 | above 0.75 | no |
| Trades per day | 1.236 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.838 % |
| Yearly return | -1.8 % (over 10.59 years) |
| Days in a position | 42 % of the days of the regime |
| Mean daily return, on days in a position | -0.37 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 464 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night4_volumehour_run/common/backtests/028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
