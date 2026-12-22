# Backtest of 031-01.g1.g1_midweek-run-carries-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1_midweek-run-carries-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ATOM as ATOMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ATOMUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 16 | -0.077101 | -12.324 |
| w13 | 13 | -0.046291 | -9.024 |
| w14 | 16 | 0.113418 | 13.301 |
| w15 | 14 | 0.020944 | -2.762 |
| w16 | 13 | -0.052985 | -7.265 |
| w17 | 15 | 0.095614 | 12.185 |
| w18 | 13 | -0.009612 | -2.55 |
| w19 | 14 | 0.047349 | 2.638 |
| w20 | 12 | -0.055033 | -9.986 |
| w21 | 17 | 0.013591 | -1.906 |
| w22 | 16 | -0.02902 | -4.856 |
| w23 | 14 | 0.018607 | -2.019 |
| w24 | 17 | 0.06847 | -2.293 |
| w25 | 12 | 0.07462 | 1.574 |
| w26 | 18 | -0.091477 | -13.64 |
| w27 | 15 | -0.032908 | -11.476 |
| w28 | 12 | -0.020399 | -3.952 |
| w29 | 17 | 0.086939 | 4.283 |
| w30 | 14 | -0.125297 | -14.178 |
| w31 | 12 | 0.089337 | 4.918 |
| w32 | 16 | -0.010136 | -6.522 |

