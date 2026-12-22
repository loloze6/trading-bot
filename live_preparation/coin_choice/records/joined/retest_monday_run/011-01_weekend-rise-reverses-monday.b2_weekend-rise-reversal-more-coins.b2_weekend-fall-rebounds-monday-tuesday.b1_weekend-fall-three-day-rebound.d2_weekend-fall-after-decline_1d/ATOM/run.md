# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ATOM as ATOMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ATOMUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 7 | 0.257195 | 21.891 |
| w13 | 10 | 0.125957 | 7.542 |
| w14 | 6 | 0.061802 | 3.976 |
| w15 | 5 | -0.100632 | -20.881 |
| w16 | 2 | 0.066915 | 5.42 |
| w17 | 2 | 0.253965 | 11.767 |
| w18 | 10 | -0.038173 | 21.302 |
| w19 | 13 | 0.159662 | 11.295 |
| w20 | 5 | -0.155203 | -24.506 |
| w21 | 8 | 0.051363 | 13.626 |
| w22 | 4 | 0.00181 | 2.871 |
| w23 | 9 | 0.058742 | 1.062 |
| w24 | 6 | -0.048818 | 0.538 |
| w25 | 13 | 0.070882 | 8.314 |
| w26 | 10 | 0.034533 | -0.761 |
| w27 | 10 | 0.054375 | 20.462 |
| w28 | 15 | -0.045932 | -1.846 |
| w29 | 7 | 0.139832 | 18.043 |
| w30 | 7 | -0.037051 | -5.357 |
| w31 | 21 | 0.157168 | 22.334 |
| w32 | 11 | 0.001692 | -15.768 |

