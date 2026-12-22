# Backtest of 022-02_combination-beats-best-single.b1_28-day-momentum-over-10-days_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_learned_run/plans/022-02_combination-beats-best-single.b1_28-day-momentum-over-10-days_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC as LTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 35 | -0.088648 | -6.008 |
| w2 | 37 | -0.008709 | 9.986 |
| w3 | 36 | -0.219213 | -48.564 |
| w4 | 30 | 0.108247 | 198.548 |
| w5 | 32 | -0.04841 | 30.095 |
| w6 | 28 | 0.029348 | 73.845 |
| w7 | 32 | -0.061155 | -16.211 |
| w8 | 46 | -0.101074 | -11.62 |
| w9 | 40 | -0.023213 | 37.072 |
| w10 | 46 | -0.069132 | 13.364 |
| w11 | 39 | 0.084004 | 16.153 |
| w12 | 45 | -0.121041 | -8.835 |
| w13 | 43 | 0.013224 | 9.886 |
| w14 | 27 | -0.038873 | 12.635 |
| w15 | 42 | 0.053571 | 53.562 |
| w16 | 40 | -0.111308 | 3.454 |
| w17 | 38 | -0.009858 | 11.449 |
| w18 | 37 | 0.020214 | -14.896 |
| w19 | 37 | -0.08774 | -13.464 |
| w20 | 43 | -0.00835 | 32.966 |
| w21 | 38 | -0.08361 | -3.15 |
| w22 | 56 | -0.071802 | -15.534 |
| w23 | 45 | -0.170906 | -37.469 |
| w24 | 34 | -0.133234 | -22.532 |
| w25 | 36 | 0.028969 | 26.939 |
| w26 | 40 | -0.183596 | -8.457 |
| w27 | 44 | 0.001192 | 72.417 |
| w28 | 31 | -0.094441 | -17.364 |
| w29 | 36 | 0.026163 | 12.608 |
| w30 | 45 | -0.16379 | -14.207 |
| w31 | 38 | 0.009468 | 18.53 |
| w32 | 48 | 0.021033 | 14.502 |

