# Backtest of 067-02.b1.b1.d3_calm-choppy-month-rise-continues_1d

- Plan: `../../../../../03_test_plan/replay_night9_chopmonth_run/plans/067-02.b1.b1.d3_calm-choppy-month-rise-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM, SOL, DASH, UNI, LINK, FET, SHIB as XLMUSD, SOLUSD, DASHUSD, UNIUSD, LINKUSD, FETUSD, SHIBUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 10 | 0.119512 | 30.948 |
| w14 | 0 | None | 0.0 |
| w15 | 17 | -0.015178 | 38.333 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 42 | -0.048936 | -18.926 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | 0.01945 | 9.569 |
| w23 | 28 | -0.0271 | 22.136 |
| w24 | 9 | -0.042901 | -2.319 |
| w25 | 15 | 0.036872 | 28.802 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | 0.072237 | 56.27 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | 0.051713 | 16.284 |
| w30 | 7 | 0.115895 | 13.317 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.493088 | -0.895 |

- SOLUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 13 | -0.03221 | -10.841 |
| w27 | 40 | -0.070628 | 7.519 |
| w28 | 0 | None | 0.0 |
| w29 | 22 | -0.062455 | -6.684 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | 0.135609 | 25.293 |

- DASHUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 0 | None | 0.0 |
| w14 | 2 | 0.047433 | 16.187 |
| w15 | 2 | -0.027683 | -8.832 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 28 | -0.087113 | -14.473 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 9 | -0.059789 | -7.043 |
| w22 | 19 | -0.099503 | -9.751 |
| w23 | 0 | None | 0.0 |
| w24 | 15 | -0.224646 | -23.632 |
| w25 | 20 | 0.144018 | 24.057 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.129957 | 59.879 |
| w28 | 0 | None | 0.0 |
| w29 | 21 | -0.227021 | -19.948 |
| w30 | 11 | -0.069872 | -41.43 |
| w31 | 0 | None | 0.0 |
| w32 | 21 | -0.031406 | 4.326 |

- UNIUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 4 | 0.033716 | 12.915 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 20 | -0.109565 | 12.021 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | 0.064094 | 4.351 |
| w31 | 0 | None | 0.0 |
| w32 | 19 | -0.002143 | 3.885 |

- LINKUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days); w13, w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 31 | -0.221969 | -20.478 |
| w22 | 37 | -0.102796 | -10.37 |
| w23 | 22 | 0.029407 | 11.443 |
| w24 | 3 | -0.064408 | -0.583 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.075703 | 36.258 |
| w28 | 0 | None | 0.0 |
| w29 | 18 | 0.064345 | 24.682 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | 0.125845 | 29.493 |

- FETUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26, w27 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 7 | -0.05593 | -2.421 |
| w29 | 24 | -0.066868 | -11.651 |
| w30 | 15 | -0.072831 | 35.836 |
| w31 | 0 | None | 0.0 |
| w32 | 12 | -0.080702 | -13.888 |

- SHIBUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 9 | 0.106161 | 15.356 |
| w28 | 0 | None | 0.0 |
| w29 | 17 | -0.117362 | -14.075 |
| w30 | 13 | -0.16948 | -24.058 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | -0.150941 | -12.91 |

