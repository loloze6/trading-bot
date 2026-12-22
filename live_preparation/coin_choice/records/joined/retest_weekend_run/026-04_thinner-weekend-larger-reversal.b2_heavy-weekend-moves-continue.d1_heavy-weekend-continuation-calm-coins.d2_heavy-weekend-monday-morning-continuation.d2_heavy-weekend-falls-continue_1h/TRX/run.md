# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: TRX as TRXUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 2 | -0.00851 | -1.497 |
| w17 | 0 | 0.018318 | 0.0 |
| w18 | 1 | 0.049042 | 3.714 |
| w19 | 1 | 0.030369 | 5.349 |
| w20 | 4 | 0.031389 | 12.348 |
| w21 | 4 | -0.002189 | 0.817 |
| w22 | 0 | -0.006916 | 0.0 |
| w23 | 4 | 0.013742 | -0.328 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | -0.010449 | -1.664 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.005019 | -0.11 |
| w28 | 4 | 0.027766 | -5.121 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.002301 | 0.009 |
| w31 | 4 | -0.007293 | 0.094 |
| w32 | 0 | None | 0.0 |

