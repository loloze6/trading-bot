---
line: 7.c no effect
backtest: 114-06_jumpy-fall-rebounds_1d
idea tested: 114-06_jumpy-fall-rebounds
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4145 USD
---
## Findings
- **F1:** The jumpy-fall rebound is not there. On the step-5 grid the forecast-weighted excess 14-day return was -1.34 % (t -1.18, 1100 cases, 207 days), and the unusual move per case was -0.39 % (t -0.46, 888 days, strength -0.021). The book's +2.01 % total move per case came entirely from the coins' +2.40 % normal drift, and the book's Sharpe trailed holding's by 0.21.
- **F2:** Among falling 28-day windows, the share of the loss carried by the three largest down days lines up only weakly with what follows (Spearman 0.12 against the 14-day excess, p 0.03; 303 grid cases). Even the jumpiest quartile gained only +2.76 % excess over 14 days (t 0.86, 48 days), and over 28 days only +1.70 % (t 0.31).
- **F3:** What the market did instead after a fall was keep falling, more after the steady falls. Over the next 28 days, the jumpy tercile of falls returned +0.19 % excess (t 0.04, 85 cases), the middle tercile -7.75 % (t -1.99, 92 cases) and the smoothest tercile -3.93 % (t -0.91, 77 cases). Smoothness against the 14-day excess had a Spearman of -0.11 (p 0.06).
- **F4:** Grading falls by depth times smoothness gives a monotone continuation over the next 28 days. From the shallowest, jumpiest quartile to the deepest, smoothest, the excess return went +2.29 % (t 0.40, 62 cases), -4.47 %, -4.93 % and -8.64 % (t -1.63, 61 cases, 21 days).
- **F5:** The fall's continuation shows in both halves of the explored data, while the rebound does not hold up. Over 28 days, the middle and smooth terciles were -7.28 % and -6.92 % in w1-w12, and -8.14 % and +0.05 % in w13-w18. The jumpy tercile was -3.16 % in w1-w12 and +2.77 % in w13-w18.
- **F6:** On the rising side the brief's claim points the wrong way. Over 28 days, smooth 28-day rises returned -1.99 % excess (t -0.24, 71 cases) and jumpy rises +6.35 % (t 0.87, 94 cases); signed smoothness against the 28-day excess had a Spearman of 0.001 (p 0.98).

## Ideas
- `114-06.c1_steady-deep-fall-continues` (from F3, F4, F5): The deeper a coin's 28-day fall and the more of it came in many small down days rather than a few large drops, the further the coin keeps falling over the next 28 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
