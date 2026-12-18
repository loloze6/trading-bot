# Backtest of 031-01.g1.g1.g2_volatile-weekends-follow-trend_1d

- Plan: `../../../../../03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2_volatile-weekends-follow-trend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ICP, CVX, QNT, MANA as ICPUSD, CVXUSD, QNTUSD, MANAUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ICPUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 3 | -0.009443 | 4.563 |
| w22 | 10 | -0.011654 | 1.506 |
| w23 | 5 | -0.057302 | -1.479 |
| w24 | 29 | 0.378525 | 144.563 |
| w25 | 14 | 0.017527 | -3.535 |
| w26 | 16 | -0.068504 | 2.172 |
| w27 | 15 | 0.014953 | 5.825 |
| w28 | 6 | -0.03551 | 3.805 |
| w29 | 12 | -0.039254 | -6.627 |
| w30 | 9 | 0.067825 | -16.77 |
| w31 | 3 | 0.06411 | 2.02 |
| w32 | 12 | -0.184437 | -21.064 |

- CVXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 12 | 0.036464 | -3.783 |
| w21 | 7 | 0.041389 | -8.429 |
| w22 | 5 | 0.110617 | 8.514 |
| w23 | 11 | -0.058067 | -5.705 |
| w24 | 13 | 0.001194 | 12.028 |
| w25 | 18 | 0.055477 | -3.021 |
| w26 | 11 | -0.027908 | 1.127 |
| w27 | 11 | 0.131607 | 56.894 |
| w28 | 5 | -0.071367 | 2.291 |
| w29 | 8 | 0.160502 | 17.507 |
| w30 | 6 | -0.047845 | -13.229 |
| w31 | 7 | 0.023071 | 1.265 |
| w32 | 14 | 0.048502 | -2.903 |

- QNTUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 9 | 0.064885 | 9.887 |
| w22 | 8 | -0.083893 | -1.681 |
| w23 | 6 | -0.073303 | -5.902 |
| w24 | 18 | 0.068178 | -8.165 |
| w25 | 14 | -0.21517 | -13.255 |
| w26 | 14 | -0.049226 | -4.55 |
| w27 | 17 | 0.144467 | -10.094 |
| w28 | 5 | -0.144578 | -0.811 |
| w29 | 7 | 0.0377 | 4.495 |
| w30 | 16 | -0.117624 | -22.143 |
| w31 | 5 | 0.016111 | -2.47 |
| w32 | 15 | -0.245614 | -20.965 |

- MANAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 14 | 0.141794 | 20.678 |
| w17 | 3 | 0.126199 | 11.304 |
| w18 | 13 | 0.435961 | 50.689 |
| w19 | 4 | -0.059204 | 0.257 |
| w20 | 7 | -0.203601 | -9.653 |
| w21 | 6 | 0.043924 | 3.991 |
| w22 | 7 | 0.098014 | 28.485 |
| w23 | 7 | 0.1716 | 11.984 |
| w24 | 15 | 0.120965 | 27.828 |
| w25 | 17 | 0.158219 | 10.702 |
| w26 | 14 | -0.036762 | 8.513 |
| w27 | 13 | 0.22008 | 65.327 |
| w28 | 9 | 0.036118 | 4.724 |
| w29 | 11 | 0.036022 | 3.735 |
| w30 | 7 | -0.04491 | -13.121 |
| w31 | 11 | -8.5e-05 | -1.773 |
| w32 | 5 | -0.004817 | -3.317 |

