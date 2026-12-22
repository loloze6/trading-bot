# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: FIL as FILUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 56 | -0.008938 | 8.809 |
| w18 | 50 | -0.043665 | -22.584 |
| w19 | 59 | 0.007318 | -2.045 |
| w20 | 43 | -0.021482 | -33.847 |
| w21 | 49 | 0.007085 | -15.971 |
| w22 | 64 | -0.005765 | -15.385 |
| w23 | 38 | -0.004951 | -11.312 |
| w24 | 48 | -0.000948 | 2.952 |
| w25 | 65 | 0.010009 | 7.539 |
| w26 | 58 | -0.002581 | -11.458 |
| w27 | 49 | 0.038264 | 22.905 |
| w28 | 53 | 0.027347 | 23.506 |
| w29 | 62 | 0.00123 | 4.33 |
| w30 | 51 | 0.025805 | -12.377 |
| w31 | 47 | -0.011741 | -8.592 |
| w32 | 58 | -0.0063 | -3.384 |

