# Backtest of 001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/validation_run/plans/001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: FIL as FILUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- FILUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 11 | -0.027752 | -7.881 |
| w19 | 10 | 0.007841 | -3.461 |
| w20 | 11 | 0.085474 | 4.508 |
| w21 | 10 | -0.100099 | -12.8 |
| w22 | 42 | -0.073125 | 5.074 |
| w23 | 18 | -0.162662 | -14.271 |
| w24 | 47 | -0.029033 | 26.015 |
| w25 | 27 | 0.123383 | 23.909 |
| w26 | 17 | -0.102606 | -8.445 |
| w27 | 41 | 0.056393 | 21.559 |
| w28 | 10 | -0.077703 | -3.593 |
| w29 | 27 | -0.044919 | -12.541 |
| w30 | 17 | -0.023176 | -3.464 |
| w31 | 25 | -0.105436 | -15.684 |
| w32 | 17 | 0.058856 | 7.42 |

