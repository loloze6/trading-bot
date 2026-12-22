# Backtest of 031-01.g1_weekly-gains-carry-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1_weekly-gains-carry-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AAVE as AAVEUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AAVEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 9 | -0.08465 | -7.937 |
| w18 | 8 | -0.006566 | -1.517 |
| w19 | 6 | -0.017678 | -2.136 |
| w20 | 6 | 0.07817 | 4.108 |
| w21 | 9 | 0.024414 | 0.217 |
| w22 | 11 | 0.024836 | 3.29 |
| w23 | 6 | -0.063457 | -5.32 |
| w24 | 11 | -0.066322 | -1.423 |
| w25 | 7 | 0.04523 | 3.049 |
| w26 | 7 | -0.011425 | -0.747 |
| w27 | 10 | 0.006586 | 4.005 |
| w28 | 8 | -0.002327 | -1.309 |
| w29 | 11 | 0.085591 | 9.363 |
| w30 | 6 | -0.026349 | -2.523 |
| w31 | 6 | -0.147606 | -11.257 |
| w32 | 6 | 0.042927 | 3.298 |

