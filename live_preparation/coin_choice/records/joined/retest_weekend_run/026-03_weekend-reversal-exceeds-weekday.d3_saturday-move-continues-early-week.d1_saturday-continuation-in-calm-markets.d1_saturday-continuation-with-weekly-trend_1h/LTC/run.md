# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC as LTCUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1 (the coin's 1h history is shorter than the plan's warm-up: 9480 bars asked, 2967 before the window); w2 (the coin's 1h history is shorter than the plan's warm-up: 9480 bars asked, 4248 before the window); w3 (the coin's 1h history is shorter than the plan's warm-up: 9480 bars asked, 5740 before the window); w4 (the coin's 1h history is shorter than the plan's warm-up: 9480 bars asked, 6761 before the window); w5 (the coin's 1h history is shorter than the plan's warm-up: 9480 bars asked, 8664 before the window).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 0 | 0.021104 | 0.0 |
| w7 | 0 | -0.008813 | 0.0 |
| w8 | 0 | -0.004499 | 0.0 |
| w9 | 0 | -0.025946 | 0.0 |
| w10 | 2 | -0.034119 | -0.804 |
| w11 | 6 | 0.006146 | 6.2 |
| w12 | 13 | -0.000359 | 5.709 |
| w13 | 6 | -0.006138 | 7.975 |
| w14 | 17 | -0.005164 | 22.803 |
| w15 | 8 | 0.007344 | -2.651 |
| w16 | 0 | None | 0.0 |
| w17 | 11 | 0.001631 | 11.293 |
| w18 | 8 | 0.029289 | -10.601 |
| w19 | 14 | 0.04448 | 8.189 |
| w20 | 6 | -0.001249 | 9.268 |
| w21 | 16 | 0.01551 | -13.349 |
| w22 | 15 | -0.023977 | 1.45 |
| w23 | 9 | -0.012836 | 2.141 |
| w24 | 16 | 0.024453 | 11.279 |
| w25 | 6 | 0.009789 | -4.424 |
| w26 | 3 | 0.003551 | 2.673 |
| w27 | 14 | 0.002082 | -8.943 |
| w28 | 2 | 0.016395 | 1.222 |
| w29 | 16 | 0.030302 | -7.108 |
| w30 | 11 | 0.011869 | -0.325 |
| w31 | 16 | 0.015204 | -1.31 |
| w32 | 18 | 0.001627 | -7.052 |

