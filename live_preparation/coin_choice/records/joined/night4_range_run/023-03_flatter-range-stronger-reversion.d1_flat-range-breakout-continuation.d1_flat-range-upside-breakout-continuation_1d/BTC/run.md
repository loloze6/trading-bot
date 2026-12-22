# Backtest of 023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_range_run/plans/023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC as BTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 46 | -0.033584 | -15.551 |
| w2 | 38 | 0.051228 | 63.018 |
| w3 | 63 | 0.030616 | 99.915 |
| w4 | 35 | -0.048249 | -0.058 |
| w5 | 36 | -0.04878 | 1.455 |
| w6 | 44 | 0.099179 | 71.088 |
| w7 | 35 | -0.020828 | -5.515 |
| w8 | 16 | 0.12757 | 10.45 |
| w9 | 24 | -0.167159 | -15.268 |
| w10 | 41 | 0.041293 | 28.238 |
| w11 | 46 | 0.08567 | 78.229 |
| w12 | 25 | 0.012794 | 8.333 |
| w13 | 37 | -0.005165 | 26.86 |
| w14 | 42 | 0.017535 | 17.01 |
| w15 | 36 | 0.143539 | 89.418 |
| w16 | 45 | 0.003987 | 37.255 |
| w17 | 32 | 0.116835 | 11.925 |
| w18 | 26 | 0.17889 | 15.778 |
| w19 | 22 | -0.058385 | -13.39 |
| w20 | 26 | 0.069872 | -4.076 |
| w21 | 24 | -0.067065 | -22.036 |
| w22 | 28 | 0.046543 | 41.487 |
| w23 | 27 | 0.156186 | 3.392 |
| w24 | 48 | -0.027146 | 51.274 |
| w25 | 26 | -0.030113 | 20.428 |
| w26 | 25 | -0.027813 | -10.281 |
| w27 | 44 | 0.007198 | 24.292 |
| w28 | 22 | 0.007751 | -5.94 |
| w29 | 45 | 0.040007 | 10.319 |
| w30 | 11 | -0.019564 | -8.833 |
| w31 | 40 | 0.041028 | 5.767 |
| w32 | 29 | 0.083833 | 32.002 |

