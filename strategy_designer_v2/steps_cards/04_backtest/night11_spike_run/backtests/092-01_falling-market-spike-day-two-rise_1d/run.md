# Backtest of 092-01_falling-market-spike-day-two-rise_1d

- Plan: `../../../../03_test_plan/night11_spike_run/plans/092-01_falling-market-spike-day-two-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, TRX, XMR, INJ, FIL, DOGE, AAVE, BCH, DOT, GRT, AVAX, LTC as XRPUSD, TRXUSD, XMRUSD, INJUSD, FILUSD, DOGEUSD, AAVEUSD, BCHUSD, DOTUSD, GRTUSD, AVAXUSD, LTCUSD; 1d bars; windows research_2016, data use 2
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 122 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 3 | 0.002092 | -0.734 |
| w8 | 2 | 0.029733 | -0.095 |
| w9 | 2 | 0.324349 | 17.437 |
| w10 | 2 | -0.045525 | -2.309 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | -0.063812 | -4.812 |
| w14 | 1 | 0.325806 | 16.393 |
| w15 | 1 | -0.022188 | -1.608 |
| w16 | 1 | -0.233722 | -8.097 |
| w17 | 4 | -0.001947 | 1.109 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 1 | -0.06273 | -1.389 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.076868 | -2.197 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | -0.002826 | 0.491 |
| w27 | 0 | None | 0.0 |
| w28 | 1 | 0.045761 | 1.453 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | -0.040512 | -1.757 |
| w32 | 1 | -0.081225 | -2.453 |

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 1 | 0.033728 | 1.674 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | 0.030242 | 0.914 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 1 | -0.013325 | -0.481 |
| w21 | 2 | -0.035234 | -2.306 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 122 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 2 | 0.120742 | 9.377 |
| w7 | 3 | 0.159221 | 8.263 |
| w8 | 1 | -0.073631 | -2.012 |
| w9 | 2 | 0.006861 | -0.56 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 3 | 0.077447 | 1.952 |
| w13 | 1 | 0.08098 | 4.778 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | 0.036009 | 1.497 |
| w18 | 1 | 0.076283 | 1.821 |
| w19 | 3 | -0.017843 | -1.37 |
| w20 | 2 | 0.043567 | 1.517 |
| w21 | 1 | 0.010231 | 0.116 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | -0.094542 | -1.909 |
| w26 | 1 | -0.062324 | -2.314 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | 0.043341 | 1.215 |
| w30 | 1 | 0.160383 | 4.895 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 1 | -0.161793 | -6.69 |
| w20 | 2 | -0.184412 | -13.864 |
| w21 | 0 | None | 0.0 |
| w22 | 1 | 0.021335 | 3.352 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.044178 | -1.286 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.091789 | 3.898 |
| w27 | 0 | None | 0.0 |
| w28 | 1 | 0.088754 | 2.153 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | 0.007743 | -0.608 |
| w31 | 3 | -0.106054 | -5.375 |
| w32 | 1 | -0.001176 | 0.046 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 2 | -0.012045 | -0.395 |
| w18 | 1 | 0.147771 | 5.209 |
| w19 | 1 | 0.001319 | -0.273 |
| w20 | 0 | None | 0.0 |
| w21 | 1 | 0.083526 | 2.188 |
| w22 | 1 | -0.020553 | -0.951 |
| w23 | 2 | -0.030926 | -3.92 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | 0.035242 | -0.005 |
| w27 | 0 | None | 0.0 |
| w28 | 2 | 0.058643 | 1.417 |
| w29 | 1 | -0.041908 | -1.337 |
| w30 | 2 | -0.143143 | -8.418 |
| w31 | 2 | -0.039268 | -2.292 |
| w32 | 1 | -0.02092 | -0.605 |

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 1 | 0.012476 | 1.551 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 3 | 0.033731 | 2.642 |
| w18 | 1 | -0.069194 | -2.487 |
| w19 | 2 | 0.070026 | 2.039 |
| w20 | 2 | 0.066339 | 1.714 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | 0.011837 | 0.07 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | 0.030834 | 0.665 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | 0.07492 | 2.641 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | 0.045302 | 0.812 |
| w31 | 3 | 0.03512 | 1.205 |
| w32 | 1 | 0.014173 | 0.147 |

- AAVEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 1 | -0.031182 | -0.869 |
| w19 | 2 | 0.003174 | -0.345 |
| w20 | 1 | -0.070797 | -1.946 |
| w21 | 1 | 0.085919 | 2.285 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | 0.068175 | 2.378 |
| w24 | 2 | 0.062325 | 4.729 |
| w25 | 1 | 0.051232 | 2.317 |
| w26 | 2 | -0.037795 | -1.32 |
| w27 | 0 | None | 0.0 |
| w28 | 2 | 0.216306 | 7.89 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | -0.064912 | -1.447 |
| w31 | 3 | 0.091079 | 4.615 |
| w32 | 1 | 0.307816 | 10.405 |

- BCHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 3 | 0.156991 | 11.202 |
| w8 | 3 | -0.002917 | -1.448 |
| w9 | 5 | 0.294238 | 25.78 |
| w10 | 1 | 0.037181 | 2.102 |
| w11 | 1 | 0.094265 | 2.662 |
| w12 | 3 | 0.032206 | 0.226 |
| w13 | 2 | -0.02383 | -1.63 |
| w14 | 0 | None | 0.0 |
| w15 | 1 | 0.015122 | 0.662 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | 0.032547 | 1.408 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | -0.010045 | -1.159 |
| w20 | 2 | -0.096448 | -5.434 |
| w21 | 1 | -0.010268 | -0.408 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.055986 | -3.809 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.106677 | 3.418 |
| w27 | 0 | None | 0.0 |
| w28 | 2 | 0.0836 | 3.245 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | 0.033501 | 0.83 |
| w31 | 1 | 0.016108 | 0.126 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 2 | -0.015542 | -0.392 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 5 | 0.040335 | -0.058 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | 0.139167 | 12.503 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.02462 | -0.436 |
| w27 | 0 | None | 0.0 |
| w28 | 2 | -0.002973 | -0.618 |
| w29 | 1 | -0.058229 | -1.702 |
| w30 | 3 | -0.045925 | -3.489 |
| w31 | 3 | -0.055281 | -4.711 |
| w32 | 1 | -0.024845 | -0.98 |

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 2 | -0.080102 | -2.627 |
| w18 | 1 | -0.055206 | -1.707 |
| w19 | 2 | -0.217398 | -10.097 |
| w20 | 3 | -0.058797 | -3.588 |
| w21 | 2 | -0.088778 | -3.295 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.079133 | -3.238 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.058065 | 1.082 |
| w27 | 0 | None | 0.0 |
| w28 | 1 | 0.084806 | 1.934 |
| w29 | 1 | -0.071739 | -1.877 |
| w30 | 1 | 0.008188 | -0.321 |
| w31 | 4 | 0.020325 | -0.201 |
| w32 | 4 | 0.264965 | 19.125 |

- AVAXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 2 | -0.060507 | -3.822 |
| w21 | 2 | -0.109819 | -3.802 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.03504 | -1.769 |
| w24 | 3 | 0.03303 | 6.398 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | -0.03994 | -4.147 |
| w27 | 0 | None | 0.0 |
| w28 | 2 | 0.003786 | -0.637 |
| w29 | 1 | -0.075648 | -1.986 |
| w30 | 1 | 0.03722 | 0.581 |
| w31 | 3 | -0.046271 | -2.874 |
| w32 | 1 | -0.14035 | -3.936 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 1 | -0.069958 | -1.964 |
| w3 | 0 | None | 0.0 |
| w4 | 1 | -0.02806 | -1.7 |
| w5 | 0 | None | 0.0 |
| w6 | 1 | 0.022471 | 2.104 |
| w7 | 2 | 0.035846 | 0.906 |
| w8 | 2 | -0.010122 | -1.417 |
| w9 | 3 | 0.009741 | -0.714 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 2 | 0.126496 | 4.771 |
| w13 | 3 | 0.104696 | 5.463 |
| w14 | 0 | None | 0.0 |
| w15 | 1 | 0.019016 | 1.637 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | 0.044742 | 1.819 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | 0.0905 | 2.231 |
| w20 | 1 | 0.031626 | 0.423 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | 0.027257 | 0.346 |
| w27 | 0 | None | 0.0 |
| w28 | 1 | 0.066963 | 1.568 |
| w29 | 2 | 0.087374 | 4.135 |
| w30 | 1 | -0.270436 | -8.619 |
| w31 | 1 | -0.054233 | -1.726 |
| w32 | 2 | 0.006748 | -0.288 |

