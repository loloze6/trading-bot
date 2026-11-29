# Backtest of 092-02_falling-market-spike-held-continues_1d

- Plan: `../../../../03_test_plan/night11_spike_run/plans/092-02_falling-market-spike-held-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, TRX, XMR, INJ, FIL, DOGE, AAVE, BCH, DOT, GRT, AVAX, LTC as XRPUSD, TRXUSD, XMRUSD, INJUSD, FILUSD, DOGEUSD, AAVEUSD, BCHUSD, DOTUSD, GRTUSD, AVAXUSD, LTCUSD; 1d bars; windows research_2016, data use 2
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 122 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 2 | 0.001829 | -0.617 |
| w8 | 2 | -0.000502 | -1.745 |
| w9 | 2 | 0.33653 | 23.146 |
| w10 | 2 | -0.048934 | -2.769 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | -0.062492 | -5.753 |
| w14 | 1 | 0.325806 | 17.585 |
| w15 | 1 | -0.022188 | -2.464 |
| w16 | 1 | -0.233722 | -8.097 |
| w17 | 4 | -0.023556 | -0.347 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 1 | -0.06273 | -2.624 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.076868 | -2.853 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | -0.056174 | -2.674 |
| w27 | 0 | None | 0.0 |
| w28 | 1 | 0.045761 | 1.61 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | -0.042044 | -2.585 |
| w32 | 1 | -0.081225 | -4.802 |

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | 0.033728 | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | 0.030242 | 1.345 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 1 | -0.013325 | -0.777 |
| w21 | 2 | -0.064769 | -2.504 |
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
| w6 | 2 | 0.097692 | 8.864 |
| w7 | 3 | 0.151368 | 10.833 |
| w8 | 1 | -0.073631 | -2.348 |
| w9 | 2 | 0.004024 | -0.904 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 3 | 0.052118 | 1.195 |
| w13 | 1 | 0.08098 | 6.432 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | 0.036009 | 1.874 |
| w18 | 1 | 0.076283 | 2.38 |
| w19 | 3 | -0.022572 | -2.636 |
| w20 | 2 | 0.043063 | 2.202 |
| w21 | 1 | 0.010231 | 0.135 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | -0.094542 | -3.507 |
| w26 | 1 | -0.062324 | -2.61 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | 0.043341 | 1.934 |
| w30 | 1 | 0.160383 | 8.62 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 1 | -0.161793 | -6.69 |
| w20 | 2 | -0.185031 | -15.323 |
| w21 | 0 | None | 0.0 |
| w22 | 1 | 0.021335 | 3.917 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.044178 | -2.132 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.101863 | 6.407 |
| w27 | 0 | None | 0.0 |
| w28 | 1 | 0.088754 | 3.198 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.002074 | -1.385 |
| w31 | 3 | -0.142483 | -7.354 |
| w32 | 1 | -0.001176 | 0.047 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 2 | -0.029031 | -1.364 |
| w18 | 1 | 0.147771 | 4.458 |
| w19 | 1 | 0.001319 | -0.133 |
| w20 | 0 | None | 0.0 |
| w21 | 1 | 0.083526 | 0.447 |
| w22 | 1 | -0.020553 | -1.056 |
| w23 | 2 | -0.022343 | -3.484 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | 0.000455 | -2.71 |
| w27 | 0 | None | 0.0 |
| w28 | 1 | 0.095639 | 1.777 |
| w29 | 1 | -0.041908 | -2.135 |
| w30 | 2 | -0.144691 | -13.281 |
| w31 | 2 | -0.028839 | -2.357 |
| w32 | 1 | -0.02092 | -1.089 |

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | 0.012476 | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 3 | 0.032128 | 2.792 |
| w18 | 1 | -0.069194 | -2.908 |
| w19 | 2 | 0.069585 | 3.516 |
| w20 | 1 | 0.032292 | 1.031 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.012679 | -1.014 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | 0.030834 | 0.848 |
| w27 | 0 | None | 0.0 |
| w28 | 2 | 0.085337 | 3.552 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | 0.045302 | 1.21 |
| w31 | 3 | 0.048265 | 3.016 |
| w32 | 1 | 0.014173 | 0.235 |

- AAVEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 1 | -0.031182 | -1.621 |
| w19 | 2 | 0.00723 | -0.274 |
| w20 | 1 | -0.070797 | -3.186 |
| w21 | 1 | 0.085919 | 3.732 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | 0.068175 | 1.987 |
| w24 | 2 | 0.040199 | 3.368 |
| w25 | 1 | 0.051232 | 2.738 |
| w26 | 2 | -0.019776 | -0.683 |
| w27 | 0 | None | 0.0 |
| w28 | 1 | 0.059525 | 0.97 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | -0.064912 | -2.813 |
| w31 | 3 | 0.071232 | 4.58 |
| w32 | 1 | 0.307816 | 17.149 |

- BCHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 3 | 0.15831 | 12.973 |
| w8 | 3 | -0.029756 | -3.118 |
| w9 | 5 | 0.311687 | 35.885 |
| w10 | 1 | 0.037181 | 2.102 |
| w11 | 1 | 0.094265 | 2.663 |
| w12 | 3 | 0.016475 | -0.811 |
| w13 | 2 | -0.024245 | -2.537 |
| w14 | 0 | None | 0.0 |
| w15 | 1 | 0.015122 | 0.851 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | 0.032547 | 1.737 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | 0.001616 | -1.036 |
| w20 | 2 | -0.097164 | -7.568 |
| w21 | 1 | -0.010268 | -0.689 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.06137 | -3.898 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.088312 | 3.02 |
| w27 | 0 | None | 0.0 |
| w28 | 2 | 0.080614 | 3.469 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | 0.033501 | 0.78 |
| w31 | 1 | 0.016108 | 0.177 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 2 | -0.006027 | -0.112 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 3 | 0.049461 | 1.579 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | 0.22113 | 19.07 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.02436 | -0.577 |
| w27 | 0 | None | 0.0 |
| w28 | 1 | 0.065224 | 0.806 |
| w29 | 1 | -0.058229 | -2.814 |
| w30 | 3 | -0.049614 | -4.539 |
| w31 | 3 | -0.060314 | -5.953 |
| w32 | 1 | -0.024845 | -0.894 |

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 2 | -0.080476 | -4.202 |
| w18 | 1 | -0.055206 | -2.664 |
| w19 | 2 | -0.217706 | -13.239 |
| w20 | 3 | -0.057797 | -5.256 |
| w21 | 2 | -0.092717 | -3.881 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.079133 | -3.646 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.061061 | 1.737 |
| w27 | 0 | None | 0.0 |
| w28 | 1 | 0.084806 | 1.946 |
| w29 | 1 | -0.071739 | -3.005 |
| w30 | 1 | 0.008188 | -0.384 |
| w31 | 3 | 0.021497 | -0.613 |
| w32 | 4 | 0.252542 | 22.745 |

- AVAXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 1 | -0.051916 | -2.682 |
| w21 | 2 | -0.071807 | -3.897 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.03733 | -2.114 |
| w24 | 3 | 0.051333 | 8.893 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | -0.030012 | -5.074 |
| w27 | 0 | None | 0.0 |
| w28 | 1 | 0.085207 | 2.959 |
| w29 | 1 | -0.075648 | -3.27 |
| w30 | 1 | 0.03722 | 0.808 |
| w31 | 3 | -0.04382 | -3.821 |
| w32 | 1 | -0.14035 | -5.784 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 1 | -0.069958 | -1.845 |
| w3 | 0 | None | 0.0 |
| w4 | 1 | -0.02806 | -1.7 |
| w5 | 0 | None | 0.0 |
| w6 | 1 | 0.022471 | 2.104 |
| w7 | 1 | 0.04115 | 1.241 |
| w8 | 2 | -0.033694 | -2.046 |
| w9 | 3 | -0.006042 | -1.882 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 2 | 0.125118 | 5.734 |
| w13 | 3 | 0.096226 | 7.656 |
| w14 | 0 | None | 0.0 |
| w15 | 1 | 0.019016 | 1.637 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | 0.044742 | 2.043 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | 0.039882 | 0.831 |
| w20 | 1 | 0.031626 | 0.645 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | 0.027257 | 0.619 |
| w27 | 0 | None | 0.0 |
| w28 | 1 | 0.066963 | 1.864 |
| w29 | 2 | 0.074645 | 4.001 |
| w30 | 1 | -0.270436 | -9.4 |
| w31 | 1 | -0.054233 | -2.294 |
| w32 | 2 | 0.009554 | -0.275 |

