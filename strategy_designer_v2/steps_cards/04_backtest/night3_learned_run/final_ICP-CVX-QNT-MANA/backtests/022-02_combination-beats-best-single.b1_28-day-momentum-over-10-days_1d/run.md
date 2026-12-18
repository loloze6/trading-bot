# Backtest of 022-02_combination-beats-best-single.b1_28-day-momentum-over-10-days_1d

- Plan: `../../../../../03_test_plan/night3_learned_run/plans/022-02_combination-beats-best-single.b1_28-day-momentum-over-10-days_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ICP, CVX, QNT, MANA as ICPUSD, CVXUSD, QNTUSD, MANAUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ICPUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 46 | -0.184328 | 2.941 |
| w22 | 32 | 0.012667 | 2.069 |
| w23 | 46 | -0.088547 | 8.069 |
| w24 | 44 | 0.173294 | 201.212 |
| w25 | 34 | 0.013518 | -1.668 |
| w26 | 43 | -0.071789 | -3.881 |
| w27 | 37 | -0.076817 | 12.015 |
| w28 | 43 | -0.189181 | 7.136 |
| w29 | 33 | -0.231197 | -17.094 |
| w30 | 41 | -0.081005 | -31.209 |
| w31 | 34 | -0.114578 | -28.695 |
| w32 | 44 | 0.035864 | -22.549 |

- CVXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 32 | 0.087441 | 39.673 |
| w21 | 36 | -0.066141 | -7.251 |
| w22 | 33 | 0.055736 | 18.475 |
| w23 | 51 | -0.066559 | 10.758 |
| w24 | 42 | -0.030204 | -26.035 |
| w25 | 38 | 0.109553 | 2.875 |
| w26 | 35 | -0.229575 | -38.112 |
| w27 | 39 | 0.120316 | 54.19 |
| w28 | 35 | -0.025235 | 6.916 |
| w29 | 35 | 0.055723 | -19.73 |
| w30 | 40 | -0.083804 | 4.535 |
| w31 | 42 | -0.103752 | -23.53 |
| w32 | 38 | 0.16336 | 92.535 |

- QNTUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 33 | 0.040353 | -3.739 |
| w22 | 38 | -0.002106 | -2.653 |
| w23 | 38 | -0.206802 | -25.002 |
| w24 | 46 | 0.04759 | 2.724 |
| w25 | 48 | -0.015911 | -18.58 |
| w26 | 52 | -0.177524 | 6.556 |
| w27 | 40 | -0.017025 | 34.974 |
| w28 | 32 | -0.177822 | 1.868 |
| w29 | 47 | 0.031922 | 13.376 |
| w30 | 43 | -0.144749 | -48.514 |
| w31 | 48 | -0.106377 | -32.438 |
| w32 | 62 | -0.20215 | -34.423 |

- MANAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 39 | -0.109922 | 92.181 |
| w17 | 38 | -0.021325 | 0.461 |
| w18 | 27 | 0.154074 | 126.707 |
| w19 | 35 | -0.097823 | 15.556 |
| w20 | 38 | -0.024848 | 0.266 |
| w21 | 37 | -0.14331 | 40.982 |
| w22 | 30 | 0.032212 | 6.36 |
| w23 | 40 | -0.080267 | 7.812 |
| w24 | 36 | 0.00866 | 12.154 |
| w25 | 36 | 0.092307 | 25.163 |
| w26 | 43 | -0.139334 | -24.931 |
| w27 | 36 | -0.03891 | 55.041 |
| w28 | 36 | -0.038872 | -3.795 |
| w29 | 44 | -0.038265 | -18.941 |
| w30 | 35 | -0.040243 | -0.486 |
| w31 | 42 | -0.095187 | -26.498 |
| w32 | 45 | -0.026324 | -22.241 |

