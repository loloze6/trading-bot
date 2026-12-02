# The candidates' splits (diagnose.py)

## v6

Books 11, of them old-state (filtered by the old changing state) 3. Falling-market windows (14): w7, w8, w9, w12, w17, w18, w19, w20, w21, w23, w26, w28, w30, w31. Rising (15). Weak (4): w18, w28, w30, w32; of them in falling-market windows: 3.
Record's label vs the daily rule's label on the same coin-day (boxed rows): 99.8 % equal (the difference: hourly and four-hour books read their label at their own bar size).

### (i) longs in falling-market windows: 25800 book-coin-days, net -2.24 points, lost -149.18, earned +146.94

| measure | wrong share of coin-days | net, label wrong (regime) | net, label right (strategy) | per 1,000 coin-days, wrong / right | gross loss on wrong-label days | undetermined: coin-days, net |
|---|---|---|---|---|---|---|
| 0. the rule's own verdict 19 days later (closes D..D+19) | 26 % | +7.24 ± 4.44 | -9.48 ± 9.52 | +1.07 / -0.50 | 24 % | 0, +0.00 |
| 1. hindsight, the rule on a centred window | 49 % | -3.34 ± 7.03 | +1.10 ± 6.91 | -0.27 / +0.08 | 52 % | 0, +0.00 |
| 1b. hindsight, the move of the next 20 days | 45 % | -5.04 ± 6.44 | +2.80 ± 7.84 | -0.44 / +0.20 | 46 % | 0, +0.00 |
| 2. distance to a change (20 days each side) | 46 % | +5.90 ± 6.92 | -8.14 ± 7.26 | +0.50 / -0.58 | 45 % | 0, +0.00 |
| 2b. the 20 days before a change only | 30 % | +7.79 ± 5.43 | -10.03 ± 8.78 | +0.99 / -0.56 | 30 % | 0, +0.00 |
| 3. a faster rule (100-day mean, 10 days) | 33 % | -4.08 ± 4.93 | +1.84 ± 9.02 | -0.48 / +0.11 | 35 % | 0, +0.00 |
| 3b. a slower rule (200-day mean, 40 days) | 12 % | +0.50 ± 1.93 | -2.73 ± 11.59 | +0.15 / -0.12 | 10 % | 0, +0.00 |
| 4. the market's label (25-coin basket) | 35 % | +1.02 ± 5.44 | -3.26 ± 8.59 | +0.11 / -0.19 | 32 % | 0, +0.00 |
| 4b. BTC's label | 40 % | -3.27 ± 5.97 | +1.03 ± 8.33 | -0.32 / +0.07 | 38 % | 0, +0.00 |

### (i') longs labelled rising or choppy in falling-market windows: 12498 book-coin-days, net -3.73 points, lost -72.88, earned +69.15

| measure | wrong share of coin-days | net, label wrong (regime) | net, label right (strategy) | per 1,000 coin-days, wrong / right | gross loss on wrong-label days | undetermined: coin-days, net |
|---|---|---|---|---|---|---|
| 0. the rule's own verdict 19 days later (closes D..D+19) | 42 % | -4.19 ± 3.76 | +0.47 ± 4.80 | -0.81 / +0.06 | 42 % | 0, +0.00 |
| 1. hindsight, the rule on a centred window | 42 % | -5.96 ± 3.16 | +2.23 ± 5.52 | -1.12 / +0.31 | 41 % | 0, +0.00 |
| 1b. hindsight, the move of the next 20 days | 48 % | -3.24 ± 4.41 | -0.49 ± 4.36 | -0.54 / -0.08 | 49 % | 0, +0.00 |
| 2. distance to a change (20 days each side) | 67 % | -3.30 ± 5.91 | -0.43 ± 2.57 | -0.39 / -0.11 | 72 % | 0, +0.00 |
| 2b. the 20 days before a change only | 49 % | -3.56 ± 4.78 | -0.17 ± 3.68 | -0.58 / -0.03 | 54 % | 0, +0.00 |
| 3. a faster rule (100-day mean, 10 days) | 49 % | -3.02 ± 3.63 | -0.71 ± 5.14 | -0.49 / -0.11 | 46 % | 0, +0.00 |
| 3b. a slower rule (200-day mean, 40 days) | 8 % | +0.24 ± 1.02 | -3.96 ± 7.17 | +0.23 / -0.35 | 7 % | 0, +0.00 |
| 4. the market's label (25-coin basket) | 44 % | +1.21 ± 3.39 | -4.94 ± 5.51 | +0.22 / -0.70 | 39 % | 0, +0.00 |
| 4b. BTC's label | 46 % | -2.51 ± 4.62 | -1.21 ± 4.53 | -0.44 / -0.18 | 49 % | 0, +0.00 |

### (ii) every boxed position in the weak windows: 17512 book-coin-days, net -1.03 points, lost -87.91, earned +86.88

