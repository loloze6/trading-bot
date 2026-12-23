# Backtest of 031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC as LTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 11 | 0.009623 | -7.348 |
| w2 | 11 | 0.184994 | 20.361 |
| w3 | 16 | -0.080513 | -3.739 |
| w4 | 12 | -0.167936 | -16.368 |
| w5 | 13 | -0.078684 | -2.293 |
| w6 | 18 | 0.012793 | 44.075 |
| w7 | 8 | 0.075186 | 2.356 |
| w8 | 8 | 0.098512 | 2.711 |
| w9 | 4 | 0.064208 | 1.029 |
| w10 | 17 | 0.044145 | 16.768 |
| w11 | 13 | 0.108248 | 9.61 |
| w12 | 5 | -0.0677 | -3.959 |
| w13 | 14 | 0.029187 | 8.413 |
| w14 | 11 | -0.062829 | 10.419 |
| w15 | 21 | 0.139784 | 34.463 |
| w16 | 17 | 0.101265 | 24.131 |
| w17 | 11 | 0.102334 | 9.438 |
| w18 | 12 | -0.011874 | 0.784 |
| w19 | 5 | -0.116148 | -6.437 |
| w20 | 5 | -0.091021 | -6.416 |
| w21 | 10 | 0.049523 | 12.851 |
| w22 | 17 | 0.069606 | 5.475 |
| w23 | 13 | 0.303943 | 18.542 |
| w24 | 13 | -0.087162 | -0.836 |
| w25 | 11 | 0.001844 | 17.673 |
| w26 | 9 | 0.133925 | 3.658 |
| w27 | 14 | 0.085482 | 36.078 |
| w28 | 11 | 0.067112 | -1.44 |
| w29 | 17 | -0.01571 | 12.183 |
| w30 | 7 | -0.473546 | -31.693 |
| w31 | 12 | 0.054694 | -2.347 |
| w32 | 10 | 0.161733 | 4.947 |

