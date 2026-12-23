# Backtest of 001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/validation_run/plans/001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: GRT as GRTUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 22 | -0.004109 | -6.858 |
| w19 | 17 | -0.039289 | -8.443 |
| w20 | 20 | 0.031058 | 0.248 |
| w21 | 9 | -0.171484 | -16.67 |
| w22 | 40 | 0.086791 | 94.955 |
| w23 | 21 | -0.114796 | -10.311 |
| w24 | 39 | -0.001956 | 31.547 |
| w25 | 28 | 0.143761 | 54.496 |
| w26 | 22 | -0.063238 | -8.106 |
| w27 | 37 | 0.042661 | 16.257 |
| w28 | 7 | 0.005229 | -1.004 |
| w29 | 30 | -0.024226 | -5.73 |
| w30 | 10 | -0.049643 | -7.826 |
| w31 | 19 | -0.190494 | -11.035 |
| w32 | 20 | -0.021117 | -10.426 |

