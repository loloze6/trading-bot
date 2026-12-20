# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h

- Plan: `../../../../../03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ICP, CVX, QNT, MANA as ICPUSD, CVXUSD, QNTUSD, MANAUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ICPUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 217 | 0.034416 | -22.926 |
| w22 | 198 | -0.019259 | 30.286 |
| w23 | 170 | 0.017662 | -41.507 |
| w24 | 211 | -0.017155 | 21.013 |
| w25 | 188 | 0.034028 | 2.225 |
| w26 | 194 | -0.022186 | -30.027 |
| w27 | 209 | 0.014378 | 50.813 |
| w28 | 202 | 0.019224 | 30.205 |
| w29 | 214 | 0.039998 | -10.637 |
| w30 | 192 | -0.005302 | 21.021 |
| w31 | 198 | -0.019011 | 4.574 |
| w32 | 207 | 0.013385 | 0.926 |

- CVXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 186 | -0.001566 | 46.858 |
| w21 | 198 | 0.029369 | -45.212 |
| w22 | 204 | -0.003721 | 19.162 |
| w23 | 212 | 0.032536 | -22.596 |
| w24 | 220 | 0.001053 | -32.897 |
| w25 | 200 | -0.00509 | -19.264 |
| w26 | 199 | -0.062254 | -8.45 |
| w27 | 211 | -0.008285 | -22.05 |
| w28 | 193 | -0.000251 | 35.495 |
| w29 | 215 | 0.039252 | -8.936 |
| w30 | 214 | 0.016786 | -15.908 |
| w31 | 201 | -0.006497 | -33.235 |
| w32 | 204 | -0.000992 | -5.454 |

- QNTUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 197 | 0.001271 | -36.686 |
| w22 | 203 | 0.027915 | 27.922 |
| w23 | 198 | 0.032606 | -25.524 |
| w24 | 216 | 0.016815 | -38.801 |
| w25 | 206 | 0.015385 | 0.583 |
| w26 | 178 | 0.087962 | 42.437 |
| w27 | 192 | -0.034079 | -31.227 |
| w28 | 196 | 0.024986 | 18.769 |
| w29 | 211 | -0.015415 | 4.112 |
| w30 | 213 | -0.008922 | -21.269 |
| w31 | 212 | -0.023212 | -36.388 |
| w32 | 194 | 0.050692 | -6.329 |

- MANAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 202 | 0.008318 | 24.37 |
| w17 | 219 | -0.013254 | 85.893 |
| w18 | 211 | 0.025915 | 121.204 |
| w19 | 216 | 0.061054 | 43.414 |
| w20 | 207 | -0.011418 | -3.142 |
| w21 | 214 | 0.020709 | -27.312 |
| w22 | 195 | -0.024741 | 37.25 |
| w23 | 202 | 0.025016 | -20.595 |
| w24 | 217 | -0.002437 | -5.672 |
| w25 | 202 | 0.048852 | 18.038 |
| w26 | 204 | -0.005647 | 11.075 |
| w27 | 219 | 0.011254 | -13.653 |
| w28 | 209 | 0.041491 | 44.059 |
| w29 | 214 | 0.032801 | 7.292 |
| w30 | 206 | 0.00836 | 5.559 |
| w31 | 199 | 0.002234 | -22.605 |
| w32 | 205 | 0.023178 | 11.019 |

