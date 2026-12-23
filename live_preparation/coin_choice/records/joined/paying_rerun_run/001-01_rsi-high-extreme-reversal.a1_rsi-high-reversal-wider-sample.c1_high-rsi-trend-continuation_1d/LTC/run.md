# Backtest of 001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/validation_run/plans/001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC as LTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 23 | -0.10298 | -14.563 |
| w2 | 24 | 0.099996 | 26.972 |
| w3 | 31 | -0.160679 | -29.042 |
| w4 | 36 | 0.101471 | 69.582 |
| w5 | 62 | -0.000492 | 39.988 |
| w6 | 27 | 0.130989 | 111.985 |
| w7 | 27 | -0.088925 | -10.198 |
| w8 | 11 | 0.013277 | -2.654 |
| w9 | 18 | -0.164797 | -12.468 |
| w10 | 40 | -0.060205 | 19.895 |
| w11 | 33 | 0.041606 | 4.062 |
| w12 | 17 | -0.018575 | -4.317 |
| w13 | 37 | 0.018538 | 17.788 |
| w14 | 43 | -0.089556 | -1.288 |
| w15 | 44 | -0.012109 | 23.759 |
| w16 | 53 | -0.04235 | 11.551 |
| w17 | 27 | 0.056869 | 6.177 |
| w18 | 35 | 0.009272 | -2.07 |
| w19 | 22 | -0.013092 | -7.173 |
| w20 | 22 | -0.026518 | -7.059 |
| w21 | 39 | -0.070952 | -11.939 |
| w22 | 46 | -0.060976 | -2.518 |
| w23 | 27 | -0.129752 | -21.119 |
| w24 | 33 | -0.112848 | -13.054 |
| w25 | 34 | 0.001736 | 8.335 |
| w26 | 17 | -0.165392 | -10.417 |
| w27 | 49 | -0.020181 | 19.456 |
| w28 | 35 | -0.143347 | -18.126 |
| w29 | 45 | 0.008229 | 14.314 |
| w30 | 19 | -0.189362 | -27.296 |
| w31 | 20 | -0.048818 | -9.875 |
| w32 | 24 | 0.046974 | 1.548 |

