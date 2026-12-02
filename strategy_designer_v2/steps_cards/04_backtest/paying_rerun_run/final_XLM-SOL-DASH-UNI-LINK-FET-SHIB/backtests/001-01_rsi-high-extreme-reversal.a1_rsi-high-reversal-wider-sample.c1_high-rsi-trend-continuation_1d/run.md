# Backtest of 001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d

- Plan: `../../../../../03_test_plan/validation_run/plans/001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM, SOL, DASH, UNI, LINK, FET, SHIB as XLMUSD, SOLUSD, DASHUSD, UNIUSD, LINKUSD, FETUSD, SHIBUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 122 days asked); w6 (a hole of 122 days); w7 (a hole of 46 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 17 | 0.051497 | 1.863 |
| w9 | 29 | 0.015821 | -6.636 |
| w10 | 27 | 0.009154 | -1.395 |
| w11 | 21 | -0.003712 | -3.012 |
| w12 | 28 | -0.099549 | -14.125 |
| w13 | 37 | 0.053744 | 26.642 |
| w14 | 44 | -0.040446 | 3.986 |
| w15 | 42 | 0.167977 | 84.786 |
| w16 | 41 | -0.013008 | 21.249 |
| w17 | 34 | -0.017409 | -6.171 |
| w18 | 36 | -0.166654 | -23.412 |
| w19 | 17 | 0.030381 | -3.485 |
| w20 | 19 | -0.017223 | -6.483 |
| w21 | 19 | -0.144169 | -18.483 |
| w22 | 43 | -0.097172 | -8.369 |
| w23 | 25 | -0.055081 | 4.735 |
| w24 | 40 | -0.096029 | -12.818 |
| w25 | 32 | 0.064102 | 9.063 |
| w26 | 20 | -0.058672 | -7.85 |
| w27 | 32 | 0.286854 | 351.895 |
| w28 | 16 | -0.078497 | -7.624 |
| w29 | 28 | 0.163652 | 55.94 |
| w30 | 10 | -0.055216 | -8.144 |
| w31 | 30 | -0.069308 | -10.809 |
| w32 | 28 | 0.082786 | 24.392 |

- SOLUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 10 | 0.091486 | 7.05 |
| w20 | 22 | -0.028424 | -7.562 |
| w21 | 14 | -0.077807 | -14.524 |
| w22 | 33 | 0.008709 | 16.534 |
| w23 | 26 | 0.069204 | 10.787 |
| w24 | 37 | 0.102053 | 185.235 |
| w25 | 39 | 0.119126 | 38.219 |
| w26 | 36 | -0.044952 | -6.207 |
| w27 | 39 | 0.02474 | 27.199 |
| w28 | 27 | -0.004736 | -0.488 |
| w29 | 49 | -0.06048 | 0.345 |
| w30 | 16 | 0.041064 | -0.831 |
| w31 | 24 | -0.0474 | -9.319 |
| w32 | 23 | 0.163352 | 51.44 |

- DASHUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 28 | 0.157187 | 90.356 |
| w7 | 18 | 0.001393 | -2.247 |
| w8 | 13 | -0.013373 | -3.829 |
| w9 | 17 | -0.147721 | -14.701 |
| w10 | 34 | 0.06617 | 25.783 |
| w11 | 25 | 0.046187 | 2.577 |
| w12 | 12 | -0.01665 | -4.24 |
| w13 | 35 | 0.093977 | 48.832 |
| w14 | 33 | 0.002694 | 6.986 |
| w15 | 32 | -0.02243 | 4.971 |
| w16 | 46 | 0.056853 | 52.412 |
| w17 | 39 | 0.067279 | 16.188 |
| w18 | 28 | -0.113155 | -20.037 |
| w19 | 16 | 0.001444 | -5.892 |
| w20 | 17 | -0.010305 | -6.761 |
| w21 | 27 | -0.130679 | -27.111 |
| w22 | 40 | -0.028086 | -0.862 |
| w23 | 5 | -0.083462 | -3.121 |
| w24 | 45 | -0.078345 | -7.938 |
| w25 | 25 | 0.117308 | 20.595 |
| w26 | 25 | -0.085921 | -12.353 |
| w27 | 30 | 0.134335 | 65.319 |
| w28 | 8 | -0.08566 | -5.554 |
| w29 | 40 | -0.083993 | -15.9 |
| w30 | 34 | 0.092332 | 32.135 |
| w31 | 20 | 0.043803 | 2.676 |
| w32 | 20 | 0.067283 | 28.919 |

- UNIUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 22 | 0.024075 | 7.917 |
| w18 | 27 | -0.178791 | -18.128 |
| w19 | 16 | 0.02207 | -4.395 |
| w20 | 32 | 0.006647 | 1.038 |
| w21 | 30 | -0.073446 | -12.24 |
| w22 | 40 | -0.112724 | -16.149 |
| w23 | 35 | -0.06603 | -13.807 |
| w24 | 35 | -0.096751 | -1.824 |
| w25 | 21 | 0.137594 | 52.818 |
| w26 | 21 | -0.061206 | -7.42 |
| w27 | 51 | -0.0582 | 16.193 |
| w28 | 9 | -0.091577 | -3.583 |
| w29 | 48 | -0.081655 | 2.893 |
| w30 | 14 | -0.140464 | -7.779 |
| w31 | 15 | -0.12189 | -5.096 |
| w32 | 46 | -0.005251 | 15.397 |

- LINKUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days); w13 (the coin's history is shorter than the plan's warm-up: 122 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 59 | 0.036548 | 102.382 |
| w15 | 37 | -0.048224 | -12.364 |
| w16 | 59 | -0.124933 | 10.322 |
| w17 | 30 | 0.020471 | 3.778 |
| w18 | 32 | -0.035043 | -10.221 |
| w19 | 24 | 0.043871 | -0.621 |
| w20 | 23 | 0.011879 | -3.775 |
| w21 | 35 | -0.101863 | -17.453 |
| w22 | 53 | -0.187063 | -20.815 |
| w23 | 25 | -0.055184 | -9.916 |
| w24 | 46 | 0.032117 | 64.826 |
| w25 | 32 | 0.02766 | -0.039 |
| w26 | 22 | 0.011456 | -2.247 |
| w27 | 41 | 0.032291 | 36.342 |
| w28 | 18 | -0.035546 | -4.273 |
| w29 | 42 | -0.010463 | 20.453 |
| w30 | 15 | -0.118971 | -5.325 |
| w31 | 27 | -0.121224 | -17.359 |
| w32 | 25 | 0.125788 | 42.145 |

- FETUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 122 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 35 | 0.112746 | 48.006 |
| w23 | 24 | -0.141419 | -13.699 |
| w24 | 44 | 0.046455 | 78.888 |
| w25 | 26 | 0.258809 | 147.922 |
| w26 | 21 | -0.045018 | -6.829 |
| w27 | 37 | -0.019067 | -3.352 |
| w28 | 10 | 0.115195 | 9.611 |
| w29 | 41 | -0.100265 | -14.105 |
| w30 | 10 | -0.05059 | -5.823 |
| w31 | 34 | 0.063952 | 3.542 |
| w32 | 21 | -0.070464 | -12.503 |

- SHIBUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 25 | 0.001701 | -3.564 |
| w21 | 13 | -0.032674 | -7.168 |
| w22 | 33 | 0.088596 | 36.308 |
| w23 | 24 | 0.019341 | -3.112 |
| w24 | 41 | -0.07563 | -1.164 |
| w25 | 31 | 0.246557 | 184.203 |
| w26 | 21 | -0.126304 | -13.445 |
| w27 | 49 | 0.029673 | 32.011 |
| w28 | 11 | -0.041152 | -6.689 |
| w29 | 23 | 0.007054 | -2.97 |
| w30 | 9 | -0.039412 | -7.306 |
| w31 | 27 | -0.093585 | -13.884 |
| w32 | 25 | -0.04037 | -11.558 |

