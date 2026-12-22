# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ATOM as ATOMUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ATOMUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 45 | -0.031756 | 1.899 |
| w13 | 41 | 0.011437 | -11.458 |
| w14 | 55 | 0.015711 | 18.731 |
| w15 | 61 | -0.025301 | -7.771 |
| w16 | 63 | 0.035321 | 18.473 |
| w17 | 64 | 0.001755 | 24.528 |
| w18 | 55 | 0.02435 | 7.199 |
| w19 | 57 | -0.01609 | -18.771 |
| w20 | 62 | -0.016257 | 12.087 |
| w21 | 63 | 0.024946 | -8.372 |
| w22 | 55 | -0.015647 | 15.774 |
| w23 | 64 | 0.005666 | -18.428 |
| w24 | 66 | -0.005992 | 4.912 |
| w25 | 59 | 0.02975 | -3.556 |
| w26 | 66 | 0.002024 | -0.635 |
| w27 | 59 | 0.017482 | 19.096 |
| w28 | 54 | 0.028597 | 20.435 |
| w29 | 58 | -0.006272 | 8.752 |
| w30 | 54 | 0.003528 | 0.841 |
| w31 | 47 | 0.019639 | -6.179 |
| w32 | 58 | -0.023361 | 11.646 |

