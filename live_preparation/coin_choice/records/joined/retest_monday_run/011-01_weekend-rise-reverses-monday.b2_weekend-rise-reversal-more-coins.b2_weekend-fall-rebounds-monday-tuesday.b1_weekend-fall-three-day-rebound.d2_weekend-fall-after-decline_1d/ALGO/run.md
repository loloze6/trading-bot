# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ALGO as ALGOUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ALGOUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 4 | 0.096931 | 7.132 |
| w15 | 9 | -0.061285 | -7.617 |
| w16 | 2 | 0.059837 | 1.123 |
| w17 | 6 | 0.241055 | 12.059 |
| w18 | 5 | 0.019087 | -11.504 |
| w19 | 15 | 0.090117 | 5.135 |
| w20 | 5 | -0.067706 | 0.093 |
| w21 | 9 | -0.002105 | 6.278 |
| w22 | 1 | -0.04189 | -0.09 |
| w23 | 8 | 0.053244 | 10.047 |
| w24 | 5 | -0.068692 | -0.189 |
| w25 | 12 | 0.095602 | 11.754 |
| w26 | 9 | 0.144297 | 11.891 |
| w27 | 9 | 0.013076 | 19.189 |
| w28 | 17 | -0.031303 | 0.922 |
| w29 | 6 | -0.067668 | 2.183 |
| w30 | 11 | -0.145194 | -5.198 |
| w31 | 9 | 0.090161 | 12.048 |
| w32 | 9 | 0.027239 | 7.906 |

