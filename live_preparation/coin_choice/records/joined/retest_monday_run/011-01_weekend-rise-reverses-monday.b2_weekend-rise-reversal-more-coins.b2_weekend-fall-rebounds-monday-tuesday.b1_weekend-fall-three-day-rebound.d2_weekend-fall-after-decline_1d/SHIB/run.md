# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SHIB as SHIBUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SHIBUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 6 | -0.162505 | -27.122 |
| w21 | 13 | 0.037012 | 0.705 |
| w22 | 7 | 0.029352 | -1.226 |
| w23 | 8 | 0.01598 | -3.11 |
| w24 | 14 | -0.111422 | -2.436 |
| w25 | 10 | -0.014625 | -0.761 |
| w26 | 16 | 0.104283 | 4.823 |
| w27 | 9 | 0.015713 | 17.652 |
| w28 | 19 | 0.057612 | 1.412 |
| w29 | 7 | 0.171459 | 14.427 |
| w30 | 6 | -0.127274 | -2.203 |
| w31 | 22 | 0.108881 | 4.395 |
| w32 | 18 | 0.019116 | -8.442 |

