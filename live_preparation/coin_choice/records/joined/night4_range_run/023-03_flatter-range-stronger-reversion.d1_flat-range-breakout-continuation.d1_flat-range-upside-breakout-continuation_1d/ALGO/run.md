# Backtest of 023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_range_run/plans/023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ALGO as ALGOUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ALGOUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 45 | -0.01489 | 48.216 |
| w15 | 23 | -0.03293 | -8.54 |
| w16 | 43 | -0.026165 | 33.274 |
| w17 | 26 | -0.054497 | -5.584 |
| w18 | 24 | -0.119205 | -5.048 |
| w19 | 22 | 0.044351 | -8.473 |
| w20 | 25 | -0.117841 | -39.015 |
| w21 | 20 | 0.169921 | 23.02 |
| w22 | 32 | -0.050401 | -10.809 |
| w23 | 19 | -0.141205 | -28.288 |
| w24 | 44 | 0.048703 | 56.983 |
| w25 | 30 | 0.034809 | 2.913 |
| w26 | 21 | -0.05518 | -13.362 |
| w27 | 21 | 0.099615 | 41.143 |
| w28 | 19 | -0.007849 | -1.021 |
| w29 | 25 | 0.035812 | 19.206 |
| w30 | 8 | -0.038016 | -12.177 |
| w31 | 31 | 0.009154 | -5.403 |
| w32 | 25 | 0.043023 | -8.219 |

