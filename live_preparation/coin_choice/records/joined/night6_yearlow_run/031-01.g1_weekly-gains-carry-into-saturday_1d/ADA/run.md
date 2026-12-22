# Backtest of 031-01.g1_weekly-gains-carry-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1_weekly-gains-carry-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ADA as ADAUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ADAUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 8 | 0.124625 | 13.6 |
| w11 | 5 | -0.054941 | -3.387 |
| w12 | 5 | -0.043708 | -4.41 |
| w13 | 13 | -0.06952 | -10.001 |
| w14 | 11 | 0.213936 | 22.209 |
| w15 | 6 | 0.062436 | 5.022 |
| w16 | 9 | 0.08499 | 11.462 |
| w17 | 11 | -0.021231 | 1.358 |
| w18 | 3 | 0.086798 | 2.405 |
| w19 | 4 | 0.112634 | 5.983 |
| w20 | 6 | 0.086532 | 3.698 |
| w21 | 6 | 0.147216 | 6.235 |
| w22 | 11 | -0.020432 | 0.037 |
| w23 | 2 | -0.050424 | -4.681 |
| w24 | 8 | 0.029494 | 6.351 |
| w25 | 7 | 0.069943 | 3.603 |
| w26 | 7 | 0.116048 | 6.575 |
| w27 | 9 | 0.116364 | 16.36 |
| w28 | 5 | -0.026146 | -3.611 |
| w29 | 6 | 0.082051 | 6.09 |
| w30 | 4 | -0.007305 | -1.804 |
| w31 | 7 | -0.062871 | -5.759 |
| w32 | 6 | 0.069788 | 2.977 |

