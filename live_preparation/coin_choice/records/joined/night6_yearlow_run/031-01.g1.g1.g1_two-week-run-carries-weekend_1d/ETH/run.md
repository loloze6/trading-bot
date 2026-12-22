# Backtest of 031-01.g1.g1.g1_two-week-run-carries-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g1_two-week-run-carries-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ETH as ETHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ETHUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 19 | 0.055187 | 26.283 |
| w2 | 18 | -0.047407 | -0.026 |
| w3 | 24 | 0.001661 | 4.468 |
| w4 | 22 | -0.203679 | 27.995 |
| w5 | 22 | 0.045606 | 21.546 |
| w6 | 26 | -0.051006 | -0.403 |
| w7 | 21 | 0.108077 | 20.485 |
| w8 | 21 | 0.06233 | 7.092 |
| w9 | 24 | 0.038885 | 8.568 |
| w10 | 24 | 0.000567 | 3.062 |
| w11 | 20 | 0.115296 | 23.509 |
| w12 | 20 | -0.03706 | -4.402 |
| w13 | 24 | 0.014339 | 5.021 |
| w14 | 26 | 0.29159 | 26.1 |
| w15 | 27 | 0.011894 | 13.01 |
| w16 | 25 | -0.045225 | 7.58 |
| w17 | 18 | 0.079839 | 6.777 |
| w18 | 24 | -0.016755 | -5.039 |
| w19 | 27 | 0.084663 | 11.652 |
| w20 | 23 | 0.082324 | -0.464 |
| w21 | 25 | 0.031859 | 4.095 |
| w22 | 20 | -0.046827 | 3.999 |
| w23 | 24 | -0.092118 | -6.252 |
| w24 | 27 | -0.01788 | 6.749 |
| w25 | 21 | 0.020022 | 11.653 |
| w26 | 22 | -0.010916 | 13.864 |
| w27 | 24 | 0.07327 | 14.096 |
| w28 | 21 | -0.02559 | -0.19 |
| w29 | 19 | 0.036803 | 18.886 |
| w30 | 20 | -0.028438 | -12.504 |
| w31 | 26 | 0.04992 | 12.123 |
| w32 | 27 | -0.05189 | -15.286 |

