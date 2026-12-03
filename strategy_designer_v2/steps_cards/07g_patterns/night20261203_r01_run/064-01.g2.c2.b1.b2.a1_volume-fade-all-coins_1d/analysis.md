---
line: 7.g patterns
backtest: 064-01.g2.c2.b1.b2.a1_volume-fade-all-coins_1d
idea tested: 064-01.g2.c2.b1.b2.a1_volume-fade-all-coins
step 5: not observable
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3866 USD
---
## Findings
- **F1:** In rising agitated markets, the coins' forward returns show no unusual move to short against. On the non-overlapping grid, the mean excess return is +0.18 % over 5 days (274 cases, t 0.22), +1.10 % over 10 days (135 cases, t 0.59) and +0.25 % over 20 days (62 cases, t 0.06), so the regime gives a short nothing to lean on.
- **F2:** The tested volume-growth signal points the brief's original long way, not the short way, and the pattern is weak. Across volume-growth terciles the excess return falls from +12.6 % to +2.1 % to +0.7 % over 10 days (Spearman rho -0.182, p 0.17, 58 cases) and from +22.0 % to +7.7 % to +4.1 % over 20 days (rho -0.212, p 0.30, 26 cases). Even after the most volume growth, coins beat their drift instead of falling, which matches the step 5 total move of -1.07 % per short case.
- **F3:** The book lost on its largest coin and gained little elsewhere. Its mean daily return was -0.071 % on BTC (1932 days), -0.019 % on ETH and -0.031 % on XMR, against +0.044 % on XRP and +0.013 % on ZEC, for a Sharpe of -0.72 over the regime's days.
- **F4:** The only short-side pattern that reached p < 0.05 was 5-day continuation (rho 0.143, p 0.02, 264 cases), and it does not stand out. After the weakest third of 5-day returns, the coin lagged its drift by 2.46 % over the next 5 days, against +1.65 % after the strongest third. It fades at longer horizons (p 0.11 over 10 days, p 0.31 over 20 days), and among the 33 feature-horizon pairs tested about 1.6 would reach p < 0.05 by chance.
- **F5:** No other angle separated short outcomes in this regime. The 20-day and 60-day returns, the volume spike, the 20-day volatility, the short-against-long volatility ratio, the distance from the 60-day high, the close location, the bar width and the 20-day stretch all had p of 0.08 or above at every horizon. The 10-day excess return also switched sign by year: +5.9 % in 2017, -13.5 % in 2018 (4 cases), -3.8 % in 2020 and +2.3 % in 2021.

## Ideas
- No ideas: Nothing stands out in rising agitated markets for short positions. Across 33 feature-horizon tests (recent returns, volume growth and spikes, volatility level and ratio, distance from the high, close location, bar width, stretch, by year and coin), only one reached p = 0.02, about what chance alone would give, and the volume signal itself leans toward rises (F2).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
