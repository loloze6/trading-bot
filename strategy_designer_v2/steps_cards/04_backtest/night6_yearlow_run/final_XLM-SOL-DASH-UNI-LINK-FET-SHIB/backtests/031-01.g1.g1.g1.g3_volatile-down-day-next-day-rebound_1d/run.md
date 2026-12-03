# Backtest of 031-01.g1.g1.g1.g3_volatile-down-day-next-day-rebound_1d

- Plan: `../../../../../03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g1.g3_volatile-down-day-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM, SOL, DASH, UNI, LINK, FET, SHIB as XLMUSD, SOLUSD, DASHUSD, UNIUSD, LINKUSD, FETUSD, SHIBUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 7 | 0.009446 | -0.848 |
| w12 | 7 | -0.069532 | -6.162 |
| w13 | 15 | 0.082999 | 1.253 |
| w14 | 0 | None | 0.0 |
| w15 | 23 | 0.237512 | 34.515 |
| w16 | 11 | -0.067041 | -3.226 |
| w17 | 12 | 0.12392 | 7.753 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 12 | 0.148583 | 8.392 |
| w21 | 10 | 0.321827 | 14.896 |
| w22 | 0 | None | 0.0 |
| w23 | 11 | -0.070704 | -2.301 |
| w24 | 2 | 0.079586 | 0.342 |
| w25 | 22 | 0.226045 | 18.178 |
| w26 | 3 | 0.079908 | 1.831 |
| w27 | 15 | -0.021798 | 7.103 |
| w28 | 21 | 0.111801 | 2.448 |
| w29 | 5 | -0.020481 | -1.026 |
| w30 | 0 | None | 0.0 |
| w31 | 11 | -0.037832 | -2.549 |
| w32 | 10 | -0.00249 | -0.213 |

- SOLUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 13 | -0.000427 | 5.655 |
| w25 | 20 | 0.110979 | 11.853 |
| w26 | 1 | 0.070722 | 2.074 |
| w27 | 0 | None | 0.0 |
| w28 | 20 | 0.039893 | 0.881 |
| w29 | 3 | 0.07534 | 3.741 |
| w30 | 9 | 0.001466 | -1.046 |
| w31 | 8 | 0.178353 | 9.761 |
| w32 | 0 | None | 0.0 |

- DASHUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 1 | 0.081218 | 1.516 |
| w13 | 18 | 0.046426 | 5.604 |
| w14 | 0 | None | 0.0 |
| w15 | 14 | 0.020221 | 1.044 |
| w16 | 20 | -0.050147 | -1.99 |
| w17 | 21 | 0.173842 | 13.578 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 7 | 0.068676 | 2.326 |
| w21 | 8 | 0.227641 | 12.062 |
| w22 | 7 | 0.069164 | 2.95 |
| w23 | 6 | 0.038267 | -0.116 |
| w24 | 2 | -0.006849 | -0.656 |
| w25 | 34 | 0.08925 | 4.584 |
| w26 | 0 | None | 0.0 |
| w27 | 20 | -0.068287 | -0.508 |
| w28 | 12 | -0.109325 | -9.352 |
| w29 | 0 | None | 0.0 |
| w30 | 29 | -0.116424 | -4.361 |
| w31 | 9 | -0.079998 | -3.868 |
| w32 | 0 | None | 0.0 |

- UNIUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 10 | -0.052785 | -1.747 |
| w25 | 33 | -0.005023 | -1.314 |
| w26 | 17 | 0.052482 | 3.162 |
| w27 | 13 | -0.081057 | -3.335 |
| w28 | 3 | 0.065507 | 1.388 |
| w29 | 16 | -0.094663 | -4.895 |
| w30 | 18 | -0.044014 | -3.929 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LINKUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days); w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 15 | 0.084854 | 5.034 |
| w21 | 7 | 0.215839 | 11.09 |
| w22 | 0 | None | 0.0 |
| w23 | 8 | -0.016449 | -1.014 |
| w24 | 20 | 0.038411 | 9.159 |
| w25 | 19 | 0.289348 | 29.754 |
| w26 | 5 | 0.282778 | 10.345 |
| w27 | 24 | -0.053685 | 0.45 |
| w28 | 16 | -0.021498 | -4.449 |
| w29 | 6 | 0.215326 | 12.421 |
| w30 | 12 | -0.039947 | -4.153 |
| w31 | 3 | 0.027604 | 0.204 |
| w32 | 0 | None | 0.0 |

- FETUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 3 | -0.014417 | -0.7 |
| w28 | 4 | -0.058505 | -5.617 |
| w29 | 0 | None | 0.0 |
| w30 | 22 | -0.084353 | -14.892 |
| w31 | 7 | -0.010696 | -0.809 |
| w32 | 8 | -0.089299 | -6.643 |

- SHIBUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 3 | -0.046373 | -2.514 |
| w27 | 21 | -0.046049 | -2.07 |
| w28 | 1 | 0.131935 | 1.32 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | 0.003129 | -2.294 |
| w31 | 8 | -0.016294 | -1.39 |
| w32 | 19 | -0.043612 | -6.658 |

