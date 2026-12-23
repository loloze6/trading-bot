# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LINK as LINKUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LINKUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 6 | -0.027033 | 2.905 |
| w14 | 9 | 0.000966 | 4.886 |
| w15 | 10 | 0.011906 | -0.911 |
| w16 | 11 | 0.033046 | 0.389 |
| w17 | 2 | 0.060188 | 1.046 |
| w18 | 7 | 0.04664 | -4.197 |
| w19 | 2 | -0.010125 | -3.364 |
| w20 | 4 | 0.042228 | 5.496 |
| w21 | 4 | -0.01787 | -0.294 |
| w22 | 8 | 0.026416 | 2.35 |
| w23 | 2 | 0.011272 | -3.055 |
| w24 | 6 | 0.028469 | 2.497 |
| w25 | 6 | 0.02189 | 1.018 |
| w26 | 1 | 0.11343 | 7.416 |
| w27 | 4 | 0.003851 | -2.011 |
| w28 | 7 | 0.040157 | -9.431 |
| w29 | 9 | 0.001097 | -6.261 |
| w30 | 4 | -0.004322 | 2.208 |
| w31 | 2 | -0.036363 | -1.137 |
| w32 | 11 | 0.00247 | 0.917 |

