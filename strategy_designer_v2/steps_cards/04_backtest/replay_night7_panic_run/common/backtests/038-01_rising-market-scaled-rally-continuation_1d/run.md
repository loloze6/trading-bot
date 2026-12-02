# Backtest of 038-01_rising-market-scaled-rally-continuation_1d

- Plan: `../../../../../03_test_plan/replay_night7_panic_run/plans/038-01_rising-market-scaled-rally-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 54 | -0.108691 | -3.72 |
| w2 | 39 | 0.17113 | 71.274 |
| w3 | 58 | -0.106782 | 27.197 |
| w4 | 55 | 0.016172 | -4.316 |
| w5 | 56 | 0.096792 | 83.252 |
| w6 | 52 | 0.069105 | 63.354 |
| w7 | 10 | -0.06484 | -6.153 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 4 | -0.122027 | -3.774 |
| w11 | 47 | 0.100928 | 67.055 |
| w12 | 7 | 0.067275 | 2.994 |
| w13 | 4 | -0.098754 | -11.434 |
| w14 | 38 | -0.067141 | 10.318 |
| w15 | 58 | 0.041335 | 73.217 |
| w16 | 56 | 0.026028 | 35.992 |
| w17 | 4 | -0.005124 | -7.022 |
| w18 | 16 | -0.271066 | -19.754 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 34 | 0.113171 | 34.193 |
| w23 | 34 | 0.035656 | 5.636 |
| w24 | 26 | 0.013861 | 14.836 |
| w25 | 51 | 0.102261 | 68.621 |
| w26 | 22 | -0.078836 | -11.246 |
| w27 | 28 | -0.027398 | 15.134 |
| w28 | 27 | -0.089838 | -16.525 |
| w29 | 46 | -0.046257 | -9.764 |
| w30 | 19 | 0.164777 | 14.522 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.083189 | 0.0 |
| w2 | 30 | 9.4e-05 | 3.074 |
| w3 | 0 | None | 0.0 |
| w4 | 7 | 0.005086 | 1.703 |
| w5 | 50 | -0.086812 | 29.199 |
| w6 | 40 | 0.171869 | 77.574 |
| w7 | 18 | -0.038392 | -10.279 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 13 | -0.004647 | 5.14 |
| w11 | 43 | 0.04422 | 3.711 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | -0.058647 | -13.204 |
| w14 | 4 | -0.021765 | -2.405 |
| w15 | 26 | 0.071258 | 16.451 |
| w16 | 53 | -0.070319 | 16.576 |
| w17 | 6 | 0.003137 | 1.538 |
| w18 | 3 | -0.161616 | -5.71 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 10 | -0.083557 | -4.878 |
| w22 | 47 | -0.049749 | 0.286 |
| w23 | 9 | -0.042584 | -11.847 |
| w24 | 0 | None | 0.0 |
| w25 | 19 | -0.06086 | 2.947 |
| w26 | 12 | -0.10481 | -8.647 |
| w27 | 13 | 0.065322 | 16.199 |
| w28 | 22 | -0.031789 | -11.645 |
| w29 | 10 | -0.131338 | -19.543 |
| w30 | 14 | -0.131805 | -18.522 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8 (the coin's history is shorter than the plan's warm-up: 440 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 14 | -0.045613 | -7.709 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | -0.079578 | -9.023 |
| w14 | 6 | -0.072613 | -3.042 |
| w15 | 38 | 0.203236 | 129.312 |
| w16 | 27 | 0.070444 | 65.652 |
| w17 | 13 | -0.132835 | -15.061 |
| w18 | 16 | -0.176829 | -7.278 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | -0.112254 | 0.0 |
| w22 | 7 | -0.07401 | -2.117 |
| w23 | 33 | -0.0217 | 13.079 |
| w24 | 18 | -0.17731 | -14.889 |
| w25 | 6 | -0.117266 | -2.105 |
| w26 | 0 | None | 0.0 |
| w27 | 11 | 0.15026 | 21.502 |
| w28 | 30 | -0.110259 | -16.343 |
| w29 | 18 | -0.137446 | -8.434 |
| w30 | 15 | 0.024728 | 0.262 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 1 | None | -0.012 |
| w11 | 51 | -0.011882 | -6.506 |
| w12 | 0 | None | 0.0 |
| w13 | 11 | -0.128142 | -15.188 |
| w14 | 5 | -0.124789 | -9.349 |
| w15 | 13 | -0.036681 | -23.716 |
| w16 | 48 | 0.01206 | 36.937 |
| w17 | 4 | -0.049035 | -5.113 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 22 | 0.005304 | 3.386 |
| w23 | 13 | -0.157528 | -9.923 |
| w24 | 45 | 0.018866 | -0.687 |
| w25 | 28 | 0.145392 | 60.135 |
| w26 | 15 | 0.038005 | 3.37 |
| w27 | 14 | -0.016171 | 1.094 |
| w28 | 18 | -0.070375 | -10.373 |
| w29 | 30 | -0.161253 | -17.191 |
| w30 | 26 | -0.013025 | -8.699 |
| w31 | 12 | -0.084777 | -17.033 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 20 | 0.238475 | 160.323 |
| w5 | 39 | 0.061485 | 56.833 |
| w6 | 45 | 0.09693 | 71.384 |
| w7 | 24 | 0.037597 | 4.961 |
| w8 | 2 | 0.016129 | -0.254 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | -0.016824 | -0.02 |
| w11 | 42 | 0.06315 | 24.882 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | -0.192146 | -20.868 |
| w14 | 41 | 0.092913 | 70.928 |
| w15 | 52 | 0.044334 | 25.811 |
| w16 | 51 | -0.032126 | 55.856 |
| w17 | 26 | -0.013323 | 3.073 |
| w18 | 58 | -0.131989 | -12.204 |
| w19 | 2 | 0.002518 | -0.241 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 33 | -0.041793 | 5.487 |
| w23 | 28 | -0.045453 | -6.98 |
| w24 | 18 | -0.088117 | -8.594 |
| w25 | 50 | 0.115175 | 53.733 |
| w26 | 16 | 0.090227 | 8.824 |
| w27 | 16 | -0.125422 | -4.362 |
| w28 | 14 | -0.064303 | -16.716 |
| w29 | 16 | -0.060538 | 2.714 |
| w30 | 23 | -0.044555 | -12.555 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 9 | -0.136486 | -21.132 |
| w14 | 39 | 0.146637 | 63.558 |
| w15 | 26 | -0.146926 | -17.846 |
| w16 | 35 | 0.07399 | 75.368 |
| w17 | 37 | 0.029676 | 38.337 |
| w18 | 21 | -0.028242 | -10.781 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 5 | -0.085406 | -8.439 |
| w23 | 10 | -0.096837 | -22.424 |
| w24 | 18 | 0.115737 | 29.989 |
| w25 | 34 | 0.127957 | 10.695 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.081059 | 0.001 |
| w28 | 15 | 0.034657 | 3.521 |
| w29 | 1 | -0.090074 | -0.913 |
| w30 | 15 | 0.039894 | -1.388 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 39 | -0.047834 | -2.546 |
| w16 | 42 | 0.009254 | 40.718 |
| w17 | 7 | -0.01963 | -1.819 |
| w18 | 28 | -0.129005 | -19.67 |
| w19 | 8 | -0.215043 | -14.096 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 11 | -0.104419 | 0.63 |
| w23 | 0 | None | 0.0 |
| w24 | 10 | -0.198226 | -8.973 |
| w25 | 37 | 0.008851 | -15.638 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.180985 | -4.743 |
| w28 | 11 | -0.014818 | -6.355 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 11 | -0.053974 | -8.251 |
| w18 | 30 | -0.160738 | -21.351 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 15 | 0.115231 | 19.119 |
| w25 | 36 | 0.02952 | -3.706 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | -0.002743 | 1.829 |
| w28 | 14 | 0.020534 | -4.594 |
| w29 | 3 | -0.138197 | -6.184 |
| w30 | 7 | -0.042974 | -6.55 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 33 | -0.031812 | -1.261 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 19 | -0.030303 | -2.866 |
| w23 | 52 | -0.111871 | -19.432 |
| w24 | 56 | -0.054564 | 20.14 |
| w25 | 39 | 0.102623 | 26.193 |
| w26 | 12 | 0.011907 | 1.408 |
| w27 | 52 | 0.067924 | 82.076 |
| w28 | 47 | -0.162481 | -14.78 |
| w29 | 65 | -0.09251 | 4.936 |
| w30 | 17 | 0.02668 | 0.022 |
| w31 | 16 | -0.020395 | -0.119 |
| w32 | 55 | 0.133068 | 0.699 |

- DOTUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | -0.169865 | -5.936 |
| w23 | 0 | None | 0.0 |
| w24 | 16 | -0.002216 | 5.828 |
| w25 | 40 | 0.055463 | -10.256 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.14105 | -4.725 |
| w28 | 11 | 0.021171 | -3.044 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 3 | -0.072336 | -3.178 |
| w24 | 19 | 0.184497 | 30.895 |
| w25 | 43 | 0.063755 | 19.238 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | -0.168128 | -7.126 |
| w28 | 11 | -0.000621 | -8.383 |
| w29 | 1 | -0.118386 | -2.462 |
| w30 | 16 | 0.093131 | 7.533 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 17 | 0.147016 | 26.194 |
| w25 | 44 | 0.013194 | 12.534 |
| w26 | 11 | -0.054608 | -9.63 |
| w27 | 8 | -0.090642 | -4.946 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | -0.007738 | 0.12 |
| w31 | 0 | None | 0.0 |
| w32 | 23 | -0.10445 | -5.315 |

- SUIUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 37 | -0.037018 | 18.227 |
| w28 | 15 | -0.030864 | -8.547 |
| w29 | 9 | -0.147989 | -11.51 |
| w30 | 10 | 0.006961 | -4.704 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 13 | 0.004595 | -4.108 |
| w12 | 0 | None | 0.0 |
| w13 | 7 | -0.145609 | -7.897 |
| w14 | 38 | -0.129286 | -3.477 |
| w15 | 9 | -0.168258 | -14.804 |
| w16 | 46 | 0.052552 | 46.537 |
| w17 | 6 | 0.031744 | 0.634 |
| w18 | 14 | 0.060951 | 7.195 |
| w19 | 4 | -0.055587 | -3.496 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | -0.135586 | 0.0 |
| w25 | 1 | -0.040027 | -4.916 |
| w26 | 9 | 0.187805 | 15.278 |
| w27 | 25 | 0.053127 | 23.509 |
| w28 | 6 | -0.019505 | -1.794 |
| w29 | 1 | -0.109399 | -2.247 |
| w30 | 54 | 0.083827 | 102.177 |
| w31 | 6 | -0.109297 | -10.538 |
| w32 | 19 | 0.032295 | 23.336 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 41 | 0.005125 | 2.518 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | -0.112259 | -16.681 |
| w14 | 43 | -0.151476 | 10.137 |
| w15 | 66 | -0.16872 | 4.285 |
| w16 | 57 | -0.065852 | 34.219 |
| w17 | 7 | -0.025208 | -3.699 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 14 | -0.102142 | -13.486 |
| w23 | 6 | -0.077183 | -3.52 |
| w24 | 24 | -0.134913 | -14.298 |
| w25 | 1 | -0.096657 | -2.408 |
| w26 | 22 | -0.02357 | -0.825 |
| w27 | 14 | -0.05325 | -1.618 |
| w28 | 46 | -0.080432 | 8.77 |
| w29 | 41 | 0.058852 | -9.507 |
| w30 | 32 | -0.148566 | -4.877 |
| w31 | 8 | 0.284848 | 44.741 |
| w32 | 4 | 0.128361 | 24.956 |

- CRVUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 6 | 0.031374 | -1.03 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 23 | -0.094599 | -5.091 |
| w23 | 1 | -0.078068 | -6.009 |
| w24 | 0 | None | 0.0 |
| w25 | 12 | -0.017947 | 1.111 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | 0.000129 | 2.671 |
| w28 | 10 | -0.125921 | -14.942 |
| w29 | 22 | -0.112947 | -16.767 |
| w30 | 7 | -0.046817 | -7.352 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | None | -0.102 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 9 | -0.077422 | -4.214 |
| w23 | 0 | None | 0.0 |
| w24 | 19 | -0.092685 | -10.255 |
| w25 | 38 | 0.042083 | -5.394 |
| w26 | 0 | None | 0.0 |
| w27 | 50 | -0.094458 | 6.721 |
| w28 | 19 | -0.15416 | -14.299 |
| w29 | 20 | -0.039757 | -1.773 |
| w30 | 11 | -0.042556 | -6.307 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 26 | 0.01644 | 23.472 |
| w23 | 34 | -0.028112 | -3.943 |
| w24 | 42 | 0.179071 | 143.567 |
| w25 | 34 | -0.034457 | -7.701 |
| w26 | 0 | None | 0.0 |
| w27 | 13 | -0.106025 | -2.181 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.17156 | -11.879 |
| w30 | 7 | -0.00254 | -3.248 |
| w31 | 0 | None | 0.0 |
| w32 | 22 | -0.09699 | -13.777 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 18 | -0.07966 | -8.035 |
| w25 | 32 | -0.056666 | -18.275 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | -0.001653 | -1.423 |
| w28 | 19 | -0.027462 | -5.503 |
| w29 | 0 | None | 0.0 |
| w30 | 14 | -0.06229 | -4.75 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ONDOUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | 0.032752 | 4.948 |

- FILUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 12 | -0.046739 | -1.56 |
| w23 | 0 | None | 0.0 |
| w24 | 21 | -0.096857 | -0.13 |
| w25 | 35 | 0.068208 | 8.843 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.152011 | -2.827 |
| w28 | 9 | 0.031493 | -1.479 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 19 | -0.040202 | -1.071 |
| w23 | 9 | 0.082782 | 5.216 |
| w24 | 17 | -0.1173 | -4.649 |
| w25 | 34 | 0.127754 | 46.088 |
| w26 | 15 | -0.018927 | -5.528 |
| w27 | 3 | -0.142862 | -4.325 |
| w28 | 8 | 0.057147 | -1.36 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TAOUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 27 | 0.026451 | 5.788 |
| w18 | 6 | -0.099971 | -4.119 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 4 | 0.007788 | -0.279 |
| w22 | 12 | -0.078761 | 0.658 |
| w23 | 0 | None | 0.0 |
| w24 | 20 | -0.036545 | 1.012 |
| w25 | 42 | 0.149478 | 70.216 |
| w26 | 11 | -0.063546 | -3.03 |
| w27 | 16 | 0.224634 | 48.309 |
| w28 | 14 | 0.100968 | 7.02 |
| w29 | 1 | -0.088595 | -1.551 |
| w30 | 15 | 0.052988 | 2.379 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- PEPEUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 14 | -0.09719 | -1.459 |
| w28 | 8 | -0.006718 | -4.096 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

