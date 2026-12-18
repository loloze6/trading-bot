# Backtest of 074-01.b1.d2_run-break-fade-steep-slide_1d

- Plan: `../../../../../03_test_plan/night9_fallcalmfade_run/plans/074-01.b1.d2_run-break-fade-steep-slide_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ICP, CVX, QNT, MANA as ICPUSD, CVXUSD, QNTUSD, MANAUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ICPUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 12 | 0.002084 | -1.551 |
| w22 | 5 | 0.139379 | 3.085 |
| w23 | 9 | -0.178872 | -10.807 |
| w24 | 7 | 0.040108 | -4.111 |
| w25 | 0 | None | 0.0 |
| w26 | 15 | 0.009214 | -2.981 |
| w27 | 2 | 0.025482 | 0.158 |
| w28 | 13 | 0.02622 | 1.25 |
| w29 | 3 | 0.047001 | 1.005 |
| w30 | 10 | -0.103446 | -14.618 |
| w31 | 14 | -0.093133 | -8.028 |
| w32 | 5 | -0.040935 | -4.176 |

- CVXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 11 | 0.096402 | 8.984 |
| w21 | 12 | 0.011231 | -0.378 |
| w22 | 4 | -0.019255 | -1.443 |
| w23 | 14 | -0.059615 | -6.502 |
| w24 | 7 | 0.006917 | -2.805 |
| w25 | 7 | 0.056102 | 2.423 |
| w26 | 7 | 0.041512 | 1.634 |
| w27 | 10 | -0.04037 | -16.735 |
| w28 | 10 | -0.068115 | -4.732 |
| w29 | 3 | 0.00083 | -0.765 |
| w30 | 18 | -0.144792 | -11.525 |
| w31 | 5 | -0.036365 | -3.346 |
| w32 | 11 | 0.015829 | -3.684 |

- QNTUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 4 | 0.015848 | 0.058 |
| w22 | 6 | 0.074347 | 1.974 |
| w23 | 5 | 0.094265 | 4.411 |
| w24 | 6 | -0.074727 | -17.063 |
| w25 | 2 | 0.010866 | -0.274 |
| w26 | 18 | -0.024713 | -4.749 |
| w27 | 2 | -0.154649 | -9.553 |
| w28 | 10 | 0.15755 | 10.705 |
| w29 | 0 | -0.072236 | 0.0 |
| w30 | 15 | -0.045271 | -7.49 |
| w31 | 8 | -0.024188 | -3.099 |
| w32 | 7 | -0.028291 | -6.604 |

- MANAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 11 | -0.055719 | -3.655 |
| w18 | 1 | -0.026956 | -2.943 |
| w19 | 11 | 0.029975 | 3.503 |
| w20 | 8 | 0.026921 | 9.555 |
| w21 | 19 | 0.041931 | 2.149 |
| w22 | 3 | 0.094671 | 2.788 |
| w23 | 11 | -0.023332 | -1.625 |
| w24 | 5 | -0.032057 | -6.581 |
| w25 | 2 | 0.05113 | 0.705 |
| w26 | 15 | 0.067338 | 4.787 |
| w27 | 2 | -0.023007 | -1.674 |
| w28 | 8 | -0.135326 | -9.256 |
| w29 | 3 | -0.030855 | -1.498 |
| w30 | 14 | -0.039262 | -1.424 |
| w31 | 14 | -0.0626 | -5.741 |
| w32 | 7 | 0.085224 | 3.837 |

