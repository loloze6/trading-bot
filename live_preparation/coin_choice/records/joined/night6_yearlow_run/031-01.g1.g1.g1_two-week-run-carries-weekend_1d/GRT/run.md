# Backtest of 031-01.g1.g1.g1_two-week-run-carries-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g1_two-week-run-carries-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: GRT as GRTUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 16 | 0.031245 | 1.486 |
| w18 | 28 | -0.143155 | -10.024 |
| w19 | 23 | 0.095072 | 13.497 |
| w20 | 26 | -0.160458 | -20.863 |
| w21 | 25 | 0.063297 | -4.838 |
| w22 | 23 | 0.041968 | 24.1 |
| w23 | 18 | -0.063271 | 0.044 |
| w24 | 26 | 0.027584 | 16.199 |
| w25 | 22 | 0.16085 | 30.343 |
| w26 | 26 | -0.019864 | 3.723 |
| w27 | 22 | 0.081526 | 5.918 |
| w28 | 21 | 0.019326 | 12.238 |
| w29 | 24 | -0.021106 | 0.031 |
| w30 | 25 | -0.08576 | -14.117 |
| w31 | 23 | -0.038131 | -5.585 |
| w32 | 27 | -0.148525 | -16.026 |

