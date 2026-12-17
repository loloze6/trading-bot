# Backtest of 133-01_much-tested-low-gives-way_1d

- Plan: `../../../../03_test_plan/n1217_levels_run/plans/133-01_much-tested-low-gives-way_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, XMR, CRV, FIL, DOGE, ETH, XRP, ATOM, GRT, LDO, AVAX as LTCUSD, ALGOUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, XRPUSD, ATOMUSD, GRTUSD, LDOUSD, AVAXUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 25 | -0.128154 | -39.172 |
| w2 | 12 | -0.013619 | -13.055 |
| w3 | 23 | -0.098118 | -32.007 |
| w4 | 31 | -0.008463 | -36.032 |
| w5 | 0 | None | 0.0 |
| w6 | 2 | -0.002075 | -1.394 |
| w7 | 0 | None | 0.0 |
| w8 | 1 | 0.16535 | 20.106 |
| w9 | 6 | 0.025328 | 18.016 |
| w10 | 0 | None | 0.0 |
| w11 | 3 | 0.076026 | 8.986 |
| w12 | 4 | 0.153775 | 33.586 |
| w13 | 3 | -0.051916 | -18.134 |
| w14 | 7 | -0.04607 | -3.843 |
| w15 | 3 | -0.205854 | -23.321 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 6 | 0.023247 | -7.714 |
| w19 | 9 | 0.094697 | 6.457 |
| w20 | 3 | 0.002785 | 0.577 |
| w21 | 16 | -0.035891 | 1.825 |
| w22 | 5 | 0.046487 | -5.907 |
| w23 | 14 | -0.237782 | -35.73 |
| w24 | 23 | -0.102291 | -18.99 |
| w25 | 15 | -0.023683 | -22.962 |
| w26 | 11 | 0.026499 | 9.284 |
| w27 | 3 | 0.021852 | -11.963 |
| w28 | 1 | 0.283519 | 9.793 |
| w29 | 12 | -0.07098 | -27.558 |
| w30 | 5 | 0.066026 | 16.974 |
| w31 | 18 | 0.009133 | -0.891 |
| w32 | 7 | -0.017163 | -7.226 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 180 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 1 | 0.060226 | 6.333 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | 0.040822 | 20.272 |
| w19 | 2 | 0.150504 | 39.902 |
| w20 | 2 | 0.034749 | -0.129 |
| w21 | 11 | -0.090714 | -39.53 |
| w22 | 12 | -0.038179 | -12.885 |
| w23 | 3 | 0.046826 | 8.144 |
| w24 | 9 | 0.081175 | -16.863 |
| w25 | 4 | 0.044348 | 1.362 |
| w26 | 1 | 0.116794 | 4.319 |
| w27 | 19 | 0.013623 | -25.286 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | -0.017476 | -8.98 |
| w30 | 5 | 0.068494 | 32.087 |
| w31 | 13 | -0.154821 | -13.997 |
| w32 | 2 | 0.003186 | 0.648 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 180 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 7 | -0.088817 | -28.362 |
| w7 | 0 | None | 0.0 |
| w8 | 2 | -0.023539 | 2.955 |
| w9 | 8 | 0.056478 | 25.072 |
| w10 | 3 | -0.051231 | -8.915 |
| w11 | 11 | -0.027538 | -16.153 |
| w12 | 12 | -0.05617 | -2.824 |
| w13 | 4 | -0.155352 | -28.228 |
| w14 | 9 | -0.092472 | -24.487 |
| w15 | 4 | -0.09944 | -12.843 |
| w16 | 3 | -0.107533 | -19.656 |
| w17 | 2 | -0.086759 | -3.613 |
| w18 | 12 | 0.049233 | -5.861 |
| w19 | 3 | 0.009633 | 1.401 |
| w20 | 0 | None | 0.0 |
| w21 | 18 | 0.00825 | -7.759 |
| w22 | 18 | -0.057663 | -13.672 |
| w23 | 32 | 0.012981 | 24.098 |
| w24 | 11 | -0.163772 | -26.132 |
| w25 | 5 | 0.143156 | 67.541 |
| w26 | 9 | 0.011289 | -9.637 |
| w27 | 2 | 0.166223 | 0.892 |
| w28 | 14 | -0.016083 | -13.602 |
| w29 | 14 | -0.003 | 13.758 |
| w30 | 3 | -0.005261 | -12.434 |
| w31 | 5 | -0.063194 | -8.369 |
| w32 | 11 | -0.087538 | 22.419 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 180 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 5 | -0.125383 | 0.474 |
| w21 | 4 | -0.003991 | -10.169 |
| w22 | 13 | 0.095214 | -0.919 |
| w23 | 8 | -0.054676 | 33.846 |
| w24 | 2 | -0.055984 | -5.832 |
| w25 | 4 | 0.158573 | 10.063 |
| w26 | 3 | 0.049314 | -3.809 |
| w27 | 11 | 0.059759 | 1.31 |
| w28 | 1 | 0.050636 | 3.401 |
| w29 | 7 | 0.065535 | 5.464 |
| w30 | 4 | 0.11578 | 2.271 |
| w31 | 10 | 0.031146 | 2.893 |
| w32 | 11 | 0.091018 | 23.205 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 1 | 0.050928 | 6.661 |
| w18 | 7 | 0.044877 | 10.824 |
| w19 | 3 | 0.014756 | 21.456 |
| w20 | 2 | 0.0232 | -3.112 |
| w21 | 13 | 0.029836 | 13.91 |
| w22 | 8 | 0.010953 | -6.304 |
| w23 | 4 | 0.059443 | 17.646 |
| w24 | 10 | 0.016026 | -47.123 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.08384 | 32.465 |
| w27 | 14 | -0.074729 | -45.062 |
| w28 | 4 | 0.022673 | 1.658 |
| w29 | 16 | 0.053862 | 19.274 |
| w30 | 11 | 0.049117 | 17.445 |
| w31 | 14 | -0.019719 | 9.152 |
| w32 | 19 | -0.001103 | -28.804 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 180 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 6 | 0.059952 | -1.874 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 5 | 0.07873 | 7.504 |
| w19 | 6 | 0.044075 | -17.736 |
| w20 | 3 | 0.065095 | 23.523 |
| w21 | 9 | 0.014307 | -33.17 |
| w22 | 16 | 0.048131 | -3.318 |
| w23 | 25 | -0.069686 | -12.815 |
| w24 | 13 | 0.046826 | 5.297 |
| w25 | 2 | 0.000366 | -1.917 |
| w26 | 4 | -0.011861 | 11.75 |
| w27 | 6 | 0.069755 | -15.34 |
| w28 | 8 | 0.132537 | 10.022 |
| w29 | 10 | -0.020797 | -14.325 |
| w30 | 7 | -0.003054 | -2.923 |
| w31 | 11 | -0.016843 | -10.535 |
| w32 | 15 | 0.049441 | -15.996 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 180 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 7 | -0.001605 | -9.403 |
| w3 | 10 | 0.052861 | 29.306 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 12 | -0.010171 | -11.824 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 4 | -0.061508 | -3.901 |
| w11 | 0 | None | 0.0 |
| w12 | 9 | 0.213494 | 23.213 |
| w13 | 2 | -0.16271 | -5.463 |
| w14 | 2 | 0.006169 | -4.719 |
| w15 | 6 | -0.127184 | -11.765 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | 0.029506 | -11.509 |
| w18 | 8 | 0.097345 | -2.439 |
| w19 | 1 | 0.16052 | 5.113 |
| w20 | 0 | None | 0.0 |
| w21 | 12 | 0.046883 | 11.941 |
| w22 | 10 | 0.010112 | -21.838 |
| w23 | 29 | -0.034048 | -12.522 |
| w24 | 22 | 0.127501 | 5.834 |
| w25 | 0 | None | 0.0 |
| w26 | 7 | 0.115595 | 32.744 |
| w27 | 5 | -0.119297 | -40.204 |
| w28 | 8 | -0.000484 | 11.467 |
| w29 | 4 | 0.041881 | 6.648 |
| w30 | 4 | 0.227944 | 1.717 |
| w31 | 6 | -0.02612 | 15.4 |
| w32 | 9 | 0.056391 | -41.721 |

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 180 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 0 | None | 0.0 |
| w8 | 1 | -0.003694 | 4.138 |
| w9 | 8 | 0.002681 | 1.747 |
| w10 | 12 | 0.081492 | 3.69 |
| w11 | 7 | 0.02101 | 17.167 |
| w12 | 8 | 0.020322 | -13.441 |
| w13 | 3 | 0.0705 | 15.47 |
| w14 | 18 | 0.069859 | -6.058 |
| w15 | 3 | -0.018055 | -11.176 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | 0.060365 | 9.752 |
| w18 | 12 | -0.074618 | 4.134 |
| w19 | 14 | 0.009319 | 58.029 |
| w21 | 11 | -0.002656 | -18.767 |
| w22 | 17 | -0.016143 | -26.037 |
| w23 | 9 | -0.000272 | -27.063 |
| w24 | 15 | 0.033731 | -7.534 |
| w25 | 3 | -0.0252 | -5.188 |
| w26 | 8 | -0.080974 | -3.815 |
| w27 | 11 | 0.133473 | 14.021 |
| w28 | 2 | -0.295711 | -13.784 |
| w29 | 6 | 0.124 | 7.043 |
| w30 | 10 | 0.135528 | 12.471 |
| w31 | 11 | -0.03607 | 2.672 |
| w32 | 30 | 0.035729 | -44.476 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 180 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 5 | 0.070247 | -5.014 |
| w14 | 7 | 0.031525 | -13.489 |
| w15 | 11 | -0.061742 | -20.069 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 7 | -0.011906 | -0.288 |
| w20 | 0 | None | 0.0 |
| w21 | 1 | 0.095389 | 9.231 |
| w22 | 4 | -0.045937 | -10.059 |
| w23 | 19 | 0.013965 | 31.775 |
| w24 | 2 | 0.088525 | 8.308 |
| w25 | 7 | 0.030876 | 15.487 |
| w26 | 3 | 0.094033 | 15.772 |
| w27 | 1 | 0.038969 | 0.652 |
| w28 | 8 | -0.117335 | -7.406 |
| w29 | 28 | -0.048348 | -36.993 |
| w30 | 16 | 0.120563 | 16.028 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | 0.070222 | 12.636 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 180 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 7 | -0.126913 | -15.108 |
| w19 | 3 | 0.06213 | -0.186 |
| w20 | 2 | 0.054006 | -5.246 |
| w21 | 2 | 0.0428 | 10.198 |
| w22 | 3 | 0.074805 | 3.617 |
| w23 | 6 | 0.047491 | 17.211 |
| w24 | 10 | 0.080351 | 11.338 |
| w25 | 5 | -0.021368 | -7.529 |
| w26 | 5 | -0.003341 | 5.19 |
| w27 | 3 | 0.10257 | -5.032 |
| w28 | 2 | 0.135714 | 22.405 |
| w29 | 9 | -0.185586 | -1.804 |
| w30 | 7 | -0.051545 | -9.557 |
| w31 | 7 | -0.030716 | 19.032 |
| w32 | 10 | -0.036146 | -12.188 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 180 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 3 | 0.019836 | -1.332 |
| w23 | 14 | 0.019058 | 12.676 |
| w24 | 21 | -0.05806 | -46.633 |
| w25 | 0 | None | 0.0 |
| w26 | 9 | -0.009849 | 2.274 |
| w27 | 6 | -0.291277 | -28.296 |
| w28 | 1 | 0.169724 | 15.206 |
| w29 | 3 | 0.078088 | 3.472 |
| w30 | 3 | 0.266585 | 13.318 |
| w31 | 8 | 0.000866 | -32.966 |
| w32 | 4 | 0.00802 | 3.943 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 180 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 2 | 0.00692 | -1.795 |
| w23 | 15 | 0.092989 | 51.207 |
| w24 | 4 | 0.036265 | -26.618 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | -0.078495 | 15.218 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.081875 | 3.223 |
| w30 | 1 | 0.099569 | 10.509 |
| w31 | 3 | -0.043232 | -4.141 |
| w32 | 30 | -0.083154 | -36.761 |


## The regime (common/regime.md, A regime's measures)

29336 coin-days, 4545 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 62 of 444 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 29.8 % | 190 | 35.0 | 46.0 | 909 | 0.000 % |
| choppy | 23.5 % | 268 | 22.0 | 25.7 | 1065 | -0.031 % |
| falling | 46.7 % | 226 | 61.0 | 60.6 | 2571 | -0.096 % |
| unknown | 0.1 % | 1 | 21.0 | 21.0 | 0 | - |

**Agitation**: false changes 29 of 390 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 44.7 % | 215 | 63.0 | 60.9 | 2761 | -0.143 % |
| agitated | 30.2 % | 172 | 41.5 | 51.6 | 899 | 0.025 % |
| unknown | 25.1 % | 244 | 19.0 | 30.2 | 885 | 0.107 % |

**Regime**: false changes 68 of 701 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 7.9 % | 99 | 16.0 | 23.5 | 405 | -0.006 % |
| rising agitated | 13.6 % | 104 | 28.0 | 38.4 | 285 | 0.030 % |
| choppy calm | 10.9 % | 146 | 19.0 | 21.9 | 604 | -0.216 % |
| choppy agitated | 6.0 % | 88 | 19.0 | 20.0 | 231 | 0.231 % |
| falling calm | 25.8 % | 170 | 31.0 | 44.5 | 1752 | -0.149 % |
| falling agitated | 10.6 % | 91 | 33.0 | 34.2 | 383 | -0.104 % |
| unknown | 25.1 % | 244 | 19.0 | 30.2 | 885 | 0.107 % |