| measure | wrong share of coin-days | net, label wrong (regime) | net, label right (strategy) | per 1,000 coin-days, wrong / right | gross loss on wrong-label days | undetermined: coin-days, net |
|---|---|---|---|---|---|---|
| 0. the rule's own verdict 19 days later (closes D..D+19) | 32 % | +2.53 ± 2.59 | -3.70 ± 3.82 | +0.48 / -0.33 | 33 % | 866, +0.15 |
| 1. hindsight, the rule on a centred window | 39 % | +0.30 ± 2.59 | -1.50 ± 3.51 | +0.06 / -0.18 | 42 % | 4000, +0.17 |
| 1b. hindsight, the move of the next 20 days | 46 % | -0.98 ± 2.75 | -0.15 ± 3.71 | -0.13 / -0.02 | 45 % | 918, +0.11 |
| 2. distance to a change (20 days each side) | 56 % | +0.97 ± 4.20 | -1.99 ± 2.67 | +0.10 / -0.26 | 61 % | 0, +0.00 |
| 2b. the 20 days before a change only | 36 % | +1.36 ± 2.93 | -2.39 ± 3.88 | +0.22 / -0.21 | 39 % | 0, +0.00 |
| 3. a faster rule (100-day mean, 10 days) | 37 % | +2.72 ± 3.23 | -3.75 ± 3.59 | +0.43 / -0.34 | 39 % | 0, +0.00 |
| 3b. a slower rule (200-day mean, 40 days) | 16 % | +1.50 ± 1.63 | -2.53 ± 4.92 | +0.54 / -0.17 | 15 % | 0, +0.00 |
| 4. the market's label (25-coin basket) | 40 % | +0.69 ± 3.08 | -1.72 ± 3.62 | +0.10 / -0.16 | 42 % | 0, +0.00 |
| 4b. BTC's label | 45 % | +0.58 ± 3.70 | -1.60 ± 3.23 | +0.07 / -0.17 | 49 % | 0, +0.00 |

### (ii') every boxed position in falling-market windows: 40843 book-coin-days, net +30.24 points, lost -244.48, earned +274.72

| measure | wrong share of coin-days | net, label wrong (regime) | net, label right (strategy) | per 1,000 coin-days, wrong / right | gross loss on wrong-label days | undetermined: coin-days, net |
|---|---|---|---|---|---|---|
| 0. the rule's own verdict 19 days later (closes D..D+19) | 26 % | +15.23 ± 4.45 | +15.00 ± 10.14 | +1.44 / +0.50 | 24 % | 0, +0.00 |
| 1. hindsight, the rule on a centred window | 48 % | +15.67 ± 7.54 | +14.57 ± 7.28 | +0.80 / +0.69 | 52 % | 0, +0.00 |
| 1b. hindsight, the move of the next 20 days | 44 % | +12.74 ± 6.80 | +17.50 ± 8.20 | +0.70 / +0.77 | 44 % | 0, +0.00 |
| 2. distance to a change (20 days each side) | 46 % | +15.97 ± 7.02 | +14.27 ± 8.21 | +0.86 / +0.64 | 45 % | 0, +0.00 |
| 2b. the 20 days before a change only | 30 % | +16.28 ± 5.20 | +13.95 ± 9.65 | +1.34 / +0.49 | 29 % | 0, +0.00 |
| 3. a faster rule (100-day mean, 10 days) | 32 % | +5.25 ± 4.89 | +24.99 ± 9.74 | +0.40 / +0.90 | 33 % | 0, +0.00 |
| 3b. a slower rule (200-day mean, 40 days) | 13 % | +2.42 ± 2.56 | +27.81 ± 11.56 | +0.45 / +0.78 | 12 % | 0, +0.00 |
| 4. the market's label (25-coin basket) | 35 % | +12.96 ± 5.13 | +17.28 ± 9.65 | +0.90 / +0.66 | 32 % | 0, +0.00 |
| 4b. BTC's label | 39 % | +9.59 ± 6.33 | +20.65 ± 9.03 | +0.60 / +0.83 | 37 % | 0, +0.00 |

### (iv) every boxed position, all windows: 82723 book-coin-days, net +145.42 points, lost -600.08, earned +745.49

| measure | wrong share of coin-days | net, label wrong (regime) | net, label right (strategy) | per 1,000 coin-days, wrong / right | gross loss on wrong-label days | undetermined: coin-days, net |
|---|---|---|---|---|---|---|
| 0. the rule's own verdict 19 days later (closes D..D+19) | 27 % | +71.11 ± 13.47 | +74.15 ± 19.02 | +3.22 / +1.24 | 26 % | 866, +0.15 |
| 1. hindsight, the rule on a centred window | 51 % | +111.17 ± 18.92 | +34.08 ± 12.41 | +2.74 / +0.89 | 55 % | 4000, +0.17 |
| 1b. hindsight, the move of the next 20 days | 44 % | +60.21 ± 15.71 | +85.10 ± 16.56 | +1.66 / +1.87 | 43 % | 918, +0.11 |
| 2. distance to a change (20 days each side) | 47 % | +81.82 ± 16.50 | +63.60 ± 15.66 | +2.10 / +1.45 | 45 % | 0, +0.00 |
| 2b. the 20 days before a change only | 31 % | +72.76 ± 14.23 | +72.65 ± 18.29 | +2.86 / +1.27 | 30 % | 0, +0.00 |
| 3. a faster rule (100-day mean, 10 days) | 33 % | +43.32 ± 10.50 | +102.10 ± 20.67 | +1.58 / +1.84 | 32 % | 0, +0.00 |
| 3b. a slower rule (200-day mean, 40 days) | 13 % | +12.76 ± 5.23 | +132.66 ± 23.87 | +1.18 / +1.84 | 11 % | 0, +0.00 |
| 4. the market's label (25-coin basket) | 35 % | +34.14 ± 12.06 | +111.28 ± 19.72 | +1.19 / +2.06 | 35 % | 0, +0.00 |
| 4b. BTC's label | 39 % | +40.60 ± 14.81 | +104.81 ± 17.51 | +1.26 / +2.07 | 38 % | 0, +0.00 |

