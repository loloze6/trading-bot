# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH as BCHUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 55 | 0.017046 | 11.005 |
| w8 | 65 | -0.009223 | 10.755 |
| w9 | 61 | -0.013997 | 5.008 |
| w10 | 47 | -0.010161 | 11.33 |
| w11 | 55 | 0.00965 | 0.497 |
| w12 | 59 | -0.033127 | 2.529 |
| w13 | 54 | 0.002313 | -9.425 |
| w14 | 67 | 0.01687 | 0.539 |
| w15 | 63 | -0.008358 | -4.952 |
| w16 | 58 | 0.003408 | 7.057 |
| w17 | 56 | 0.003107 | 15.546 |
| w18 | 60 | 0.015842 | -23.002 |
| w19 | 57 | 0.001635 | -10.206 |
| w20 | 61 | 0.013054 | -0.696 |
| w21 | 52 | -0.003654 | -10.757 |
| w22 | 65 | -0.007753 | -12.767 |
| w23 | 53 | 0.004675 | -3.877 |
| w24 | 64 | 0.006234 | -4.344 |
| w25 | 63 | -0.011683 | -28.312 |
| w26 | 65 | 0.030884 | -12.195 |
| w27 | 57 | -0.00112 | 28.524 |
| w28 | 43 | 0.009681 | 16.78 |
| w29 | 63 | 0.01029 | -8.69 |
| w30 | 54 | -0.018341 | -17.442 |
| w31 | 58 | -0.022594 | -8.17 |
| w32 | 61 | 0.014537 | 3.575 |

