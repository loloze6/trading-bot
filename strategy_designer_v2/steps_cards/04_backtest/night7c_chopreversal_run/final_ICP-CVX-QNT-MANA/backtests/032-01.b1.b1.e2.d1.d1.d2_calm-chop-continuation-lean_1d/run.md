# Backtest of 032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d

- Plan: `../../../../../03_test_plan/night7c_chopreversal_run/plans/032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ICP, CVX, QNT, MANA as ICPUSD, CVXUSD, QNTUSD, MANAUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ICPUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 182 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 31 | 0.112435 | 12.617 |
| w23 | 29 | -0.044102 | -2.875 |
| w24 | 25 | 0.013361 | 106.25 |
| w25 | 34 | 0.066912 | -13.322 |
| w26 | 28 | 0.017265 | 13.198 |
| w27 | 42 | -0.075098 | -15.485 |
| w28 | 40 | -0.104789 | 5.182 |
| w29 | 42 | -0.017731 | -39.064 |
| w30 | 28 | 0.305071 | -6.952 |
| w31 | 27 | -0.085381 | -26.046 |
| w32 | 37 | 0.044253 | -14.271 |

- CVXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 182 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 41 | -0.085837 | -15.305 |
| w22 | 29 | -0.002536 | 5.032 |
| w23 | 39 | -0.115614 | 14.009 |
| w24 | 29 | 0.009641 | 15.338 |
| w25 | 21 | 0.019974 | 34.827 |
| w26 | 33 | -0.132589 | -47.254 |
| w27 | 33 | 0.045208 | 2.296 |
| w28 | 35 | -0.035642 | -0.222 |
| w29 | 34 | 0.044198 | -0.539 |
| w30 | 40 | -0.139257 | -35.121 |
| w31 | 35 | -0.149249 | -27.696 |
| w32 | 37 | 0.030392 | 30.375 |

- QNTUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 182 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 26 | 0.052439 | -5.441 |
| w23 | 49 | -0.118428 | -18.813 |
| w24 | 27 | 0.109316 | 0.196 |
| w25 | 35 | 0.038551 | -2.202 |
| w26 | 37 | 0.013916 | 26.347 |
| w27 | 35 | -0.025147 | -13.005 |
| w28 | 40 | -0.270873 | -17.178 |
| w29 | 39 | -0.044562 | -8.43 |
| w30 | 42 | 0.015409 | -0.601 |
| w31 | 33 | -0.164111 | -25.365 |
| w32 | 40 | -0.198199 | -40.576 |

- MANAUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 182 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 41 | -0.019518 | -7.812 |
| w18 | 26 | -0.049067 | 84.686 |
| w19 | 25 | -0.055348 | 5.421 |
| w20 | 35 | -0.078042 | -9.687 |
| w21 | 27 | 0.107541 | 49.636 |
| w22 | 29 | 0.118674 | 53.332 |
| w23 | 33 | 0.070819 | 51.999 |
| w24 | 31 | 0.002116 | 26.829 |
| w25 | 34 | -0.023629 | -6.163 |
| w26 | 34 | -0.049124 | 8.039 |
| w27 | 38 | 0.005786 | 8.206 |
| w28 | 45 | -0.041913 | 12.804 |
| w29 | 30 | -0.042433 | -23.161 |
| w30 | 29 | 0.023872 | -23.14 |
| w31 | 30 | -0.122377 | -12.926 |
| w32 | 30 | 0.01652 | -27.212 |

