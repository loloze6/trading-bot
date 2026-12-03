---
line: 7.g patterns
backtest: 096-02.c2_calm-uptrend-ten-day-slide-continues_1d
idea tested: 096-02.c2_calm-uptrend-ten-day-slide-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4650 USD
---
## Findings
- **F1:** In rising calm bars, a deeper close below the 20-day high is followed by a weaker 15-day unusual return, and this survives a Bonferroni cut over the ~30 feature × horizon tests (0.05/30 ≈ 0.0017). Spearman is +0.498 (p < 0.001, 46 non-overlapping grid cases) and the deepest quintile averages −18.20 % (t −2.79). The same holds at 10 days (rho +0.272, p 0.017, 77 cases) and for the 60-day high (rho +0.512, p 0.002, 35 cases at 15 days).
- **F2:** In rising calm bars, a wider day's range against the coin's usual daily move is followed by a lower 15-day unusual return: Spearman −0.398 (p 0.010, 41 cases). The narrowest quintile averages +9.73 % (t 2.25) against −3.33 % for the widest; at 10 days the Spearman is −0.284 (p 0.020, 67 cases).
- **F3:** In rising calm bars, a larger average daily move over the last 10 days against the past 90 days is followed by a lower 15-day unusual return: Spearman −0.383 (p 0.014, 41 cases), and −0.280 at 10 days (p 0.022, 67 cases).
- **F4:** In rising agitated bars none of these readings orders the next 10 days, which matches the brief's contrast between calm and agitated uptrends. Every Spearman is between −0.085 and +0.103 with p ≥ 0.30, for example the drawdown from the 20-day high +0.103 (102 cases), day width −0.035 (78 cases) and recent-to-usual swing +0.026 (78 cases).
- **F5:** The tested reading itself, the 10-day return scaled by the usual 10-day move, orders the next 15 days on the plain grid: Spearman +0.445 (p 0.007, 35 cases), with the deepest quintile at −21.31 % (t −2.46). The strategy's own entries miss this:
- **F6:** The brief's own shock score (how far the day falls against the usual move, times how close it ends to its low) is weakly followed by decline. Its Spearman with the unusual return is −0.254 at 10 days (p 0.038, 67 cases) and −0.308 at 15 days (p 0.050, 41 cases). Where the close sits in the day's range adds nothing on its own (Spearman −0.065 at 15 days, p 0.62).
- **F7:** The book's 73 shorts average −1.39 % net with a median of −4.47 %, and ZEC alone loses 17.04 % per trade over 12 trades, so the loss is spread over typical trades with one coin worst.

## Ideas
- `096-02.c2.g2_calm-uptrend-wide-day-decline` (from F2, F4, F6): In a rising, calm market, the wider a coin's day is (its high-to-low range against its usual daily move), the more the coin falls over the next 15 days.
- `096-02.c2.g3_calm-uptrend-swing-expansion-decline` (from F3, F4): In a rising, calm market, the larger a coin's average daily move over the last 10 days against its average daily move over the last 90 days, the more the coin falls over the next 15 days.

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `096-02.c2.g1_calm-uptrend-slip-from-high` (from F1, F4, F5): In a rising, calm market, the further a coin's close sits below its highest close of the last 20 days, measured against its usual daily move, the more it falls over the next 15 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
