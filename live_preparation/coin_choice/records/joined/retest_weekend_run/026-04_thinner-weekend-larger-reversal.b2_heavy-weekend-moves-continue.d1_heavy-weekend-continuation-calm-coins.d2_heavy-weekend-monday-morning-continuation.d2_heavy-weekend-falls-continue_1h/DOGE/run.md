# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOGE as DOGEUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 2 | -0.014549 | 0.701 |
| w16 | 0 | 0.002415 | 0.0 |
| w17 | 2 | 0.01909 | 3.119 |
| w18 | 2 | 0.040974 | 4.415 |
| w19 | 2 | -0.019393 | 0.194 |
| w20 | 1 | 0.053581 | 9.457 |
| w21 | 2 | 0.000187 | 0.682 |
| w22 | 2 | -0.013718 | -0.055 |
| w23 | 1 | 0.003746 | 0.399 |
| w24 | 2 | 0.016224 | 1.842 |
| w25 | 2 | 0.02218 | -0.057 |
| w26 | 3 | 0.094647 | 8.138 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | 0.096728 | -1.159 |
| w29 | 4 | 0.010281 | 0.953 |
| w30 | 0 | None | 0.0 |
| w31 | 4 | -0.024789 | -0.876 |
| w32 | 0 | None | 0.0 |

