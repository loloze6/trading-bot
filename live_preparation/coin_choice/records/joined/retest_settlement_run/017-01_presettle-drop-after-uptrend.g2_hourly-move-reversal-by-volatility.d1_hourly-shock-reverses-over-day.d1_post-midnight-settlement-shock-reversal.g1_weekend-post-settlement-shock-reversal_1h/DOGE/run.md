# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOGE as DOGEUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 34 | 0.058911 | 1.981 |
| w15 | 39 | 0.000706 | -4.704 |
| w16 | 53 | 0.012321 | -11.936 |
| w17 | 62 | 0.020586 | 9.443 |
| w18 | 56 | -0.008045 | -13.959 |
| w19 | 61 | -0.000171 | 2.702 |
| w20 | 47 | 0.012246 | 9.956 |
| w21 | 46 | -0.007082 | 6.038 |
| w22 | 64 | -0.021363 | 2.446 |
| w23 | 56 | 0.027784 | 18.771 |
| w24 | 65 | -0.001373 | -15.469 |
| w25 | 61 | 0.004779 | -0.96 |
| w26 | 60 | 0.017091 | -3.359 |
| w27 | 58 | 0.005802 | -23.827 |
| w28 | 49 | 0.022849 | 49.503 |
| w29 | 59 | -0.015491 | -3.967 |
| w30 | 53 | 0.00355 | 8.072 |
| w31 | 56 | 0.000677 | -14.241 |
| w32 | 55 | 0.003719 | 1.692 |

