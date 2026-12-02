# Backtest of 074-01.b1.b1.b1.b1.g1_falling-drop-bounce-fade_1d

- Plan: `../../../../../03_test_plan/replay_night9_chopdeep_run/plans/074-01.b1.b1.b1.b1.g1_falling-drop-bounce-fade_1d.md`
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
| w7 | 0 | None | 0.0 |
| w8 | 4 | 0.148238 | 11.344 |
| w9 | 6 | 0.239278 | 46.85 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 3 | -0.059666 | -3.204 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 4 | 0.060996 | 3.584 |
| w18 | 0 | None | 0.0 |
| w19 | 3 | 0.06709 | 4.855 |
| w20 | 6 | 0.099638 | 12.642 |
| w21 | 3 | 0.037575 | 2.163 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | -0.019554 | -0.367 |
| w31 | 7 | 0.034198 | 2.845 |
| w32 | 2 | 0.017477 | 0.648 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 2 | -0.020805 | -3.176 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 2 | 0.1655 | 10.998 |
| w9 | 5 | 0.123099 | 17.212 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 4 | 0.034979 | 2.637 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | -0.030672 | -1.431 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | 0.086612 | 3.885 |
| w20 | 5 | 0.117512 | 15.77 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.133606 | -6.363 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | 0.023318 | 2.464 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | 0.050946 | 3.14 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.071735 | -3.463 |
| w31 | 6 | 0.006037 | 1.643 |
| w32 | 2 | -0.036048 | -2.497 |

- XRPUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8 (the coin's history is shorter than the plan's warm-up: 440 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w9 | 0 | None | 0.0 |
| w10 | 2 | 0.09393 | 4.447 |
| w11 | 3 | 0.002426 | -0.247 |
| w12 | 4 | 0.052301 | 4.868 |
| w13 | 0 | None | 0.0 |
| w14 | 1 | 0.012011 | 0.078 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | -0.04838 | -2.397 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | 0.081204 | 4.794 |
| w21 | 0 | -0.107795 | 0.0 |
| w22 | 2 | 0.092749 | 5.735 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | 0.130185 | 16.819 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | 0.048752 | 2.371 |
| w30 | 2 | -0.073066 | -3.036 |
| w31 | 3 | 0.085686 | 6.444 |
| w32 | 3 | 0.019291 | 1.304 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 1 | 0.049332 | 0.783 |
| w11 | 0 | None | 0.0 |
| w12 | 3 | -0.043413 | -3.848 |
| w13 | 0 | None | 0.0 |
| w14 | 1 | -0.033288 | -1.949 |
| w15 | 1 | 0.002202 | -0.319 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | -0.025894 | -1.591 |
| w18 | 2 | -0.042259 | -2.641 |
| w19 | 1 | 0.017604 | 0.646 |
| w20 | 8 | 0.14851 | 23.427 |
| w21 | 2 | 0.011601 | 0.387 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | 0.062406 | 4.914 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.228025 | -13.033 |
| w28 | 5 | 0.107 | 7.645 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | -0.025017 | -1.306 |
| w32 | 3 | 0.125856 | 11.576 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 3 | 0.095589 | 6.842 |
| w9 | 7 | 0.147779 | 24.048 |
| w10 | 2 | 0.095817 | 2.214 |
| w11 | 0 | None | 0.0 |
| w12 | 3 | 0.046617 | 3.696 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | 0.047901 | 2.607 |
| w20 | 6 | 0.112431 | 17.291 |
| w21 | 4 | 0.050146 | 3.691 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.024262 | -1.987 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | 0.356661 | 29.755 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.126002 | -4.592 |
| w31 | 6 | 0.004936 | 2.713 |
| w32 | 2 | 0.047527 | 2.323 |

- ADAUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 1 | -0.003642 | 0.168 |
| w19 | 3 | 0.056678 | 4.31 |
| w20 | 6 | 0.148425 | 21.179 |
| w21 | 3 | 0.040728 | 2.874 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | -0.057756 | -1.982 |
| w24 | 1 | -0.015456 | -3.011 |
| w25 | 0 | None | 0.0 |
| w26 | 8 | 0.154886 | 17.772 |
| w27 | 3 | -0.028216 | -5.569 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.030894 | -2.54 |
| w30 | 4 | -0.017285 | 0.237 |
| w31 | 4 | 0.031255 | 2.409 |
| w32 | 4 | -0.048663 | -6.018 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | -0.093295 | -4.13 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | 0.043465 | 2.407 |
| w20 | 8 | 0.136759 | 18.121 |
| w21 | 2 | 0.025558 | 1.147 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | -0.007975 | -1.533 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | 0.065476 | 7.227 |
| w27 | 1 | -0.11962 | -7.775 |
| w28 | 2 | -0.016136 | -0.991 |
| w29 | 3 | 0.097739 | 4.319 |
| w30 | 6 | -0.167885 | -14.681 |
| w31 | 2 | -0.016038 | -1.511 |
| w32 | 2 | -0.106912 | -5.812 |

- ALGOUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 1 | -0.036549 | -1.881 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | -0.085578 | -3.557 |
| w20 | 7 | 0.117842 | 9.302 |
| w21 | 3 | 0.04577 | 2.369 |
| w22 | 1 | -0.1104 | -4.898 |
| w23 | 3 | 0.038562 | 1.98 |
| w24 | 2 | -0.049335 | -8.174 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | 0.163708 | 13.862 |
| w27 | 3 | -0.044459 | -10.433 |
| w28 | 4 | 0.102688 | 7.618 |
| w29 | 2 | -0.014693 | -1.309 |
| w30 | 4 | -0.013324 | -0.32 |
| w31 | 5 | -0.002567 | -1.974 |
| w32 | 2 | 0.089849 | 2.855 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 3 | 0.089739 | 4.746 |
| w20 | 0 | None | 0.0 |
| w21 | 2 | 0.092803 | 5.209 |
| w22 | 1 | -0.023595 | -1.797 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.028797 | -1.432 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 2 | -0.086657 | -4.199 |
| w20 | 6 | 0.085352 | 15.558 |
| w21 | 3 | 0.092921 | 6.025 |
| w22 | 0 | None | 0.0 |
| w23 | 3 | 0.075989 | 4.503 |
| w24 | 2 | 0.013673 | -2.773 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | -0.01738 | -0.934 |
| w27 | 0 | None | 0.0 |
| w28 | 4 | 0.095103 | 7.01 |
| w29 | 1 | -0.014739 | -0.872 |
| w30 | 4 | -0.039849 | -2.111 |
| w31 | 5 | 0.056725 | 4.879 |
| w32 | 3 | 0.22982 | 15.45 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 1 | 0.000309 | -2.152 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | 0.080212 | 5.474 |
| w27 | 3 | -0.127768 | -13.997 |
| w28 | 3 | -0.069162 | -4.28 |
| w29 | 2 | -0.081405 | -3.855 |
| w30 | 5 | -0.04514 | -3.014 |
| w31 | 5 | 0.015461 | 1.975 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.128657 | -8.595 |
| w28 | 6 | 0.051076 | 4.823 |
| w29 | 4 | 0.009846 | -0.184 |
| w30 | 3 | -0.082602 | -6.259 |
| w31 | 2 | 0.039751 | 2.546 |
| w32 | 1 | -0.244135 | -15.355 |

- SUIUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 0 | None | 0.0 |
| w28 | 3 | 0.112955 | 7.718 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | 0.011653 | 3.169 |
| w31 | 3 | 0.041632 | 3.649 |
| w32 | 2 | -0.122563 | -10.686 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 3 | 0.172572 | 11.414 |
| w9 | 3 | 0.026042 | 3.627 |
| w10 | 2 | 0.000845 | -0.261 |
| w11 | 0 | None | 0.0 |
| w12 | 7 | 0.077583 | 7.511 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | -0.021306 | -0.978 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | -0.066989 | -2.716 |
| w20 | 3 | 0.223305 | 14.299 |
| w21 | 3 | -0.027079 | -1.527 |
| w22 | 2 | -0.095304 | -4.925 |
| w23 | 7 | -0.067332 | -7.962 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | -0.005118 | -0.236 |
| w26 | 3 | -0.035023 | -4.162 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 6 | 0.011831 | 0.27 |
| w9 | 5 | 0.071117 | 10.965 |
| w10 | 1 | -0.066245 | -4.165 |
| w11 | 0 | None | 0.0 |
| w12 | 3 | -0.075422 | -5.303 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | 0.086697 | 2.959 |
| w20 | 0 | None | 0.0 |
| w21 | 1 | 0.114512 | 3.921 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 4 | -0.020956 | -1.807 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 5 | 0.058058 | 5.407 |
| w21 | 4 | 0.046842 | 3.637 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | 0.043317 | 2.34 |
| w24 | 2 | 0.010286 | -0.757 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | -0.009102 | -2.568 |
| w27 | 2 | -0.113698 | -16.522 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.053936 | -2.384 |
| w31 | 3 | -0.07134 | -4.414 |
| w32 | 1 | -0.070486 | -7.228 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 3 | 0.332727 | 25.704 |
| w21 | 1 | -0.012759 | -0.334 |
| w22 | 1 | 0.004176 | -0.205 |
| w23 | 3 | 0.014913 | 1.313 |
| w24 | 1 | -0.014418 | -1.668 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.076527 | -7.38 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | 0.196097 | 13.962 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | 0.047127 | 3.689 |
| w31 | 4 | 0.008447 | 1.332 |
| w32 | 1 | 0.091775 | 4.052 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.030322 | -2.91 |
| w27 | 1 | -0.027419 | -1.074 |
| w28 | 2 | 0.055733 | 3.53 |
| w29 | 4 | 0.045368 | 1.363 |
| w30 | 4 | 0.027684 | 3.393 |
| w31 | 6 | -0.026459 | -2.864 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 2 | -0.096095 | -11.252 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.122519 | 7.558 |
| w27 | 0 | None | 0.0 |
| w28 | 2 | 0.130811 | 8.324 |
| w29 | 2 | -0.088637 | -5.514 |
| w30 | 4 | 0.01169 | 1.034 |
| w31 | 4 | 0.062073 | 7.088 |
| w32 | 2 | 0.047679 | 2.096 |

- ONDOUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 4 | -0.002814 | 1.318 |
| w31 | 3 | -0.009045 | -0.259 |
| w32 | 0 | None | 0.0 |

- FILUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 1 | -0.059121 | -2.354 |
| w20 | 3 | 0.195428 | 19.666 |
| w21 | 3 | 0.069697 | 5.537 |
| w22 | 0 | None | 0.0 |
| w23 | 3 | -0.009583 | -0.341 |
| w24 | 2 | -0.030086 | -5.058 |
| w25 | 0 | None | 0.0 |
| w26 | 7 | 0.141513 | 15.05 |
| w27 | 2 | -0.014277 | -2.132 |
| w28 | 3 | 0.086091 | 5.654 |
| w29 | 4 | -0.009099 | -1.641 |
| w30 | 1 | -0.050722 | -1.708 |
| w31 | 3 | -0.039347 | -2.509 |
| w32 | 6 | 0.017427 | -6.703 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 6 | 0.236353 | 27.777 |
| w21 | 3 | 0.076125 | 5.424 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | -0.07024 | -2.951 |
| w24 | 1 | -0.04563 | -8.18 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.061156 | 4.02 |
| w27 | 1 | -0.184843 | -11.039 |
| w28 | 4 | 0.059637 | 5.325 |
| w29 | 1 | -0.053105 | -1.919 |
| w30 | 6 | -0.047752 | -4.349 |
| w31 | 4 | 0.02424 | 2.324 |
| w32 | 5 | -0.01076 | -1.796 |

- TAOUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 3 | 0.088461 | 6.724 |
| w32 | 2 | -0.083744 | -7.501 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 3 | 0.053805 | 3.991 |
| w19 | 3 | -0.054658 | -3.293 |
| w20 | 3 | 0.142137 | 12.723 |
| w21 | 1 | 0.012046 | 0.431 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | 0.272089 | 25.4 |
| w24 | 1 | 0.038399 | 1.614 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.004633 | 0.227 |
| w27 | 0 | None | 0.0 |
| w28 | 2 | 0.105113 | 5.777 |
| w29 | 2 | -0.051878 | -2.866 |
| w30 | 5 | 0.023395 | 2.566 |
| w31 | 3 | 0.010069 | 0.783 |
| w32 | 5 | -0.116149 | -10.638 |

- PEPEUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 0 | None | 0.0 |
| w28 | 3 | -0.032563 | -1.931 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | -0.137251 | -12.899 |
| w31 | 2 | 0.048003 | 2.198 |
| w32 | 4 | 0.147162 | 11.842 |

