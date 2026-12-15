# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h

- Plan: `../../../home/user/trading-bot/strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: FIL, GRT, TAO, DOGE, PEPE as FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- FILUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 16 | 0.030281 | 20.317 |
| w20 | 3 | 0.003382 | 1.378 |
| w21 | 10 | 0.003388 | -13.077 |
| w22 | 4 | -0.022001 | -3.549 |
| w23 | 11 | 0.019557 | 4.626 |
| w24 | 10 | 0.025695 | 10.778 |
| w25 | 2 | 0.007462 | 16.507 |
| w26 | 10 | 0.065233 | -3.491 |
| w27 | 16 | 0.02141 | -0.797 |
| w28 | 8 | 0.013691 | 1.378 |
| w29 | 23 | -0.011419 | -11.049 |
| w30 | 7 | 0.015882 | 2.859 |
| w31 | 6 | -0.027339 | 1.469 |
| w32 | 12 | -0.011136 | -6.664 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 10 | 0.002226 | -3.649 |
| w21 | 19 | -0.015751 | -17.994 |
| w22 | 10 | -0.034046 | -0.57 |
| w23 | 13 | -0.000562 | 9.539 |
| w24 | 10 | 0.030477 | 3.982 |
| w25 | 4 | 0.041367 | 5.245 |
| w26 | 6 | 0.059461 | 4.569 |
| w27 | 14 | 0.023295 | 25.455 |
| w28 | 10 | 0.04054 | 3.386 |
| w29 | 20 | -0.009122 | -7.531 |
| w30 | 6 | 0.012969 | -4.489 |
| w31 | 18 | -0.034434 | -2.838 |
| w32 | 14 | -0.003096 | 1.364 |

- TAOUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 9 | 0.01625 | 3.923 |
| w31 | 7 | 0.010429 | 9.921 |
| w32 | 14 | 0.006353 | 4.658 |

- DOGEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 395 days asked); w17 (the coin's 1h history is shorter than the plan's warm-up: 9480 bars asked, 9315 before the window).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 15 | 0.019873 | -12.814 |
| w19 | 21 | 0.036443 | -7.04 |
| w20 | 10 | 0.032175 | 12.066 |
| w21 | 10 | -0.007523 | -5.002 |
| w22 | 14 | 0.004032 | 16.931 |
| w23 | 16 | 0.004947 | -0.836 |
| w24 | 11 | 0.020998 | 10.382 |
| w25 | 6 | 0.001357 | 7.427 |
| w26 | 2 | -0.016558 | -0.809 |
| w27 | 5 | -0.001169 | -4.683 |
| w28 | 12 | -0.002114 | -4.833 |
| w29 | 20 | 0.013995 | -6.311 |
| w30 | 6 | 0.002612 | -2.359 |
| w31 | 27 | 0.010314 | -6.476 |
| w32 | 12 | 0.007184 | -7.322 |

- PEPEUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 12 | 0.006831 | -0.804 |
| w28 | 22 | 0.109719 | 7.617 |
| w29 | 19 | 0.00821 | -1.788 |
| w30 | 11 | 0.022029 | 0.38 |
| w31 | 16 | -0.013659 | -6.851 |
| w32 | 18 | 0.006588 | -1.037 |

