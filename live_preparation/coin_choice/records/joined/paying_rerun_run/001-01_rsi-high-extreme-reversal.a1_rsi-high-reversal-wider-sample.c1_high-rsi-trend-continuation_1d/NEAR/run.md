# Backtest of 001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/validation_run/plans/001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: NEAR as NEARUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 31 | -0.032923 | 7.328 |
| w23 | 9 | -0.097695 | -7.249 |
| w24 | 35 | 0.069517 | 92.122 |
| w25 | 41 | 0.09018 | 41.101 |
| w26 | 36 | -0.05892 | -9.429 |
| w27 | 34 | 0.040321 | 16.652 |
| w28 | 13 | -0.076881 | -5.773 |
| w29 | 32 | 0.003773 | -1.51 |
| w30 | 24 | -0.034378 | -8.255 |
| w31 | 40 | -0.078782 | -10.839 |
| w32 | 31 | 0.057753 | 40.864 |

