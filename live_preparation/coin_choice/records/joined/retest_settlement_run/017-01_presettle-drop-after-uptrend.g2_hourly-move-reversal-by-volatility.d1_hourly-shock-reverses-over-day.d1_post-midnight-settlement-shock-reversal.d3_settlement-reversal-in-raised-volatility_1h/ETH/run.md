# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ETH as ETHUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's 1h history is shorter than the plan's warm-up: 1441 bars asked, 768 before the window).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 164 | 0.016008 | -16.986 |
| w3 | 160 | 0.032552 | 8.263 |
| w4 | 185 | 0.009501 | -20.874 |
| w5 | 187 | 0.002002 | 0.503 |
| w6 | 197 | -0.039591 | 13.201 |
| w7 | 99 | -0.001825 | -20.865 |
| w8 | 204 | 0.004736 | 11.85 |
| w9 | 179 | -0.027053 | 14.323 |
| w10 | 183 | 0.00076 | 13.958 |
| w11 | 203 | 0.017003 | 12.517 |
| w12 | 202 | -0.02809 | 1.931 |
| w13 | 207 | -0.000838 | -11.775 |
| w14 | 208 | -0.012096 | 13.664 |
| w15 | 222 | 0.01584 | 27.837 |
| w16 | 205 | 0.034071 | 34.333 |
| w17 | 214 | -0.011173 | 38.033 |
| w18 | 223 | 0.012346 | -25.558 |
| w19 | 205 | 0.035676 | 52.047 |
| w20 | 195 | -0.028068 | -5.522 |
| w21 | 205 | 0.004014 | -31.976 |
| w22 | 216 | -0.004013 | 97.057 |
| w23 | 205 | 0.071973 | -22.552 |
| w24 | 214 | 0.031754 | -51.009 |
| w25 | 202 | 0.041715 | 15.557 |
| w26 | 208 | -0.038347 | -9.455 |
| w27 | 223 | -0.00893 | -2.165 |
| w28 | 203 | 0.012707 | 11.966 |
| w29 | 226 | 0.021168 | 1.416 |
| w30 | 203 | 0.0097 | 20.884 |
| w31 | 191 | -0.039219 | -33.108 |
| w32 | 205 | 0.019301 | -16.304 |

