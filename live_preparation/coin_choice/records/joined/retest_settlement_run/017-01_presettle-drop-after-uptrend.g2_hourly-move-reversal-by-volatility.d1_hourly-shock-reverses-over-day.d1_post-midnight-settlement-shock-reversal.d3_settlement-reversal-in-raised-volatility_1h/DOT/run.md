# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOT as DOTUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOTUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 194 | 0.025696 | 39.144 |
| w17 | 198 | 0.009419 | 19.155 |
| w18 | 205 | 0.022743 | -44.605 |
| w19 | 211 | 0.030037 | 50.246 |
| w20 | 212 | 0.00791 | -20.26 |
| w21 | 203 | 0.006538 | -31.768 |
| w22 | 216 | 0.008738 | 23.896 |
| w23 | 213 | 0.020316 | -14.907 |
| w24 | 203 | 0.023778 | -34.135 |
| w25 | 203 | 0.051024 | 7.765 |
| w26 | 205 | -0.036612 | 9.213 |
| w27 | 216 | -0.007343 | -28.014 |
| w28 | 192 | 0.019875 | 40.186 |
| w29 | 203 | 0.013598 | 0.698 |
| w30 | 197 | 0.035908 | 3.086 |
| w31 | 203 | 0.000359 | -16.909 |
| w32 | 201 | 0.017455 | 18.19 |

