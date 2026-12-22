# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ADA as ADAUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ADAUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 7 | -0.045197 | 2.949 |
| w11 | 16 | 0.056364 | 21.173 |
| w12 | 9 | 0.110854 | 16.945 |
| w13 | 7 | 0.10132 | 8.136 |
| w14 | 2 | 0.016488 | -4.688 |
| w15 | 6 | -0.134495 | -21.507 |
| w16 | 5 | -0.015738 | 24.274 |
| w17 | 2 | 0.208826 | 16.826 |
| w18 | 10 | -0.160185 | -19.179 |
| w19 | 12 | 0.070668 | 16.184 |
| w20 | 8 | -0.136941 | -21.535 |
| w21 | 10 | 0.028218 | 2.552 |
| w22 | 2 | -0.038577 | 3.502 |
| w23 | 8 | 0.039157 | 6.03 |
| w24 | 4 | -0.038177 | 1.758 |
| w25 | 10 | 0.08156 | 1.337 |
| w26 | 9 | 0.016135 | 15.391 |
| w27 | 12 | -0.005488 | 14.903 |
| w28 | 14 | -0.000774 | 8.817 |
| w29 | 1 | 0.163573 | 5.239 |
| w30 | 5 | -0.08599 | -7.88 |
| w31 | 16 | 0.201693 | 14.098 |
| w32 | 7 | 0.038535 | -10.084 |