### (i) longs in falling-market windows, old-state books left out: 15995 book-coin-days, net -4.50 points, lost -100.38, earned +95.88

| measure | wrong share of coin-days | net, label wrong (regime) | net, label right (strategy) | per 1,000 coin-days, wrong / right | gross loss on wrong-label days | undetermined: coin-days, net |
|---|---|---|---|---|---|---|
| 0. the rule's own verdict 19 days later (closes D..D+19) | 25 % | +7.66 ± 3.15 | -12.17 ± 6.78 | +1.92 / -1.01 | 23 % | 0, +0.00 |
| 1. hindsight, the rule on a centred window | 55 % | -3.50 ± 5.51 | -1.00 ± 4.34 | -0.40 / -0.14 | 58 % | 0, +0.00 |
| 1b. hindsight, the move of the next 20 days | 45 % | -3.33 ± 4.44 | -1.17 ± 5.64 | -0.46 / -0.13 | 44 % | 0, +0.00 |
| 2. distance to a change (20 days each side) | 44 % | +4.40 ± 4.99 | -8.90 ± 5.08 | +0.63 / -0.99 | 45 % | 0, +0.00 |
| 2b. the 20 days before a change only | 29 % | +7.03 ± 3.96 | -11.54 ± 6.14 | +1.50 / -1.02 | 29 % | 0, +0.00 |
| 3. a faster rule (100-day mean, 10 days) | 33 % | -4.28 ± 3.76 | -0.22 ± 5.96 | -0.81 / -0.02 | 36 % | 0, +0.00 |
| 3b. a slower rule (200-day mean, 40 days) | 10 % | +0.94 ± 1.24 | -5.44 ± 8.19 | +0.56 / -0.38 | 8 % | 0, +0.00 |
| 4. the market's label (25-coin basket) | 34 % | -0.41 ± 3.96 | -4.09 ± 5.97 | -0.08 / -0.39 | 32 % | 0, +0.00 |
| 4b. BTC's label | 37 % | -2.88 ± 4.18 | -1.62 ± 5.86 | -0.48 / -0.16 | 37 % | 0, +0.00 |

## one generation (no rule 3, shared days 0.6)

Books 19, of them old-state (filtered by the old changing state) 0. Falling-market windows (14): w7, w8, w9, w12, w17, w18, w19, w20, w21, w23, w26, w28, w30, w31. Rising (15). Weak (7): w12, w18, w21, w28, w30, w31, w32; of them in falling-market windows: 6.
Record's label vs the daily rule's label on the same coin-day (boxed rows): 99.0 % equal (the difference: hourly and four-hour books read their label at their own bar size).

### (i) longs in falling-market windows: 31170 book-coin-days, net -1.95 points, lost -116.32, earned +114.36

| measure | wrong share of coin-days | net, label wrong (regime) | net, label right (strategy) | per 1,000 coin-days, wrong / right | gross loss on wrong-label days | undetermined: coin-days, net |
|---|---|---|---|---|---|---|
| 0. the rule's own verdict 19 days later (closes D..D+19) | 26 % | +5.07 ± 3.43 | -7.02 ± 6.84 | +0.63 / -0.30 | 25 % | 0, +0.00 |
| 1. hindsight, the rule on a centred window | 52 % | -2.51 ± 5.20 | +0.56 ± 5.07 | -0.15 / +0.04 | 53 % | 0, +0.00 |
| 1b. hindsight, the move of the next 20 days | 46 % | -1.49 ± 4.70 | -0.46 ± 5.77 | -0.11 / -0.03 | 44 % | 0, +0.00 |
| 2. distance to a change (20 days each side) | 46 % | +5.24 ± 5.63 | -7.20 ± 4.76 | +0.37 / -0.43 | 48 % | 0, +0.00 |
| 2b. the 20 days before a change only | 31 % | +6.00 ± 4.54 | -7.95 ± 6.04 | +0.63 / -0.37 | 32 % | 0, +0.00 |
| 3. a faster rule (100-day mean, 10 days) | 33 % | -3.93 ± 3.85 | +1.97 ± 6.34 | -0.38 / +0.09 | 36 % | 0, +0.00 |
| 3b. a slower rule (200-day mean, 40 days) | 12 % | +1.50 ± 1.41 | -3.45 ± 8.47 | +0.41 / -0.13 | 10 % | 0, +0.00 |
| 4. the market's label (25-coin basket) | 35 % | +1.42 ± 4.37 | -3.38 ± 5.94 | +0.13 / -0.17 | 33 % | 0, +0.00 |
| 4b. BTC's label | 39 % | -2.47 ± 4.80 | +0.52 ± 5.67 | -0.20 / +0.03 | 40 % | 0, +0.00 |

