# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC as BTCUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 28 | -0.037157 | -5.372 |
| w2 | 27 | -0.007251 | 7.701 |
| w3 | 27 | -0.051252 | 6.407 |
| w4 | 31 | -0.012196 | -3.213 |
| w5 | 32 | 0.000347 | -1.067 |
| w6 | 30 | -0.021911 | -4.871 |
| w7 | 29 | 0.010995 | -6.846 |
| w8 | 29 | -0.011566 | 9.117 |
| w9 | 24 | 0.016151 | 2.236 |
| w10 | 17 | 0.036583 | 6.232 |
| w11 | 25 | -0.013676 | 32.95 |
| w12 | 17 | 0.039885 | 18.39 |
| w13 | 24 | 0.018559 | -14.02 |
| w14 | 30 | 0.012669 | 22.084 |
| w15 | 28 | 0.031963 | 9.437 |
| w16 | 20 | -0.02035 | 4.755 |
| w17 | 25 | 0.026891 | 17.502 |
| w18 | 27 | 0.018981 | -13.648 |
| w19 | 20 | 0.019478 | -4.921 |
| w20 | 23 | 0.036199 | 25.66 |
| w21 | 26 | -0.013574 | -10.237 |
| w22 | 16 | 0.060981 | 15.757 |
| w23 | 19 | -0.002139 | 5.816 |
| w24 | 16 | 0.030279 | 32.689 |
| w25 | 24 | 0.03318 | 29.851 |
| w26 | 19 | 0.016095 | 10.632 |
| w27 | 16 | -0.00127 | 9.324 |
| w28 | 12 | 0.027721 | -8.361 |
| w29 | 22 | 0.023842 | -2.745 |
| w30 | 17 | -0.010727 | -0.851 |
| w31 | 21 | -0.00798 | -0.562 |
| w32 | 25 | 0.002118 | -7.419 |

