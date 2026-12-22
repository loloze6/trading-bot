# Backtest of 031-01.g1.g1.g1_two-week-run-carries-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g1_two-week-run-carries-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ADA as ADAUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ADAUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 25 | 0.06423 | -1.532 |
| w11 | 26 | -0.10491 | -11.856 |
| w12 | 26 | -0.029281 | -4.808 |
| w13 | 23 | -0.015125 | 0.319 |
| w14 | 23 | 0.115224 | 3.198 |
| w15 | 21 | 0.222663 | 21.659 |
| w16 | 25 | 0.172836 | 16.878 |
| w17 | 22 | 0.048962 | 18.402 |
| w18 | 23 | -0.101475 | -6.433 |
| w19 | 22 | 0.064996 | 23.848 |
| w20 | 28 | -0.045587 | -11.152 |
| w21 | 25 | 0.030471 | -6.672 |
| w22 | 16 | 0.04265 | 4.942 |
| w23 | 23 | 0.025928 | 4.488 |
| w24 | 27 | -0.003548 | 2.294 |
| w25 | 27 | 0.141307 | 6.024 |
| w26 | 26 | -0.035552 | 4.118 |
| w27 | 23 | 0.095717 | 18.454 |
| w28 | 22 | 0.009705 | -39.034 |
| w29 | 23 | 0.044695 | 9.357 |
| w30 | 20 | -0.029301 | -12.183 |
| w31 | 17 | 0.028174 | 3.895 |
| w32 | 24 | -0.059223 | -21.867 |

