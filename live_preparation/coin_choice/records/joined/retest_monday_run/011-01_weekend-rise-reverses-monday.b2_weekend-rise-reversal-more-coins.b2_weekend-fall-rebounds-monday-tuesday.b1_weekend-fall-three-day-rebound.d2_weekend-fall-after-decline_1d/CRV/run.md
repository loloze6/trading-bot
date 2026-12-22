# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: CRV as CRVUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- CRVUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 5 | 0.000385 | 8.883 |
| w17 | 7 | 0.256596 | 30.993 |
| w18 | 7 | 0.034141 | 47.344 |
| w19 | 13 | 0.040829 | 12.569 |
| w20 | 4 | -0.055146 | -1.882 |
| w21 | 12 | 0.039891 | 17.698 |
| w22 | 5 | 0.217416 | 19.359 |
| w23 | 8 | -0.217077 | -17.562 |
| w24 | 6 | -0.111214 | -0.723 |
| w25 | 11 | 0.152801 | 7.567 |
| w26 | 12 | 0.144858 | 5.854 |
| w27 | 9 | -0.013699 | 21.612 |
| w28 | 12 | 0.03088 | 5.271 |
| w29 | 5 | 0.185545 | 0.167 |
| w30 | 6 | -0.089346 | -1.469 |
| w31 | 19 | 0.132171 | 6.265 |
| w32 | 8 | -0.003587 | -8.252 |

