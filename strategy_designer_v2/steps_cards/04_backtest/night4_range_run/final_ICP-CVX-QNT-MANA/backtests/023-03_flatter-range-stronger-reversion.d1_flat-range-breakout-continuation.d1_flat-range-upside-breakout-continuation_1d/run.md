# Backtest of 023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d

- Plan: `../../../../../03_test_plan/night4_range_run/plans/023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ICP, CVX, QNT, MANA as ICPUSD, CVXUSD, QNTUSD, MANAUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ICPUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 12 | -0.16343 | -28.037 |
| w22 | 34 | 0.127835 | 33.991 |
| w23 | 11 | -0.248195 | -19.05 |
| w24 | 45 | 0.224904 | 119.966 |
| w25 | 38 | -0.019107 | -11.319 |
| w26 | 15 | 0.066118 | -1.105 |
| w27 | 29 | 0.078202 | 21.162 |
| w28 | 10 | -0.163736 | -14.55 |
| w29 | 29 | -0.040938 | -14.403 |
| w30 | 21 | 0.245187 | 32.984 |
| w31 | 34 | -0.023005 | -9.61 |
| w32 | 24 | -0.01646 | 5.927 |

- CVXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 40 | -0.03939 | -29.861 |
| w21 | 15 | -0.014556 | -15.114 |
| w22 | 27 | 0.115899 | 26.984 |
| w23 | 17 | 0.041752 | -11.735 |
| w24 | 30 | -0.020716 | 10.302 |
| w25 | 21 | 0.197984 | 20.473 |
| w26 | 24 | -0.093623 | -21.614 |
| w27 | 17 | 0.086741 | 54.464 |
| w28 | 19 | 0.027127 | 0.509 |
| w29 | 28 | 0.127458 | 26.0 |
| w30 | 12 | -0.069774 | -26.629 |
| w31 | 28 | -0.203943 | -23.59 |
| w32 | 40 | 0.124916 | 20.786 |

- QNTUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 24 | -0.001881 | 15.382 |
| w22 | 26 | -0.044946 | -3.269 |
| w23 | 17 | -0.12047 | -27.096 |
| w24 | 34 | 0.057199 | 29.531 |
| w25 | 28 | -0.017852 | 1.724 |
| w26 | 26 | -0.066945 | -21.832 |
| w27 | 33 | 0.077591 | 33.478 |
| w28 | 22 | -0.127104 | -18.117 |
| w29 | 44 | 0.062718 | 10.983 |
| w30 | 26 | -0.135383 | -13.405 |
| w31 | 23 | -0.071902 | -17.119 |
| w32 | 22 | -0.057341 | -13.578 |

- MANAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 54 | -0.057832 | 86.684 |
| w17 | 35 | -0.020656 | -2.627 |
| w18 | 30 | -0.114224 | 23.399 |
| w19 | 22 | -0.037294 | -14.508 |
| w20 | 27 | -0.0176 | -11.183 |
| w21 | 18 | -0.120323 | -48.59 |
| w22 | 36 | 0.216133 | 50.511 |
| w23 | 11 | -0.052653 | -20.778 |
| w24 | 42 | 0.012337 | 27.034 |
| w25 | 25 | 0.022063 | -2.171 |
| w26 | 31 | -0.095502 | -28.679 |
| w27 | 30 | 0.110529 | 26.892 |
| w28 | 16 | 0.060236 | 2.418 |
| w29 | 22 | 0.044452 | 1.985 |
| w30 | 15 | 0.108453 | -8.13 |
| w31 | 34 | 0.032891 | -4.105 |
| w32 | 26 | -0.026812 | 10.534 |

