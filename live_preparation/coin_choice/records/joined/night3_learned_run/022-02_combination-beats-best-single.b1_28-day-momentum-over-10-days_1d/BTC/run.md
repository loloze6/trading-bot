# Backtest of 022-02_combination-beats-best-single.b1_28-day-momentum-over-10-days_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_learned_run/plans/022-02_combination-beats-best-single.b1_28-day-momentum-over-10-days_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC as BTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 36 | -0.047042 | 0.782 |
| w2 | 33 | 0.063287 | -2.261 |
| w3 | 39 | -0.002528 | 73.357 |
| w4 | 47 | -0.167999 | -43.36 |
| w5 | 30 | 0.034787 | 118.595 |
| w6 | 32 | -0.000479 | 58.702 |
| w7 | 43 | -0.100506 | -11.852 |
| w8 | 46 | -0.089518 | -20.96 |
| w9 | 42 | 0.023212 | 72.598 |
| w10 | 32 | 0.024705 | 41.777 |
| w11 | 39 | -0.033015 | 32.923 |
| w12 | 41 | -0.064297 | -1.431 |
| w13 | 43 | -0.018651 | 7.773 |
| w14 | 31 | 0.010093 | -10.294 |
| w15 | 30 | 0.129252 | 138.509 |
| w16 | 38 | -0.073681 | 13.109 |
| w17 | 24 | 0.107366 | 40.22 |
| w18 | 29 | 0.032662 | 2.213 |
| w19 | 47 | -0.074356 | -10.604 |
| w20 | 46 | 0.006103 | 49.84 |
| w21 | 43 | -0.138074 | -32.583 |
| w22 | 30 | -0.044297 | -12.007 |
| w23 | 43 | -0.001739 | -25.761 |
| w24 | 36 | 0.030599 | 61.165 |
| w25 | 21 | 0.102138 | 9.396 |
| w26 | 56 | -0.128014 | -33.175 |
| w27 | 34 | 0.027845 | 76.345 |
| w28 | 46 | -0.077815 | -8.053 |
| w29 | 43 | -0.004457 | 12.851 |
| w30 | 48 | 0.029828 | -14.025 |
| w31 | 37 | 0.024134 | -33.241 |
| w32 | 48 | 0.130841 | 51.082 |