### (i') longs labelled rising or choppy in falling-market windows: 15633 book-coin-days, net -2.99 points, lost -59.74, earned +56.75

| measure | wrong share of coin-days | net, label wrong (regime) | net, label right (strategy) | per 1,000 coin-days, wrong / right | gross loss on wrong-label days | undetermined: coin-days, net |
|---|---|---|---|---|---|---|
| 0. the rule's own verdict 19 days later (closes D..D+19) | 39 % | -3.79 ± 2.92 | +0.80 ± 3.95 | -0.63 / +0.08 | 42 % | 0, +0.00 |
| 1. hindsight, the rule on a centred window | 43 % | -4.04 ± 2.52 | +1.05 ± 4.41 | -0.60 / +0.12 | 41 % | 0, +0.00 |
| 1b. hindsight, the move of the next 20 days | 49 % | -1.66 ± 3.42 | -1.33 ± 3.62 | -0.22 / -0.17 | 46 % | 0, +0.00 |
| 2. distance to a change (20 days each side) | 67 % | -2.62 ± 4.90 | -0.37 ± 1.81 | -0.25 / -0.07 | 75 % | 0, +0.00 |
| 2b. the 20 days before a change only | 47 % | -2.91 ± 4.08 | -0.09 ± 2.81 | -0.39 / -0.01 | 55 % | 0, +0.00 |
| 3. a faster rule (100-day mean, 10 days) | 45 % | -2.68 ± 2.80 | -0.31 ± 4.16 | -0.38 / -0.04 | 46 % | 0, +0.00 |
| 3b. a slower rule (200-day mean, 40 days) | 10 % | +0.50 ± 0.79 | -3.49 ± 5.64 | +0.33 / -0.25 | 8 % | 0, +0.00 |
| 4. the market's label (25-coin basket) | 46 % | +0.59 ± 3.14 | -3.59 ± 4.09 | +0.08 / -0.43 | 43 % | 0, +0.00 |
| 4b. BTC's label | 47 % | -2.89 ± 3.92 | -0.11 ± 3.36 | -0.39 / -0.01 | 53 % | 0, +0.00 |

### (ii) every boxed position in the weak windows: 29840 book-coin-days, net +0.14 points, lost -99.20, earned +99.34

| measure | wrong share of coin-days | net, label wrong (regime) | net, label right (strategy) | per 1,000 coin-days, wrong / right | gross loss on wrong-label days | undetermined: coin-days, net |
|---|---|---|---|---|---|---|
| 0. the rule's own verdict 19 days later (closes D..D+19) | 28 % | +4.16 ± 2.51 | -4.79 ± 4.67 | +0.52 / -0.23 | 28 % | 1165, +0.77 |
| 1. hindsight, the rule on a centred window | 46 % | +0.94 ± 3.27 | -1.78 ± 3.70 | +0.08 / -0.13 | 47 % | 4583, +0.98 |
| 1b. hindsight, the move of the next 20 days | 46 % | +1.11 ± 3.37 | -1.76 ± 3.83 | +0.09 / -0.11 | 44 % | 1233, +0.80 |
| 2. distance to a change (20 days each side) | 48 % | +2.24 ± 4.30 | -2.10 ± 3.22 | +0.16 / -0.14 | 53 % | 0, +0.00 |
| 2b. the 20 days before a change only | 32 % | +4.31 ± 3.32 | -4.16 ± 4.40 | +0.46 / -0.20 | 34 % | 0, +0.00 |
| 3. a faster rule (100-day mean, 10 days) | 34 % | +0.96 ± 3.16 | -0.81 ± 4.47 | +0.09 / -0.04 | 37 % | 0, +0.00 |
| 3b. a slower rule (200-day mean, 40 days) | 12 % | +0.05 ± 1.17 | +0.09 ± 6.21 | +0.01 / +0.00 | 11 % | 0, +0.00 |
| 4. the market's label (25-coin basket) | 34 % | +2.04 ± 3.28 | -1.90 ± 4.27 | +0.20 / -0.10 | 37 % | 0, +0.00 |
| 4b. BTC's label | 39 % | +1.26 ± 3.90 | -1.12 ± 3.73 | +0.11 / -0.06 | 44 % | 0, +0.00 |

### (ii') every boxed position in falling-market windows: 47003 book-coin-days, net +16.03 points, lost -170.69, earned +186.72

