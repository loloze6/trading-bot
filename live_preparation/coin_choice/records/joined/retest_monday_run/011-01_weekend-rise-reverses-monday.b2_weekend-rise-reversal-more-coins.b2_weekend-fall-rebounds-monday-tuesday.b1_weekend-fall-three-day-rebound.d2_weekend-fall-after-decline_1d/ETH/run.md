# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ETH as ETHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ETHUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 2 | -0.086686 | -5.429 |
| w2 | 5 | -0.042196 | -1.932 |
| w3 | 13 | -0.129793 | -0.92 |
| w4 | 2 | -0.047865 | -0.272 |
| w5 | 5 | 0.058076 | 8.486 |
| w6 | 4 | 0.021912 | 2.626 |
| w7 | 9 | -0.019734 | -0.405 |
| w8 | 7 | -0.031498 | -8.178 |
| w9 | 4 | -0.067534 | -7.69 |
| w10 | 10 | 0.020698 | 3.553 |
| w11 | 6 | 0.001857 | -6.26 |
| w12 | 8 | 0.244211 | 28.643 |
| w13 | 8 | 0.141772 | 7.985 |
| w14 | 5 | 0.168585 | 6.907 |
| w15 | 3 | -0.095833 | -11.655 |
| w16 | 4 | 0.174854 | 16.218 |
| w17 | 2 | 0.35989 | 20.931 |
| w18 | 5 | -0.042396 | -2.35 |
| w19 | 11 | 0.18695 | 21.559 |
| w20 | 6 | -0.152048 | -32.319 |
| w21 | 11 | 0.073131 | 11.984 |
| w22 | 3 | -0.030628 | 15.455 |
| w23 | 10 | -0.012128 | 7.056 |
| w24 | 6 | -0.126758 | -0.021 |
| w25 | 4 | 0.060284 | 7.643 |
| w26 | 8 | 0.060077 | -2.681 |
| w27 | 11 | 0.060382 | 29.082 |
| w28 | 20 | 0.012236 | -2.254 |
| w29 | 2 | 0.170306 | 8.188 |
| w30 | 2 | -0.050202 | -2.431 |
| w31 | 8 | 0.13335 | 2.941 |
| w32 | 8 | 0.025412 | -28.525 |

