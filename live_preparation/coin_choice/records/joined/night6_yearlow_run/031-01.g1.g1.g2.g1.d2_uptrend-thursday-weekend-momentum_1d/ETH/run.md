# Backtest of 031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ETH as ETHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ETHUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 15 | -0.00619 | 26.511 |
| w2 | 5 | -0.319024 | -34.475 |
| w3 | 6 | 0.05484 | -1.565 |
| w4 | 19 | 0.081836 | 11.601 |
| w5 | 14 | -0.073014 | 3.068 |
| w6 | 13 | -0.016247 | 16.68 |
| w7 | 6 | 0.033708 | 11.232 |
| w8 | 1 | -0.118222 | -0.625 |
| w9 | 1 | -0.008464 | -0.001 |
| w10 | 10 | 0.078422 | 9.645 |
| w11 | 11 | -0.012412 | 7.008 |
| w12 | 3 | -0.029061 | -0.701 |
| w13 | 7 | 0.066711 | 2.715 |
| w14 | 14 | -0.026168 | 42.131 |
| w15 | 13 | -0.011167 | 16.234 |
| w16 | 20 | -0.061317 | 1.387 |
| w17 | 9 | 0.125276 | 24.942 |
| w18 | 12 | -0.03095 | -3.448 |
| w19 | 4 | 0.079676 | 4.01 |
| w20 | 3 | -0.147343 | -4.039 |
| w21 | 3 | 0.071055 | 6.419 |
| w22 | 15 | 0.09936 | 18.867 |
| w23 | 7 | -0.080967 | -5.426 |
| w24 | 12 | -0.102341 | -5.392 |
| w25 | 13 | -0.052587 | -4.528 |
| w26 | 6 | 0.00409 | 2.54 |
| w27 | 9 | 0.07329 | 21.09 |
| w28 | 0 | 0.107323 | 0.0 |
| w29 | 15 | -0.011626 | 11.938 |
| w30 | 2 | -0.336263 | -12.284 |
| w31 | 5 | 0.066836 | 1.212 |
| w32 | 3 | 0.110353 | 2.322 |

