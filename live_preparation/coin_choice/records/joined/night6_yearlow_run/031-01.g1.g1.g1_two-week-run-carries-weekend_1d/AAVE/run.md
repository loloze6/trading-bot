# Backtest of 031-01.g1.g1.g1_two-week-run-carries-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g1_two-week-run-carries-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AAVE as AAVEUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AAVEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 21 | 0.005137 | -13.768 |
| w18 | 25 | -0.056204 | -2.601 |
| w19 | 23 | 0.01351 | 6.367 |
| w20 | 21 | 0.077473 | 1.564 |
| w21 | 21 | 0.078821 | 10.025 |
| w22 | 22 | -0.022261 | 8.167 |
| w23 | 23 | -0.019976 | -3.473 |
| w24 | 21 | -0.039032 | 2.329 |
| w25 | 26 | 0.061998 | 5.672 |
| w26 | 19 | -0.029409 | -5.076 |
| w27 | 25 | -0.035089 | -0.644 |
| w28 | 23 | -0.046346 | -4.573 |
| w29 | 23 | 0.027399 | -0.301 |
| w30 | 20 | -0.089447 | -18.144 |
| w31 | 16 | -0.062882 | -10.087 |
| w32 | 25 | 0.026679 | -1.883 |

