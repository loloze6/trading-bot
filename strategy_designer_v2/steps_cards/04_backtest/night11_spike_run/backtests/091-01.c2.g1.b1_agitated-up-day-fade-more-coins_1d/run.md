# Backtest of 091-01.c2.g1.b1_agitated-up-day-fade-more-coins_1d

- Plan: `../../../../03_test_plan/night11_spike_run/plans/091-01.c2.g1.b1_agitated-up-day-fade-more-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, TRX, XMR, INJ, FIL, DOGE, AAVE, BCH, DOT, GRT, AVAX, LTC as XRPUSD, TRXUSD, XMRUSD, INJUSD, FILUSD, DOGEUSD, AAVEUSD, BCHUSD, DOTUSD, GRTUSD, AVAXUSD, LTCUSD; 1d bars; windows research_2016, data use 2
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 972 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 4 | 0.061129 | 1.27 |
| w15 | 6 | 0.001038 | -0.796 |
| w16 | 8 | -0.02752 | -15.056 |
| w17 | 17 | 0.07897 | 2.549 |
| w18 | 13 | -0.070989 | -2.023 |
| w19 | 16 | -0.045445 | -3.513 |
| w21 | 0 | 0.003869 | 0.0 |
| w22 | 0 | 0.064373 | 0.0 |
| w23 | 0 | -0.027775 | 0.0 |
| w24 | 9 | -0.014362 | -1.922 |
| w25 | 14 | 0.02045 | 0.295 |
| w26 | 16 | 0.055785 | 0.476 |
| w27 | 2 | 0.099931 | 5.007 |
| w28 | 13 | 0.069218 | 5.108 |
| w29 | 1 | 0.010489 | 0.027 |
| w30 | 21 | -0.023061 | 0.709 |
| w31 | 19 | -0.012686 | -2.534 |
| w32 | 17 | -0.035846 | -7.728 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 972 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 2 | 0.051257 | 0.94 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 6 | 0.038042 | 0.051 |
| w26 | 2 | -0.058653 | -3.975 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | -0.019188 | -1.432 |
| w29 | 0 | None | 0.0 |
| w30 | 19 | 0.078869 | 2.586 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | -0.025584 | -0.859 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 972 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 26 | -0.044098 | -1.38 |
| w13 | 18 | 0.05868 | -3.711 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 12 | -0.006856 | -3.308 |
| w18 | 9 | -0.08133 | -4.548 |
| w19 | 13 | -0.041894 | -6.605 |
| w20 | 22 | -0.059288 | -9.541 |
| w21 | 8 | 0.02093 | -0.211 |
| w22 | 6 | -0.137445 | -8.058 |
| w23 | 4 | -0.092121 | -7.62 |
| w24 | 5 | -0.015976 | -6.855 |
| w25 | 15 | -0.077106 | -15.494 |
| w26 | 6 | 0.049787 | 0.282 |
| w27 | 2 | -0.030638 | -1.035 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | -0.068156 | -7.787 |
| w30 | 4 | -0.055043 | -10.332 |
| w31 | 18 | 0.047432 | 3.099 |
| w32 | 11 | 0.059494 | 0.471 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 972 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 21 | 0.011487 | -2.104 |
| w27 | 6 | -0.056302 | -6.059 |
| w28 | 29 | 0.045965 | 8.929 |
| w29 | 5 | -0.11368 | -7.06 |
| w30 | 23 | 0.05404 | 13.476 |
| w31 | 23 | -0.010224 | -2.143 |
| w32 | 4 | -0.127292 | -7.431 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 972 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 13 | 0.044805 | -8.504 |
| w25 | 4 | 0.028281 | 1.408 |
| w26 | 30 | 0.072168 | 10.793 |
| w27 | 6 | -0.044157 | -5.495 |
| w28 | 26 | 0.004993 | 3.545 |
| w29 | 7 | -0.117457 | -8.25 |
| w30 | 24 | -0.281939 | -55.677 |
| w31 | 25 | 0.04523 | 4.86 |
| w32 | 19 | -0.017637 | -2.557 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 972 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 13 | -0.025803 | -7.138 |
| w22 | 14 | 0.004018 | -2.189 |
| w23 | 11 | 0.042161 | 3.476 |
| w24 | 10 | 0.022977 | -1.138 |
| w25 | 5 | 0.008833 | -1.976 |
| w26 | 26 | -0.089019 | -8.312 |
| w27 | 5 | -0.017446 | -6.228 |
| w28 | 27 | -0.014937 | 2.641 |
| w29 | 6 | -0.176306 | -9.988 |
| w30 | 19 | 0.019594 | 5.6 |
| w31 | 20 | -0.064662 | -8.77 |
| w32 | 20 | -0.083063 | -6.974 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 972 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 6 | -0.066349 | -13.165 |
| w25 | 8 | -0.078481 | -5.817 |
| w26 | 12 | 0.02858 | -3.739 |
| w27 | 0 | None | 0.0 |
| w28 | 22 | 0.10438 | 17.122 |
| w29 | 3 | 0.045135 | 0.577 |
| w30 | 21 | -0.023088 | 3.836 |
| w31 | 27 | -0.038782 | -0.83 |
| w32 | 18 | -0.018609 | -9.802 |

- BCHUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 972 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 5 | 0.035376 | -0.554 |
| w15 | 6 | -0.030002 | -4.433 |
| w16 | 0 | None | 0.0 |
| w17 | 15 | 0.032193 | -0.349 |
| w18 | 15 | -0.042973 | -2.326 |
| w19 | 24 | -0.007179 | -1.041 |
| w20 | 30 | 0.061973 | 15.029 |
| w21 | 12 | -0.021359 | -2.725 |
| w22 | 5 | -0.046917 | -2.761 |
| w23 | 10 | 0.100498 | 4.359 |
| w24 | 6 | -0.087097 | -10.372 |
| w25 | 0 | None | 0.0 |
| w26 | 23 | -0.035633 | -6.455 |
| w27 | 5 | -0.070445 | -4.305 |
| w28 | 20 | 0.051741 | 3.385 |
| w29 | 0 | None | 0.0 |
| w30 | 10 | 0.023067 | -1.337 |
| w31 | 18 | -0.02849 | -5.494 |
| w32 | 22 | -0.000863 | 5.91 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 972 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 16 | -0.069655 | -6.892 |
| w24 | 13 | -0.028591 | -22.708 |
| w25 | 4 | 0.017363 | -0.203 |
| w26 | 23 | -0.157789 | -14.125 |
| w27 | 8 | 0.009048 | -4.461 |
| w28 | 24 | -0.009951 | 0.369 |
| w29 | 10 | -0.089485 | -7.84 |
| w30 | 18 | 0.020473 | 5.964 |
| w31 | 24 | -0.059882 | -5.089 |
| w32 | 21 | -0.101565 | -7.78 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 972 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 12 | 0.052771 | -6.838 |
| w25 | 0 | None | 0.0 |
| w26 | 28 | -0.038904 | -3.475 |
| w27 | 5 | -0.029107 | -4.641 |
| w28 | 27 | 0.0426 | 8.024 |
| w29 | 6 | -0.095036 | -6.586 |
| w30 | 29 | 0.105439 | 21.966 |
| w31 | 28 | 0.034782 | 4.736 |
| w32 | 18 | -0.055819 | -9.48 |

- AVAXUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 972 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 4 | -0.122628 | -7.74 |
| w28 | 28 | 0.062547 | 13.001 |
| w29 | 6 | -0.066296 | -4.891 |
| w30 | 18 | -0.063215 | -2.603 |
| w31 | 15 | -0.096784 | -5.939 |
| w32 | 17 | -0.06048 | -5.846 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 972 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | -0.056642 | 0.0 |
| w4 | 4 | 0.016512 | -2.591 |
| w5 | 0 | None | 0.0 |
| w6 | 3 | -0.044454 | -2.521 |
| w7 | 22 | 0.021368 | 1.442 |
| w8 | 29 | 0.06783 | 10.2 |
| w9 | 28 | 0.101384 | 20.533 |
| w10 | 6 | 0.035349 | -2.474 |
| w11 | 10 | 0.093754 | 6.518 |
| w12 | 33 | 0.060657 | 8.593 |
| w13 | 19 | 0.097235 | 6.439 |
| w14 | 4 | -0.030989 | -1.339 |
| w15 | 8 | 0.01975 | -4.038 |
| w16 | 0 | None | 0.0 |
| w17 | 15 | 0.031468 | 0.917 |
| w18 | 5 | 0.031521 | 1.253 |
| w19 | 27 | -0.01846 | -0.815 |
| w20 | 23 | 0.072298 | 17.363 |
| w21 | 7 | 0.061883 | 2.157 |
| w22 | 0 | None | 0.0 |
| w23 | 6 | -0.079836 | -6.262 |
| w24 | 12 | 0.028842 | -2.24 |
| w25 | 1 | -0.043924 | -2.232 |
| w26 | 24 | -0.064087 | -6.177 |
| w27 | 2 | -0.045422 | -5.158 |
| w28 | 15 | 0.038793 | 2.317 |
| w29 | 3 | -0.019433 | -2.02 |
| w30 | 18 | -0.022692 | -1.295 |
| w31 | 23 | -0.030874 | 0.574 |
| w32 | 16 | -0.075976 | -8.38 |