| measure | wrong share of coin-days | net, label wrong (regime) | net, label right (strategy) | per 1,000 coin-days, wrong / right | gross loss on wrong-label days | undetermined: coin-days, net |
|---|---|---|---|---|---|---|
| 0. the rule's own verdict 19 days later (closes D..D+19) | 27 % | +10.65 ± 3.22 | +5.38 ± 6.82 | +0.85 / +0.16 | 25 % | 0, +0.00 |
| 1. hindsight, the rule on a centred window | 50 % | +7.82 ± 5.26 | +8.21 ± 4.93 | +0.33 / +0.35 | 52 % | 0, +0.00 |
| 1b. hindsight, the move of the next 20 days | 45 % | +7.37 ± 4.63 | +8.66 ± 5.65 | +0.35 / +0.33 | 43 % | 0, +0.00 |
| 2. distance to a change (20 days each side) | 47 % | +11.74 ± 5.30 | +4.29 ± 5.08 | +0.53 / +0.17 | 48 % | 0, +0.00 |
| 2b. the 20 days before a change only | 31 % | +12.23 ± 4.17 | +3.80 ± 6.19 | +0.84 / +0.12 | 31 % | 0, +0.00 |
| 3. a faster rule (100-day mean, 10 days) | 33 % | +1.48 ± 3.60 | +14.55 ± 6.45 | +0.09 / +0.46 | 35 % | 0, +0.00 |
| 3b. a slower rule (200-day mean, 40 days) | 12 % | +2.73 ± 1.52 | +13.30 ± 8.08 | +0.47 / +0.32 | 11 % | 0, +0.00 |
| 4. the market's label (25-coin basket) | 36 % | +8.17 ± 3.96 | +7.86 ± 6.24 | +0.48 / +0.26 | 33 % | 0, +0.00 |
| 4b. BTC's label | 39 % | +5.11 ± 4.65 | +10.92 ± 5.83 | +0.28 / +0.38 | 39 % | 0, +0.00 |

### (iv) every boxed position, all windows: 102271 book-coin-days, net +126.42 points, lost -438.91, earned +565.33

| measure | wrong share of coin-days | net, label wrong (regime) | net, label right (strategy) | per 1,000 coin-days, wrong / right | gross loss on wrong-label days | undetermined: coin-days, net |
|---|---|---|---|---|---|---|
| 0. the rule's own verdict 19 days later (closes D..D+19) | 28 % | +60.67 ± 9.07 | +64.98 ± 15.09 | +2.14 / +0.89 | 26 % | 1166, +0.77 |
| 1. hindsight, the rule on a centred window | 53 % | +90.37 ± 13.87 | +35.07 ± 9.78 | +1.76 / +0.76 | 55 % | 4584, +0.98 |
| 1b. hindsight, the move of the next 20 days | 44 % | +52.55 ± 10.95 | +73.07 ± 13.56 | +1.17 / +1.30 | 43 % | 1234, +0.79 |
| 2. distance to a change (20 days each side) | 49 % | +70.99 ± 12.18 | +55.43 ± 12.27 | +1.43 / +1.05 | 47 % | 0, +0.00 |
| 2b. the 20 days before a change only | 32 % | +64.93 ± 10.16 | +61.49 ± 14.35 | +1.98 / +0.89 | 31 % | 0, +0.00 |
| 3. a faster rule (100-day mean, 10 days) | 34 % | +35.44 ± 8.66 | +90.98 ± 15.25 | +1.01 / +1.35 | 34 % | 1, -0.00 |
| 3b. a slower rule (200-day mean, 40 days) | 12 % | +12.27 ± 3.64 | +114.14 ± 18.54 | +0.98 / +1.27 | 11 % | 1, -0.00 |
| 4. the market's label (25-coin basket) | 36 % | +31.26 ± 10.11 | +95.15 ± 14.20 | +0.86 / +1.44 | 36 % | 1, -0.00 |
| 4b. BTC's label | 40 % | +34.58 ± 10.29 | +91.83 ± 13.82 | +0.85 / +1.49 | 38 % | 1, -0.00 |

## (iii) rising book (replay, night7_panic 038-02)


### all windows: 7185 coin-days, net +222.21 points (mean over its coins), lost -527.61

| measure | wrong share of coin-days | net, label wrong (regime) | net, label right (strategy) | per 1,000 coin-days, wrong / right | gross loss on wrong-label days | undetermined: coin-days, net |
|---|---|---|---|---|---|---|
| 0. the rule's own verdict 19 days later (closes D..D+19) | 15 % | -46.95 ± 8.29 | +267.73 ± 47.41 | -43.67 / +44.00 | 14 % | 25, +1.42 |
| 1. hindsight, the rule on a centred window | 61 % | +219.01 ± 44.71 | +2.67 ± 18.03 | +50.65 / +0.98 | 70 % | 143, +0.52 |
| 1b. hindsight, the move of the next 20 days | 52 % | +17.71 ± 27.82 | +203.09 ± 38.62 | +4.75 / +59.24 | 50 % | 29, +1.41 |
| 2. distance to a change (20 days each side) | 32 % | +6.43 ± 17.35 | +215.78 ± 43.50 | +2.81 / +44.05 | 26 % | 0, +0.00 |
| 2b. the 20 days before a change only | 17 % | -49.51 ± 8.80 | +271.72 ± 47.22 | -41.12 / +45.43 | 16 % | 0, +0.00 |
| 3. a faster rule (100-day mean, 10 days) | 23 % | +10.90 ± 19.10 | +211.30 ± 43.76 | +6.63 / +38.14 | 22 % | 0, +0.00 |
| 3b. a slower rule (200-day mean, 40 days) | 19 % | +34.29 ± 15.65 | +187.92 ± 44.86 | +24.95 / +32.34 | 15 % | 0, +0.00 |
| 4. the market's label (25-coin basket) | 22 % | +50.27 ± 22.85 | +171.94 ± 43.73 | +31.96 / +30.64 | 18 % | 0, +0.00 |
| 4b. BTC's label | 15 % | +5.06 ± 5.96 | +217.14 ± 48.92 | +4.84 / +35.38 | 8 % | 0, +0.00 |

