# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC as LTCUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.020904 | 0.0 |
| w2 | 14 | -0.002677 | 1.982 |
| w3 | 0 | None | 0.0 |
| w4 | 17 | 0.003061 | -1.148 |
| w5 | 29 | -0.016177 | -1.326 |
| w6 | 29 | 0.028275 | 66.116 |
| w7 | 13 | 0.005025 | -9.284 |
| w8 | 23 | -0.014591 | 12.181 |
| w9 | 19 | -0.012832 | 2.123 |
| w10 | 27 | 0.004763 | -10.977 |
| w11 | 26 | 0.029716 | 6.071 |
| w12 | 23 | 0.022084 | 24.666 |
| w13 | 25 | 0.031269 | -4.585 |
| w14 | 34 | -0.00695 | 30.042 |
| w15 | 30 | -0.009856 | -4.98 |
| w16 | 16 | -0.016829 | -11.669 |
| w17 | 24 | 0.007826 | 11.67 |
| w18 | 23 | 0.010625 | -11.777 |
| w19 | 23 | 0.028129 | 4.674 |
| w20 | 28 | 0.011776 | 8.322 |
| w21 | 28 | 0.009944 | -6.64 |
| w22 | 32 | -0.00981 | 2.112 |
| w23 | 20 | -0.002458 | 7.478 |
| w24 | 30 | 0.027183 | 4.012 |
| w25 | 30 | -0.000676 | 5.727 |
| w26 | 19 | -0.028424 | -5.828 |
| w27 | 27 | -0.019244 | -4.792 |
| w28 | 24 | 0.064672 | 8.762 |
| w29 | 27 | 0.047903 | -4.039 |
| w30 | 18 | 0.013183 | -16.878 |
| w31 | 18 | -0.019735 | -8.329 |
| w32 | 25 | 0.021863 | -9.741 |

