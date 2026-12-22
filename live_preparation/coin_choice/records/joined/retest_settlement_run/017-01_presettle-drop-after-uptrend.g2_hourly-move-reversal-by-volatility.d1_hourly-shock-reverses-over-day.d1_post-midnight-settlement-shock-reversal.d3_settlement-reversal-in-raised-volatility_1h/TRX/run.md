# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: TRX as TRXUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 207 | 0.023074 | 32.651 |
| w16 | 205 | -0.000899 | -0.147 |
| w17 | 219 | -0.00848 | 24.814 |
| w18 | 213 | 0.013528 | -15.713 |
| w19 | 215 | 0.028379 | 19.539 |
| w20 | 127 | -0.032057 | 53.4 |
| w21 | 84 | -0.010697 | 14.429 |
| w22 | 196 | 0.01822 | -33.044 |
| w23 | 144 | -0.001452 | 3.282 |
| w24 | 153 | 0.003476 | -54.696 |
| w25 | 161 | 0.00854 | 7.573 |
| w26 | 153 | -0.018342 | -16.583 |
| w27 | 207 | 0.02338 | -71.666 |
| w28 | 190 | -0.002003 | 26.439 |
| w29 | 199 | -0.019654 | -29.459 |
| w30 | 215 | -0.005927 | -22.989 |
| w31 | 213 | -0.000205 | -13.941 |
| w32 | 217 | 0.028931 | -25.269 |

