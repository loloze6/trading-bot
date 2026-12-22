# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: CRV as CRVUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- CRVUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 4 | -0.011926 | 1.466 |
| w17 | 4 | 0.005082 | -2.96 |
| w18 | 5 | -0.004722 | 1.767 |
| w19 | 3 | 0.024568 | 3.336 |
| w20 | 1 | 0.033831 | 11.938 |
| w21 | 6 | 0.002499 | -0.603 |
| w22 | 0 | None | 0.0 |
| w23 | 3 | -0.014976 | 0.79 |
| w24 | 2 | 0.011043 | 2.59 |
| w25 | 4 | 0.03515 | -0.702 |
| w26 | 1 | 0.062914 | 10.545 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | 0.07523 | -1.795 |
| w29 | 1 | 0.002418 | 0.61 |
| w30 | 0 | None | 0.0 |
| w31 | 5 | -0.001602 | -2.222 |
| w32 | 1 | 0.00587 | 0.099 |

