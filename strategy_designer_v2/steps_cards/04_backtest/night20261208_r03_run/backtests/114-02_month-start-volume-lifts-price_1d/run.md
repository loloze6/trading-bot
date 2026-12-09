# Backtest of 114-02_month-start-volume-lifts-price_1d

- Plan: `../../../../03_test_plan/night20261208_r03_run/plans/114-02_month-start-volume-lifts-price_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, ATOM, XMR, CRV, FIL, DOGE, AVAX, ETH, ADA, TRX, GRT, LDO as BCHUSD, ATOMUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, AVAXUSD, ETHUSD, ADAUSD, TRXUSD, GRTUSD, LDOUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 5 | 0.135342 | 2.805 |
| w9 | 6 | 0.064462 | -0.109 |
| w10 | 4 | 0.582843 | 18.487 |
| w11 | 1 | -0.038504 | 0.138 |
| w12 | 8 | 0.106243 | 6.428 |
| w13 | 5 | 0.091465 | 1.788 |
| w14 | 4 | -0.284687 | -11.095 |
| w15 | 5 | -0.048218 | -11.627 |
| w16 | 4 | 0.058392 | 4.757 |
| w17 | 6 | 0.023863 | 1.743 |
| w18 | 6 | 0.061938 | 12.409 |
| w19 | 4 | -0.066063 | -5.261 |
| w20 | 2 | 0.022729 | -1.976 |
| w21 | 4 | -0.00347 | -0.834 |
| w22 | 2 | -0.077278 | -5.251 |
| w23 | 3 | 0.026624 | 1.416 |
| w24 | 3 | -0.000837 | -6.856 |
| w25 | 3 | 0.491531 | 45.323 |
| w26 | 4 | -0.127783 | -16.092 |
| w27 | 5 | 0.009653 | -0.171 |
| w28 | 2 | 0.136278 | 2.416 |
| w29 | 7 | 0.077181 | -0.615 |
| w30 | 7 | 0.080921 | 13.582 |
| w31 | 6 | 0.068338 | 1.408 |
| w32 | 4 | -0.101502 | -24.088 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 4 | 0.033656 | -0.657 |
| w14 | 4 | -0.078864 | -2.969 |
| w15 | 2 | 0.044132 | 1.583 |
| w16 | 2 | -0.122388 | -0.841 |
| w17 | 5 | 0.018932 | -1.834 |
| w18 | 3 | -0.058441 | -3.722 |
| w19 | 4 | 0.012162 | 9.891 |
| w20 | 5 | -0.045957 | -3.325 |
| w21 | 3 | -0.045776 | -1.112 |
| w22 | 4 | -0.052802 | 2.724 |
| w23 | 7 | -0.023502 | 0.226 |
| w24 | 6 | -0.111973 | -13.558 |
| w25 | 2 | 0.07497 | 2.839 |
| w26 | 4 | -0.087671 | -13.126 |
| w27 | 5 | 0.049505 | -0.271 |
| w28 | 5 | 0.038833 | 1.68 |
| w29 | 7 | 0.007451 | 2.827 |
| w30 | 4 | 0.160203 | 5.781 |
| w31 | 6 | 0.162324 | 10.296 |
| w32 | 1 | -0.099948 | -2.015 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 3 | -0.129037 | -2.209 |
| w7 | 5 | 0.019354 | 2.752 |
| w8 | 5 | 0.05785 | -0.436 |
| w9 | 2 | -0.00793 | 1.535 |
| w10 | 1 | 0.35838 | 11.43 |
| w11 | 3 | -0.056065 | 2.927 |
| w12 | 5 | 0.079662 | 0.966 |
| w13 | 2 | 0.072435 | 0.209 |
| w14 | 2 | -0.153105 | -1.499 |
| w15 | 4 | -0.116737 | -10.396 |
| w16 | 4 | 0.072896 | 2.266 |
| w17 | 3 | 0.032302 | -0.503 |
| w18 | 7 | -0.011313 | -1.15 |
| w19 | 3 | -0.077914 | -9.497 |
| w20 | 5 | -0.079125 | -1.787 |
| w21 | 5 | -0.053334 | 0.325 |
| w22 | 3 | -0.08457 | -6.016 |
| w23 | 8 | -0.001403 | 4.069 |
| w24 | 7 | -0.107874 | -3.96 |
| w25 | 6 | 0.016776 | -6.994 |
| w26 | 7 | 0.038454 | -4.026 |
| w27 | 6 | -0.009968 | 34.447 |
| w28 | 3 | -0.005156 | -4.856 |
| w29 | 4 | 0.123172 | 3.708 |
| w30 | 5 | 0.091228 | 4.789 |
| w31 | 3 | -0.079901 | -1.411 |
| w32 | 8 | -0.116318 | 6.916 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 4 | 0.10237 | 1.707 |
| w18 | 5 | -0.084403 | -3.965 |
| w19 | 6 | 0.019901 | 0.616 |
| w20 | 7 | 0.058857 | 4.9 |
| w21 | 2 | -0.08053 | -1.505 |
| w22 | 2 | -0.120086 | -7.051 |
| w23 | 4 | -0.00556 | 0.636 |
| w24 | 4 | -0.021616 | 3.75 |
| w25 | 3 | 0.098445 | -0.807 |
| w26 | 4 | 0.02852 | -7.843 |
| w27 | 4 | 0.040479 | 14.059 |
| w28 | 3 | -0.054708 | -1.471 |
| w29 | 5 | 0.081123 | 1.082 |
| w30 | 4 | 0.018348 | 6.775 |
| w31 | 7 | 0.064799 | -1.256 |
| w32 | 5 | -0.020414 | 1.052 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 6 | 0.031816 | 13.359 |
| w18 | 2 | -0.026339 | -2.159 |
| w19 | 3 | -0.082824 | -3.561 |
| w20 | 4 | -0.048914 | -7.777 |
| w21 | 4 | 0.008137 | 2.717 |
| w22 | 3 | -0.061879 | -0.476 |
| w23 | 2 | 0.028316 | 17.519 |
| w24 | 5 | -0.021107 | -8.981 |
| w25 | 4 | -0.021071 | -6.946 |
| w26 | 5 | -0.058672 | -15.693 |
| w27 | 6 | 0.069506 | 4.35 |
| w28 | 3 | -0.065466 | -0.415 |
| w29 | 4 | 0.009758 | -3.668 |
| w30 | 5 | 0.005161 | -2.849 |
| w31 | 2 | 0.06008 | 1.222 |
| w32 | 3 | -0.184596 | -2.261 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 4 | -0.014045 | -0.647 |
| w16 | 3 | 0.140219 | 43.469 |
| w17 | 3 | 0.030712 | 1.932 |
| w18 | 7 | -0.007351 | -0.8 |
| w19 | 4 | -0.025934 | 0.054 |
| w20 | 4 | -0.016804 | -2.468 |
| w21 | 3 | -0.146385 | -7.832 |
| w22 | 5 | -0.127142 | 14.269 |
| w23 | 4 | -0.080413 | -3.444 |
| w24 | 5 | -0.069113 | -4.332 |
| w25 | 3 | -0.034226 | 5.73 |
| w26 | 4 | -0.124207 | -8.501 |
| w27 | 6 | -0.023909 | -6.905 |
| w28 | 3 | 0.213411 | -3.265 |
| w29 | 7 | 0.016077 | -1.237 |
| w30 | 4 | 0.20402 | 4.77 |
| w31 | 4 | 0.237214 | 12.708 |
| w32 | 6 | 0.026014 | 4.085 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 5 | -0.067259 | -3.761 |
| w22 | 4 | 0.040934 | 4.147 |
| w23 | 4 | -0.049756 | -3.704 |
| w24 | 6 | -0.121811 | -8.121 |
| w25 | 3 | 0.021616 | -2.747 |
| w26 | 5 | -0.085046 | -15.042 |
| w27 | 5 | 0.132042 | 2.22 |
| w28 | 1 | -0.079592 | -1.499 |
| w29 | 6 | -0.01263 | 0.151 |
| w30 | 6 | 0.102263 | 3.983 |
| w31 | 7 | 0.06299 | 2.494 |
| w32 | 7 | -0.08536 | -3.344 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 2 | -0.263622 | -2.516 |
| w3 | 5 | -0.052307 | -2.157 |
| w4 | 6 | 0.068204 | 28.065 |
| w5 | 7 | 0.064462 | 7.269 |
| w6 | 3 | -0.109026 | 0.015 |
| w7 | 5 | -0.05044 | 6.378 |
| w8 | 7 | 0.072053 | 6.168 |
| w9 | 4 | -0.005575 | -5.077 |
| w10 | 6 | 0.345749 | 2.902 |
| w11 | 5 | 0.001413 | 0.403 |
| w12 | 6 | 0.079321 | -1.068 |
| w13 | 4 | 0.073485 | 3.42 |
| w14 | 4 | -0.163204 | -1.988 |
| w15 | 5 | -0.110405 | -16.871 |
| w16 | 2 | 0.098345 | 4.397 |
| w17 | 8 | 0.022569 | 14.405 |
| w18 | 7 | 0.024318 | -1.633 |
| w19 | 5 | -0.037214 | -3.896 |
| w20 | 6 | 0.030961 | -2.252 |
| w21 | 3 | -0.065371 | -0.508 |
| w22 | 5 | -0.031643 | -1.169 |
| w23 | 7 | 0.003864 | 0.306 |
| w24 | 7 | -0.14378 | -8.956 |
| w25 | 2 | -0.174018 | -3.44 |
| w26 | 4 | -0.112445 | -5.195 |
| w27 | 7 | -0.038068 | -10.315 |
| w28 | 4 | 0.088638 | -6.19 |
| w29 | 8 | -0.014964 | 2.491 |
| w30 | 5 | 0.212909 | 15.923 |
| w31 | 4 | 0.137731 | -0.888 |
| w32 | 4 | 0.100867 | 7.052 |

- ADAUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 4 | -0.010914 | -0.268 |
| w12 | 6 | 0.035963 | 0.021 |
| w13 | 6 | 0.055743 | 6.012 |
| w14 | 4 | -0.137461 | 1.965 |
| w15 | 4 | -0.051286 | 1.233 |
| w16 | 5 | -0.017034 | 10.06 |
| w17 | 3 | 0.002101 | 2.262 |
| w18 | 7 | 0.138869 | 3.133 |
| w19 | 4 | -0.059137 | -5.929 |
| w20 | 6 | 0.067365 | -1.843 |
| w21 | 2 | -0.046729 | 0.837 |
| w22 | 6 | -0.066489 | -2.181 |
| w23 | 6 | 0.004949 | -0.547 |
| w24 | 7 | 0.034347 | 9.905 |
| w25 | 3 | -0.015913 | -2.338 |
| w26 | 1 | -0.154494 | -3.681 |
| w27 | 7 | -0.031891 | -9.654 |
| w28 | 2 | 0.768756 | 14.118 |
| w29 | 5 | 0.07672 | 11.79 |
| w30 | 4 | 0.298657 | 15.184 |
| w31 | 7 | 0.178126 | 3.399 |
| w32 | 5 | -0.024911 | -5.444 |

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 3 | 0.02585 | 15.399 |
| w16 | 6 | 0.02106 | 11.556 |
| w17 | 2 | 0.030299 | 0.501 |
| w18 | 2 | 0.101103 | 7.463 |
| w19 | 6 | -0.057739 | -6.885 |
| w20 | 5 | -0.040683 | 3.445 |
| w21 | 3 | -0.031147 | -0.896 |
| w22 | 3 | -0.033334 | 0.251 |
| w23 | 4 | 0.0545 | 3.796 |
| w24 | 7 | -0.0713 | -3.586 |
| w25 | 4 | -0.017358 | -0.771 |
| w26 | 6 | 0.024026 | 0.65 |
| w27 | 6 | 0.016293 | 98.644 |
| w28 | 3 | 0.009882 | -0.36 |
| w29 | 5 | 0.022395 | 4.216 |
| w30 | 3 | 0.102155 | 2.323 |
| w31 | 7 | -0.026524 | 1.069 |
| w32 | 7 | -0.239744 | -3.357 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 4 | 0.022806 | 1.354 |
| w19 | 3 | 0.095454 | 2.447 |
| w20 | 6 | -0.01545 | -0.038 |
| w21 | 3 | 0.014666 | 0.138 |
| w22 | 2 | 0.009607 | 3.147 |
| w23 | 5 | 0.144863 | 10.421 |
| w24 | 6 | -0.143727 | -7.431 |
| w25 | 2 | -0.037026 | -1.569 |
| w26 | 5 | -0.135578 | -11.312 |
| w27 | 6 | -0.04253 | -4.611 |
| w28 | 2 | 0.150044 | -1.47 |
| w29 | 6 | 0.013834 | -3.104 |
| w30 | 4 | 0.158158 | 6.997 |
| w31 | 8 | 0.034956 | 1.571 |
| w32 | 3 | -0.161582 | -4.309 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 3 | 0.134494 | 6.285 |
| w23 | 6 | -0.007214 | 1.889 |
| w24 | 6 | -0.213199 | -9.561 |
| w25 | 3 | -0.092301 | -8.651 |
| w26 | 4 | -0.008409 | 2.301 |
| w27 | 4 | -0.128527 | -9.103 |
| w28 | 1 | -0.08597 | -4.924 |
| w29 | 2 | 0.032802 | -0.607 |
| w30 | 2 | 0.176178 | 1.757 |
| w31 | 7 | 0.049215 | -2.62 |
| w32 | 3 | 0.10858 | 9.151 |


## The regime (common/regime.md, A regime's measures)

28126 coin-days, 1308 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 52 of 412 changes (13 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.2 % | 188 | 36.0 | 49.7 | 393 | 0.560 % |
| choppy | 21.3 % | 243 | 21.0 | 24.7 | 287 | 0.450 % |
| falling | 45.2 % | 209 | 61.0 | 60.9 | 624 | -0.091 % |
| unknown | 0.2 % | 3 | 21.0 | 21.3 | 4 | 3.005 % |

**Agitation**: false changes 27 of 371 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 43.5 % | 200 | 58.5 | 61.2 | 653 | -0.007 % |
| agitated | 29.8 % | 162 | 45.5 | 51.7 | 330 | 0.482 % |
| unknown | 26.7 % | 240 | 19.0 | 31.3 | 325 | 0.461 % |

**Regime**: false changes 57 of 665 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.7 % | 98 | 19.0 | 27.9 | 147 | -0.197 % |
| rising agitated | 13.9 % | 99 | 31.0 | 39.5 | 132 | 1.342 % |
| choppy calm | 10.2 % | 133 | 19.0 | 21.6 | 151 | 0.480 % |
| choppy agitated | 5.4 % | 85 | 19.0 | 17.9 | 61 | 0.071 % |
| falling calm | 23.6 % | 156 | 30.0 | 42.5 | 355 | -0.135 % |
| falling agitated | 10.5 % | 85 | 32.0 | 34.7 | 137 | -0.163 % |
| unknown | 26.7 % | 240 | 19.0 | 31.3 | 325 | 0.461 % |
