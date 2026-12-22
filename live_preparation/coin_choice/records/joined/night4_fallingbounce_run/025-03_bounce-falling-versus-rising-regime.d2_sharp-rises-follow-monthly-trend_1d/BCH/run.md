# Backtest of 025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH as BCHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 9 | -0.081288 | -8.507 |
| w8 | 4 | 0.058285 | 5.098 |
| w9 | 12 | -0.325694 | -38.732 |
| w10 | 8 | 0.129612 | 16.618 |
| w11 | 7 | -0.007077 | -1.358 |
| w12 | 6 | -0.056798 | -12.269 |
| w13 | 7 | -0.045889 | 18.956 |
| w14 | 5 | 0.102195 | 36.227 |
| w15 | 6 | -0.052157 | -12.027 |
| w16 | 9 | -0.061062 | -10.954 |
| w17 | 8 | 0.060694 | -2.133 |
| w18 | 1 | -0.151013 | -4.521 |
| w19 | 6 | -0.120834 | -10.973 |
| w20 | 1 | -0.021469 | -5.996 |
| w21 | 3 | -0.008755 | -6.999 |
| w22 | 7 | 0.033739 | -8.906 |
| w23 | 7 | 0.217421 | 42.077 |
| w24 | 10 | -0.054112 | -3.647 |
| w25 | 5 | -0.048324 | 0.967 |
| w26 | 6 | 0.09246 | -3.479 |
| w27 | 6 | -0.057005 | 32.264 |
| w28 | 4 | 0.065533 | -3.486 |
| w29 | 10 | -0.194034 | -10.728 |
| w30 | 11 | -0.003109 | 3.286 |
| w31 | 2 | -0.008731 | 0.675 |
| w32 | 5 | -0.047539 | -8.955 |

