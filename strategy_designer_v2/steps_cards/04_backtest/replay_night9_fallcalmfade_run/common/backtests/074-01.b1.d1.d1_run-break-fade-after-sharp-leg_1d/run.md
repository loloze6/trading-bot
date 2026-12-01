# Backtest of 074-01.b1.d1.d1_run-break-fade-after-sharp-leg_1d

- Plan: `../../../../../03_test_plan/replay_night9_fallcalmfade_run/plans/074-01.b1.d1.d1_run-break-fade-after-sharp-leg_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 1 | -0.030358 | -0.187 |
| w8 | 12 | 0.141895 | 13.653 |
| w9 | 11 | 0.133083 | 29.527 |
| w10 | 4 | 0.016391 | -1.469 |
| w11 | 0 | None | 0.0 |
| w12 | 3 | 0.041827 | 1.231 |
| w13 | 5 | 0.003237 | 0.515 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 6 | 0.100522 | 3.392 |
| w18 | 0 | None | 0.0 |
| w19 | 10 | -0.099305 | -6.699 |
| w20 | 8 | 0.110959 | 12.637 |
| w21 | 11 | -0.015544 | -1.706 |
| w22 | 1 | 0.006236 | -0.064 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | 0.034487 | 0.232 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.006787 | 0.029 |
| w31 | 11 | 0.015729 | 3.186 |
| w32 | 9 | 0.019627 | 0.632 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.006396 | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 4 | -0.064244 | -7.768 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 9 | 0.254718 | 29.0 |
| w9 | 11 | 0.218521 | 35.328 |
| w10 | 3 | 0.080378 | 1.198 |
| w11 | 0 | None | 0.0 |
| w12 | 10 | -0.019203 | -2.371 |
| w13 | 3 | -0.031871 | -0.983 |
| w14 | 4 | -0.025829 | -2.599 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 4 | -0.065867 | -2.889 |
| w18 | 2 | -0.029907 | -0.652 |
| w19 | 12 | 0.086942 | 7.538 |
| w20 | 8 | 0.001237 | 2.211 |
| w21 | 6 | 0.092702 | 3.08 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | -0.039783 | -3.261 |
| w25 | 1 | 0.01967 | 0.776 |
| w26 | 4 | 0.173512 | 11.414 |
| w27 | 3 | -0.0257 | -4.471 |
| w28 | 3 | 0.067366 | 3.588 |
| w29 | 1 | -0.053296 | -0.932 |
| w30 | 3 | 0.036291 | 1.191 |
| w31 | 11 | 0.020298 | 2.793 |
| w32 | 11 | 0.036359 | 2.218 |

- XRPUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8 (the coin's history is shorter than the plan's warm-up: 440 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w9 | 4 | -0.070872 | -6.193 |
| w10 | 8 | 0.065688 | 3.477 |
| w11 | 3 | 0.005767 | 0.083 |
| w12 | 10 | 0.051464 | 6.168 |
| w13 | 3 | -0.026607 | -0.627 |
| w14 | 8 | -0.002795 | -1.431 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 3 | 0.029046 | 0.482 |
| w18 | 0 | None | 0.0 |
| w19 | 7 | 0.048636 | 4.533 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | 0.037157 | 0.294 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | -0.013004 | -0.619 |
| w26 | 7 | 0.156332 | 14.693 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | -0.028083 | 0.0 |
| w30 | 8 | -0.085777 | -3.136 |
| w31 | 10 | 0.034216 | 3.697 |
| w32 | 10 | -0.000311 | -2.337 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 4 | -0.019422 | -0.716 |
| w11 | 0 | None | 0.0 |
| w12 | 9 | 0.118327 | 6.512 |
| w13 | 2 | -0.044332 | -1.247 |
| w14 | 4 | -0.023163 | -3.358 |
| w15 | 2 | 0.05625 | 1.208 |
| w16 | 0 | None | 0.0 |
| w17 | 4 | 0.048618 | 1.819 |
| w18 | 6 | -0.055174 | -3.524 |
| w19 | 13 | 0.057228 | 4.113 |
| w20 | 11 | 0.143835 | 16.105 |
| w21 | 11 | -0.021866 | -4.374 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | 0.061455 | 4.678 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | -0.024504 | -0.653 |
| w27 | 6 | -0.113206 | -9.812 |
| w28 | 1 | -0.035907 | -0.798 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | -0.069549 | -2.714 |
| w32 | 16 | 0.12088 | 14.638 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 9 | 0.25008 | 30.608 |
| w9 | 13 | 0.259848 | 46.887 |
| w10 | 7 | 0.079531 | 1.028 |
| w11 | 0 | None | 0.0 |
| w12 | 8 | 0.220514 | 14.603 |
| w13 | 0 | -0.010654 | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 5 | -0.076027 | -2.91 |
| w20 | 10 | 0.18341 | 24.694 |
| w21 | 10 | 0.140876 | 9.403 |
| w22 | 1 | -0.02418 | -0.169 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | 0.020553 | -1.088 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | -0.002217 | -0.03 |
| w27 | 4 | -0.061011 | -7.249 |
| w28 | 5 | 0.027606 | 1.593 |
| w29 | 2 | -0.034201 | -1.162 |
| w30 | 2 | -0.020352 | -0.246 |
| w31 | 12 | 0.033226 | 4.414 |
| w32 | 10 | 0.002644 | -1.339 |

- ADAUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 1 | 0.008593 | -0.007 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | 0.025151 | 0.639 |
| w19 | 15 | 0.034966 | 2.872 |
| w20 | 9 | 0.008615 | 2.642 |
| w21 | 15 | -0.032445 | -3.627 |
| w22 | 1 | -0.195074 | -3.863 |
| w23 | 4 | -0.011914 | -0.613 |
| w24 | 4 | 0.027961 | -2.721 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | 0.1553 | 15.351 |
| w27 | 6 | -0.037522 | -8.504 |
| w28 | 1 | -0.009256 | -0.063 |
| w29 | 4 | 0.015049 | -0.238 |
| w30 | 10 | -0.016732 | 0.326 |
| w31 | 11 | -0.032937 | -2.741 |
| w32 | 7 | -0.087048 | -7.887 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | -0.093295 | -1.44 |
| w18 | 0 | None | 0.0 |
| w19 | 3 | 0.03443 | 1.349 |
| w20 | 12 | 0.025381 | 1.668 |
| w21 | 3 | 0.000484 | -0.24 |
| w22 | 1 | -0.025166 | -0.326 |
| w23 | 11 | -0.151393 | -11.816 |
| w24 | 8 | -0.025412 | -10.261 |
| w25 | 0 | None | 0.0 |
| w26 | 13 | -0.001004 | 0.339 |
| w27 | 5 | -0.051117 | -4.852 |
| w28 | 6 | -0.019831 | -1.708 |
| w29 | 6 | -0.012268 | -2.699 |
| w30 | 11 | -0.130231 | -9.599 |
| w31 | 8 | -0.074083 | -6.642 |
| w32 | 7 | 0.094246 | 5.092 |

- ALGOUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 5 | 0.00599 | -1.341 |
| w18 | 0 | None | 0.0 |
| w19 | 9 | 0.077497 | 7.634 |
| w20 | 11 | -0.024472 | -0.215 |
| w21 | 8 | 0.116726 | 7.582 |
| w22 | 5 | -0.069171 | -6.572 |
| w23 | 11 | 0.010671 | 2.644 |
| w24 | 6 | -0.028615 | -10.052 |
| w25 | 0 | None | 0.0 |
| w26 | 11 | 0.115384 | 9.11 |
| w27 | 5 | -0.022372 | -6.951 |
| w28 | 2 | -0.018052 | -0.678 |
| w29 | 5 | 0.01468 | -0.597 |
| w30 | 8 | 0.081742 | 6.316 |
| w31 | 13 | -0.031299 | -5.468 |
| w32 | 6 | -0.095255 | -5.588 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 9 | 0.133397 | 10.123 |
| w20 | 0 | None | 0.0 |
| w21 | 10 | -0.011467 | -3.009 |
| w22 | 1 | -0.023595 | -0.4 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | -0.069842 | -4.227 |
| w31 | 1 | 0.075536 | 0.346 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 9 | 0.068705 | 4.076 |
| w20 | 9 | 0.007864 | 2.629 |
| w21 | 12 | 0.014531 | -3.132 |
| w22 | 0 | None | 0.0 |
| w23 | 8 | -0.083773 | -8.27 |
| w24 | 7 | 0.005375 | -8.386 |
| w25 | 0 | None | 0.0 |
| w26 | 7 | -0.124448 | -10.148 |
| w27 | 6 | -0.064823 | -11.221 |
| w28 | 5 | 0.109275 | 6.383 |
| w29 | 10 | -0.03523 | -4.884 |
| w30 | 8 | -0.025962 | -1.353 |
| w31 | 12 | 0.038134 | 2.913 |
| w32 | 12 | 0.096623 | 6.1 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 9 | 0.061541 | 5.344 |
| w24 | 4 | 0.022631 | -3.098 |
| w25 | 0 | None | 0.0 |
| w26 | 8 | 0.003307 | -1.257 |
| w27 | 6 | -0.005457 | -2.045 |
| w28 | 7 | 0.007054 | 0.553 |
| w29 | 6 | 0.043238 | 1.393 |
| w30 | 7 | -0.043299 | -2.192 |
| w31 | 10 | -0.030998 | -1.846 |
| w32 | 10 | 0.038644 | 3.015 |

- NEARUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 6 | 0.029439 | -3.29 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | 0.036826 | 0.246 |
| w27 | 7 | -0.089223 | -5.562 |
| w28 | 7 | -0.075346 | -5.703 |
| w29 | 6 | 0.059604 | 1.98 |
| w30 | 5 | 0.00943 | -0.347 |
| w31 | 9 | -0.013332 | -0.775 |
| w32 | 1 | 0.037951 | 1.299 |

- SUIUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 0 | 0.023676 | 0.0 |
| w28 | 4 | 0.055334 | 2.239 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | -0.02246 | -0.907 |
| w31 | 13 | -0.000868 | 0.665 |
| w32 | 10 | -0.0522 | -6.048 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 10 | 0.045876 | 3.504 |
| w9 | 13 | 0.120467 | 14.187 |
| w10 | 8 | -0.000681 | -0.126 |
| w11 | 1 | 0.095846 | -0.109 |
| w12 | 11 | 0.035596 | 4.068 |
| w13 | 0 | 0.002242 | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 3 | 0.029558 | 0.921 |
| w18 | 2 | -0.052201 | -1.113 |
| w19 | 4 | 0.022412 | 0.812 |
| w20 | 9 | 0.170817 | 12.117 |
| w21 | 12 | -0.01059 | -0.345 |
| w22 | 7 | 0.018848 | -0.446 |
| w23 | 9 | 0.021744 | 3.879 |
| w24 | 3 | -0.021929 | -1.622 |
| w25 | 2 | -0.036175 | -0.901 |
| w26 | 2 | 0.09095 | 1.446 |
| w27 | 0 | None | 0.0 |
| w28 | 4 | 0.03256 | 1.88 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | -0.108185 | -2.775 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 9 | 0.28069 | 19.553 |
| w9 | 10 | 0.050183 | 7.606 |
| w10 | 3 | 0.070543 | 0.954 |
| w11 | 0 | None | 0.0 |
| w12 | 8 | 0.08457 | 5.929 |
| w13 | 0 | -0.042552 | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | -0.012259 | -0.165 |
| w18 | 3 | -0.075431 | -3.792 |
| w19 | 7 | 0.10375 | 5.512 |
| w20 | 2 | -0.041011 | -2.539 |
| w21 | 6 | 0.082762 | 2.707 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | -0.047277 | -3.769 |
| w25 | 6 | -0.096392 | -8.151 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 1 | -0.06471 | -0.763 |
| w32 | 3 | -0.016109 | -0.928 |

- CRVUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 3 | -0.039264 | -1.345 |
| w20 | 12 | -0.170214 | -16.456 |
| w21 | 12 | 0.068769 | 5.854 |
| w22 | 0 | None | 0.0 |
| w23 | 8 | 0.10411 | 6.861 |
| w24 | 4 | -0.033517 | -4.713 |
| w25 | 1 | -0.062706 | -0.371 |
| w26 | 11 | 0.179318 | 22.193 |
| w27 | 5 | -0.03287 | -10.516 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | -0.120391 | -6.068 |
| w31 | 12 | -0.002551 | -0.017 |
| w32 | 9 | 0.0194 | -3.143 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 8 | 0.040785 | 2.425 |
| w21 | 7 | 0.041108 | 2.54 |
| w22 | 1 | -0.032077 | -1.322 |
| w23 | 5 | -0.037743 | -3.219 |
| w24 | 3 | 0.036198 | -0.241 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | -0.064589 | -4.198 |
| w27 | 0 | None | 0.0 |
| w28 | 2 | 0.121221 | 3.634 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | 0.058267 | 4.798 |
| w31 | 11 | -0.051021 | -3.605 |
| w32 | 9 | 0.058954 | 2.372 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | -0.012228 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 7 | 0.095187 | 6.255 |
| w27 | 5 | -0.058018 | -8.274 |
| w28 | 6 | -0.049763 | -3.233 |
| w29 | 4 | -0.018226 | -0.841 |
| w30 | 8 | 0.047306 | 3.622 |
| w31 | 11 | -0.040781 | -3.807 |
| w32 | 1 | -0.080579 | -1.642 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 6 | -0.063405 | -10.095 |
| w25 | 0 | None | 0.0 |
| w26 | 8 | 0.057527 | 4.443 |
| w27 | 7 | -0.165237 | -16.54 |
| w28 | 2 | 0.071452 | 3.609 |
| w29 | 6 | -0.151869 | -12.877 |
| w30 | 7 | 0.084763 | 5.386 |
| w31 | 9 | -0.015809 | -1.075 |
| w32 | 7 | 0.034859 | 0.574 |

- ONDOUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 9 | 0.021362 | 3.311 |
| w31 | 12 | -0.03436 | -1.937 |
| w32 | 0 | None | 0.0 |

- FILUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 12 | -0.007384 | -0.369 |
| w20 | 9 | 0.072747 | 6.659 |
| w21 | 9 | 0.01554 | 1.935 |
| w22 | 0 | None | 0.0 |
| w23 | 7 | -0.055174 | -4.144 |
| w24 | 5 | 0.007336 | -5.182 |
| w25 | 0 | None | 0.0 |
| w26 | 8 | 0.131667 | 11.318 |
| w27 | 7 | -0.084582 | -8.387 |
| w28 | 6 | 0.00627 | 0.459 |
| w29 | 9 | -0.021481 | -3.597 |
| w30 | 8 | -0.078658 | -13.994 |
| w31 | 11 | 0.037578 | 2.24 |
| w32 | 9 | -0.028376 | -4.059 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 10 | -0.132355 | -13.026 |
| w21 | 10 | 0.066422 | 5.73 |
| w22 | 2 | -0.089692 | -4.365 |
| w23 | 3 | -0.141137 | -6.886 |
| w24 | 7 | -0.015657 | -8.803 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | 0.159199 | 10.588 |
| w27 | 6 | -0.118055 | -10.024 |
| w28 | 5 | 0.019432 | 2.198 |
| w29 | 9 | -0.000458 | -1.729 |
| w30 | 12 | -0.056462 | -4.996 |
| w31 | 11 | 0.001346 | -0.179 |
| w32 | 14 | 0.106941 | 10.141 |

- TAOUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 6 | 0.047834 | 3.199 |
| w32 | 3 | -0.008815 | 0.252 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 3 | 0.003183 | 0.603 |
| w19 | 12 | 0.040673 | 2.629 |
| w20 | 12 | -0.024402 | -1.658 |
| w21 | 5 | -0.012614 | -1.474 |
| w22 | 1 | 0.052366 | 0.541 |
| w23 | 5 | 0.060011 | 3.772 |
| w24 | 7 | -0.017154 | -6.605 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | -0.02004 | -0.605 |
| w27 | 3 | -0.040408 | -4.189 |
| w28 | 4 | -0.033825 | -1.024 |
| w29 | 7 | -0.013836 | -1.422 |
| w30 | 8 | 0.028724 | 3.015 |
| w31 | 10 | -0.015394 | -0.93 |
| w32 | 9 | -0.170436 | -15.758 |

- PEPEUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 1 | -0.026119 | -0.238 |
| w28 | 5 | -0.068134 | -3.397 |
| w29 | 1 | -0.046106 | -1.626 |
| w30 | 11 | -0.049015 | -3.846 |
| w31 | 11 | 0.034984 | 0.709 |
| w32 | 11 | 0.063132 | 3.591 |

