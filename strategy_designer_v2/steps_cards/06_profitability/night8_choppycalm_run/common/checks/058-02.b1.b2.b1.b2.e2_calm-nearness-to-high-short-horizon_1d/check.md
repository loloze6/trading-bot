---
backtest: 058-02.b1.b2.b1.b2.e2_calm-nearness-to-high-short-horizon_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.8669 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.02142 | above 0 | yes |
| Mean daily return, on days in a position | 0.001111 | at least 0.0005 | yes |
| Lowest Sharpe, one window left out | 0.7768 | above 0 | yes |
| Calmar | 0.4735 | above 0.75 | no |
| Trades per day | 0.1908 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.415 % |
| Yearly return | +21.9 % (over 10.59 years) |
| Days in a position | 58 % of the coins' days |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/night8_choppycalm_run/common/backtests/058-02.b1.b2.b1.b2.e2_calm-nearness-to-high-short-horizon_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
