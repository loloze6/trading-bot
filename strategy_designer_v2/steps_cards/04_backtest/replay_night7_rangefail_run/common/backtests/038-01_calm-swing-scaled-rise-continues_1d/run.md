# Backtest of 038-01_calm-swing-scaled-rise-continues_1d

- Plan: `../../../../../03_test_plan/replay_night7_rangefail_run/plans/038-01_calm-swing-scaled-rise-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 48 | 0.019961 | 76.626 |
| w4 | 5 | -0.084347 | -25.425 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 33 | 0.089768 | 10.074 |
| w9 | 30 | 0.019442 | -22.813 |
| w10 | 16 | 0.124368 | 36.379 |
| w11 | 9 | 0.146483 | 52.371 |
| w12 | 18 | -0.043298 | -11.835 |
| w13 | 26 | -0.015473 | -2.047 |
| w14 | 22 | 0.102284 | 20.038 |
| w15 | 49 | 0.037599 | 39.994 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 39 | 0.086077 | 4.381 |
| w19 | 30 | -0.038074 | -2.982 |
| w20 | 3 | -0.165992 | -12.263 |
| w21 | 26 | -0.045856 | -25.5 |
| w22 | 35 | 0.107077 | 76.681 |
| w23 | 32 | -0.082748 | -14.707 |
| w24 | 42 | 0.090697 | 63.634 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 20 | -0.161807 | -7.659 |
| w28 | 15 | -0.059811 | -16.561 |
| w29 | 25 | -0.001002 | 13.741 |
| w30 | 31 | 0.108992 | -3.367 |
| w31 | 3 | -0.039021 | -12.501 |
| w32 | 18 | 0.255787 | 40.965 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 1 | -0.134046 | -0.029 |
| w4 | 2 | -0.058193 | -2.663 |
| w5 | 0 | None | 0.0 |
| w6 | 3 | -0.01399 | 1.415 |
| w7 | 5 | -0.023239 | 0.583 |
| w8 | 36 | -0.007476 | -18.724 |
| w9 | 28 | 0.015788 | -15.19 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 24 | -0.063404 | -13.854 |
| w13 | 29 | 0.021434 | 14.124 |
| w14 | 21 | 0.09417 | 28.431 |
| w15 | 1 | -0.162922 | -16.151 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 30 | 0.067178 | 2.852 |
| w19 | 29 | 0.002554 | -3.47 |
| w20 | 2 | -0.14217 | -18.926 |
| w21 | 32 | -0.063733 | 2.855 |
| w22 | 27 | -0.038252 | -9.31 |
| w23 | 18 | 0.110723 | 18.611 |
| w24 | 27 | -0.089304 | 1.185 |
| w25 | 30 | 0.030387 | 3.274 |
| w26 | 9 | 0.016952 | -2.359 |
| w27 | 16 | 0.019626 | 7.623 |
| w28 | 0 | None | 0.0 |
| w29 | 24 | 0.036296 | 28.998 |
| w30 | 11 | -0.028946 | -6.47 |
| w31 | 32 | -0.136282 | -20.003 |
| w32 | 33 | 0.08372 | 8.786 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 15 | 0.000179 | 6.035 |
| w14 | 16 | 0.286823 | 78.063 |
| w15 | 13 | 0.175746 | 72.641 |
| w16 | 0 | None | 0.0 |
| w17 | 5 | 0.017268 | 1.89 |
| w18 | 40 | 0.004325 | -11.78 |
| w19 | 29 | -0.016602 | -4.134 |
| w21 | 0 | -0.009875 | 0.0 |
| w22 | 0 | -0.093451 | 0.0 |
| w23 | 0 | 0.038425 | 0.0 |
| w24 | 19 | 0.011505 | 13.203 |
| w25 | 21 | 0.040588 | -2.399 |
| w26 | 12 | 0.203431 | 16.386 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 16 | 0.227198 | 70.372 |
| w30 | 31 | 0.049713 | -8.349 |
| w31 | 0 | None | 0.0 |
| w32 | 22 | 0.18481 | 33.21 |

- BCHUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 18 | 0.06335 | 14.131 |
| w15 | 29 | 0.012703 | -28.275 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 35 | -0.05164 | -26.869 |
| w19 | 35 | 0.07153 | -18.856 |
| w20 | 1 | -0.113363 | -4.054 |
| w21 | 3 | -0.072855 | -3.165 |
| w22 | 42 | 0.034422 | 32.164 |
| w23 | 13 | 0.279571 | 78.46 |
| w24 | 13 | -0.01967 | 13.82 |
| w25 | 0 | -0.057994 | 0.0 |
| w26 | 7 | 0.001023 | -4.306 |
| w27 | 22 | 0.039351 | 19.945 |
| w28 | 0 | None | 0.0 |
| w29 | 31 | -0.150988 | -10.883 |
| w30 | 35 | -0.03216 | -2.07 |
| w31 | 0 | -0.034074 | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 36 | -0.007089 | -15.939 |
| w9 | 11 | -0.092378 | -6.332 |
| w10 | 6 | -0.097062 | -11.953 |
| w11 | 34 | 0.114527 | 34.212 |
| w12 | 34 | 0.005696 | -4.612 |
| w13 | 27 | 0.035085 | 42.553 |
| w14 | 15 | 0.194768 | 70.418 |
| w15 | 6 | -0.10732 | -23.014 |
| w16 | 2 | 0.316237 | 22.19 |
| w17 | 0 | None | 0.0 |
| w18 | 34 | -0.097619 | -6.19 |
| w19 | 33 | 0.03615 | -10.543 |
| w20 | 8 | -0.177285 | -20.951 |
| w21 | 1 | -0.238045 | -7.064 |
| w22 | 26 | -0.056482 | 4.921 |
| w23 | 31 | -0.088978 | -15.64 |
| w24 | 35 | 0.033255 | 34.464 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | 0.091557 | 1.741 |
| w31 | 5 | -0.020709 | -12.912 |
| w32 | 30 | 0.145069 | 39.437 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 26 | -0.114908 | -32.292 |
| w19 | 24 | 0.152639 | 16.637 |
| w20 | 1 | -0.177278 | -17.144 |
| w21 | 26 | -0.03164 | -9.736 |
| w22 | 46 | -0.011735 | 30.916 |
| w23 | 26 | -0.109839 | -9.17 |
| w24 | 34 | 0.272982 | 218.461 |
| w25 | 0 | None | 0.0 |
| w26 | 7 | -0.012973 | -6.085 |
| w27 | 12 | 0.239807 | 30.755 |
| w28 | 0 | None | 0.0 |
| w29 | 23 | 0.135007 | 48.282 |
| w30 | 24 | 0.003989 | -20.739 |
| w31 | 12 | -0.118213 | -13.618 |
| w32 | 26 | 0.238256 | 33.304 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 26 | -0.00108 | -10.76 |
| w20 | 20 | -0.031068 | -8.835 |
| w21 | 39 | -0.097537 | -25.545 |
| w22 | 35 | 0.039816 | 22.854 |
| w23 | 27 | -0.138505 | -22.147 |
| w24 | 39 | -0.038121 | 3.254 |
| w25 | 0 | None | 0.0 |
| w26 | 8 | -0.116049 | -22.278 |
| w27 | 14 | -0.006526 | -6.253 |
| w28 | 0 | None | 0.0 |
| w29 | 29 | -0.053015 | 1.415 |
| w30 | 8 | -0.009317 | -16.25 |
| w31 | 32 | 0.034691 | 1.556 |
| w32 | 38 | 0.013281 | -9.831 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 27 | 0.034682 | -7.214 |
| w22 | 14 | -0.141386 | -13.099 |
| w23 | 25 | -0.046956 | -28.052 |
| w24 | 46 | -0.061173 | 16.734 |
| w25 | 0 | None | 0.0 |
| w26 | 7 | 0.071884 | 4.439 |
| w27 | 31 | 0.035197 | 21.079 |
| w28 | 0 | None | 0.0 |
| w29 | 20 | 0.155907 | 39.588 |
| w30 | 33 | 0.011729 | -21.168 |
| w31 | 24 | 0.166786 | 16.18 |
| w32 | 20 | -0.037514 | -23.848 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 29 | -0.074249 | 16.029 |
| w23 | 27 | -0.083735 | -3.517 |
| w24 | 57 | -0.133512 | 15.757 |
| w25 | 10 | -0.016552 | -3.145 |
| w26 | 22 | 0.188229 | 18.825 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 42 | -0.051265 | 21.08 |
| w30 | 38 | -0.067103 | -22.272 |
| w31 | 51 | -0.089379 | 17.371 |
| w32 | 50 | 0.1016 | 11.549 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 27 | -0.096323 | -25.513 |
| w24 | 39 | 0.041935 | 34.888 |
| w25 | 0 | None | 0.0 |
| w26 | 9 | -0.05662 | -10.893 |
| w27 | 26 | 0.008238 | 35.075 |
| w28 | 0 | None | 0.0 |
| w29 | 26 | 0.006255 | 3.529 |
| w30 | 14 | 0.061558 | -4.522 |
| w31 | 0 | None | 0.0 |
| w32 | 23 | 0.075332 | -6.658 |

- AVAXUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 39 | -0.023879 | 9.052 |
| w28 | 0 | None | 0.0 |
| w29 | 23 | 0.009457 | 7.644 |
| w30 | 14 | 0.112985 | 10.385 |
| w31 | 27 | -0.159109 | -8.266 |
| w32 | 30 | 0.030301 | 6.243 |

- NEARUSD: 4 of 32 windows run. 28 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24, w25, w26, w27, w28 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w29 | 11 | -0.069574 | -6.807 |
| w30 | 16 | -0.000386 | -11.384 |
| w31 | 21 | 0.065041 | 7.302 |
| w32 | 12 | 0.117678 | 31.16 |

- SUIUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 10 | -0.092412 | -5.08 |
| w32 | 34 | 0.158357 | 28.344 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 19 | -0.037772 | -14.316 |
| w13 | 7 | 0.248959 | 62.598 |
| w14 | 23 | 0.090331 | 33.065 |
| w15 | 1 | -0.081926 | -4.903 |
| w16 | 5 | 0.119331 | 22.935 |
| w17 | 0 | None | 0.0 |
| w18 | 22 | 0.117848 | 12.369 |
| w19 | 27 | -0.029392 | -2.372 |
| w20 | 4 | -0.120771 | -10.036 |
| w21 | 33 | -0.09581 | -27.722 |
| w22 | 42 | -0.055933 | -1.228 |
| w23 | 23 | -0.096819 | -13.538 |
| w24 | 45 | -0.161751 | -0.35 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 15 | -0.059695 | 0.641 |
| w30 | 14 | 0.142096 | 105.424 |
| w31 | 0 | None | 0.0 |
| w32 | 10 | 0.13074 | 38.976 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 28 | -0.071405 | -17.995 |
| w13 | 19 | 0.059941 | 37.953 |
| w14 | 25 | -0.011669 | 29.161 |
| w15 | 12 | -0.149895 | -10.507 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 29 | -0.00644 | -8.68 |
| w19 | 22 | -0.076381 | -27.256 |
| w20 | 0 | None | 0.0 |
| w21 | 45 | -0.164017 | -35.121 |
| w22 | 40 | -0.075448 | 3.414 |
| w23 | 32 | 0.101244 | 0.278 |
| w24 | 58 | -0.164704 | 2.255 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 29 | 0.115314 | 21.361 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | 0.1777 | 34.507 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | -0.301727 | -10.342 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 30 | -0.07002 | -14.872 |
| w24 | 48 | -0.114507 | 3.923 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 15 | 0.078063 | 63.702 |
| w28 | 0 | None | 0.0 |
| w29 | 18 | 0.193307 | 37.799 |
| w30 | 23 | 0.010267 | -14.024 |
| w31 | 33 | -0.114346 | -23.342 |
| w32 | 36 | 0.120639 | 36.432 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 35 | -0.022839 | 25.37 |
| w25 | 8 | 0.029863 | 18.909 |
| w26 | 3 | -0.060257 | -10.861 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 24 | -0.075001 | 10.573 |
| w30 | 28 | -0.032336 | -24.201 |
| w31 | 14 | 0.03493 | -12.158 |
| w32 | 26 | 0.230757 | 48.648 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 23 | 0.005372 | -6.508 |
| w28 | 0 | None | 0.0 |
| w29 | 28 | -0.016534 | -3.605 |
| w30 | 10 | 0.053387 | -6.388 |
| w31 | 29 | -0.084312 | -5.476 |
| w32 | 19 | 0.033721 | 25.105 |

- LDOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26, w27 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 0 | None | 0.0 |
| w29 | 18 | 0.130006 | 44.072 |
| w30 | 12 | -0.069578 | -15.452 |
| w31 | 30 | -0.073014 | -9.346 |
| w32 | 28 | 0.18525 | 35.727 |

- ONDOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 950 days asked).
- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 42 | -0.146058 | 6.223 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | -0.048556 | -9.854 |
| w27 | 39 | -0.033211 | 4.481 |
| w28 | 0 | None | 0.0 |
| w29 | 25 | -0.096838 | -12.47 |
| w30 | 15 | 0.010781 | -6.143 |
| w31 | 3 | -0.070942 | -4.287 |
| w32 | 9 | -0.071045 | -15.024 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 32 | 0.07605 | 49.277 |
| w25 | 0 | None | 0.0 |
| w26 | 7 | 0.014419 | -2.389 |
| w27 | 41 | 0.093304 | 28.364 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | 0.03679 | 5.678 |
| w30 | 18 | -0.084896 | -19.346 |
| w31 | 18 | -0.125746 | -11.6 |
| w32 | 23 | 0.189394 | 14.054 |

- TAOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 950 days asked).
- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 6 | 0.42136 | 116.124 |
| w22 | 20 | -0.083072 | -0.737 |
| w23 | 37 | -0.081276 | -19.023 |
| w24 | 42 | -0.036129 | 32.43 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.131568 | 4.32 |
| w28 | 0 | None | 0.0 |
| w29 | 24 | 0.046867 | 24.99 |
| w30 | 21 | 0.131807 | 3.592 |
| w31 | 31 | -0.076826 | -6.21 |
| w32 | 33 | 0.113305 | 1.699 |

- PEPEUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 4 | 0.00036 | -0.212 |
| w32 | 37 | 0.14402 | 19.69 |

