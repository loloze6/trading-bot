# Backtest of 133-03.b1.b2.b1.b1.g1_calm-broken-low-fade_1d

- Plan: `../../../../03_test_plan/n1217_levels_run/plans/133-03.b1.b2.b1.b1.g1_calm-broken-low-fade_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, XMR, CRV, FIL, DOGE, ETH, XRP, ATOM, GRT, LDO, AVAX as LTCUSD, ALGOUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, XRPUSD, ATOMUSD, GRTUSD, LDOUSD, AVAXUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | 0.131147 | 0.0 |
| w2 | 0 | -0.015441 | 0.0 |
| w3 | 0 | -0.089447 | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 4 | -0.042379 | -4.049 |
| w9 | 4 | 0.097472 | 34.58 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 5 | -0.062333 | 0.377 |
| w13 | 0 | None | 0.0 |
| w14 | 4 | -0.039898 | -11.867 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 2 | -0.013611 | -1.326 |
| w19 | 6 | -0.184289 | -4.793 |
| w20 | 2 | -0.07409 | 6.881 |
| w21 | 10 | -0.144392 | -17.564 |
| w22 | 11 | -0.08093 | -12.099 |
| w23 | 9 | -0.376297 | -26.854 |
| w24 | 8 | -0.049855 | -7.021 |
| w25 | 14 | -0.05071 | -9.037 |
| w26 | 2 | 0.093258 | 19.435 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.156106 | -6.117 |
| w30 | 4 | -0.107945 | -4.301 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | 0.135226 | 20.574 |

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 1 | 0.09934 | -2.489 |
| w19 | 3 | 0.026159 | 13.894 |
| w20 | 1 | -0.104493 | -0.032 |
| w21 | 2 | -0.345822 | -1.041 |
| w22 | 10 | 0.108808 | 3.994 |
| w23 | 0 | -0.093054 | 0.0 |
| w24 | 6 | -0.049271 | -1.017 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.047541 | -27.311 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.170133 | -42.045 |
| w30 | 14 | 0.058739 | 36.465 |
| w31 | 9 | -0.052627 | 10.155 |
| w32 | 10 | 0.039912 | -12.271 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 3 | -0.003813 | 2.67 |
| w9 | 4 | 0.125522 | 33.693 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 10 | -0.030908 | 5.908 |
| w13 | 4 | -0.040143 | -12.547 |
| w14 | 6 | -0.064827 | -4.045 |
| w15 | 4 | -0.12873 | -4.368 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 11 | 0.072116 | 7.239 |
| w19 | 12 | 0.096366 | 47.083 |
| w20 | 0 | None | 0.0 |
| w21 | 12 | -0.064887 | -9.79 |
| w22 | 8 | -0.007842 | -8.547 |
| w23 | 21 | 0.056459 | -7.192 |
| w24 | 22 | 0.022954 | -30.72 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.066194 | -10.059 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | 0.303745 | 4.813 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 2 | -0.037139 | 2.708 |
| w21 | 3 | 0.086809 | 1.853 |
| w22 | 7 | -0.029345 | -0.93 |
| w23 | 16 | 0.008663 | 11.221 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.030223 | -49.729 |
| w30 | 6 | -0.062461 | 24.415 |
| w31 | 8 | 6.2e-05 | 9.364 |
| w32 | 19 | 0.059802 | -17.306 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 6 | -0.047242 | 18.54 |
| w22 | 3 | -0.254848 | -30.166 |
| w23 | 3 | 0.15902 | 24.348 |
| w24 | 8 | -0.005106 | -8.339 |
| w25 | 0 | None | 0.0 |
| w26 | 10 | 0.035426 | -1.018 |
| w27 | 9 | 0.002199 | -8.207 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | -0.070194 | -5.167 |
| w30 | 7 | 0.087489 | 25.878 |
| w31 | 0 | None | 0.0 |
| w32 | 10 | -0.062392 | 11.163 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 8 | -0.001452 | 1.401 |
| w19 | 1 | -0.39126 | -0.008 |
| w20 | 2 | 0.013615 | 5.799 |
| w21 | 6 | 0.006846 | -37.793 |
| w22 | 11 | -0.302754 | -15.59 |
| w23 | 20 | -0.059265 | -14.569 |
| w24 | 16 | -0.041912 | -18.745 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.045637 | -11.487 |
| w30 | 1 | 0.031477 | 2.235 |
| w31 | 3 | 0.12941 | 1.713 |
| w32 | 13 | -0.021691 | -17.427 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 2 | -0.010093 | -0.65 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 4 | 0.037754 | 4.093 |
| w12 | 6 | 0.236417 | 26.62 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 10 | -0.10397 | 0.581 |
| w19 | 2 | 0.148393 | 19.072 |
| w20 | 1 | 0.211244 | 3.284 |
| w21 | 0 | None | 0.0 |
| w22 | 6 | -0.244551 | -8.369 |
| w23 | 19 | -0.219191 | -6.299 |
| w24 | 20 | 0.010659 | -19.512 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | -0.124273 | 0.071 |
| w31 | 6 | -0.020947 | 24.82 |
| w32 | 2 | 0.209092 | 9.009 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 7 | 0.239174 | -4.604 |
| w11 | 5 | -0.078151 | -21.039 |
| w12 | 7 | -0.039494 | 9.618 |
| w13 | 0 | None | 0.0 |
| w14 | 11 | -0.051462 | -31.899 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 6 | 0.057586 | 13.31 |
| w19 | 7 | -0.136964 | 4.184 |
| w21 | 0 | 0.08217 | 0.0 |
| w22 | 0 | -0.017022 | 0.0 |
| w23 | 0 | -0.001513 | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 6 | 0.034721 | 12.792 |
| w26 | 6 | -0.191365 | -42.519 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.047373 | -5.214 |
| w30 | 8 | -0.0283 | 17.868 |
| w31 | 0 | 0.090321 | 0.0 |
| w32 | 16 | 0.068351 | 3.629 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 2 | 0.095701 | -14.874 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 6 | -0.022781 | 2.446 |
| w20 | 0 | None | 0.0 |
| w21 | 4 | 0.022928 | 0.743 |
| w22 | 4 | 0.130167 | -0.462 |
| w23 | 26 | -0.100986 | 9.343 |
| w24 | 5 | -0.040302 | -20.755 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.115599 | -10.12 |
| w30 | 8 | 0.137727 | 17.561 |
| w31 | 1 | 0.076639 | 0.052 |
| w32 | 7 | -0.04672 | 4.978 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 1 | -0.060951 | 8.082 |
| w21 | 2 | 0.155184 | 31.796 |
| w22 | 0 | None | 0.0 |
| w23 | 7 | 0.045391 | -8.25 |
| w24 | 14 | 0.010671 | -23.254 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.139102 | -8.031 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | -0.081328 | 0.0 |
| w30 | 7 | -0.056347 | 15.905 |
| w31 | 6 | 0.024897 | 0.016 |
| w32 | 9 | -0.090727 | 1.367 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 28 | 0.003274 | -23.048 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.001297 | 0.636 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | 0.099338 | -1.946 |
| w30 | 2 | -0.077824 | -1.007 |
| w31 | 6 | -0.090102 | -7.007 |
| w32 | 1 | 0.075731 | 4.706 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 20 | -0.145211 | -2.305 |
| w24 | 18 | 0.074966 | -36.366 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.108053 | 1.339 |
| w27 | 2 | 0.007313 | -4.787 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.10462 | -11.39 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 9 | -0.096976 | -8.659 |


## The regime (common/regime.md, A regime's measures)

26178 coin-days, 4276 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 53 of 385 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 29.1 % | 166 | 35.0 | 45.9 | 382 | -0.049 % |
| choppy | 23.0 % | 234 | 22.0 | 25.7 | 989 | 0.052 % |
| falling | 47.9 % | 200 | 64.0 | 62.7 | 2905 | -0.086 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 27 of 373 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.8 % | 206 | 64.5 | 62.0 | 4180 | -0.052 % |
| agitated | 33.3 % | 168 | 43.0 | 52.0 | 0 | - |
| unknown | 17.9 % | 214 | 19.0 | 21.9 | 96 | 0.019 % |

**Regime**: false changes 65 of 679 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 8.7 % | 96 | 16.0 | 23.7 | 378 | -0.040 % |
| rising agitated | 15.2 % | 103 | 28.0 | 38.6 | 0 | - |
| choppy calm | 12.1 % | 145 | 19.0 | 21.8 | 954 | 0.055 % |
| choppy agitated | 6.5 % | 84 | 19.0 | 20.2 | 0 | - |
| falling calm | 28.0 % | 163 | 31.0 | 45.0 | 2848 | -0.090 % |
| falling agitated | 11.7 % | 89 | 33.0 | 34.3 | 0 | - |
| unknown | 17.9 % | 214 | 19.0 | 21.9 | 96 | 0.019 % |
