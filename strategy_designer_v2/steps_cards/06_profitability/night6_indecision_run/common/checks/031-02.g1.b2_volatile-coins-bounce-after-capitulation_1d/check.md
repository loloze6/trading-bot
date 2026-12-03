---
backtest: 031-02.g1.b2_volatile-coins-bounce-after-capitulation_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.6385 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.393 | above 0 | no |
| Mean daily return, on days in a position | 0.003733 | at least 0.0005 | yes |
| Lowest Sharpe, one window left out | 0.5733 | above 0 | yes |
| Calmar | 0.5355 | above 0.75 | no |
| Trades per day | 0.01679 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.375 % |
| Yearly return | +4.4 % (over 10.59 years) |
| Days in a position | 3 % of the coins' days |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/night6_indecision_run/common/backtests/031-02.g1.b2_volatile-coins-bounce-after-capitulation_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