### falling-market windows (v6's): 2205 coin-days, net -15.57 points (mean over its coins), lost -105.40

| measure | wrong share of coin-days | net, label wrong (regime) | net, label right (strategy) | per 1,000 coin-days, wrong / right | gross loss on wrong-label days | undetermined: coin-days, net |
|---|---|---|---|---|---|---|
| 0. the rule's own verdict 19 days later (closes D..D+19) | 30 % | -22.27 ± 5.31 | +6.70 ± 8.88 | -33.79 / +4.33 | 38 % | 0, +0.00 |
| 1. hindsight, the rule on a centred window | 48 % | -13.37 ± 7.87 | -2.20 ± 7.98 | -12.63 / -1.92 | 54 % | 0, +0.00 |
| 1b. hindsight, the move of the next 20 days | 71 % | -17.65 ± 9.86 | +2.08 ± 5.19 | -11.31 / +3.23 | 75 % | 0, +0.00 |
| 2. distance to a change (20 days each side) | 42 % | -16.18 ± 6.75 | +0.61 ± 7.84 | -17.34 / +0.48 | 48 % | 0, +0.00 |
| 2b. the 20 days before a change only | 32 % | -22.70 ± 5.64 | +7.13 ± 8.63 | -31.75 / +4.79 | 40 % | 0, +0.00 |
| 3. a faster rule (100-day mean, 10 days) | 38 % | -8.52 ± 6.23 | -7.05 ± 8.88 | -10.18 / -5.15 | 39 % | 0, +0.00 |
| 3b. a slower rule (200-day mean, 40 days) | 15 % | +2.87 ± 4.06 | -18.43 ± 11.32 | +8.63 / -9.84 | 14 % | 0, +0.00 |
| 4. the market's label (25-coin basket) | 33 % | -1.59 ± 4.57 | -13.98 ± 11.45 | -2.18 / -9.46 | 25 % | 0, +0.00 |
| 4b. BTC's label | 26 % | -1.61 ± 4.68 | -13.96 ± 11.41 | -2.77 / -8.59 | 25 % | 0, +0.00 |

Its coin-days by side and label trend (count, points): long choppy: 26, +1.21; long rising: 7159, +221.00

## (iii) falling book failed on 25 coins (replay, night9_fallcalmfade 070-01.b1.b1)


### all windows: 1187 coin-days, net +49.42 points (mean over its coins), lost -84.29

| measure | wrong share of coin-days | net, label wrong (regime) | net, label right (strategy) | per 1,000 coin-days, wrong / right | gross loss on wrong-label days | undetermined: coin-days, net |
|---|---|---|---|---|---|---|
| 0. the rule's own verdict 19 days later (closes D..D+19) | 15 % | -14.39 ± 6.77 | +63.95 ± 22.98 | -84.12 / +64.21 | 25 % | 20, -0.15 |
| 1. hindsight, the rule on a centred window | 54 % | +47.86 ± 19.87 | +0.51 ± 10.29 | +90.30 / +1.10 | 52 % | 199, +1.05 |
| 1b. hindsight, the move of the next 20 days | 48 % | +22.14 ± 13.91 | +27.30 ± 16.90 | +39.40 / +45.42 | 49 % | 24, -0.02 |
| 2. distance to a change (20 days each side) | 25 % | -7.06 ± 9.40 | +56.48 ± 20.85 | -23.76 / +63.46 | 36 % | 0, +0.00 |
| 2b. the 20 days before a change only | 16 % | -14.80 ± 6.83 | +64.22 ± 22.96 | -75.89 / +64.74 | 26 % | 0, +0.00 |
| 3. a faster rule (100-day mean, 10 days) | 21 % | -2.97 ± 6.71 | +52.39 ± 21.84 | -11.97 / +55.79 | 27 % | 0, +0.00 |
| 3b. a slower rule (200-day mean, 40 days) | 11 % | +6.96 ± 6.47 | +42.46 ± 22.10 | +54.81 / +40.06 | 13 % | 0, +0.00 |
| 4. the market's label (25-coin basket) | 23 % | -3.15 ± 7.68 | +52.58 ± 22.84 | -11.34 / +57.84 | 28 % | 0, +0.00 |
| 4b. BTC's label | 32 % | -3.13 ± 11.13 | +52.55 ± 21.36 | -8.27 / +64.96 | 37 % | 0, +0.00 |

### falling-market windows (v6's): 692 coin-days, net +62.27 points (mean over its coins), lost -52.80

