# Backtest of 032-02.b1.e2_tight-range-breakouts-continue_1d

- Plan: `../../../../../03_test_plan/night7c_rangefail_run/plans/032-02.b1.e2_tight-range-breakouts-continue_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ICP, CVX, QNT, MANA as ICPUSD, CVXUSD, QNTUSD, MANAUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ICPUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 5 | -0.109831 | -1.44 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.026782 | 9.706 |
| w25 | 2 | 0.060298 | 0.29 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.059837 | -1.889 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.035001 | -5.44 |
| w30 | 0 | 0.126391 | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | -0.165309 | -4.487 |

- CVXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | 0.035359 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | 0.021245 | -0.983 |
| w25 | 0 | -0.123129 | 0.0 |
| w26 | 2 | 0.132694 | 0.121 |
| w27 | 0 | -0.150223 | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | 0.085754 | 0.728 |
| w30 | 0 | None | 0.0 |
| w31 | 1 | -0.205155 | -1.384 |
| w32 | 2 | 0.005066 | 0.685 |

- QNTUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 2 | -0.017752 | 4.346 |
| w22 | 2 | 0.045711 | 1.976 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.036688 | 0.761 |
| w25 | 1 | 0.001547 | -1.665 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.050704 | 0.542 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.196577 | -7.068 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- MANAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 8 | 0.026114 | 2.835 |
| w17 | 1 | -0.084045 | -1.972 |
| w18 | 2 | 0.792325 | 4.707 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | 0.280923 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | -0.042591 | 1.443 |
| w25 | 4 | 0.050869 | 4.965 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.065513 | 16.398 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | 0.065368 | 0.0 |
| w30 | 1 | -0.087171 | -7.159 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

