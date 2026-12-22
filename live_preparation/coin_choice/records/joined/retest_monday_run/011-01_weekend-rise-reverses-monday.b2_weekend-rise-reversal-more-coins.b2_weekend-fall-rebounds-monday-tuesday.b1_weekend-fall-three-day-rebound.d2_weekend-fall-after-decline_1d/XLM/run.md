# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM as XLMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (a hole of 9 days); w6 (a hole of 122 days); w7 (a hole of 46 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 8 | -0.013532 | -6.468 |
| w9 | 7 | -0.001838 | -2.348 |
| w10 | 8 | -0.114778 | -6.997 |
| w11 | 13 | 0.017882 | 19.712 |
| w12 | 4 | 0.070198 | 30.407 |
| w13 | 8 | 0.172432 | 15.644 |
| w14 | 6 | 0.164619 | 17.449 |
| w15 | 7 | -0.10881 | -24.483 |
| w16 | 5 | 0.045882 | 7.589 |
| w17 | 2 | 0.267243 | 9.424 |
| w18 | 9 | -0.080845 | -1.044 |
| w19 | 12 | 0.14309 | 9.495 |
| w20 | 9 | -0.17501 | -27.47 |
| w21 | 6 | 0.018225 | -27.087 |
| w22 | 7 | -0.012172 | 4.617 |
| w23 | 7 | -0.034388 | 0.718 |
| w24 | 7 | -0.10795 | -4.061 |
| w25 | 11 | 0.107202 | -4.9 |
| w26 | 12 | 0.12905 | 33.564 |
| w27 | 5 | -0.008886 | 26.43 |
| w28 | 15 | 0.023106 | 7.997 |
| w29 | 5 | 0.095617 | 5.193 |
| w30 | 7 | -0.164712 | -8.427 |
| w31 | 12 | 0.09363 | 9.437 |
| w32 | 12 | -0.049564 | -3.454 |