| measure | wrong share of coin-days | net, label wrong (regime) | net, label right (strategy) | per 1,000 coin-days, wrong / right | gross loss on wrong-label days | undetermined: coin-days, net |
|---|---|---|---|---|---|---|
| 0. the rule's own verdict 19 days later (closes D..D+19) | 5 % | -3.19 ± 2.14 | +65.46 ± 22.50 | -86.21 / +99.93 | 10 % | 0, +0.00 |
| 1. hindsight, the rule on a centred window | 58 % | +54.55 ± 18.94 | +7.71 ± 9.63 | +135.37 / +26.69 | 53 % | 0, +0.00 |
| 1b. hindsight, the move of the next 20 days | 40 % | +32.83 ± 11.71 | +29.44 ± 16.61 | +119.38 / +70.59 | 37 % | 0, +0.00 |
| 2. distance to a change (20 days each side) | 18 % | +4.80 ± 6.69 | +57.46 ± 20.37 | +39.37 / +100.81 | 25 % | 0, +0.00 |
| 2b. the 20 days before a change only | 6 % | -3.32 ± 2.16 | +65.58 ± 22.49 | -82.91 / +100.59 | 10 % | 0, +0.00 |
| 3. a faster rule (100-day mean, 10 days) | 12 % | +2.32 ± 4.53 | +59.95 ± 21.27 | +27.25 / +98.76 | 16 % | 0, +0.00 |
| 3b. a slower rule (200-day mean, 40 days) | 13 % | +7.19 ± 6.41 | +55.07 ± 20.53 | +78.18 / +91.79 | 18 % | 0, +0.00 |
| 4. the market's label (25-coin basket) | 22 % | +4.80 ± 3.99 | +57.47 ± 22.28 | +31.78 / +106.22 | 18 % | 0, +0.00 |
| 4b. BTC's label | 25 % | +9.62 ± 8.60 | +52.64 ± 20.97 | +55.63 / +101.43 | 21 % | 0, +0.00 |

Its coin-days by side and label trend (count, points): short falling: 1187, +49.42

## (iii) naming no market, long and short, in v6 and the one generation (paying_rerun 001-01)


### all windows: 16377 coin-days, net +349.24 points (mean over its coins), lost -924.36

| measure | wrong share of coin-days | net, label wrong (regime) | net, label right (strategy) | per 1,000 coin-days, wrong / right | gross loss on wrong-label days | undetermined: coin-days, net |
|---|---|---|---|---|---|---|
| 0. the rule's own verdict 19 days later (closes D..D+19) | 27 % | +197.67 ± 43.44 | +139.25 ± 49.83 | +45.97 / +11.79 | 24 % | 262, +12.33 |
| 1. hindsight, the rule on a centred window | 57 % | +301.74 ± 56.14 | +37.06 ± 31.64 | +33.89 / +5.52 | 59 % | 763, +10.44 |
| 1b. hindsight, the move of the next 20 days | 45 % | +127.83 ± 48.80 | +209.34 ± 43.46 | +17.74 / +23.52 | 44 % | 274, +12.07 |
| 2. distance to a change (20 days each side) | 47 % | +204.77 ± 51.74 | +144.47 ± 40.44 | +26.54 / +16.68 | 47 % | 0, +0.00 |
| 2b. the 20 days before a change only | 31 % | +186.00 ± 45.79 | +163.24 ± 47.94 | +37.02 / +14.38 | 30 % | 0, +0.00 |
| 3. a faster rule (100-day mean, 10 days) | 35 % | +79.63 ± 32.39 | +269.61 ± 58.65 | +14.06 / +25.16 | 35 % | 0, +0.00 |
| 3b. a slower rule (200-day mean, 40 days) | 12 % | +29.49 ± 15.71 | +319.75 ± 69.22 | +14.50 / +22.29 | 11 % | 0, +0.00 |
| 4. the market's label (25-coin basket) | 33 % | +80.01 ± 34.23 | +269.23 ± 56.92 | +14.70 / +24.62 | 35 % | 0, +0.00 |
| 4b. BTC's label | 37 % | +82.75 ± 45.34 | +266.49 ± 48.26 | +13.76 / +25.72 | 36 % | 0, +0.00 |

### falling-market windows (v6's): 5747 coin-days, net -37.24 points (mean over its coins), lost -236.06

| measure | wrong share of coin-days | net, label wrong (regime) | net, label right (strategy) | per 1,000 coin-days, wrong / right | gross loss on wrong-label days | undetermined: coin-days, net |
|---|---|---|---|---|---|---|
| 0. the rule's own verdict 19 days later (closes D..D+19) | 24 % | +22.70 ± 8.20 | -59.94 ± 15.73 | +16.69 / -13.66 | 21 % | 0, +0.00 |
| 1. hindsight, the rule on a centred window | 57 % | -25.01 ± 13.30 | -12.23 ± 10.26 | -7.63 / -4.95 | 60 % | 0, +0.00 |
| 1b. hindsight, the move of the next 20 days | 46 % | -18.47 ± 10.75 | -18.77 ± 13.22 | -6.94 / -6.08 | 44 % | 0, +0.00 |
| 2. distance to a change (20 days each side) | 43 % | +2.10 ± 12.54 | -39.33 ± 11.48 | +0.85 / -12.00 | 47 % | 0, +0.00 |
| 2b. the 20 days before a change only | 28 % | +13.85 ± 9.85 | -51.09 ± 14.08 | +8.51 / -12.40 | 30 % | 0, +0.00 |
| 3. a faster rule (100-day mean, 10 days) | 34 % | -18.60 ± 10.89 | -18.64 ± 12.55 | -9.48 / -4.93 | 41 % | 0, +0.00 |
| 3b. a slower rule (200-day mean, 40 days) | 11 % | +0.40 ± 3.61 | -37.64 ± 18.71 | +0.64 / -7.36 | 9 % | 0, +0.00 |
| 4. the market's label (25-coin basket) | 33 % | -12.94 ± 9.31 | -24.30 ± 14.37 | -6.84 / -6.30 | 34 % | 0, +0.00 |
| 4b. BTC's label | 37 % | -17.76 ± 10.25 | -19.48 ± 13.79 | -8.42 / -5.36 | 39 % | 0, +0.00 |

