# Backtest of 042-01_falling-agitated-low-close-rebound_1d

- Plan: `../../../../../03_test_plan/night7_chopreversal_run/plans/042-01_falling-agitated-low-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 7 | 0.059541 | 3.313 |
| w2 | 13 | -0.02462 | 0.053 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 45 | 0.085213 | 6.417 |
| w8 | 0 | None | 0.0 |
| w9 | 37 | 0.156366 | 6.099 |
| w10 | 14 | -0.043513 | -1.411 |
| w11 | 5 | -0.066393 | -3.204 |
| w12 | 20 | -0.099274 | -13.031 |
| w13 | 42 | 0.195317 | 31.119 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 64 | -0.085205 | -19.163 |
| w18 | 3 | 0.074129 | 3.01 |
| w19 | 9 | -0.039941 | -5.774 |
| w20 | 58 | 0.010572 | -16.478 |
| w21 | 39 | 0.1928 | 21.812 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | 0.083747 | 8.436 |
| w25 | 0 | None | 0.0 |
| w26 | 19 | 0.160618 | 13.814 |
| w27 | 0 | None | 0.0 |
| w28 | 42 | 0.18998 | 28.06 |
| w29 | 0 | None | 0.0 |
| w30 | 29 | 0.021667 | -5.725 |
| w31 | 43 | -0.032924 | -18.562 |
| w32 | 21 | -0.017516 | -3.787 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 18 | 0.065489 | 4.616 |
| w8 | 0 | None | 0.0 |
| w9 | 43 | 0.101759 | -0.335 |
| w10 | 16 | -0.039488 | 0.649 |
| w11 | 19 | 0.103434 | 11.352 |
| w12 | 0 | None | 0.0 |
| w13 | 33 | 0.229835 | 34.167 |
| w14 | 0 | None | 0.0 |
| w15 | 9 | 0.002029 | 2.382 |
| w16 | 0 | None | 0.0 |
| w17 | 36 | 0.056174 | 4.434 |
| w18 | 5 | 0.048203 | 2.656 |
| w19 | 0 | None | 0.0 |
| w20 | 60 | 0.053667 | -5.311 |
| w21 | 1 | 0.393083 | 14.003 |
| w22 | 2 | 0.064559 | 3.062 |
| w23 | 21 | -0.000701 | -4.793 |
| w24 | 5 | 0.206667 | 7.883 |
| w25 | 1 | -0.039182 | -1.119 |
| w26 | 52 | 0.134688 | 7.313 |
| w27 | 1 | 0.047127 | 2.285 |
| w28 | 39 | 0.097928 | 10.246 |
| w29 | 4 | 0.050594 | 4.175 |
| w30 | 43 | -0.070077 | -15.748 |
| w31 | 23 | 0.08786 | 3.492 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 790 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 11 | 0.116842 | 7.38 |
| w13 | 43 | 0.215452 | 41.549 |
| w14 | 0 | None | 0.0 |
| w15 | 4 | 0.004286 | -1.403 |
| w16 | 19 | 0.097516 | 20.708 |
| w17 | 27 | -0.008107 | -1.364 |
| w18 | 0 | None | 0.0 |
| w19 | 4 | 0.025313 | 0.675 |
| w21 | 0 | -0.004696 | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | 0.069463 | 3.257 |
| w25 | 17 | -0.036251 | -10.031 |
| w26 | 12 | 0.04436 | 8.552 |
| w27 | 7 | -0.042487 | 0.349 |
| w28 | 36 | 0.03674 | 4.301 |
| w29 | 0 | None | 0.0 |
| w30 | 23 | 0.056978 | -0.25 |
| w31 | 23 | 0.120321 | 10.279 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 34 | 0.137184 | 20.926 |
| w14 | 0 | None | 0.0 |
| w15 | 7 | 0.046789 | 4.347 |
| w16 | 0 | None | 0.0 |
| w17 | 20 | -0.021583 | -2.934 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 63 | 0.067854 | -11.128 |
| w21 | 18 | 0.288487 | 24.029 |
| w22 | 0 | None | 0.0 |
| w23 | 6 | 0.108866 | 8.694 |
| w24 | 20 | 0.043662 | 4.5 |
| w25 | 0 | None | 0.0 |
| w26 | 45 | 0.08286 | -0.17 |
| w27 | 2 | 0.072822 | 3.112 |
| w28 | 26 | -0.128692 | -18.743 |
| w29 | 1 | 0.142667 | 2.957 |
| w30 | 13 | 0.110293 | 7.132 |
| w31 | 18 | 0.122184 | 8.852 |
| w32 | 22 | -0.013783 | -14.134 |

- ETHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 64 | 0.209357 | 14.82 |
| w10 | 20 | -0.026651 | -0.348 |
| w11 | 14 | 0.034444 | 3.693 |
| w12 | 17 | 0.063084 | 3.369 |
| w13 | 40 | 0.196175 | 33.764 |
| w14 | 2 | 0.065973 | 1.682 |
| w15 | 3 | 0.020354 | 1.395 |
| w16 | 0 | None | 0.0 |
| w17 | 24 | -0.024864 | -1.472 |
| w18 | 0 | None | 0.0 |
| w19 | 19 | -0.130961 | -16.028 |
| w20 | 67 | -0.020789 | -22.307 |
| w21 | 17 | 0.192149 | 17.863 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | None | -0.047 |
| w26 | 51 | 0.097053 | 2.386 |
| w27 | 20 | 0.022432 | 4.707 |
| w28 | 64 | 0.124335 | -2.921 |
| w29 | 5 | 0.18856 | 13.294 |
| w30 | 22 | 0.137115 | 6.482 |
| w31 | 36 | -0.016 | -10.4 |
| w32 | 17 | -0.013521 | -1.012 |

- ADAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 2 | -0.065391 | -0.736 |
| w19 | 14 | -0.183953 | -19.567 |
| w20 | 47 | -0.093679 | -21.622 |
| w21 | 26 | 0.108753 | 4.251 |
| w22 | 0 | None | 0.0 |
| w23 | 32 | 0.019766 | -5.339 |
| w24 | 0 | None | 0.0 |
| w25 | 15 | -0.071689 | -10.338 |
| w26 | 41 | 0.037273 | -3.562 |
| w27 | 1 | 0.004258 | 0.744 |
| w28 | 61 | 0.02516 | 1.401 |
| w29 | 4 | -0.050916 | -2.165 |
| w30 | 37 | -0.046625 | -20.283 |
| w31 | 32 | -0.001995 | -6.673 |
| w32 | 21 | 0.04189 | 3.52 |

- ATOMUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 3 | -0.046836 | -3.146 |
| w19 | 1 | -0.129496 | -2.3 |
| w20 | 33 | -0.072157 | -12.117 |
| w21 | 26 | 0.059973 | 3.798 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 16 | 0.060298 | 2.176 |
| w26 | 64 | 0.004444 | -32.022 |
| w27 | 23 | -0.035148 | -3.139 |
| w28 | 66 | 0.001934 | -13.211 |
| w29 | 1 | -0.111249 | -4.179 |
| w30 | 42 | 0.017173 | -14.614 |
| w31 | 9 | -0.024515 | -2.466 |
| w32 | 13 | -0.075283 | -7.489 |

- ALGOUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 39 | -0.11688 | -22.048 |
| w21 | 27 | 0.102598 | 6.624 |
| w22 | 20 | 0.014037 | -0.486 |
| w23 | 20 | -0.039686 | -15.668 |
| w24 | 0 | None | 0.0 |
| w25 | 5 | 0.07741 | 1.927 |
| w26 | 39 | 0.008504 | -10.761 |
| w27 | 0 | None | 0.0 |
| w28 | 64 | -0.067752 | -19.179 |
| w29 | 5 | -0.048369 | -3.201 |
| w30 | 2 | 0.004974 | -0.415 |
| w31 | 26 | 0.015063 | -0.003 |
| w32 | 3 | -0.015348 | -1.28 |

- TRXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 20 | 0.113271 | 6.704 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 12 | 0.076815 | 6.288 |
| w26 | 7 | -0.032996 | -1.006 |
| w27 | 0 | None | 0.0 |
| w28 | 22 | 0.132556 | 15.543 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | 0.163958 | 7.777 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 14 | 0.050978 | 2.051 |
| w26 | 70 | -0.001234 | -25.604 |
| w27 | 3 | 0.034795 | 3.353 |
| w28 | 54 | -0.071968 | -22.529 |
| w29 | 0 | None | 0.0 |
| w30 | 48 | -0.110938 | -29.262 |
| w31 | 52 | 0.085925 | -0.856 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 56 | -0.006659 | -12.051 |
| w27 | 3 | 0.06198 | 4.093 |
| w28 | 69 | 0.05957 | -10.095 |
| w29 | 1 | -0.040983 | -0.275 |
| w30 | 25 | 0.003597 | -4.797 |
| w31 | 24 | 0.00175 | -4.619 |
| w32 | 11 | 0.180717 | 12.941 |

- NEARUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 3 | 0.07298 | 4.03 |
| w28 | 67 | 0.129105 | 0.433 |
| w29 | 0 | None | 0.0 |
| w30 | 34 | 0.072848 | 8.29 |
| w31 | 38 | 0.046893 | 2.097 |
| w32 | 0 | None | 0.0 |

- SUIUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 41 | 0.016554 | -10.787 |
| w31 | 25 | 0.117727 | 6.927 |
| w32 | 5 | -0.075623 | -3.972 |

- ZECUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 16 | 0.059475 | 2.943 |
| w11 | 14 | -0.090595 | -11.58 |
| w12 | 42 | 0.010354 | -9.952 |
| w13 | 45 | 0.140115 | 38.157 |
| w14 | 4 | -0.074685 | -2.147 |
| w15 | 16 | 0.218377 | 22.009 |
| w16 | 0 | None | 0.0 |
| w17 | 34 | 0.008023 | -1.635 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | 0.021729 | 0.965 |
| w20 | 51 | -0.044986 | -16.694 |
| w21 | 21 | 0.171216 | 14.19 |
| w22 | 13 | 0.011659 | 0.824 |
| w23 | 22 | 0.135859 | 14.103 |
| w24 | 0 | None | 0.0 |
| w25 | 50 | 0.059649 | -0.348 |
| w26 | 18 | -0.004027 | 2.994 |
| w27 | 10 | -0.006504 | 2.119 |
| w28 | 54 | 0.026593 | -3.026 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 72 | -0.134496 | -22.688 |
| w32 | 1 | -0.014366 | -0.107 |

- XMRUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 8 | 0.066378 | 5.902 |
| w12 | 2 | -0.002993 | -1.047 |
| w13 | 39 | 0.229186 | 35.209 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 34 | 0.137256 | 19.936 |
| w18 | 0 | None | 0.0 |
| w19 | 26 | -0.087782 | -15.282 |
| w20 | 47 | 0.023784 | -1.878 |
| w21 | 3 | 0.174259 | 7.357 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 9 | -0.012609 | 0.048 |
| w25 | 42 | 0.215278 | 30.07 |
| w26 | 5 | 0.274117 | 16.235 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 13 | 0.077795 | 6.806 |
| w30 | 10 | 0.097679 | 11.948 |
| w31 | 27 | 0.078816 | 6.261 |
| w32 | 17 | 0.036263 | 5.066 |

- CRVUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 2 | 0.035877 | 0.088 |
| w24 | 0 | None | 0.0 |
| w25 | 25 | 0.077478 | 4.034 |
| w26 | 57 | 0.189937 | 15.418 |
| w27 | 0 | None | 0.0 |
| w28 | 57 | 0.025321 | 0.256 |
| w29 | 0 | None | 0.0 |
| w30 | 23 | 0.041079 | -2.679 |
| w31 | 21 | -0.009813 | -6.555 |
| w32 | 12 | 0.095607 | 8.943 |

- AAVEUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 2 | 0.152079 | 7.426 |
| w24 | 0 | None | 0.0 |
| w25 | 10 | 0.026694 | 0.263 |
| w26 | 17 | -0.021861 | 1.878 |
| w27 | 0 | None | 0.0 |
| w28 | 59 | 0.100483 | -0.794 |
| w29 | 4 | 0.025469 | 1.766 |
| w30 | 45 | 0.005405 | -13.18 |
| w31 | 40 | 0.093171 | 3.094 |
| w32 | 11 | 0.195627 | 21.645 |

- INJUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 18 | 0.015051 | -1.643 |
| w26 | 42 | 0.068517 | 3.251 |
| w27 | 5 | 0.104062 | 5.438 |
| w28 | 57 | -0.023821 | -18.977 |
| w29 | 0 | None | 0.0 |
| w30 | 47 | -0.018398 | -20.311 |
| w31 | 14 | -0.124711 | -12.874 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 6 | -0.018467 | -0.476 |
| w28 | 32 | -0.003681 | -6.817 |
| w29 | 0 | None | 0.0 |
| w30 | 25 | 0.091631 | 3.065 |
| w31 | 24 | -0.069691 | -13.393 |
| w32 | 0 | None | 0.0 |

- ONDOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 790 days asked).
- FILUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 4 | -0.005836 | 0.295 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 9 | -0.039674 | -3.969 |
| w26 | 59 | 0.031009 | -11.754 |
| w27 | 2 | 0.051291 | 1.881 |
| w28 | 50 | -0.028582 | -15.304 |
| w29 | 0 | None | 0.0 |
| w30 | 41 | 0.00235 | -2.808 |
| w31 | 51 | 0.068319 | -2.022 |
| w32 | 24 | 0.07506 | 3.613 |

- GRTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | 0.01057 | 0.189 |
| w26 | 60 | 0.025085 | -16.24 |
| w27 | 3 | 0.079145 | 4.955 |
| w28 | 49 | -0.088134 | -25.91 |
| w29 | 0 | None | 0.0 |
| w30 | 38 | -0.117178 | -29.342 |
| w31 | 24 | 0.10731 | 4.369 |
| w32 | 1 | 0.244136 | 5.402 |

- TAOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 790 days asked).
- DOGEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 50 | 0.143768 | 6.776 |
| w21 | 1 | -0.006136 | -0.023 |
| w22 | 2 | 0.0754 | 3.034 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 72 | 0.022933 | -10.862 |
| w27 | 3 | 0.054494 | 4.847 |
| w28 | 74 | 0.024377 | -14.322 |
| w29 | 1 | 0.004611 | 0.078 |
| w30 | 23 | 0.079335 | 2.583 |
| w31 | 23 | -0.034395 | -4.774 |
| w32 | 0 | None | 0.0 |

- PEPEUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 26 | 0.072457 | -0.419 |
| w31 | 16 | 0.064807 | 3.065 |
| w32 | 0 | None | 0.0 |

