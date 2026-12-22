# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: TRX as TRXUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 62 | -0.015602 | -12.114 |
| w16 | 56 | 0.008199 | 9.184 |
| w17 | 64 | 0.006746 | 24.193 |
| w18 | 61 | 0.001209 | -11.159 |
| w19 | 63 | 0.013303 | 0.264 |
| w20 | 30 | -0.009034 | 13.117 |
| w21 | 18 | -0.006007 | 18.347 |
| w22 | 62 | -0.015005 | 4.635 |
| w23 | 40 | 0.005006 | 2.406 |
| w24 | 46 | 0.011775 | 3.704 |
| w25 | 55 | -0.010856 | 24.305 |
| w26 | 37 | -0.008027 | 12.334 |
| w27 | 53 | 0.008468 | 6.812 |
| w28 | 48 | 0.00928 | 0.271 |
| w29 | 57 | -0.028926 | 1.753 |
| w30 | 54 | -0.019261 | -14.72 |
| w31 | 63 | 0.011891 | -5.123 |
| w32 | 65 | 0.00603 | -3.619 |

