# Backtest of 023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_range_run/plans/023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC as LTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 43 | -0.134702 | -9.936 |
| w2 | 31 | 0.082061 | 8.608 |
| w3 | 30 | -0.160437 | -20.108 |
| w4 | 20 | 0.022137 | 16.647 |
| w5 | 48 | -0.158594 | 24.786 |
| w6 | 32 | 0.018074 | 71.619 |
| w7 | 26 | -0.016427 | -9.677 |
| w8 | 15 | 0.029661 | -8.185 |
| w9 | 19 | -0.179478 | -23.542 |
| w10 | 38 | 0.075506 | 34.888 |
| w11 | 27 | 0.007177 | 6.489 |
| w12 | 18 | 0.025593 | 8.807 |
| w13 | 36 | 0.062205 | 31.799 |
| w14 | 31 | -0.21496 | 2.422 |
| w15 | 44 | 0.040489 | 31.21 |
| w16 | 31 | 0.058218 | 45.851 |
| w17 | 22 | 0.090183 | 6.21 |
| w18 | 21 | 0.042744 | 13.524 |
| w19 | 26 | -0.066454 | -24.373 |
| w20 | 26 | -0.059456 | -39.031 |
| w21 | 27 | -0.098936 | -6.201 |
| w22 | 34 | 0.051165 | 11.682 |
| w23 | 27 | -0.136966 | -33.815 |
| w24 | 41 | -0.073633 | 4.934 |
| w25 | 43 | -0.10862 | -4.089 |
| w26 | 34 | -0.139946 | -22.876 |
| w27 | 47 | -0.012408 | 9.196 |
| w28 | 29 | -0.154382 | -30.426 |
| w29 | 31 | 0.086325 | 27.493 |
| w30 | 16 | -0.120397 | -26.118 |
| w31 | 30 | -0.008322 | -11.606 |
| w32 | 27 | 0.180228 | 19.742 |

