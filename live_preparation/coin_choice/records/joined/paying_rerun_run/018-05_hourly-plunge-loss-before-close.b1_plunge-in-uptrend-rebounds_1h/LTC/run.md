# Backtest of 018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_1h_run/plans/018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC as LTCUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | 0.015744 | 0.0 |
| w2 | 24 | 0.035573 | 0.634 |
| w3 | 0 | 0.059958 | 0.0 |
| w4 | 28 | 0.033018 | 34.159 |
| w5 | 74 | 0.066231 | 82.118 |
| w6 | 80 | 0.026222 | 144.389 |
| w7 | 13 | 0.030289 | 2.566 |
| w8 | 31 | -0.000128 | -7.191 |
| w9 | 14 | -0.009774 | 8.418 |
| w10 | 61 | -0.012459 | 2.422 |
| w11 | 46 | -0.021161 | 22.003 |
| w12 | 20 | 0.035938 | -18.786 |
| w13 | 64 | -0.002361 | 18.867 |
| w14 | 74 | 0.021711 | 22.568 |
| w15 | 68 | -0.001387 | 25.338 |
| w16 | 83 | 0.014534 | 45.219 |
| w17 | 44 | 0.025298 | 1.824 |
| w18 | 50 | -0.019008 | -21.507 |
| w19 | 27 | -0.008459 | -6.526 |
| w20 | 33 | 0.021618 | -7.968 |
| w21 | 44 | -0.024614 | 3.579 |
| w22 | 71 | 0.009383 | 19.662 |
| w23 | 46 | -0.005344 | -19.58 |
| w24 | 73 | 0.036249 | 8.356 |
| w25 | 54 | 0.049622 | 6.275 |
| w26 | 35 | -0.059898 | -8.04 |
| w27 | 85 | -0.011353 | 37.489 |
| w28 | 44 | 0.035372 | -4.993 |
| w29 | 86 | 0.016214 | 66.454 |
| w30 | 24 | 0.005061 | -10.444 |
| w31 | 35 | 0.000581 | -0.42 |
| w32 | 38 | 0.03462 | -24.309 |

