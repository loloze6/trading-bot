# Backtest of 133-03.b1.b2.b1_broken-low-after-rebound_1d

- Plan: `../../../../03_test_plan/n1217_levels_run/plans/133-03.b1.b2.b1_broken-low-after-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, XMR, CRV, FIL, DOGE, ETH, XRP, ATOM, GRT, LDO, AVAX as LTCUSD, ALGOUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, XRPUSD, ATOMUSD, GRTUSD, LDOUSD, AVAXUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 11 | 0.131147 | -2.944 |
| w2 | 9 | 0.088879 | 6.12 |
| w3 | 16 | -0.086516 | -18.533 |
| w4 | 10 | 0.009682 | -3.825 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 4 | -0.042379 | -4.049 |
| w9 | 4 | 0.097472 | 34.58 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | 0.048 | 0.0 |
| w12 | 8 | -0.08545 | -0.804 |
| w13 | 0 | None | 0.0 |
| w14 | 6 | -0.04109 | -10.525 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 2 | -0.013611 | -1.326 |
| w19 | 6 | -0.184289 | -4.793 |
| w20 | 3 | -0.017555 | 8.51 |
| w21 | 10 | -0.144392 | -17.564 |
| w22 | 11 | -0.08093 | -12.099 |
| w23 | 13 | -0.368151 | -24.862 |
| w24 | 12 | -0.071017 | -10.295 |
| w25 | 14 | -0.05071 | -9.037 |
| w26 | 11 | 0.116968 | 43.244 |
| w27 | 0 | None | 0.0 |
| w28 | 5 | -0.086453 | -7.629 |
| w29 | 4 | -0.143549 | -6.117 |
| w30 | 8 | 0.030449 | 4.618 |
| w31 | 4 | 0.068584 | 7.081 |
| w32 | 6 | 0.135226 | 20.574 |

- ALGOUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 3 | 0.078531 | -8.147 |
| w15 | 2 | 0.062515 | -1.908 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 10 | 0.109053 | 4.412 |
| w19 | 3 | 0.026159 | 13.894 |
| w20 | 1 | -0.104493 | -0.032 |
| w21 | 6 | -0.112108 | 4.673 |
| w22 | 14 | 0.109502 | -15.426 |
| w23 | 0 | -0.093054 | 0.0 |
| w24 | 6 | -0.049271 | -1.017 |
| w25 | 4 | -0.001699 | -0.927 |
| w26 | 1 | 0.154114 | 2.633 |
| w27 | 5 | -0.047541 | -27.311 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | -0.107481 | -39.875 |
| w30 | 14 | 0.058739 | 36.465 |
| w31 | 9 | -0.052627 | 10.155 |
| w32 | 14 | 0.051944 | -9.137 |

- XMRUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 0 | None | 0.0 |
| w6 | 0 | -0.058496 | 0.0 |
| w7 | 0 | 0.133756 | 0.0 |
| w8 | 3 | -0.003813 | 2.67 |
| w9 | 4 | 0.125522 | 33.693 |
| w10 | 2 | -0.085558 | -1.178 |
| w11 | 9 | -0.038088 | -1.482 |
| w12 | 9 | -0.031567 | 6.081 |
| w13 | 6 | -0.051774 | -21.973 |
| w14 | 9 | -0.12385 | -5.631 |
| w15 | 5 | -0.16896 | -9.601 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 14 | 0.046643 | 2.641 |
| w19 | 12 | 0.085509 | 41.442 |
| w20 | 0 | None | 0.0 |
| w21 | 16 | -0.064538 | -9.905 |
| w22 | 8 | -0.007842 | -8.547 |
| w23 | 21 | 0.056459 | -7.192 |
| w24 | 22 | 0.022954 | -30.72 |
| w25 | 15 | 0.157115 | 41.931 |
| w26 | 11 | 0.026746 | -9.373 |
| w27 | 6 | 0.066194 | -10.059 |
| w28 | 7 | -0.033674 | -11.153 |
| w29 | 3 | 0.071169 | 10.816 |
| w30 | 4 | -0.069655 | -3.898 |
| w31 | 0 | -0.085211 | 0.0 |
| w32 | 6 | 0.254724 | 7.869 |

- CRVUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 1 | 0.062803 | 5.264 |
| w18 | 2 | 0.020964 | -6.915 |
| w19 | 0 | None | 0.0 |
| w20 | 4 | -0.084552 | 2.361 |
| w21 | 3 | 0.086809 | 1.853 |
| w22 | 7 | -0.029345 | -0.93 |
| w23 | 16 | 0.008663 | 11.221 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | 0.051001 | 3.459 |
| w26 | 5 | 0.024194 | -9.214 |
| w27 | 6 | 0.070137 | -9.394 |
| w28 | 3 | 0.058889 | 1.38 |
| w29 | 8 | -0.033404 | -49.729 |
| w30 | 6 | -0.062461 | 24.415 |
| w31 | 8 | 6.2e-05 | 9.364 |
| w32 | 19 | 0.059802 | -17.306 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 5 | -0.034137 | -8.357 |
| w18 | 7 | -0.044875 | 1.377 |
| w19 | 1 | 0.058488 | 1.49 |
| w20 | 1 | 0.039621 | 1.659 |
| w21 | 10 | -0.062658 | 16.668 |
| w22 | 6 | -0.237273 | -30.676 |
| w23 | 11 | -0.066295 | 26.612 |
| w24 | 8 | -0.005106 | -8.339 |
| w25 | 0 | None | 0.0 |
| w26 | 14 | -0.012245 | 7.454 |
| w27 | 9 | 0.002199 | -8.207 |
| w28 | 3 | 0.104037 | 13.675 |
| w29 | 11 | -0.070194 | -5.167 |
| w30 | 8 | 0.100493 | 30.172 |
| w31 | 11 | -0.098696 | 2.485 |
| w32 | 10 | -0.062392 | 11.163 |

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 5 | 0.034997 | -23.01 |
| w15 | 6 | 0.014938 | -11.946 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 8 | -0.001452 | 1.401 |
| w19 | 1 | -0.39126 | -0.008 |
| w20 | 2 | 0.013615 | 5.799 |
| w21 | 6 | 0.006846 | -37.793 |
| w22 | 11 | -0.302754 | -15.59 |
| w23 | 20 | -0.059265 | -14.569 |
| w24 | 16 | -0.041912 | -18.745 |
| w25 | 15 | 0.051603 | -49.443 |
| w26 | 3 | 0.005004 | 1.393 |
| w27 | 4 | 0.065294 | -5.48 |
| w28 | 7 | 0.091011 | 3.183 |
| w29 | 4 | -0.046137 | -11.487 |
| w30 | 4 | 0.054281 | 17.071 |
| w31 | 3 | 0.12941 | 1.713 |
| w32 | 13 | -0.021691 | -17.427 |

- ETHUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 6 | -0.009773 | 18.039 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 6 | 0.078052 | -1.712 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | 0.11526 | 0.0 |
| w11 | 4 | 0.037754 | 4.093 |
| w12 | 6 | 0.236417 | 26.62 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 6 | -0.121838 | -2.138 |
| w16 | 2 | 0.061649 | -1.312 |
| w17 | 0 | None | 0.0 |
| w18 | 10 | -0.10397 | 0.581 |
| w19 | 2 | 0.148393 | 19.072 |
| w20 | 22 | -0.08904 | -8.23 |
| w21 | 5 | -0.076156 | 2.111 |
| w22 | 10 | -0.191943 | -15.853 |
| w23 | 19 | -0.219191 | -6.299 |
| w24 | 20 | 0.010659 | -19.512 |
| w25 | 0 | None | 0.0 |
| w26 | 9 | -0.06179 | 16.512 |
| w27 | 7 | 0.018928 | -15.299 |
| w28 | 10 | -0.0771 | 0.75 |
| w29 | 4 | -0.035466 | -5.691 |
| w30 | 11 | 0.114259 | 41.643 |
| w31 | 6 | 0.002773 | 19.398 |
| w32 | 3 | 0.224242 | 10.514 |

- XRPUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 4 | -0.020017 | -2.869 |
| w7 | 0 | None | 0.0 |
| w8 | 2 | -0.031335 | 7.429 |
| w9 | 3 | -0.091409 | -3.353 |
| w10 | 7 | 0.239174 | -4.604 |
| w11 | 6 | -0.045908 | -20.69 |
| w12 | 7 | -0.039494 | 9.618 |
| w13 | 2 | 0.164566 | 8.458 |
| w14 | 11 | -0.025984 | -30.138 |
| w15 | 1 | 0.049092 | 0.06 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | -0.035233 | -3.337 |
| w18 | 6 | 0.057586 | 13.31 |
| w19 | 7 | -0.136964 | 4.184 |
| w21 | 8 | 0.102154 | -31.237 |
| w22 | 10 | -0.042272 | -13.37 |
| w23 | 5 | -0.001513 | 0.316 |
| w24 | 5 | -0.059892 | -5.48 |
| w25 | 6 | 0.034721 | 12.792 |
| w26 | 10 | -0.245187 | -42.501 |
| w27 | 15 | 0.079387 | -60.386 |
| w28 | 2 | -0.030879 | 0.653 |
| w29 | 9 | -0.020546 | -4.301 |
| w30 | 8 | -0.0283 | 17.868 |
| w31 | 5 | 0.026012 | 3.202 |
| w32 | 19 | 0.072826 | 3.723 |

- ATOMUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 2 | -0.075416 | -2.25 |
| w13 | 8 | 0.079679 | 31.371 |
| w14 | 13 | 0.015066 | -19.653 |
| w15 | 5 | 0.053471 | -16.12 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 2 | 0.165522 | 23.803 |
| w19 | 6 | -0.022781 | 2.446 |
| w20 | 0 | None | 0.0 |
| w21 | 4 | 0.022928 | 0.743 |
| w22 | 4 | 0.130167 | -0.462 |
| w23 | 26 | -0.100986 | 9.343 |
| w24 | 5 | -0.040302 | -20.755 |
| w25 | 4 | -0.087945 | -1.113 |
| w26 | 5 | 0.057219 | 17.75 |
| w27 | 2 | -0.10176 | -9.284 |
| w28 | 5 | 0.03291 | 1.64 |
| w29 | 12 | -0.123132 | -14.099 |
| w30 | 17 | 0.036782 | 32.595 |
| w31 | 1 | 0.076639 | 0.052 |
| w32 | 7 | -0.04672 | 4.978 |

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 2 | -0.003271 | 19.294 |
| w18 | 2 | -0.033801 | 0.238 |
| w19 | 3 | 0.132299 | 6.437 |
| w20 | 1 | -0.060951 | 8.082 |
| w21 | 2 | 0.155184 | 31.796 |
| w22 | 1 | 0.056974 | 0.369 |
| w23 | 8 | 0.051979 | -6.503 |
| w24 | 14 | 0.010671 | -23.254 |
| w25 | 2 | -0.044544 | -0.633 |
| w26 | 1 | 0.196815 | 0.206 |
| w27 | 3 | -0.139102 | -8.031 |
| w28 | 1 | 0.108852 | 2.656 |
| w29 | 0 | -0.081328 | 0.0 |
| w30 | 7 | -0.056347 | 15.905 |
| w31 | 6 | 0.017503 | 0.016 |
| w32 | 9 | -0.090727 | 1.367 |

- LDOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 7 | 0.04301 | 6.884 |
| w22 | 1 | 0.081293 | 0.838 |
| w23 | 15 | -0.020639 | 10.227 |
| w24 | 28 | 0.003274 | -23.048 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | -0.07659 | 4.55 |
| w27 | 2 | 0.001297 | 0.636 |
| w28 | 1 | 0.305882 | 9.398 |
| w29 | 3 | 0.090926 | -1.518 |
| w30 | 2 | -0.077824 | -1.007 |
| w31 | 6 | -0.090102 | -7.007 |
| w32 | 1 | 0.075731 | 4.706 |

- AVAXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 2 | -0.035993 | 8.519 |
| w21 | 2 | 0.04587 | 1.705 |
| w22 | 7 | -0.006303 | -17.292 |
| w23 | 20 | -0.145211 | -2.305 |
| w24 | 18 | 0.074966 | -36.366 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | -0.010347 | 23.969 |
| w27 | 2 | 0.007313 | -4.787 |
| w28 | 1 | 0.122875 | 3.344 |
| w29 | 6 | -0.071668 | -12.602 |
| w30 | 3 | -0.037756 | 8.923 |
| w31 | 1 | 0.038037 | 3.527 |
| w32 | 9 | -0.096976 | -8.659 |


## The regime (common/regime.md, A regime's measures)

30558 coin-days, 7345 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 62 of 455 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 29.0 % | 196 | 34.5 | 45.2 | 1025 | 0.006 % |
| choppy | 22.7 % | 270 | 22.0 | 25.7 | 1868 | 0.057 % |
| falling | 45.1 % | 229 | 60.0 | 60.2 | 4322 | -0.075 % |
| unknown | 3.2 % | 11 | 88.0 | 89.8 | 130 | -0.033 % |

**Agitation**: false changes 29 of 390 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 42.9 % | 215 | 63.0 | 60.9 | 4551 | -0.053 % |
| agitated | 29.0 % | 172 | 41.5 | 51.6 | 1333 | 0.058 % |
| unknown | 28.1 % | 254 | 19.0 | 33.8 | 1461 | -0.037 % |

**Regime**: false changes 68 of 701 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 7.6 % | 99 | 16.0 | 23.5 | 437 | -0.019 % |
| rising agitated | 13.1 % | 104 | 28.0 | 38.4 | 354 | 0.147 % |
| choppy calm | 10.5 % | 146 | 19.0 | 21.9 | 1104 | 0.052 % |
| choppy agitated | 5.8 % | 88 | 19.0 | 20.0 | 359 | 0.209 % |
| falling calm | 24.8 % | 170 | 31.0 | 44.5 | 3010 | -0.097 % |
| falling agitated | 10.2 % | 91 | 33.0 | 34.2 | 620 | -0.080 % |
| unknown | 28.1 % | 254 | 19.0 | 33.8 | 1461 | -0.037 % |
