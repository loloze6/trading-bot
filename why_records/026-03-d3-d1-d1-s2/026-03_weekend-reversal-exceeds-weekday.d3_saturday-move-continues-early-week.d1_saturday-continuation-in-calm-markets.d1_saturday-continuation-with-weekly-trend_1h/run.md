# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h

- Plan: `../../../home/user/trading-bot/strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ADA, ATOM, ALGO, TRX, DOT as ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ADAUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 8 | 0.015917 | 7.052 |
| w14 | 4 | -0.007864 | 16.829 |
| w15 | 10 | -0.038341 | 10.998 |
| w16 | 0 | None | 0.0 |
| w17 | 13 | -0.010123 | 9.49 |
| w18 | 10 | 0.030473 | 0.174 |
| w19 | 13 | 0.04164 | 9.31 |
| w20 | 9 | -0.018137 | 2.895 |
| w21 | 14 | -0.022106 | -12.398 |
| w22 | 14 | -0.049729 | -4.866 |
| w23 | 14 | 0.006301 | 2.01 |
| w24 | 10 | 0.005338 | 9.092 |
| w25 | 4 | 0.012031 | 0.352 |
| w26 | 2 | 0.009307 | 2.152 |
| w27 | 12 | 0.018141 | 8.844 |
| w28 | 0 | None | 0.0 |
| w29 | 22 | 0.013961 | 0.677 |
| w30 | 12 | 0.015008 | -3.466 |
| w31 | 22 | -0.035837 | -10.704 |
| w32 | 10 | -0.010815 | 2.726 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 7 | -0.000828 | 3.734 |
| w16 | 0 | None | 0.0 |
| w17 | 8 | -0.005555 | -4.236 |
| w18 | 12 | 0.039701 | -5.733 |
| w19 | 16 | -0.011764 | 4.527 |
| w20 | 11 | 0.014748 | 6.689 |
| w21 | 20 | 0.005774 | -15.45 |
| w22 | 16 | -0.01671 | -4.446 |
| w23 | 19 | -0.008927 | -1.24 |
| w24 | 8 | -0.023469 | 8.452 |
| w25 | 2 | 0.007182 | -1.011 |
| w26 | 9 | 0.057453 | 4.069 |
| w27 | 14 | 0.010083 | -1.63 |
| w28 | 0 | None | 0.0 |
| w29 | 21 | -0.016345 | -15.905 |
| w30 | 8 | 0.030203 | 1.069 |
| w31 | 16 | 0.005765 | 5.959 |
| w32 | 16 | 0.001817 | 3.671 |

- ALGOUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 15 | 0.01825 | 4.212 |
| w18 | 4 | 0.024014 | 2.435 |
| w19 | 14 | 0.035524 | 8.803 |
| w20 | 12 | 0.041958 | -16.062 |
| w21 | 9 | 0.004199 | -8.561 |
| w22 | 19 | -0.026809 | -8.58 |
| w23 | 17 | -0.009509 | -7.827 |
| w24 | 10 | -0.009774 | 4.356 |
| w25 | 4 | -0.00718 | -0.791 |
| w26 | 10 | 0.052932 | 1.932 |
| w27 | 10 | 0.003903 | 8.851 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | 0.024529 | -3.901 |
| w30 | 16 | 0.033002 | -4.07 |
| w31 | 16 | -0.013299 | -10.126 |
| w32 | 12 | 0.008447 | -5.224 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16 (the coin's history is shorter than the plan's warm-up: 395 days asked); w17 (the coin's 1h history is shorter than the plan's warm-up: 9480 bars asked, 9418 before the window).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 19 | 0.029787 | -18.299 |
| w19 | 22 | -0.022738 | 1.831 |
| w20 | 1 | 0.017024 | 0.218 |
| w21 | 16 | 0.017469 | -7.662 |
| w22 | 11 | -0.000341 | -1.028 |
| w23 | 18 | -0.025625 | 4.736 |
| w24 | 19 | 0.019801 | -6.585 |
| w25 | 12 | 0.026307 | 20.546 |
| w26 | 20 | -0.000972 | 32.096 |
| w27 | 10 | -0.005538 | -13.746 |
| w28 | 2 | -0.012674 | -0.728 |
| w29 | 12 | 0.016942 | 3.465 |
| w30 | 20 | -0.009482 | -5.335 |
| w31 | 26 | -0.040333 | -18.952 |
| w32 | 18 | -0.0168 | 3.68 |

- DOTUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 19 | 0.003282 | -3.213 |
| w20 | 15 | 0.011799 | 9.27 |
| w21 | 14 | -0.004489 | -7.819 |
| w22 | 16 | -0.014335 | 0.678 |
| w23 | 12 | 0.012484 | -3.836 |
| w24 | 11 | 0.013762 | 13.073 |
| w25 | 2 | 0.001804 | -0.725 |
| w26 | 5 | 0.053715 | 2.151 |
| w27 | 11 | -0.001528 | -6.872 |
| w28 | 6 | 0.037158 | 5.35 |
| w29 | 24 | -0.005476 | -10.358 |
| w30 | 6 | 0.017179 | -2.018 |
| w31 | 6 | -0.042606 | 0.827 |
| w32 | 15 | -0.004321 | -1.558 |

