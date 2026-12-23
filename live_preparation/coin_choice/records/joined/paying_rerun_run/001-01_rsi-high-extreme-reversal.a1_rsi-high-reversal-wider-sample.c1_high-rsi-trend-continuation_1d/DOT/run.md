# Backtest of 001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/validation_run/plans/001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOT as DOTUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 30 | 0.016356 | 7.168 |
| w18 | 32 | -0.049605 | -10.6 |
| w19 | 19 | 0.01995 | -4.619 |
| w20 | 18 | 0.020702 | -2.973 |
| w21 | 12 | -0.123068 | -14.804 |
| w22 | 38 | -0.049936 | 3.59 |
| w23 | 19 | -0.130092 | -13.276 |
| w24 | 44 | 0.027885 | 30.319 |
| w25 | 20 | 0.129665 | 22.396 |
| w26 | 18 | -0.139071 | -11.523 |
| w27 | 32 | 0.152309 | 58.61 |
| w28 | 11 | -0.078943 | -6.006 |
| w29 | 26 | -0.020651 | -7.463 |
| w30 | 20 | -0.017725 | -10.193 |
| w31 | 17 | -0.126022 | -8.974 |
| w32 | 19 | -0.032009 | -7.132 |

