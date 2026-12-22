# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH as BCHUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 193 | 0.008655 | -1.756 |
| w8 | 210 | -0.012531 | 8.594 |
| w9 | 192 | -0.014552 | 9.423 |
| w10 | 175 | -0.008398 | -31.296 |
| w11 | 206 | 0.019912 | 31.947 |
| w12 | 201 | -0.005448 | 1.552 |
| w13 | 204 | 0.012692 | -11.646 |
| w14 | 224 | -0.000585 | -14.286 |
| w15 | 217 | 0.023152 | 47.806 |
| w16 | 213 | 0.01586 | -8.061 |
| w17 | 208 | -0.006513 | 22.577 |
| w18 | 226 | 0.021172 | -45.847 |
| w19 | 201 | 0.01449 | -5.506 |
| w20 | 199 | 0.026164 | -27.413 |
| w21 | 193 | 0.000408 | -29.518 |
| w22 | 215 | -0.005781 | -27.305 |
| w23 | 207 | 0.038917 | -63.93 |
| w24 | 221 | 0.04111 | -15.114 |
| w25 | 202 | 0.007136 | -47.262 |
| w26 | 211 | 0.003221 | -14.121 |
| w27 | 224 | -0.008728 | 21.023 |
| w28 | 193 | 0.048443 | 45.007 |
| w29 | 212 | -0.010879 | -24.824 |
| w30 | 217 | -0.014483 | -27.876 |
| w31 | 203 | -0.036834 | -35.479 |
| w32 | 214 | 0.035157 | -31.12 |

