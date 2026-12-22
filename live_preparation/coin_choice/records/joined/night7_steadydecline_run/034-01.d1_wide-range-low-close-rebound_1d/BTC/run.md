# Backtest of 034-01.d1_wide-range-low-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7_steadydecline_run/plans/034-01.d1_wide-range-low-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC as BTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 29 | 0.137292 | 13.727 |
| w2 | 56 | 0.047199 | 12.438 |
| w3 | 2 | 0.034949 | 2.46 |
| w4 | 66 | -0.186064 | -35.328 |
| w5 | 93 | 0.059624 | 64.739 |
| w6 | 71 | -0.042552 | 39.339 |
| w7 | 65 | -0.001067 | -3.201 |
| w8 | 0 | None | 0.0 |
| w9 | 38 | 0.080637 | -3.114 |
| w10 | 28 | -0.037314 | -0.409 |
| w11 | 79 | -0.116904 | -0.786 |
| w12 | 26 | -0.00431 | -5.026 |
| w13 | 44 | 0.092532 | 8.812 |
| w14 | 33 | 0.004574 | 6.506 |
| w15 | 47 | 0.044913 | 26.23 |
| w16 | 70 | -0.014739 | 19.905 |
| w17 | 70 | 0.008898 | -7.539 |
| w18 | 33 | 0.157809 | 20.4 |
| w19 | 27 | -0.004188 | -3.655 |
| w20 | 43 | 0.042895 | -9.923 |
| w21 | 42 | 0.211149 | 22.855 |
| w22 | 23 | 0.071399 | 12.437 |
| w23 | 0 | None | 0.0 |
| w24 | 48 | 0.223959 | 66.067 |
| w25 | 72 | -0.010149 | 9.474 |
| w26 | 70 | 0.097957 | 9.554 |
| w27 | 34 | 0.070444 | 25.29 |
| w28 | 45 | 0.156762 | 18.838 |
| w29 | 4 | -0.019544 | -0.221 |
| w30 | 50 | 0.004496 | -13.367 |
| w31 | 71 | 0.020496 | -18.786 |
| w32 | 35 | -0.013271 | -3.899 |

