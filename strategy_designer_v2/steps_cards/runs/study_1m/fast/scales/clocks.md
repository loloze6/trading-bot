# Hours kept, every clock (`clocks.py`), days to 2021

**A. Kraken / Binance** (15min: Binance)

| Pattern | t, usual clock | t, every clock | One bar late | Per dollar, bps | Sharpe at double cost | t beyond holding | Added to the bot's Sharpe | Of 2 % a day |
|---|---|---|---|---|---|---|---|---|
| run_break_fade, every 1h | 1.59 / 2.03 | 0.21 / 0.38 | -0.14 / 0.24 | 4.8 / -3.0 | -0.21 / -0.16 | 1.35 / 1.22 | -0.74 / -0.85 | 0.1 % / 0.2 % |
| heavy_low_close, every 1h | 2.45 / 2.26 | 3.55 / 2.77 | 2.86 / 2.75 | 114.3 / 111.7 | 1.33 / 1.27 | 2.25 / 2.27 | -0.03 / -0.21 | 3.5 % / 4.4 % |
| wide_low_close, every 1h | 3.36 / 3.31 | 4.28 / 2.51 | 3.48 / 2.46 | 100.1 / 79.4 | 1.58 / 1.06 | 2.47 / 1.81 | -0.06 / -0.12 | 4.7 % / 3.2 % |
| wide_low_agit, every 1h | 2.79 / 2.53 | 3.88 / 2.0 | 3.44 / 2.01 | 139.5 / 94.7 | 1.5 / 0.89 | 2.44 / 1.36 | -0.24 / -0.41 | 4.0 % / 2.4 % |
| agit_down_bar, every 1h | 2.61 / 2.19 | 3.5 / 2.25 | 3.11 / 2.22 | 109.6 / 95.8 | 1.31 / 1.0 | 2.3 / 1.47 | -0.16 / -0.17 | 2.6 % / 2.2 % |
| packed_fall, every 1h | 0.37 / 0.49 | -0.3 / -0.09 | -0.64 / -0.16 | -46.6 / 30.5 | -0.14 / -0.06 | -1.45 / -0.74 | -0.78 / -0.55 | None / None |
| calm_slide, every 1h | -0.74 / 0.0 | -0.34 / 0.64 | -0.78 / 0.63 | -111.1 / -131.3 | -0.16 / 0.3 | 1.39 / 1.94 | -0.18 / -0.31 | None / 0.4 % |
| flat_after_rise, every 1h | 4.52 / 2.86 | 5.26 / 2.9 | 4.37 / 2.86 | 529.0 / 489.4 | 2.11 / 1.39 | 2.13 / 2.07 | -0.12 / -0.07 | 5.3 % / 4.5 % |
| heavy_breakout, every 1h | 5.69 / 3.84 | 6.43 / 3.88 | 6.65 / 4.01 | 56.0 / 49.3 | 2.13 / 1.4 | 4.52 / 3.32 | 0.1 / 0.23 | 13.4 % / 7.8 % |
| heavy_up_rising, every 1h | 4.85 / 2.98 | 5.68 / 3.38 | 5.28 / 3.33 | 84.7 / 78.7 | 2.04 / 1.38 | 3.33 / 2.71 | 0.0 / 0.1 | 7.8 % / 5.9 % |
| heavy_breakout, every 15min | 3.84 | 3.78 | 3.84 | 48.4 | 1.33 | 3.14 | 0.19 | 8.9 % |
| heavy_up_rising, every 15min | 2.98 | 3.44 | 3.45 | 81.1 | 1.41 | 2.71 | 0.12 | 6.3 % |

**B. Lift: a 4h bar up by 2 usual moves, followed 16 h**

