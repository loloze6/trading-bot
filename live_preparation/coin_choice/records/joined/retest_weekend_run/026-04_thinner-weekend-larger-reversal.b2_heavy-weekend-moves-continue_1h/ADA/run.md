# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ADA as ADAUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ADAUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 13 | -0.037505 | -2.085 |
| w11 | 11 | -0.010293 | 12.318 |
| w12 | 8 | 0.017375 | -2.777 |
| w13 | 6 | 0.011668 | 2.146 |
| w14 | 8 | 0.00944 | -0.644 |
| w15 | 12 | -0.051632 | 10.298 |
| w16 | 12 | 0.002887 | 12.355 |
| w17 | 3 | -0.058122 | -2.171 |
| w18 | 3 | 0.024338 | -4.614 |
| w19 | 4 | -0.02267 | 2.375 |
| w20 | 2 | 0.006558 | -1.197 |
| w21 | 2 | -0.01726 | -7.627 |
| w22 | 6 | 0.131459 | 10.6 |
| w23 | 4 | -0.009937 | -1.432 |
| w24 | 8 | 8.7e-05 | 6.581 |
| w25 | 2 | 0.024244 | 0.726 |
| w26 | 3 | 0.10907 | 3.956 |
| w27 | 6 | 0.00092 | -1.438 |
| w28 | 5 | 0.021954 | -5.063 |
| w29 | 4 | 0.014679 | 2.029 |
| w30 | 4 | -0.000931 | 0.222 |
| w31 | 4 | -0.029011 | -2.546 |
| w32 | 8 | -0.005601 | -9.5 |

