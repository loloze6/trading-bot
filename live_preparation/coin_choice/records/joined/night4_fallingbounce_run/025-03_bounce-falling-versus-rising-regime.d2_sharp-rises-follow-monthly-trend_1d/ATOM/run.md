# Backtest of 025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ATOM as ATOMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ATOMUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 6 | -0.103714 | 2.984 |
| w13 | 10 | 0.027602 | -13.725 |
| w14 | 9 | 0.139231 | 17.61 |
| w15 | 7 | -0.095677 | -15.87 |
| w16 | 7 | 0.060797 | 12.028 |
| w17 | 9 | 0.047069 | 19.792 |
| w18 | 7 | 0.120551 | 15.313 |
| w19 | 7 | -0.075588 | -1.788 |
| w20 | 8 | 0.062669 | 20.186 |
| w21 | 4 | 0.030727 | -17.437 |
| w22 | 12 | 0.028836 | 4.95 |
| w23 | 5 | -0.045899 | 5.892 |
| w24 | 5 | -0.084486 | -1.577 |
| w25 | 6 | -0.02243 | 4.876 |
| w26 | 3 | -0.063683 | 6.532 |
| w27 | 4 | 0.038878 | 29.246 |
| w28 | 3 | 0.307182 | 2.205 |
| w29 | 5 | 0.180869 | 7.907 |
| w30 | 2 | 0.051467 | 2.063 |
| w31 | 7 | -0.062752 | -2.516 |
| w32 | 4 | -0.01961 | -0.995 |

