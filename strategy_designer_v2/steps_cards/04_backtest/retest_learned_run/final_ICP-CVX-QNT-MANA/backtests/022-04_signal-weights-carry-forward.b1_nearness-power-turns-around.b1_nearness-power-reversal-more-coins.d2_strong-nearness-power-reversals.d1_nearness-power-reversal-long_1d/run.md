# Backtest of 022-04_signal-weights-carry-forward.b1_nearness-power-turns-around.b1_nearness-power-reversal-more-coins.d2_strong-nearness-power-reversals.d1_nearness-power-reversal-long_1d

- Plan: `../../../../../03_test_plan/retest_learned_run/plans/022-04_signal-weights-carry-forward.b1_nearness-power-turns-around.b1_nearness-power-reversal-more-coins.d2_strong-nearness-power-reversals.d1_nearness-power-reversal-long_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ICP, CVX, QNT, MANA as ICPUSD, CVXUSD, QNTUSD, MANAUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ICPUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26, w27, w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 4 | -0.037962 | -2.184 |
| w32 | 13 | 0.256005 | 33.435 |

- CVXUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 17 | 0.130644 | 2.573 |
| w31 | 49 | -0.240037 | -22.096 |
| w32 | 27 | 0.138315 | 29.498 |

- QNTUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26, w27, w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 22 | -0.057138 | -15.979 |
| w32 | 38 | -0.172963 | -30.301 |

- MANAUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 33 | 0.136886 | -18.909 |
| w27 | 10 | 0.020078 | 4.386 |
| w28 | 25 | 0.082226 | -1.023 |
| w29 | 1 | -0.081022 | -0.814 |
| w30 | 4 | -0.035267 | -5.193 |
| w31 | 5 | -0.190998 | -6.144 |
| w32 | 27 | -0.112438 | -29.095 |

