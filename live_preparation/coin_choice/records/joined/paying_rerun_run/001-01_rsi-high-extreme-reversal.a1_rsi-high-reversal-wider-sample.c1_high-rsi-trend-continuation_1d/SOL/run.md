# Backtest of 001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/validation_run/plans/001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SOL as SOLUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SOLUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 21 | -0.030625 | -7.322 |
| w21 | 13 | -0.072614 | -13.649 |
| w22 | 32 | 0.012186 | 17.301 |
| w23 | 28 | 0.068502 | 10.84 |
| w24 | 38 | 0.101509 | 171.838 |
| w25 | 39 | 0.117034 | 37.837 |
| w26 | 37 | -0.044086 | -6.071 |
| w27 | 38 | 0.025187 | 27.895 |
| w28 | 27 | -0.005669 | -0.577 |
| w29 | 49 | -0.060554 | 0.299 |
| w30 | 16 | 0.040277 | -0.947 |
| w31 | 24 | -0.048973 | -9.316 |
| w32 | 23 | 0.162461 | 51.141 |

