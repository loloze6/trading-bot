# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ADA as ADAUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ADAUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 51 | 0.017902 | 1.9 |
| w11 | 55 | 0.001372 | 0.321 |
| w12 | 59 | -0.042495 | 1.116 |
| w13 | 47 | 0.017281 | 8.906 |
| w14 | 64 | 0.00837 | 1.444 |
| w15 | 60 | 0.01315 | -8.614 |
| w16 | 53 | 0.010061 | -4.112 |
| w17 | 66 | 0.022449 | 27.723 |
| w18 | 61 | 0.02513 | -22.053 |
| w19 | 61 | -0.004869 | -4.547 |
| w20 | 56 | 0.003588 | 5.812 |
| w21 | 57 | 0.005806 | -2.543 |
| w22 | 61 | -0.007304 | 31.076 |
| w23 | 53 | 0.019303 | -10.415 |
| w24 | 66 | 0.022574 | -15.275 |
| w25 | 55 | 0.026612 | 0.873 |
| w26 | 59 | -0.005744 | -2.345 |
| w27 | 65 | 0.009198 | -0.366 |
| w28 | 57 | 0.015861 | 41.183 |
| w29 | 63 | 0.00485 | 14.306 |
| w30 | 54 | 0.003204 | 5.661 |
| w31 | 56 | 0.016195 | -8.644 |
| w32 | 56 | 0.007719 | 2.608 |

