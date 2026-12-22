# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ADA as ADAUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ADAUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 6 | -0.030998 | -2.212 |
| w11 | 5 | 0.017412 | 0.112 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | 0.012569 | 4.563 |
| w14 | 2 | -0.009635 | -0.26 |
| w15 | 6 | -0.037831 | -0.644 |
| w16 | 0 | 0.021699 | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 1 | 0.046026 | 4.88 |
| w19 | 4 | -0.022024 | 0.653 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.012776 | -3.06 |
| w24 | 1 | 0.014933 | 1.965 |
| w25 | 2 | 0.024244 | -1.618 |
| w26 | 1 | 0.107564 | 14.119 |
| w27 | 2 | -0.009647 | -0.52 |
| w28 | 3 | 0.069676 | 2.269 |
| w29 | 0 | 0.00446 | 0.0 |
| w30 | 2 | -0.000663 | 1.626 |
| w31 | 2 | -0.030347 | -2.573 |
| w32 | 0 | 0.02668 | 0.0 |

