# Backtest of 025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC as BTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 2 | 0.015981 | 8.33 |
| w2 | 5 | 0.125963 | 16.432 |
| w3 | 16 | 0.05634 | 36.662 |
| w4 | 7 | -0.177462 | -36.676 |
| w5 | 4 | 0.065133 | 13.308 |
| w6 | 8 | 0.169454 | 22.045 |
| w7 | 2 | 0.005138 | 0.063 |
| w8 | 5 | -0.030039 | -0.77 |
| w9 | 5 | 0.008681 | 3.261 |
| w10 | 8 | 0.019268 | 13.688 |
| w11 | 10 | -0.122456 | 0.379 |
| w12 | 2 | 0.082504 | -0.255 |
| w13 | 4 | -0.013292 | 0.467 |
| w14 | 5 | -0.131477 | -0.803 |
| w15 | 10 | -0.073956 | 0.549 |
| w16 | 6 | 0.113 | 4.865 |
| w17 | 4 | 0.005253 | -12.265 |
| w18 | 3 | -0.040249 | 1.791 |
| w19 | 2 | 0.082765 | -3.525 |
| w20 | 7 | 0.204815 | 33.076 |
| w21 | 9 | 0.053062 | -15.629 |
| w22 | 12 | 0.180336 | 50.879 |
| w23 | 8 | -0.005671 | 1.96 |
| w24 | 7 | -0.12966 | 8.113 |
| w25 | 9 | 0.0353 | 19.849 |
| w26 | 6 | -0.100695 | -0.212 |
| w27 | 5 | -0.028284 | 28.134 |
| w28 | 5 | 0.146075 | 6.239 |
| w29 | 7 | -0.048173 | -3.474 |
| w30 | 3 | 0.007664 | 10.844 |
| w31 | 7 | 0.082493 | 1.538 |
| w32 | 5 | 0.212603 | 18.969 |

