# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC as BTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 5 | 0.091175 | 1.243 |
| w2 | 13 | 0.078569 | 7.127 |
| w3 | 8 | 0.018117 | 15.564 |
| w4 | 15 | -0.066118 | -24.374 |
| w5 | 13 | 0.058205 | 15.919 |
| w6 | 14 | -0.044212 | -1.399 |
| w7 | 9 | 0.014623 | -5.278 |
| w8 | 4 | 0.065303 | -0.287 |
| w9 | 7 | 0.241946 | 35.299 |
| w10 | 8 | 0.033734 | 1.963 |
| w11 | 12 | 0.113129 | 11.804 |
| w12 | 6 | 0.208989 | 9.055 |
| w13 | 11 | 0.148921 | 6.553 |
| w14 | 9 | 0.059674 | 1.457 |
| w15 | 17 | -0.087479 | 6.25 |
| w16 | 7 | -0.008227 | -1.189 |
| w17 | 9 | 0.131409 | 0.779 |
| w18 | 6 | -0.011088 | -6.955 |
| w19 | 9 | -0.06729 | -0.234 |
| w20 | 8 | -0.096199 | -11.067 |
| w21 | 8 | -0.002235 | 1.7 |
| w22 | 13 | 0.15236 | 9.441 |
| w23 | 8 | 0.054814 | 0.639 |
| w24 | 10 | -0.06005 | -2.616 |
| w25 | 11 | -0.084169 | 13.795 |
| w26 | 13 | -0.147882 | -8.058 |
| w27 | 4 | -0.337524 | -16.521 |
| w28 | 10 | 0.107504 | 19.977 |
| w29 | 4 | -0.012224 | 2.207 |
| w30 | 17 | -0.144663 | 4.14 |
| w31 | 6 | 0.080817 | 1.679 |
| w32 | 8 | 0.008178 | 3.518 |