Its coin-days by side and label trend (count, points): long choppy: 4174, +63.04; long falling: 5196, +57.04; long rising: 7007, +229.16

## (iii) naming no market, in practice short in falling markets, v6's largest weight (night9_fallcalmfade 074-01.b1.d2)


### all windows: 2167 coin-days, net +32.68 points (mean over its coins), lost -84.01

| measure | wrong share of coin-days | net, label wrong (regime) | net, label right (strategy) | per 1,000 coin-days, wrong / right | gross loss on wrong-label days | undetermined: coin-days, net |
|---|---|---|---|---|---|---|
| 0. the rule's own verdict 19 days later (closes D..D+19) | 21 % | +5.04 ± 4.32 | +27.35 ± 13.89 | +11.03 / +16.09 | 21 % | 10, +0.29 |
| 1. hindsight, the rule on a centred window | 43 % | +24.60 ± 10.46 | +7.89 ± 8.85 | +28.63 / +6.85 | 41 % | 157, +0.19 |
| 1b. hindsight, the move of the next 20 days | 45 % | +15.96 ± 8.02 | +16.43 ± 11.07 | +16.39 / +13.89 | 41 % | 10, +0.29 |
| 2. distance to a change (20 days each side) | 41 % | +8.24 ± 6.87 | +24.44 ± 12.24 | +9.32 / +19.05 | 42 % | 0, +0.00 |
| 2b. the 20 days before a change only | 24 % | +4.81 ± 4.59 | +27.87 ± 13.78 | +9.25 / +16.92 | 24 % | 0, +0.00 |
| 3. a faster rule (100-day mean, 10 days) | 25 % | +3.69 ± 4.60 | +28.99 ± 13.58 | +6.90 / +17.76 | 26 % | 0, +0.00 |
| 3b. a slower rule (200-day mean, 40 days) | 14 % | +3.57 ± 3.15 | +29.11 ± 14.04 | +11.62 / +15.65 | 12 % | 0, +0.00 |
| 4. the market's label (25-coin basket) | 32 % | +8.59 ± 5.19 | +24.09 ± 13.62 | +12.58 / +16.23 | 29 % | 0, +0.00 |
| 4b. BTC's label | 38 % | +6.65 ± 7.42 | +26.03 ± 12.61 | +8.01 / +19.47 | 40 % | 0, +0.00 |

### falling-market windows (v6's): 1600 coin-days, net +39.61 points (mean over its coins), lost -58.73

| measure | wrong share of coin-days | net, label wrong (regime) | net, label right (strategy) | per 1,000 coin-days, wrong / right | gross loss on wrong-label days | undetermined: coin-days, net |
|---|---|---|---|---|---|---|
| 0. the rule's own verdict 19 days later (closes D..D+19) | 20 % | +6.32 ± 3.76 | +33.29 ± 12.98 | +19.38 / +26.13 | 20 % | 0, +0.00 |
| 1. hindsight, the rule on a centred window | 44 % | +29.04 ± 10.26 | +10.57 ± 7.59 | +41.08 / +11.83 | 42 % | 0, +0.00 |
| 1b. hindsight, the move of the next 20 days | 42 % | +19.75 ± 7.50 | +19.86 ± 10.06 | +29.17 / +21.52 | 40 % | 0, +0.00 |
| 2. distance to a change (20 days each side) | 40 % | +9.12 ± 5.77 | +30.49 ± 11.60 | +14.10 / +31.99 | 42 % | 0, +0.00 |
| 2b. the 20 days before a change only | 23 % | +7.22 ± 4.02 | +32.39 ± 12.89 | +19.89 / +26.19 | 23 % | 0, +0.00 |
| 3. a faster rule (100-day mean, 10 days) | 25 % | +6.86 ± 4.13 | +32.75 ± 12.61 | +17.37 / +27.18 | 24 % | 0, +0.00 |
| 3b. a slower rule (200-day mean, 40 days) | 16 % | +3.84 ± 3.01 | +35.77 ± 12.95 | +15.44 / +26.47 | 14 % | 0, +0.00 |
| 4. the market's label (25-coin basket) | 34 % | +11.63 ± 4.78 | +27.99 ± 12.66 | +21.61 / +26.35 | 28 % | 0, +0.00 |
| 4b. BTC's label | 36 % | +12.48 ± 5.85 | +27.13 ± 12.26 | +21.44 / +26.65 | 32 % | 0, +0.00 |

Its coin-days by side and label trend (count, points): short choppy: 433, +3.73; short falling: 1578, +29.44; short rising: 156, -0.49
