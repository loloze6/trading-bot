# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d3_large-weekend-fall-rebound.b1_turbulent-weekend-fall-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d3_large-weekend-fall-rebound.b1_turbulent-weekend-fall-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP as XRPUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | 0.186895 | 0.0 |
| w13 | 10 | 0.087447 | 5.059 |
| w14 | 2 | 0.064266 | -1.357 |
| w15 | 8 | 0.264538 | 9.394 |
| w16 | 7 | -0.083428 | -2.117 |
| w17 | 3 | 0.275515 | 9.826 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | -0.198918 | -7.018 |
| w20 | 1 | -0.013274 | -3.74 |
| w21 | 6 | 0.151035 | 18.714 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | -0.017101 | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 4 | 0.464486 | 9.115 |
| w26 | 5 | -0.089023 | 14.51 |
| w27 | 6 | 0.001199 | 5.233 |
| w28 | 13 | 0.031348 | 13.947 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 5 | -0.019849 | -2.643 |
| w32 | 1 | 0.049083 | 1.786 |

