---
backtest: 058-02.b1.g1.b2.b1_agitated-falling-selloffs-rebound_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: falling agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.2794 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.3814 | above 0 | no |
| Lowest Sharpe, one window left out | 0.08357 | above 0 | yes |
| Calmar | 0.1015 | above 0.75 | no |
| Trades per day | 0.399 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.204 % |
| Yearly return | +3.9 % (over 3.19 years) |
| Days in a position | 68 % of the days of the regime |
| Mean daily return, on days in a position | 2.59 bps |
| Days of the regime | 11 % of the coins' days |
| Periods of the regime | 138 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/replay_night8_choppycalm_run/common/backtests/058-02.b1.g1.b2.b1_agitated-falling-selloffs-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
