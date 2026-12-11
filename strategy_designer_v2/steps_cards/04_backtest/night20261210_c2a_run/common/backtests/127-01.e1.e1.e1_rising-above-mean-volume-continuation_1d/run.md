# Backtest of 127-01.e1.e1.e1_rising-above-mean-volume-continuation_1d

- Plan: `../../../../../03_test_plan/night20261210_c2a_run/plans/127-01.e1.e1.e1_rising-above-mean-volume-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 43 | -0.015612 | -5.702 |
| w2 | 45 | 0.033843 | 37.771 |
| w3 | 75 | 0.09803 | 84.043 |
| w4 | 55 | -0.184129 | -14.604 |
| w5 | 60 | 0.042803 | 83.247 |
| w6 | 59 | 0.054946 | 61.531 |
| w7 | 8 | -0.202764 | -8.61 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 5 | -0.107051 | -4.129 |
| w11 | 51 | 0.115039 | 60.75 |
| w12 | 10 | 0.01175 | -0.243 |
| w13 | 3 | -0.122396 | -6.55 |
| w14 | 43 | -0.053457 | 9.895 |
| w15 | 67 | 0.083834 | 102.592 |
| w16 | 57 | -0.053538 | 15.819 |
| w17 | 7 | -0.12207 | -7.976 |
| w18 | 18 | -0.125012 | -12.649 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 40 | -0.109335 | -5.431 |
| w23 | 35 | -0.018306 | -15.407 |
| w24 | 37 | 0.012644 | 22.255 |
| w25 | 51 | -0.084286 | 11.453 |
| w26 | 24 | -0.045324 | -1.891 |
| w27 | 32 | 0.138645 | 52.112 |
| w28 | 21 | -0.106779 | -7.955 |
| w29 | 51 | -0.042309 | -6.073 |
| w30 | 21 | 0.013514 | 1.718 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.018986 | 0.0 |
| w2 | 25 | -0.011515 | -0.881 |
| w3 | 0 | None | 0.0 |
| w4 | 7 | 0.011532 | 3.984 |
| w5 | 56 | 0.078551 | 41.032 |
| w6 | 52 | 0.177051 | 87.702 |
| w7 | 15 | -0.005983 | -2.443 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 22 | -0.006624 | 5.271 |
| w11 | 35 | 0.07675 | 7.071 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | -0.086708 | -5.78 |
| w14 | 6 | -0.056898 | -2.915 |
| w15 | 30 | 0.080783 | 18.653 |
| w16 | 47 | -0.05323 | 6.412 |
| w17 | 13 | 0.095171 | 10.702 |
| w18 | 1 | -0.084871 | -4.278 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 5 | -0.109226 | -8.111 |
| w22 | 45 | 0.03684 | 7.047 |
| w23 | 2 | -0.110718 | -3.56 |
| w24 | 0 | None | 0.0 |
| w25 | 14 | -0.13032 | -10.023 |
| w26 | 14 | -0.064927 | -9.455 |
| w27 | 11 | 0.05276 | 8.716 |
| w28 | 27 | -0.072306 | -12.968 |
| w29 | 8 | -0.061071 | -4.81 |
| w30 | 11 | -0.13958 | -22.614 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 220 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 10 | -0.101481 | -3.992 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 11 | -0.165061 | -9.107 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 5 | -0.067105 | -1.002 |
| w15 | 38 | 0.224522 | 139.388 |
| w16 | 37 | -0.015099 | 29.163 |
| w17 | 9 | -0.260832 | -4.447 |
| w18 | 5 | -0.208187 | -8.797 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | -0.229776 | 0.0 |
| w22 | 5 | -0.094605 | -3.271 |
| w23 | 36 | -0.0622 | -12.726 |
| w24 | 17 | -0.252735 | -17.813 |
| w25 | 6 | -0.280602 | -6.983 |
| w26 | 1 | -0.094747 | -0.605 |
| w27 | 16 | -0.041913 | -1.071 |
| w28 | 30 | -0.114758 | -13.362 |
| w29 | 20 | -0.05799 | -6.442 |
| w30 | 12 | 0.002643 | -4.735 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 33 | -0.013604 | -1.917 |
| w12 | 0 | None | 0.0 |
| w13 | 7 | -0.00776 | 0.446 |
| w14 | 3 | -0.1284 | -5.929 |
| w15 | 14 | -0.005252 | -10.269 |
| w16 | 49 | -0.057594 | 29.129 |
| w17 | 10 | 0.085811 | 9.791 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 26 | -0.130537 | -13.859 |
| w23 | 7 | -0.126105 | -10.259 |
| w24 | 53 | -0.083886 | -6.609 |
| w25 | 36 | 0.090223 | 47.023 |
| w26 | 11 | -0.00209 | -1.239 |
| w27 | 8 | 0.070257 | 6.629 |
| w28 | 6 | -0.159645 | -12.096 |
| w29 | 30 | -0.120281 | -1.75 |
| w30 | 39 | -0.069318 | -9.69 |
| w31 | 12 | 0.010643 | -2.467 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 42 | -0.083781 | -4.219 |
| w3 | 22 | 0.132544 | 5.458 |
| w4 | 30 | 0.243823 | 159.528 |
| w5 | 52 | 0.099958 | 82.738 |
| w6 | 51 | 0.049484 | 59.587 |
| w7 | 13 | -0.069986 | -1.665 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | -0.045083 | -1.811 |
| w11 | 30 | 0.131698 | 38.776 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | -0.116089 | -11.312 |
| w14 | 51 | 0.07114 | 60.267 |
| w15 | 54 | 0.020343 | 29.026 |
| w16 | 55 | 0.048212 | 79.857 |
| w17 | 23 | -0.003675 | 2.563 |
| w18 | 46 | -0.052913 | -12.806 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 42 | -0.025027 | 12.151 |
| w23 | 30 | -0.138887 | -16.881 |
| w24 | 26 | -0.15754 | 2.953 |
| w25 | 39 | 0.062475 | 28.68 |
| w26 | 12 | 0.071494 | 16.386 |
| w27 | 13 | -0.06229 | 0.893 |
| w28 | 7 | -0.176864 | -17.088 |
| w29 | 20 | -0.054366 | 7.574 |
| w30 | 16 | -0.117264 | -11.313 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 5 | -0.150734 | -13.003 |
| w14 | 51 | 0.185978 | 62.867 |
| w15 | 27 | -0.069002 | -3.465 |
| w16 | 65 | 0.085561 | 72.608 |
| w17 | 32 | 0.047181 | 33.795 |
| w18 | 13 | -0.034112 | -10.123 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | -0.161146 | -6.196 |
| w23 | 6 | -0.072273 | -16.321 |
| w24 | 25 | 0.124656 | 38.232 |
| w25 | 33 | 0.111651 | 9.471 |
| w26 | 0 | None | 0.0 |
| w27 | 9 | -0.001475 | 2.048 |
| w28 | 11 | -0.088193 | -5.802 |
| w29 | 0 | None | 0.0 |
| w30 | 11 | -0.075624 | -20.97 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 23 | 0.002956 | -13.12 |
| w14 | 19 | 0.046722 | 19.578 |
| w15 | 39 | -0.049314 | -8.554 |
| w16 | 54 | -0.002886 | 31.537 |
| w17 | 10 | -0.006168 | -5.267 |
| w18 | 25 | -0.039807 | -1.794 |
| w19 | 7 | -0.034685 | -1.542 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 13 | -0.112056 | -5.793 |
| w23 | 0 | None | 0.0 |
| w24 | 11 | 0.021298 | 5.488 |
| w25 | 26 | 0.086937 | 13.536 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.156781 | -3.682 |
| w28 | 6 | -0.197109 | -11.641 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 43 | 0.005529 | 21.904 |
| w17 | 9 | -0.045498 | -3.771 |
| w18 | 21 | -0.128822 | -13.128 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 25 | 0.166041 | 30.098 |
| w25 | 29 | 0.153407 | 32.891 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.004266 | 0.51 |
| w28 | 19 | 0.002418 | -6.428 |
| w29 | 2 | -0.112349 | -5.195 |
| w30 | 7 | -0.084499 | -5.987 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 55 | 0.003879 | 72.095 |
| w17 | 7 | -0.120529 | -4.012 |
| w18 | 34 | -0.096522 | -8.088 |
| w19 | 0 | None | 0.0 |
| w20 | 2 | -0.045753 | -16.162 |
| w21 | 0 | None | 0.0 |
| w22 | 24 | -0.0486 | -0.107 |
| w23 | 65 | -0.006128 | -2.37 |
| w24 | 72 | 0.07763 | 49.895 |
| w25 | 48 | 0.021202 | 6.481 |
| w26 | 26 | -0.136431 | -20.102 |
| w27 | 52 | 0.102681 | 125.806 |
| w28 | 52 | -0.222111 | -16.032 |
| w29 | 67 | -0.075917 | 21.007 |
| w30 | 16 | -0.065147 | -17.503 |
| w31 | 16 | 0.000738 | 3.682 |
| w32 | 61 | 0.100849 | 7.832 |

- DOTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 13 | -0.113082 | -11.007 |
| w18 | 17 | -0.002408 | 1.137 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 3 | -0.104342 | -7.057 |
| w23 | 0 | None | 0.0 |
| w24 | 22 | 0.100449 | 22.741 |
| w25 | 28 | 0.095895 | 10.512 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.03927 | -1.875 |
| w28 | 5 | -0.072229 | -4.88 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 13 | -0.069468 | -6.174 |
| w23 | 0 | None | 0.0 |
| w24 | 16 | 0.166825 | 25.726 |
| w25 | 40 | 0.134211 | 18.364 |
| w26 | 0 | None | 0.0 |
| w27 | 12 | -0.027904 | 0.704 |
| w28 | 7 | -0.121147 | -7.757 |
| w29 | 1 | -0.038253 | -0.558 |
| w30 | 16 | 0.050484 | 6.836 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 22 | 0.224038 | 30.636 |
| w25 | 52 | 0.017074 | 31.292 |
| w26 | 16 | 0.011197 | 0.093 |
| w27 | 5 | 0.005173 | 1.349 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | -0.003651 | -1.144 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | -0.097113 | -2.926 |

- SUIUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 48 | 0.04508 | 13.236 |
| w26 | 0 | None | 0.0 |
| w27 | 41 | -0.079101 | 30.323 |
| w28 | 17 | -0.092095 | -8.389 |
| w29 | 12 | -0.168626 | -13.555 |
| w30 | 13 | 0.008139 | -4.995 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 27 | -0.003515 | 11.508 |
| w7 | 8 | -0.07604 | -7.516 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 17 | 0.008449 | 2.929 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | -0.047265 | -1.6 |
| w14 | 48 | -0.027246 | 8.492 |
| w15 | 7 | -0.154628 | -20.229 |
| w16 | 53 | -0.083237 | 11.656 |
| w17 | 10 | 0.127583 | 10.992 |
| w18 | 10 | 0.119588 | 16.749 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.048542 | -7.479 |
| w25 | 2 | -0.033816 | -2.605 |
| w26 | 16 | 0.054304 | 11.777 |
| w27 | 41 | -0.022068 | 17.779 |
| w28 | 4 | -0.160019 | -4.265 |
| w29 | 1 | -0.075551 | -2.777 |
| w30 | 51 | 0.256288 | 159.965 |
| w31 | 7 | -0.083555 | -8.915 |
| w32 | 21 | -0.012967 | 9.004 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 39 | 0.071657 | 53.189 |
| w7 | 28 | -0.145256 | -16.118 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 29 | -0.046086 | -6.995 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | -0.027066 | -6.874 |
| w14 | 52 | -0.097757 | 11.236 |
| w15 | 71 | -0.089206 | 1.912 |
| w16 | 52 | -0.014382 | 37.706 |
| w17 | 10 | -0.051262 | -5.107 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 23 | 0.04877 | -3.111 |
| w23 | 3 | -0.055125 | -2.535 |
| w24 | 31 | -0.0914 | -10.193 |
| w25 | 0 | None | 0.0 |
| w26 | 23 | -0.07132 | -7.9 |
| w27 | 12 | -0.071826 | -5.915 |
| w28 | 54 | -0.037696 | 13.143 |
| w29 | 31 | -0.011345 | 5.064 |
| w30 | 37 | -0.144367 | -6.319 |
| w31 | 5 | 0.012063 | 8.097 |
| w32 | 5 | 0.127992 | 21.264 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 14 | -0.139069 | -15.136 |
| w18 | 34 | 0.043536 | 22.71 |
| w19 | 5 | -0.115353 | -8.54 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 19 | -0.186913 | -19.39 |
| w23 | 1 | -0.121891 | -5.792 |
| w24 | 0 | None | 0.0 |
| w25 | 10 | 0.130321 | 6.648 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.014799 | -2.617 |
| w28 | 8 | -0.109667 | -5.354 |
| w29 | 17 | -0.022701 | -6.551 |
| w30 | 6 | -0.016288 | -3.044 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.166038 | 1.183 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 13 | -0.183539 | -16.665 |
| w23 | 0 | None | 0.0 |
| w24 | 26 | -0.110669 | -6.539 |
| w25 | 31 | 0.103657 | 17.64 |
| w26 | 0 | None | 0.0 |
| w27 | 60 | -0.157701 | 11.5 |
| w28 | 12 | -0.123131 | -12.974 |
| w29 | 37 | -0.102639 | -5.773 |
| w30 | 7 | -0.09583 | -10.991 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 41 | -0.117615 | 12.679 |
| w23 | 39 | 0.046979 | -3.182 |
| w24 | 45 | 0.210016 | 181.373 |
| w25 | 39 | -0.044575 | -6.653 |
| w26 | 0 | None | 0.0 |
| w27 | 10 | -0.006025 | 1.583 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.12972 | -5.935 |
| w30 | 10 | 0.042279 | -1.441 |
| w31 | 0 | None | 0.0 |
| w32 | 19 | -0.133566 | -10.239 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 27 | -0.24148 | -16.954 |
| w23 | 6 | -0.050977 | -7.203 |
| w24 | 10 | -0.059395 | -0.46 |
| w25 | 35 | -0.020282 | -22.451 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.137828 | -2.403 |
| w28 | 22 | -0.062444 | -8.607 |
| w29 | 0 | None | 0.0 |
| w30 | 10 | -0.130037 | -13.798 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ONDOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 13 | -0.053638 | -5.928 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | 0.011981 | 3.467 |

- FILUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 9 | -0.032716 | -2.592 |
| w23 | 0 | None | 0.0 |
| w24 | 18 | -0.001163 | 7.609 |
| w25 | 27 | 0.149882 | 24.46 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.002181 | -0.003 |
| w28 | 8 | -0.134626 | -5.999 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 3 | -0.033593 | -10.279 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 17 | -0.115433 | -8.401 |
| w23 | 8 | -0.015886 | -5.315 |
| w24 | 17 | -0.066201 | 4.884 |
| w25 | 35 | 0.157618 | 35.509 |
| w26 | 19 | -5.8e-05 | -3.064 |
| w27 | 1 | -0.119359 | -6.235 |
| w28 | 7 | -0.237453 | -10.714 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TAOUSD: 4 of 32 windows run. 28 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w29 | 1 | -0.056726 | -2.634 |
| w30 | 4 | -0.101238 | -4.595 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 9 | 0.152921 | 19.199 |
| w16 | 41 | 0.019116 | 238.617 |
| w17 | 20 | 0.020774 | 3.02 |
| w18 | 2 | -0.060697 | -3.743 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 3 | -0.049659 | -0.827 |
| w22 | 8 | -0.065394 | -3.846 |
| w23 | 0 | None | 0.0 |
| w24 | 15 | 0.092658 | 7.698 |
| w25 | 31 | 0.159822 | 72.96 |
| w26 | 12 | -0.023839 | -3.318 |
| w27 | 17 | 0.264082 | 57.785 |
| w28 | 9 | -0.031203 | -6.43 |
| w29 | 0 | None | 0.0 |
| w30 | 17 | -0.118782 | -22.902 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- PEPEUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 22 | 0.044961 | 10.941 |
| w26 | 33 | 0.080505 | 6.03 |
| w27 | 12 | -0.055398 | -0.29 |
| w28 | 5 | -0.138738 | -5.9 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

