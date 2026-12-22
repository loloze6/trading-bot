# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ETH as ETHUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's 1h history is shorter than the plan's warm-up: 1441 bars asked, 768 before the window).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 51 | 0.010116 | 2.252 |
| w3 | 53 | 0.039148 | -0.675 |
| w4 | 56 | -0.009372 | 3.255 |
| w5 | 53 | 0.002599 | -2.343 |
| w6 | 56 | -0.011878 | -0.034 |
| w7 | 26 | -0.011446 | -4.842 |
| w8 | 55 | -0.000482 | 3.193 |
| w9 | 64 | 0.002704 | 8.994 |
| w10 | 60 | -0.001913 | 9.533 |
| w11 | 56 | 0.007898 | 3.712 |
| w12 | 59 | -0.057665 | 1.678 |
| w13 | 57 | 0.002778 | -6.756 |
| w14 | 61 | -0.004786 | 18.243 |
| w15 | 63 | 0.00143 | -10.087 |
| w16 | 56 | 0.011406 | 5.631 |
| w17 | 64 | 0.008945 | 19.175 |
| w18 | 56 | -0.007009 | -2.192 |
| w19 | 59 | 0.008149 | 6.415 |
| w20 | 56 | 0.005293 | 11.869 |
| w21 | 57 | -0.010352 | -2.965 |
| w22 | 65 | -0.028182 | 1.199 |
| w23 | 51 | 0.043146 | 3.036 |
| w24 | 57 | 0.004606 | -5.574 |
| w25 | 57 | 0.020901 | 1.371 |
| w26 | 60 | 0.012982 | 5.637 |
| w27 | 64 | 0.019131 | 3.984 |
| w28 | 54 | 0.021549 | 30.788 |
| w29 | 64 | -0.009116 | 4.559 |
| w30 | 53 | 0.008831 | 28.756 |
| w31 | 50 | 0.006298 | 11.221 |
| w32 | 50 | -0.005117 | -2.44 |

