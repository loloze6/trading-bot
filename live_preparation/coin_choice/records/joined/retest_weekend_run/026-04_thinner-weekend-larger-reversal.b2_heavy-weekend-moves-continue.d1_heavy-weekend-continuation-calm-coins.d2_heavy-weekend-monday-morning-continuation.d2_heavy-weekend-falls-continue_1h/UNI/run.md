# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: UNI as UNIUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- UNIUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 2 | -0.016274 | -7.952 |
| w18 | 1 | 0.045385 | 3.382 |
| w19 | 4 | 0.042028 | 9.871 |
| w20 | 2 | -0.004588 | 4.192 |
| w21 | 1 | 0.016791 | 1.199 |
| w22 | 0 | 0.067388 | 0.0 |
| w23 | 5 | 0.011281 | -0.253 |
| w24 | 4 | -0.003455 | 1.638 |
| w25 | 2 | 0.033173 | -0.219 |
| w26 | 1 | 0.097785 | 16.931 |
| w27 | 0 | None | 0.0 |
| w28 | 2 | 0.046212 | -4.052 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.000189 | 2.324 |
| w31 | 2 | -0.035015 | -1.931 |
| w32 | 0 | -0.001293 | 0.0 |

