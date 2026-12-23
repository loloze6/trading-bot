# Backtest of 001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/validation_run/plans/001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ADA as ADAUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ADAUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 30 | -0.110013 | -13.632 |
| w12 | 24 | -0.063179 | -7.611 |
| w13 | 36 | 0.065021 | 38.685 |
| w14 | 48 | -0.014542 | 39.146 |
| w15 | 44 | -0.025957 | 5.39 |
| w16 | 48 | 0.095501 | 96.009 |
| w17 | 24 | 0.065551 | 57.841 |
| w18 | 9 | -0.126376 | -11.809 |
| w19 | 15 | 0.049832 | 2.683 |
| w20 | 26 | -0.047974 | -11.15 |
| w21 | 10 | -0.153441 | -11.749 |
| w22 | 44 | -0.046844 | 10.478 |
| w23 | 14 | -0.229933 | -12.833 |
| w24 | 30 | 0.134503 | 140.691 |
| w25 | 23 | 0.105794 | 13.145 |
| w26 | 18 | -0.071139 | -8.31 |
| w27 | 30 | 0.234679 | 149.82 |
| w28 | 17 | -0.165322 | -13.757 |
| w29 | 33 | 0.008992 | 9.016 |
| w30 | 12 | -0.040785 | -7.394 |
| w31 | 10 | -0.171598 | -8.599 |
| w32 | 24 | 0.030004 | -0.122 |

