# Backtest of 058-02.b1.g1.b2.b1_agitated-falling-selloffs-rebound_1d

- Plan: `../../../../../03_test_plan/night8_choppycalm_run/plans/058-02.b1.g1.b2.b1_agitated-falling-selloffs-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 2 | 0.02684 | 0.25 |
| w2 | 8 | 0.003238 | 1.037 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 23 | 0.045081 | 2.292 |
| w8 | 0 | None | 0.0 |
| w9 | 20 | 0.209818 | 19.815 |
| w10 | 7 | 0.048811 | 2.118 |
| w11 | 5 | -0.078733 | -3.306 |
| w12 | 10 | -0.065604 | -7.947 |
| w13 | 17 | 0.258858 | 21.047 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 37 | 0.158685 | 18.826 |
| w18 | 1 | 0.092316 | 4.104 |
| w19 | 7 | -0.040042 | -3.726 |
| w20 | 25 | 0.053616 | -3.743 |
| w21 | 19 | 0.276445 | 18.595 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | 0.09751 | 5.213 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | 0.066616 | 1.739 |
| w27 | 0 | None | 0.0 |
| w28 | 21 | 0.187718 | 18.534 |
| w29 | 0 | None | 0.0 |
| w30 | 20 | 0.075506 | 2.256 |
| w31 | 28 | -0.086896 | -25.807 |
| w32 | 13 | -0.024237 | -2.61 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 7 | 0.096346 | 3.008 |
| w8 | 0 | None | 0.0 |
| w9 | 28 | 0.187858 | 14.851 |
| w10 | 9 | -0.027316 | 0.061 |
| w11 | 11 | 0.126897 | 11.032 |
| w12 | 0 | None | 0.0 |
| w13 | 14 | 0.314123 | 25.212 |
| w14 | 0 | None | 0.0 |
| w15 | 3 | 0.051076 | 3.556 |
| w16 | 0 | None | 0.0 |
| w17 | 21 | 0.120101 | 7.891 |
| w18 | 4 | 0.060961 | 3.191 |
| w19 | 0 | None | 0.0 |
| w20 | 31 | 0.032955 | -2.421 |
| w21 | 1 | 0.393083 | 19.101 |
| w22 | 2 | 0.074257 | 3.057 |
| w23 | 8 | 0.00473 | -1.589 |
| w24 | 1 | 0.066606 | 2.334 |
| w25 | 1 | -0.042376 | -0.507 |
| w26 | 21 | 0.097935 | 3.342 |
| w27 | 1 | 0.047127 | 1.777 |
| w28 | 23 | 0.104441 | 7.933 |
| w29 | 3 | 0.092892 | 4.305 |
| w30 | 28 | -0.026343 | -6.935 |
| w31 | 15 | 0.147054 | 6.547 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 790 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 6 | 0.080758 | 2.389 |
| w13 | 21 | 0.249051 | 22.996 |
| w14 | 0 | None | 0.0 |
| w15 | 2 | -0.009703 | -0.983 |
| w16 | 7 | 0.015707 | 4.161 |
| w17 | 14 | 0.030764 | 1.206 |
| w18 | 0 | None | 0.0 |
| w19 | 4 | 0.143881 | 4.175 |
| w21 | 0 | 0.035982 | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | 0.043222 | 1.56 |
| w25 | 12 | -0.03754 | -7.036 |
| w26 | 5 | 0.041779 | 5.036 |
| w27 | 5 | -0.019682 | 2.688 |
| w28 | 21 | 0.102882 | 9.091 |
| w29 | 0 | None | 0.0 |
| w30 | 9 | 0.073468 | 2.984 |
| w31 | 16 | 0.312837 | 20.479 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 16 | 0.217781 | 17.08 |
| w14 | 0 | None | 0.0 |
| w15 | 6 | 0.068601 | 4.525 |
| w16 | 0 | None | 0.0 |
| w17 | 11 | -0.009986 | -1.417 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 40 | 0.083846 | -4.087 |
| w21 | 7 | 0.361079 | 19.375 |
| w22 | 0 | None | 0.0 |
| w23 | 3 | 0.181906 | 12.874 |
| w24 | 11 | 0.06931 | 2.854 |
| w25 | 0 | None | 0.0 |
| w26 | 23 | -0.063059 | -13.915 |
| w27 | 2 | 0.066078 | 3.375 |
| w28 | 14 | -0.088012 | -11.642 |
| w29 | 1 | 0.142667 | 0.845 |
| w30 | 9 | 0.004354 | -1.97 |
| w31 | 11 | 0.184106 | 10.657 |
| w32 | 16 | -0.021704 | -12.551 |

- ETHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 38 | 0.20643 | 24.639 |
| w10 | 12 | 0.145856 | 8.007 |
| w11 | 6 | 0.03125 | 1.505 |
| w12 | 11 | 0.031513 | 0.685 |
| w13 | 17 | 0.284809 | 20.647 |
| w14 | 2 | 0.127574 | 1.498 |
| w15 | 1 | -0.006609 | 0.026 |
| w16 | 0 | None | 0.0 |
| w17 | 12 | 0.030928 | 3.967 |
| w18 | 0 | None | 0.0 |
| w19 | 11 | -0.147198 | -12.99 |
| w20 | 38 | -0.020668 | -14.617 |
| w21 | 10 | 0.318134 | 22.54 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | None | -0.057 |
| w26 | 25 | 0.07457 | -2.24 |
| w27 | 10 | 0.025534 | 3.142 |
| w28 | 39 | 0.056861 | -4.659 |
| w29 | 2 | 0.070086 | 0.016 |
| w30 | 11 | 0.135554 | 7.453 |
| w31 | 21 | -0.042116 | -12.137 |
| w32 | 6 | -0.043757 | -2.959 |

- ADAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 1 | None | -0.053 |
| w19 | 11 | -0.193638 | -14.333 |
| w20 | 28 | 0.053312 | -0.08 |
| w21 | 10 | 0.260721 | 14.517 |
| w22 | 0 | None | 0.0 |
| w23 | 17 | 0.050453 | 1.73 |
| w24 | 0 | None | 0.0 |
| w25 | 10 | -0.088304 | -7.861 |
| w26 | 22 | 0.096214 | 5.857 |
| w27 | 1 | 0.004258 | 0.774 |
| w28 | 37 | 0.024774 | -2.854 |
| w29 | 3 | -0.013237 | -0.544 |
| w30 | 19 | -0.006569 | -8.741 |
| w31 | 22 | 0.023562 | -2.555 |
| w32 | 14 | -0.000733 | -2.364 |

- ATOMUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 2 | -0.033745 | -1.93 |
| w19 | 0 | None | 0.0 |
| w20 | 16 | -0.029874 | -5.415 |
| w21 | 13 | 0.225815 | 15.004 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 8 | 0.060876 | 1.034 |
| w26 | 43 | -0.003559 | -23.693 |
| w27 | 13 | -0.074637 | -8.956 |
| w28 | 35 | -0.007722 | -9.32 |
| w29 | 1 | -0.111249 | -3.141 |
| w30 | 21 | 0.051796 | -5.344 |
| w31 | 4 | 0.021501 | -0.136 |
| w32 | 5 | -0.122192 | -5.183 |

- ALGOUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 24 | 0.006074 | -3.639 |
| w21 | 15 | 0.21345 | 14.034 |
| w22 | 12 | -0.054921 | -5.044 |
| w23 | 12 | -0.022622 | -9.234 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.071601 | 0.646 |
| w26 | 21 | -0.004186 | -8.194 |
| w27 | 0 | None | 0.0 |
| w28 | 36 | -0.039807 | -13.487 |
| w29 | 3 | -0.06059 | -3.377 |
| w30 | 1 | 0.013645 | -0.035 |
| w31 | 16 | 0.095597 | 5.575 |
| w32 | 3 | -0.03305 | -3.001 |

- TRXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 7 | 0.06482 | 1.673 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 6 | 0.078386 | 3.604 |
| w26 | 3 | -0.001296 | 0.408 |
| w27 | 0 | None | 0.0 |
| w28 | 12 | 0.04811 | 5.311 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | 0.177072 | 6.725 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 9 | 0.148219 | 5.626 |
| w26 | 40 | -0.098109 | -28.651 |
| w27 | 2 | 0.046639 | 4.197 |
| w28 | 32 | -0.119611 | -20.746 |
| w29 | 0 | None | 0.0 |
| w30 | 28 | -0.032576 | -12.048 |
| w31 | 33 | 0.04078 | -1.678 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 35 | 0.024308 | -4.199 |
| w27 | 2 | 0.077592 | 4.736 |
| w28 | 35 | -0.018219 | -12.229 |
| w29 | 0 | None | 0.0 |
| w30 | 11 | 0.036147 | -0.001 |
| w31 | 15 | -0.038925 | -4.22 |
| w32 | 4 | 0.177387 | 6.357 |

- NEARUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 2 | 0.091626 | 4.521 |
| w28 | 31 | 0.067683 | -1.925 |
| w29 | 0 | None | 0.0 |
| w30 | 20 | -0.023757 | -5.335 |
| w31 | 25 | -0.086315 | -6.283 |
| w32 | 0 | None | 0.0 |

- SUIUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 26 | 0.024009 | -4.244 |
| w31 | 15 | 0.189038 | 11.596 |
| w32 | 1 | -0.095068 | -5.418 |

- ZECUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 8 | 0.160613 | 4.35 |
| w11 | 10 | -0.052078 | -5.681 |
| w12 | 24 | 0.063488 | 0.122 |
| w13 | 23 | 0.11617 | 14.652 |
| w14 | 3 | -0.048188 | -0.658 |
| w15 | 8 | 0.212733 | 18.264 |
| w16 | 0 | None | 0.0 |
| w17 | 21 | 0.124298 | 11.13 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | 0.021729 | 0.691 |
| w20 | 33 | 0.077373 | 1.642 |
| w21 | 9 | 0.252708 | 14.982 |
| w22 | 6 | -0.03587 | -1.175 |
| w23 | 9 | 0.095432 | 6.219 |
| w24 | 0 | None | 0.0 |
| w25 | 30 | 0.099075 | 6.936 |
| w26 | 11 | 0.101981 | 11.673 |
| w27 | 5 | 0.00076 | 0.611 |
| w28 | 26 | -0.022883 | -8.067 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 47 | -0.129028 | -20.641 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 3 | 0.09407 | 4.248 |
| w12 | 2 | 0.035349 | 0.556 |
| w13 | 18 | 0.26752 | 18.74 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 20 | 0.219866 | 24.043 |
| w18 | 0 | None | 0.0 |
| w19 | 13 | -0.095916 | -12.91 |
| w20 | 23 | 0.003948 | -5.024 |
| w21 | 2 | 0.137813 | 3.177 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | 0.005505 | 0.37 |
| w25 | 20 | 0.28331 | 29.925 |
| w26 | 2 | 0.276842 | 6.192 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | -0.018278 | -1.692 |
| w30 | 1 | 0.006569 | 0.017 |
| w31 | 10 | 0.150922 | 7.844 |
| w32 | 9 | 0.042939 | 2.375 |

- CRVUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 16 | 0.108409 | 5.403 |
| w26 | 37 | 0.133587 | 8.427 |
| w27 | 0 | None | 0.0 |
| w28 | 28 | 0.057696 | 5.046 |
| w29 | 0 | None | 0.0 |
| w30 | 14 | 0.009767 | -5.876 |
| w31 | 12 | 0.013272 | -1.974 |
| w32 | 5 | 0.105971 | 4.587 |

- AAVEUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 2 | 0.161333 | 7.124 |
| w24 | 0 | None | 0.0 |
| w25 | 7 | 0.005988 | -1.276 |
| w26 | 10 | -0.001269 | 1.705 |
| w27 | 0 | None | 0.0 |
| w28 | 31 | 0.138611 | 9.53 |
| w29 | 1 | 0.052219 | 2.065 |
| w30 | 22 | 0.060934 | -0.95 |
| w31 | 15 | 0.092434 | 4.453 |
| w32 | 5 | 0.038588 | 2.006 |

- INJUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 7 | 0.008958 | -2.089 |
| w26 | 23 | 0.117239 | 9.584 |
| w27 | 3 | 0.140131 | 6.516 |
| w28 | 34 | 0.007612 | -9.834 |
| w29 | 0 | None | 0.0 |
| w30 | 27 | 0.041083 | -6.912 |
| w31 | 10 | -0.088743 | -6.459 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 3 | 0.016774 | 1.809 |
| w28 | 22 | 0.029026 | -1.597 |
| w29 | 0 | None | 0.0 |
| w30 | 13 | 0.088501 | 3.344 |
| w31 | 14 | -0.054098 | -6.852 |
| w32 | 0 | None | 0.0 |

- ONDOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 790 days asked).
- FILUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 1 | 0.023553 | 0.262 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 6 | -0.035627 | -1.307 |
| w26 | 31 | 0.056867 | -3.652 |
| w27 | 1 | 0.060956 | 2.848 |
| w28 | 26 | -0.059829 | -13.315 |
| w29 | 0 | None | 0.0 |
| w30 | 25 | -0.034604 | -8.171 |
| w31 | 25 | 0.095228 | 2.644 |
| w32 | 11 | 0.04047 | 0.982 |

- GRTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | 0.012928 | 0.018 |
| w26 | 36 | 0.045976 | -6.618 |
| w27 | 2 | 0.090351 | 5.292 |
| w28 | 28 | -0.071116 | -17.641 |
| w29 | 0 | None | 0.0 |
| w30 | 21 | -0.018206 | -12.074 |
| w31 | 13 | 0.226126 | 10.832 |
| w32 | 1 | 0.245283 | 7.649 |

- TAOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 790 days asked).
- DOGEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 26 | 0.190544 | 14.945 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | 0.060849 | 1.64 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 42 | -0.033855 | -13.441 |
| w27 | 2 | 0.056167 | 6.549 |
| w28 | 42 | -0.002837 | -9.901 |
| w29 | 0 | None | 0.0 |
| w30 | 11 | 0.05197 | 1.818 |
| w31 | 18 | -0.004026 | -1.011 |
| w32 | 0 | None | 0.0 |

- PEPEUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 9 | 0.061557 | 1.071 |
| w31 | 9 | 0.088863 | 4.817 |
| w32 | 0 | None | 0.0 |

