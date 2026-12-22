# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AAVE as AAVEUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AAVEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 4 | 0.318749 | 18.834 |
| w18 | 9 | -0.178063 | 1.129 |
| w19 | 11 | 0.081257 | 12.968 |
| w20 | 6 | -0.151468 | -20.271 |
| w21 | 10 | 0.136255 | 11.742 |
| w22 | 9 | 0.106044 | 13.473 |
| w23 | 9 | -0.031247 | -4.464 |
| w24 | 4 | -0.09941 | -0.686 |
| w25 | 15 | 0.072376 | 3.438 |
| w26 | 11 | 0.150333 | 39.077 |
| w27 | 2 | -0.065071 | 32.044 |
| w28 | 14 | 0.142909 | 9.873 |
| w29 | 4 | 0.223666 | 11.917 |
| w30 | 8 | -0.156187 | -2.728 |
| w31 | 20 | 0.236094 | 33.27 |
| w32 | 11 | 0.004783 | 1.689 |

