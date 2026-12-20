# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h

- Plan: `../../../../../03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ICP, CVX, QNT, MANA as ICPUSD, CVXUSD, QNTUSD, MANAUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ICPUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 15 | 0.006258 | -6.948 |
| w24 | 15 | -0.006134 | 0.687 |
| w25 | 0 | None | 0.0 |
| w26 | 11 | 0.00726 | 10.387 |
| w27 | 11 | 0.004765 | -2.824 |
| w28 | 12 | 0.012824 | -3.25 |
| w29 | 24 | -0.006241 | 4.568 |
| w30 | 3 | 0.004055 | -0.15 |
| w31 | 6 | -0.002388 | -0.542 |
| w32 | 8 | 0.003042 | 0.266 |

- CVXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 13 | 0.012853 | 2.267 |
| w24 | 8 | 0.018956 | 0.049 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.000602 | 4.442 |
| w27 | 8 | 0.015528 | -0.541 |
| w28 | 10 | 0.043895 | 2.599 |
| w29 | 21 | 0.016041 | -2.028 |
| w30 | 7 | -0.014947 | -7.357 |
| w31 | 15 | 0.005274 | -1.541 |
| w32 | 14 | -0.018096 | 1.057 |

- QNTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22 (the coin's history is shorter than the plan's warm-up: 395 days asked); w23 (the coin's 1h history is shorter than the plan's warm-up: 9480 bars asked, 9215 before the window).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 8 | 0.023734 | 11.118 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | 0.019519 | 0.786 |
| w27 | 10 | 0.013996 | -6.846 |
| w28 | 6 | 0.032417 | -1.827 |
| w29 | 23 | 0.01016 | -7.901 |
| w30 | 7 | 0.025382 | 3.128 |
| w31 | 18 | 0.011254 | -3.599 |
| w32 | 16 | 0.01311 | -7.41 |

- MANAUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 21 | 0.015858 | 0.153 |
| w20 | 11 | -0.020039 | 3.256 |
| w21 | 14 | 0.02599 | -8.053 |
| w22 | 9 | 0.065423 | 5.518 |
| w23 | 16 | 0.002682 | -5.136 |
| w24 | 10 | -0.002799 | 25.258 |
| w25 | 4 | -0.006927 | 6.032 |
| w26 | 10 | 0.051658 | 5.097 |
| w27 | 8 | 0.025563 | 5.606 |
| w28 | 0 | None | 0.0 |
| w29 | 21 | -0.005194 | -4.63 |
| w30 | 7 | 0.064116 | 2.287 |
| w31 | 17 | -0.043837 | -3.509 |
| w32 | 8 | -0.015308 | -1.054 |

