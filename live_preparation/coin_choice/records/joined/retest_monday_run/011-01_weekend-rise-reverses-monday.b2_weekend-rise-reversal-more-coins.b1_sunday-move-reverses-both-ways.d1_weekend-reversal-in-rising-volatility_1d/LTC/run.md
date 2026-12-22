# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC as LTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 9 | -0.084403 | -21.45 |
| w2 | 8 | 0.175635 | 10.934 |
| w3 | 9 | 0.053139 | 5.303 |
| w4 | 14 | -0.013149 | -17.993 |
| w5 | 10 | 0.064793 | -6.037 |
| w6 | 20 | 0.128483 | 19.771 |
| w7 | 9 | 0.091088 | 4.113 |
| w8 | 12 | 0.005626 | -6.592 |
| w9 | 11 | -0.037802 | -3.409 |
| w10 | 10 | 0.166506 | 3.957 |
| w11 | 10 | 0.015826 | -6.919 |
| w12 | 9 | 0.178817 | 7.307 |
| w13 | 13 | 0.062188 | -2.141 |
| w14 | 8 | 0.089833 | 6.963 |
| w15 | 15 | -0.006468 | 11.968 |
| w16 | 5 | 0.018249 | -0.468 |
| w17 | 12 | 0.292611 | 23.578 |
| w18 | 11 | 0.018014 | 17.336 |
| w19 | 7 | -0.183702 | -2.68 |
| w20 | 5 | 0.054191 | -2.331 |
| w21 | 10 | -0.034827 | -1.485 |
| w22 | 10 | 0.000752 | -6.004 |
| w23 | 7 | 0.099944 | 5.766 |
| w24 | 8 | 0.067584 | 7.761 |
| w25 | 14 | 0.206093 | -0.928 |
| w26 | 6 | 0.192977 | 9.274 |
| w27 | 16 | -0.094726 | -12.938 |
| w28 | 6 | -0.071731 | -8.637 |
| w29 | 10 | -0.0435 | -11.142 |
| w30 | 9 | -0.037082 | 7.191 |
| w31 | 6 | -0.029715 | -3.998 |
| w32 | 10 | -0.012881 | -4.721 |

