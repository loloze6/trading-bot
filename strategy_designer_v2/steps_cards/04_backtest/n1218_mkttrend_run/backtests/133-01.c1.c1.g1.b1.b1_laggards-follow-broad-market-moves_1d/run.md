# Backtest of 133-01.c1.c1.g1.b1.b1_laggards-follow-broad-market-moves_1d

- Plan: `../../../../03_test_plan/n1218_mkttrend_run/plans/133-01.c1.c1.g1.b1.b1_laggards-follow-broad-market-moves_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, ALGO, XMR, AAVE, FIL, DOGE, LDO, ZEC, GRT, LTC, TRX, BTC as BCHUSD, ALGOUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, LDOUSD, ZECUSD, GRTUSD, LTCUSD, TRXUSD, BTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 58 | -0.066913 | -11.422 |
| w12 | 0 | None | 0.0 |
| w13 | 11 | -0.027132 | -15.915 |
| w14 | 10 | -0.070526 | -1.878 |
| w15 | 11 | 0.147971 | 7.384 |
| w16 | 54 | 0.256201 | 58.019 |
| w17 | 7 | -0.087091 | 10.799 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 35 | 0.064748 | 0.753 |
| w23 | 18 | 0.018256 | -5.047 |
| w24 | 71 | -0.112237 | -28.814 |
| w25 | 41 | 0.16898 | 29.687 |
| w26 | 18 | 0.01927 | -1.47 |
| w27 | 20 | 0.161461 | 12.727 |
| w28 | 21 | -0.04357 | -13.499 |
| w29 | 40 | -0.06015 | -17.114 |
| w30 | 38 | -0.062327 | -12.183 |
| w31 | 17 | -0.068702 | -18.443 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 5 | -0.056667 | -12.304 |
| w16 | 43 | 0.044767 | -11.784 |
| w17 | 12 | 0.034933 | 12.612 |
| w18 | 38 | 0.029222 | 4.242 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 13 | 0.012485 | -17.276 |
| w25 | 44 | -0.053764 | 46.735 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.041295 | 1.667 |
| w28 | 12 | -0.03315 | 0.537 |
| w29 | 5 | -0.028447 | -10.353 |
| w30 | 7 | 0.030842 | 2.029 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 64 | 0.12892 | 71.905 |
| w7 | 27 | 0.026905 | -4.447 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 47 | 0.105276 | 6.518 |
| w12 | 0 | None | 0.0 |
| w13 | 10 | 0.096852 | 5.103 |
| w14 | 41 | -0.092327 | 6.565 |
| w15 | 69 | -0.096673 | -34.496 |
| w16 | 58 | 0.023428 | 15.593 |
| w17 | 12 | 0.067962 | 20.005 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | None | -0.113 |
| w20 | 1 | 0.098493 | -4.08 |
| w21 | 0 | None | 0.0 |
| w22 | 33 | -0.116432 | -36.997 |
| w23 | 21 | -0.075946 | -2.316 |
| w24 | 32 | -0.193008 | -32.749 |
| w25 | 3 | -0.089168 | -6.806 |
| w26 | 50 | 0.017192 | -15.234 |
| w27 | 27 | 0.106306 | 11.101 |
| w28 | 71 | 0.095458 | 16.278 |
| w29 | 48 | -0.045132 | -15.514 |
| w30 | 34 | 0.140077 | -18.606 |
| w31 | 15 | 0.133985 | 8.403 |
| w32 | 7 | -0.174489 | -17.677 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 13 | -0.002628 | -6.593 |
| w23 | 0 | None | 0.0 |
| w24 | 17 | -0.293546 | -16.874 |
| w25 | 49 | 0.071787 | 12.431 |
| w26 | 0 | None | 0.0 |
| w27 | 42 | 0.005908 | -11.2 |
| w28 | 21 | -0.004454 | 2.771 |
| w29 | 24 | -0.036196 | -2.656 |
| w30 | 16 | 0.009166 | 2.182 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 17 | 0.105262 | 3.725 |
| w23 | 1 | -0.093952 | -2.275 |
| w24 | 18 | -0.099855 | 7.629 |
| w25 | 35 | 0.098081 | -13.229 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | -0.043158 | -2.731 |
| w28 | 9 | -0.035139 | -4.972 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 23 | 0.079998 | 7.37 |
| w16 | 60 | -0.007037 | 18.406 |
| w17 | 30 | -0.132747 | -1.601 |
| w18 | 6 | -0.107023 | -8.573 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 6 | 0.070275 | 1.664 |
| w22 | 18 | -0.11203 | -13.131 |
| w23 | 0 | None | 0.0 |
| w24 | 21 | -0.067362 | -4.574 |
| w25 | 61 | 0.093545 | 12.233 |
| w26 | 15 | -0.018667 | -0.178 |
| w27 | 23 | -0.016945 | 6.32 |
| w28 | 17 | 0.121296 | 4.142 |
| w29 | 2 | -0.000512 | -0.014 |
| w30 | 11 | 0.001512 | 6.277 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 23 | -0.116588 | -16.835 |
| w23 | 4 | -0.006656 | 4.51 |
| w24 | 16 | -0.107009 | -3.077 |
| w25 | 29 | -0.164034 | -28.104 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.077026 | 2.329 |
| w28 | 16 | -0.07276 | 7.85 |
| w29 | 1 | -0.060163 | -1.456 |
| w30 | 16 | 0.028973 | -2.008 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 35 | -0.018649 | 14.762 |
| w7 | 19 | -0.008567 | 7.178 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 16 | -0.04281 | 7.648 |
| w12 | 0 | None | 0.0 |
| w13 | 16 | -0.018939 | -0.853 |
| w14 | 35 | -0.021872 | 16.813 |
| w15 | 13 | -0.07698 | -18.025 |
| w16 | 37 | 0.114059 | 70.71 |
| w17 | 4 | -0.055946 | -1.348 |
| w18 | 14 | -0.089574 | -4.147 |
| w19 | 7 | -0.032104 | -0.7 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | -0.020101 | -0.467 |
| w25 | 3 | -0.026266 | -8.705 |
| w26 | 16 | -0.111811 | -11.839 |
| w27 | 23 | -0.045713 | -18.284 |
| w28 | 11 | -0.055667 | -10.187 |
| w29 | 1 | -0.108741 | -9.893 |
| w30 | 41 | -0.09443 | -34.273 |
| w31 | 13 | -0.019845 | 4.976 |
| w32 | 17 | 0.117732 | 14.9 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 10 | -0.068155 | 8.745 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 21 | -0.062022 | -4.493 |
| w23 | 6 | -0.107754 | -6.573 |
| w24 | 17 | -0.120533 | -25.592 |
| w25 | 37 | -0.0031 | -5.024 |
| w26 | 10 | -0.109888 | -5.786 |
| w27 | 11 | -0.179104 | -5.45 |
| w28 | 9 | 0.105827 | 1.929 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | 0.004047 | 0.0 |
| w2 | 28 | 0.105255 | 0.209 |
| w3 | 0 | None | 0.0 |
| w4 | 5 | -0.004938 | 0.39 |
| w5 | 45 | 0.040763 | 18.732 |
| w6 | 36 | -0.052697 | 24.245 |
| w7 | 44 | -0.079925 | -10.253 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 15 | 0.123606 | 21.219 |
| w11 | 40 | -0.071874 | -2.694 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | -0.063757 | -6.126 |
| w14 | 9 | -0.042838 | 5.63 |
| w15 | 11 | -0.190689 | -23.686 |
| w16 | 55 | 0.088075 | 20.439 |
| w17 | 10 | 0.033448 | 23.124 |
| w18 | 6 | -0.122634 | -2.932 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 11 | -0.07144 | -2.748 |
| w22 | 49 | -0.031448 | -8.006 |
| w23 | 6 | 0.114073 | 9.375 |
| w24 | 0 | None | 0.0 |
| w25 | 28 | 0.128866 | 23.773 |
| w26 | 29 | -0.067247 | -1.102 |
| w27 | 24 | 0.189081 | 15.4 |
| w28 | 32 | -0.048294 | -9.936 |
| w29 | 12 | -0.133054 | -13.731 |
| w30 | 18 | 0.097579 | 6.656 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 48 | 0.075577 | 36.604 |
| w17 | 30 | -0.019266 | 8.666 |
| w18 | 28 | -0.134196 | -26.658 |
| w19 | 0 | None | 0.0 |
| w20 | 8 | 0.229591 | 19.081 |
| w21 | 0 | None | 0.0 |
| w22 | 26 | 0.111559 | 15.668 |
| w23 | 71 | -0.119274 | -25.396 |
| w24 | 72 | -0.045277 | -5.423 |
| w25 | 72 | 0.149467 | 26.889 |
| w26 | 27 | -0.094642 | -17.544 |
| w27 | 78 | 0.156178 | 136.87 |
| w28 | 71 | 0.004616 | 21.451 |
| w29 | 85 | -0.050369 | -6.9 |
| w30 | 37 | -0.030326 | -18.42 |
| w31 | 21 | -0.035774 | -2.258 |
| w32 | 80 | 0.175668 | 8.166 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 53 | -0.13694 | 4.255 |
| w2 | 58 | 0.063152 | 11.505 |
| w3 | 55 | 0.005649 | -16.773 |
| w4 | 57 | 0.103744 | 19.761 |
| w5 | 66 | 0.005715 | 18.607 |
| w6 | 51 | -0.024682 | 2.599 |
| w7 | 19 | -0.02292 | 4.091 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 6 | 0.011871 | -1.207 |
| w11 | 59 | 0.017264 | 6.975 |
| w12 | 13 | 0.225268 | 26.945 |
| w13 | 8 | -0.01684 | 6.267 |
| w14 | 49 | -0.222087 | -9.843 |
| w15 | 69 | -0.172902 | -50.251 |
| w16 | 58 | 0.017963 | 8.226 |
| w17 | 9 | -0.005263 | 15.506 |
| w18 | 30 | -0.126745 | 0.007 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 57 | -0.041623 | -21.01 |
| w23 | 65 | -0.033643 | 6.466 |
| w24 | 37 | -0.264895 | -5.861 |
| w25 | 68 | -0.030365 | -7.027 |
| w26 | 37 | 0.040983 | 9.707 |
| w27 | 38 | 0.042026 | 29.385 |
| w28 | 48 | 0.098993 | 30.819 |
| w29 | 80 | -0.150753 | -33.235 |
| w30 | 29 | 0.022623 | -6.74 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

30674 coin-days, 7373 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 71 of 468 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.6 % | 211 | 35.0 | 48.9 | 7289 | 0.054 % |
| choppy | 23.3 % | 284 | 22.0 | 25.2 | 84 | -0.699 % |
| falling | 43.1 % | 225 | 48.0 | 58.7 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 38 of 432 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 44.4 % | 227 | 60.0 | 60.0 | 2419 | -0.085 % |
| agitated | 31.7 % | 186 | 44.5 | 52.3 | 3097 | 0.133 % |
| unknown | 23.9 % | 271 | 19.0 | 27.1 | 1857 | 0.069 % |

**Regime**: false changes 75 of 773 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.3 % | 110 | 19.5 | 28.7 | 2385 | -0.071 % |
| rising agitated | 14.8 % | 118 | 26.5 | 38.3 | 3069 | 0.143 % |
| choppy calm | 10.5 % | 153 | 19.0 | 21.1 | 34 | -1.088 % |
| choppy agitated | 6.8 % | 111 | 19.0 | 18.7 | 28 | -1.028 % |
| falling calm | 23.6 % | 164 | 30.0 | 44.1 | 0 | - |
| falling agitated | 10.2 % | 98 | 30.5 | 31.8 | 0 | - |
| unknown | 23.9 % | 271 | 19.0 | 27.1 | 1857 | 0.069 % |
