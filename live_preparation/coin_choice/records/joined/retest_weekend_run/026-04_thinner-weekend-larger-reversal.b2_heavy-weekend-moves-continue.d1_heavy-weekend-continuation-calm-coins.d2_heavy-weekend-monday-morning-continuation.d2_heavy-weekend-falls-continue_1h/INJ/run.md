# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: INJ as INJUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- INJUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 3 | 0.025987 | 7.413 |
| w20 | 9 | 0.029717 | 6.14 |
| w21 | 2 | None | -0.079 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | 0.002297 | -2.247 |
| w24 | 2 | 0.000931 | -0.069 |
| w25 | 2 | 0.028525 | -0.142 |
| w26 | 1 | 0.050888 | 6.544 |
| w27 | 2 | 0.027763 | -0.223 |
| w28 | 6 | 0.049951 | -7.917 |
| w29 | 0 | 0.009829 | 0.0 |
| w30 | 2 | -0.016288 | -0.404 |
| w31 | 6 | -0.03757 | -2.903 |
| w32 | 2 | -0.017725 | -0.665 |

