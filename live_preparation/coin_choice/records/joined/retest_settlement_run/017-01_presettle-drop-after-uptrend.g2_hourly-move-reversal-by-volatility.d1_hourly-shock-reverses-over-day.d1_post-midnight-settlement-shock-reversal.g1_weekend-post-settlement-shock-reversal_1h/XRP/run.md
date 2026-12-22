# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP as XRPUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 54 | -0.033892 | 5.071 |
| w7 | 27 | 0.005562 | 2.758 |
| w8 | 60 | 6.3e-05 | 6.938 |
| w9 | 62 | 0.000173 | 21.501 |
| w10 | 55 | 0.012378 | 13.198 |
| w11 | 55 | 0.011959 | 13.376 |
| w12 | 62 | -0.035549 | -2.218 |
| w13 | 59 | 0.002638 | 10.36 |
| w14 | 52 | 0.008455 | 41.062 |
| w15 | 66 | -0.015042 | -33.949 |
| w16 | 58 | 0.008784 | -20.378 |
| w17 | 65 | 0.02051 | 34.537 |
| w18 | 62 | 0.017063 | -15.597 |
| w19 | 57 | 0.000315 | 6.562 |
| w20 | 57 | 0.010915 | 12.956 |
| w21 | 52 | -0.012795 | 13.989 |
| w22 | 64 | 0.010853 | -6.128 |
| w23 | 56 | 0.017614 | 4.775 |
| w24 | 58 | 0.017378 | -11.494 |
| w25 | 55 | 0.01044 | -5.019 |
| w26 | 55 | 0.00836 | -14.859 |
| w27 | 60 | 0.006909 | 31.911 |
| w28 | 50 | 0.018268 | 20.749 |
| w29 | 66 | -0.013812 | 4.983 |
| w30 | 53 | -0.007617 | 11.363 |
| w31 | 53 | 0.005931 | -6.37 |
| w32 | 62 | 0.004221 | 2.718 |

