# Backtest of 031-01.g1.g1_midweek-run-carries-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1_midweek-run-carries-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ALGO as ALGOUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ALGOUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 16 | 0.184908 | 28.409 |
| w15 | 15 | -0.010421 | -4.572 |
| w16 | 15 | -0.031411 | -2.381 |
| w17 | 11 | 0.018885 | 0.952 |
| w18 | 18 | -0.023298 | -5.239 |
| w19 | 12 | 0.07046 | 3.27 |
| w20 | 14 | 0.023594 | 2.02 |
| w21 | 15 | -0.031799 | -9.387 |
| w22 | 14 | 0.051076 | 2.02 |
| w23 | 13 | 0.078554 | 7.635 |
| w24 | 14 | -0.060793 | -11.926 |
| w25 | 13 | -0.005164 | -5.413 |
| w26 | 17 | -0.038656 | -7.802 |
| w27 | 15 | -0.005749 | -6.794 |
| w28 | 10 | -0.0553 | -5.074 |
| w29 | 17 | 0.095674 | 7.534 |
| w30 | 15 | -0.035591 | -6.213 |
| w31 | 16 | 0.024163 | -0.626 |
| w32 | 14 | -0.107201 | -12.169 |