| Reading | Coins | t | One bar late | Per dollar, bps | Sharpe at double cost | 2018, 19, 20, 21 | Of 2 % a day |
|---|---|---|---|---|---|---|---|
| long only, 2 usual, 4 bars | our 25, Kraken | 3.66 | 5.72 | 57.4 | 1.16 | 1.4, 0.87, 1.11, 2.74 | 4.2 % |
| against the average, 2 usual, 4 bars | our 25, Kraken | -1.13 | 2.59 | 8.0 | -1.51 | -1.06, -3.86, -0.53, 1.14 | None |
| long only, 1.33 usual, 4 bars | our 25, Kraken | 4.03 | 5.63 | 46.7 | 1.21 | 0.82, 1.42, 1.27, 1.74 | 5.2 % |
| against the average, 1.33 usual, 4 bars | our 25, Kraken | -3.19 | 0.57 | 3.0 | -3.05 | -4.21, -3.02, -1.94, -0.02 | None |
| long only, 2.67 usual, 4 bars | our 25, Kraken | 3.16 | 4.56 | 73.0 | 1.05 | 1.98, 1.02, 1.06, 2.78 | 3.6 % |
| against the average, 2.67 usual, 4 bars | our 25, Kraken | -0.16 | 2.42 | 15.3 | -0.75 | -0.14, -2.86, 0.42, 1.79 | None |
| long only, 2 usual, 3 bars | our 25, Kraken | 1.88 | 4.6 | 36.1 | 0.38 | 0.55, 0.4, 0.34, 2.54 | 1.6 % |
| against the average, 2 usual, 3 bars | our 25, Kraken | -1.8 | 1.1 | 6.7 | -1.89 | -1.41, -4.04, -1.45, 1.45 | None |
| long only, 2 usual, 5 bars | our 25, Kraken | 4.8 | 4.07 | 72.2 | 1.68 | 1.41, 0.54, 1.5, 2.53 | 6.8 % |
| against the average, 2 usual, 5 bars | our 25, Kraken | 0.19 | 0.95 | 11.8 | -0.87 | -0.51, -3.48, 0.52, 0.95 | 0.1 % |
| long only, 2 usual, 4 bars | our 25, Binance | 3.27 | 3.73 | 54.0 | 1.23 | 0.97, 0.8, 1.38, 3.02 | 5.4 % |
| against the average, 2 usual, 4 bars | our 25, Binance | -0.29 | 1.76 | 11.3 | -1.56 | -0.13, -3.44, 0.22, 1.03 | None |
| long only, 1.33 usual, 4 bars | our 25, Binance | 2.81 | 3.77 | 40.2 | 0.91 | 0.61, 1.19, 1.08, 2.09 | 4.3 % |
| against the average, 1.33 usual, 4 bars | our 25, Binance | -1.87 | -0.72 | 6.1 | -3.22 | -2.12, -2.38, -1.71, 0.11 | None |
| long only, 2.67 usual, 4 bars | our 25, Binance | 3.25 | 3.67 | 73.2 | 1.33 | 1.2, 0.72, 1.52, 3.07 | 4.6 % |
| against the average, 2.67 usual, 4 bars | our 25, Binance | 1.06 | 2.39 | 22.8 | -0.33 | -0.62, -3.22, 1.14, 2.07 | 0.5 % |
| long only, 2 usual, 3 bars | our 25, Binance | 1.43 | 3.98 | 38.6 | 0.29 | 0.13, 0.31, 0.4, 2.84 | 1.8 % |
| against the average, 2 usual, 3 bars | our 25, Binance | -0.22 | 1.1 | 12.1 | -1.6 | -0.01, -3.24, -0.96, 1.64 | None |
| long only, 2 usual, 5 bars | our 25, Binance | 3.3 | 2.69 | 61.8 | 1.31 | 0.95, 0.84, 1.67, 2.74 | 6.2 % |
| against the average, 2 usual, 5 bars | our 25, Binance | 0.27 | 1.35 | 12.5 | -1.18 | 1.32, -2.9, 0.76, 0.85 | 0.1 % |
| long only, 2 usual, 4 bars | 25 of the time | 3.92 | 4.31 | 55.3 | 1.57 | 1.11, 1.2, 1.18, 4.04 | 6.0 % |
| against the average, 2 usual, 4 bars | 25 of the time | 1.91 | 3.4 | 16.3 | -0.62 | -0.09, -2.03, -0.11, 3.7 | 1.1 % |
| long only, 1.33 usual, 4 bars | 25 of the time | 2.64 | 3.8 | 36.6 | 0.84 | 0.24, 0.93, 0.86, 2.62 | 3.5 % |
| against the average, 1.33 usual, 4 bars | 25 of the time | -1.22 | 0.54 | 8.0 | -2.97 | -2.08, -4.3, -1.33, 2.11 | None |
| long only, 2.67 usual, 4 bars | 25 of the time | 3.91 | 4.41 | 64.9 | 1.64 | 1.26, 1.19, 1.56, 4.0 | 5.1 % |
| against the average, 2.67 usual, 4 bars | 25 of the time | 1.98 | 3.43 | 20.5 | -0.11 | -1.37, -1.41, 1.61, 2.95 | 1.1 % |
| long only, 2 usual, 3 bars | 25 of the time | 2.08 | 4.57 | 34.9 | 0.61 | -0.05, 0.72, 0.2, 3.45 | 2.9 % |
| against the average, 2 usual, 3 bars | 25 of the time | 0.47 | 2.48 | 11.8 | -1.48 | -1.32, -2.24, -1.67, 3.31 | 0.1 % |
| long only, 2 usual, 5 bars | 25 of the time | 3.86 | 2.44 | 63.9 | 1.6 | 1.12, 1.17, 1.4, 3.69 | 7.1 % |
| against the average, 2 usual, 5 bars | 25 of the time | 2.65 | 1.14 | 18.5 | -0.13 | 1.5, -1.28, 0.71, 3.22 | 2.0 % |
