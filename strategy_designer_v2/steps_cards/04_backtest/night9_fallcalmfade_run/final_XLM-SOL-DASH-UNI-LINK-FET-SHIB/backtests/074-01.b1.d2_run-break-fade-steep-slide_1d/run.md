# Backtest of 074-01.b1.d2_run-break-fade-steep-slide_1d

- Plan: `../../../../../03_test_plan/night9_fallcalmfade_run/plans/074-01.b1.d2_run-break-fade-steep-slide_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM, SOL, DASH, UNI, LINK, FET, SHIB as XLMUSD, SOLUSD, DASHUSD, UNIUSD, LINKUSD, FETUSD, SHIBUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 122 days asked); w6 (a hole of 122 days); w7 (a hole of 46 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 5 | 0.069816 | 3.107 |
| w9 | 7 | 0.061886 | 5.341 |
| w10 | 6 | -0.022306 | -3.13 |
| w11 | 9 | -0.146589 | -12.352 |
| w12 | 8 | 0.050102 | 3.936 |
| w13 | 6 | 0.099278 | 3.211 |
| w14 | 1 | -0.03357 | -1.605 |
| w15 | 6 | 0.052954 | 2.352 |
| w16 | 0 | None | 0.0 |
| w17 | 10 | 0.057385 | 0.859 |
| w18 | 4 | 0.031492 | 1.342 |
| w19 | 10 | 0.02342 | 0.911 |
| w20 | 7 | 0.009838 | 1.447 |
| w21 | 9 | -0.007342 | -1.576 |
| w22 | 0 | None | 0.0 |
| w23 | 3 | 0.030077 | 3.379 |
| w24 | 6 | 0.028861 | -0.771 |
| w25 | 1 | -0.011615 | -0.593 |
| w26 | 13 | 0.101273 | 6.834 |
| w27 | 0 | None | 0.0 |
| w28 | 12 | -0.03633 | -2.916 |
| w29 | 4 | -0.0325 | -4.301 |
| w30 | 16 | -0.08155 | -8.465 |
| w31 | 11 | -0.111648 | -10.448 |
| w32 | 4 | -0.012958 | -3.422 |

- SOLUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 12 | -0.055537 | -3.259 |
| w20 | 10 | 0.014231 | 5.592 |
| w21 | 16 | -0.072132 | -3.643 |
| w22 | 4 | 0.047716 | 0.823 |
| w23 | 1 | -0.085043 | -4.288 |
| w24 | 4 | 0.006192 | -2.618 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | -0.016861 | -1.811 |
| w27 | 2 | -0.00842 | -0.45 |
| w28 | 7 | 0.029292 | 1.999 |
| w29 | 0 | None | 0.0 |
| w30 | 9 | -0.005899 | 0.501 |
| w31 | 12 | -0.085962 | -4.847 |
| w32 | 7 | -0.082989 | -7.402 |

- DASHUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 4 | -0.011447 | -3.029 |
| w7 | 9 | 0.151646 | 10.819 |
| w8 | 17 | 0.1847 | 26.568 |
| w9 | 13 | 0.155501 | 24.116 |
| w10 | 4 | 0.20469 | 2.301 |
| w11 | 9 | -0.139126 | -10.714 |
| w12 | 15 | -0.098198 | -10.223 |
| w13 | 7 | 0.106036 | 3.047 |
| w14 | 2 | -0.041908 | -3.058 |
| w15 | 6 | 0.043214 | 0.777 |
| w16 | 0 | None | 0.0 |
| w17 | 11 | 0.041224 | 1.285 |
| w18 | 9 | -0.045506 | -3.733 |
| w19 | 9 | 0.063134 | 3.597 |
| w20 | 11 | 0.008321 | 0.543 |
| w21 | 12 | -0.019889 | -4.928 |
| w22 | 2 | -0.006421 | -0.552 |
| w23 | 13 | -0.019038 | -2.39 |
| w24 | 6 | -0.020397 | -4.017 |
| w25 | 3 | -0.004251 | -0.557 |
| w26 | 14 | 0.034436 | -0.632 |
| w27 | 3 | 0.065675 | 2.813 |
| w28 | 11 | -0.084486 | -5.595 |
| w29 | 3 | -0.164366 | -7.92 |
| w30 | 2 | -0.012532 | -0.652 |
| w31 | 11 | -0.162096 | -12.757 |
| w32 | 5 | 0.030994 | -0.485 |

- UNIUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 7 | 0.169128 | 5.182 |
| w18 | 6 | 0.001208 | 0.291 |
| w19 | 12 | 0.014769 | 2.778 |
| w20 | 9 | 0.09654 | 10.71 |
| w21 | 11 | -0.092604 | -5.663 |
| w22 | 3 | 0.084 | 3.426 |
| w23 | 7 | -0.00501 | -0.447 |
| w24 | 6 | 0.008301 | -3.134 |
| w25 | 1 | 0.042403 | 0.856 |
| w26 | 13 | -0.022751 | -2.975 |
| w27 | 2 | 0.031105 | 0.148 |
| w28 | 15 | 0.218729 | 23.141 |
| w29 | 2 | 0.061834 | 1.17 |
| w30 | 15 | -0.113292 | -13.391 |
| w31 | 16 | 0.05421 | 6.422 |
| w32 | 6 | -0.048329 | -7.604 |

- LINKUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days); w13 (the coin's history is shorter than the plan's warm-up: 122 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 4 | -0.073518 | -1.499 |
| w16 | 0 | None | 0.0 |
| w17 | 11 | 0.123628 | 5.166 |
| w18 | 5 | -0.079633 | -6.504 |
| w19 | 13 | -0.023891 | -0.87 |
| w20 | 8 | 0.115985 | 14.322 |
| w21 | 10 | -0.058006 | -3.939 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | -0.035325 | -3.679 |
| w24 | 3 | -0.0227 | -3.449 |
| w25 | 4 | 0.116793 | 7.131 |
| w26 | 10 | 0.060279 | 2.959 |
| w27 | 3 | -0.013735 | -1.289 |
| w28 | 9 | 0.054901 | 4.514 |
| w29 | 4 | -0.069919 | -3.712 |
| w30 | 15 | -0.054369 | -2.434 |
| w31 | 12 | -0.016477 | -0.636 |
| w32 | 7 | -0.159322 | -11.77 |

- FETUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 122 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 3 | 0.047696 | 0.707 |
| w23 | 9 | 0.109957 | 7.037 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 13 | 0.179911 | 20.149 |
| w27 | 1 | -0.003116 | -0.124 |
| w28 | 13 | 0.104094 | 9.655 |
| w29 | 3 | -0.045786 | -2.36 |
| w30 | 16 | 0.025292 | 5.535 |
| w31 | 10 | -0.051667 | -5.123 |
| w32 | 16 | 0.056532 | 2.471 |

- SHIBUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 8 | 0.150295 | 16.18 |
| w21 | 11 | -0.019003 | -2.63 |
| w22 | 3 | 0.046956 | 1.016 |
| w23 | 6 | 0.007103 | 0.241 |
| w24 | 5 | -0.034358 | -5.509 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | -0.041668 | -8.035 |
| w27 | 3 | -0.052686 | -3.125 |
| w28 | 12 | 0.013284 | 0.38 |
| w29 | 3 | -0.047827 | -2.088 |
| w30 | 16 | -0.120053 | -11.356 |
| w31 | 12 | -0.07997 | -8.246 |
| w32 | 9 | -0.185657 | -21.138 |

