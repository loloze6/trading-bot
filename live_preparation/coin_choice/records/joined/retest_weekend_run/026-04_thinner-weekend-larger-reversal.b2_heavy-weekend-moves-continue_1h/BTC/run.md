# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC as BTCUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 12 | -0.044569 | -3.191 |
| w2 | 7 | 0.016294 | 23.765 |
| w3 | 6 | -0.034237 | 2.457 |
| w4 | 2 | 0.001779 | 1.804 |
| w5 | 7 | -0.017815 | -9.738 |
| w6 | 3 | -0.009025 | -7.258 |
| w7 | 5 | 0.004935 | -2.03 |
| w8 | 4 | 0.022358 | 3.155 |
| w9 | 2 | -0.035047 | 0.684 |
| w10 | 4 | -0.015805 | -2.803 |
| w11 | 7 | 0.003142 | 27.211 |
| w12 | 2 | 0.054114 | -1.281 |
| w13 | 2 | -0.010568 | 2.716 |
| w14 | 3 | -0.001892 | 18.576 |
| w15 | 4 | 0.050326 | 3.338 |
| w16 | 8 | -0.022381 | 9.34 |
| w17 | 2 | -0.026255 | 0.591 |
| w18 | 2 | 0.033751 | -2.83 |
| w19 | 0 | 0.031536 | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | 0.071416 | 17.275 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.008718 | 1.045 |
| w26 | 1 | 0.115936 | 3.676 |
| w27 | 0 | None | 0.0 |
| w28 | 2 | 0.048453 | -3.482 |
| w29 | 5 | -0.00402 | -7.716 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | -0.033896 | 2.808 |
| w32 | 0 | None | 0.0 |

