# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ETH as ETHUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's 1h history is shorter than the plan's warm-up: 1441 bars asked, 768 before the window).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 6 | -0.006244 | -0.238 |
| w3 | 7 | -0.002947 | 5.194 |
| w4 | 0 | None | 0.0 |
| w5 | 4 | -0.008597 | -1.372 |
| w6 | 1 | 0.019145 | 7.633 |
| w7 | 2 | -0.020977 | -0.356 |
| w8 | 6 | 0.029406 | -1.623 |
| w9 | 4 | -0.009985 | -0.164 |
| w10 | 2 | -0.055131 | -2.311 |
| w11 | 2 | 0.007311 | 0.188 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | -0.012439 | 1.861 |
| w14 | 2 | -0.027082 | -0.261 |
| w15 | 2 | -0.023809 | 2.403 |
| w16 | 3 | -0.003973 | 0.289 |
| w17 | 2 | -0.028229 | -3.301 |
| w18 | 0 | 0.032795 | 0.0 |
| w19 | 2 | 0.014195 | -0.039 |
| w20 | 2 | 0.04325 | 19.767 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.034975 | -0.787 |
| w26 | 1 | 0.163654 | 20.803 |
| w27 | 0 | None | 0.0 |
| w28 | 5 | 0.041637 | 10.54 |
| w29 | 2 | -0.014391 | -1.317 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | -0.027849 | -0.816 |
| w32 | 0 | None | 0.0 |

