# Backtest of 001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/validation_run/plans/001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: CRV as CRVUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 37 | -0.145922 | -23.066 |
| w18 | 53 | -0.138396 | -12.43 |
| w19 | 16 | -0.065231 | -13.716 |
| w20 | 27 | -0.073326 | -9.048 |
| w21 | 16 | -0.197883 | -20.058 |
| w22 | 28 | 0.071837 | 29.29 |
| w23 | 14 | -0.014059 | -5.617 |
| w24 | 41 | -0.145473 | -11.629 |
| w25 | 20 | 0.128909 | 21.333 |
| w26 | 22 | -0.035763 | -4.253 |
| w27 | 34 | 0.207118 | 141.079 |
| w28 | 30 | -0.026841 | -3.853 |
| w29 | 36 | 0.092412 | 25.973 |
| w30 | 7 | -0.065744 | -3.71 |
| w31 | 23 | -0.036377 | -9.077 |
| w32 | 40 | 0.025865 | 16.813 |

