# Backtest of 001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/validation_run/plans/001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SHIB as SHIBUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SHIBUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 13 | -0.032751 | -7.175 |
| w22 | 29 | 0.088734 | 36.37 |
| w23 | 23 | 0.020834 | -1.247 |
| w24 | 40 | -0.086832 | -5.162 |
| w25 | 29 | 0.240475 | 173.515 |
| w26 | 21 | -0.125767 | -13.552 |
| w27 | 49 | 0.027671 | 29.465 |
| w28 | 10 | -0.040385 | -7.006 |
| w29 | 25 | 0.005481 | -3.221 |
| w30 | 10 | -0.044963 | -7.631 |
| w31 | 25 | -0.090276 | -12.794 |
| w32 | 25 | -0.044781 | -12.238 |

