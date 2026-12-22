# Backtest of 031-01.g1_weekly-gains-carry-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1_weekly-gains-carry-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: TRX as TRXUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 7 | -0.096121 | 3.172 |
| w16 | 9 | -0.001963 | 3.272 |
| w17 | 7 | 0.04552 | 5.072 |
| w18 | 7 | 0.059765 | 2.802 |
| w19 | 7 | 0.036617 | 0.72 |
| w20 | 5 | -0.081395 | -3.976 |
| w21 | 9 | -0.011142 | -2.748 |
| w22 | 6 | -0.027119 | -0.832 |
| w23 | 13 | 0.024436 | 1.705 |
| w24 | 10 | 0.034458 | 5.172 |
| w25 | 8 | 0.110512 | 8.905 |
| w26 | 10 | 0.065992 | 8.213 |
| w27 | 9 | 0.011399 | 11.101 |
| w28 | 9 | 0.026231 | 2.661 |
| w29 | 13 | -0.045274 | -3.218 |
| w30 | 6 | -0.015246 | -1.944 |
| w31 | 9 | 0.232349 | 14.089 |
| w32 | 10 | 0.032041 | 0.07 |

