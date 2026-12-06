---
line: 7.g patterns
backtest: 098-02.g2.b1_light-volume-fade-all-coins_1d
idea tested: 098-02.g2.b1_light-volume-fade-all-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4132 USD
---
## Findings
- **F1:** In rising calm bars (933 bars, 458 cases on the 2-day grid over 268 days), the day's close location in its range predicts the next 2 days' return: slope −3.6 % per unit of location (t −3.31, t −2.60 with cases of one day taken together). Closes in the top quarter averaged −0.34 % over 2 days (146 cases), against +1.06 % for the rest (Welch t −2.43), with the regime's mean at +0.62 %.
- **F2:** The location effect lasts about 2 to 3 days and is gone within a week. At 1 day the slope is t −0.79. At 3 days it is −3.7 % (t −2.41, top quarter −0.63 % against +1.64 %, Welch t −2.74). At 5 days it is +2.2 % (t +0.71).
- **F3:** Most of the gradient comes from the low end. Two-day returns by close location were:
- **F4:** The effect holds broadly across coins and years. The slope is negative on all 5 coins (BTC t −1.85, ETH −1.42, ZEC −3.32), in all 4 years (2020 t −2.63, 2021 t −2.18), and in 6 of 7 windows with enough cases.
- **F5:** Light volume does not add the give-back the tested idea claimed. In a joint regression on location, range, volume and 1-day move, only location counts (t −2.75) and volume does not (t +1.26). Among closes above mid-range, light-volume days averaged −0.00 % against +0.68 % for heavy-volume days. That matches the book's failure: Sharpe −0.13, mean −2.41 bps a day in a position.
- **F6:** Among closes above mid-range, narrow days and days whose gain from open to close fills most of their range gave back; wide days and small-body days did not. By tertile:

## Ideas
- `098-02.g2.b1.g1_calm-uptrend-high-close-fade` (from F1, F2, F4, F5): In a rising, calm market, the higher a day closes in its own range, the lower the coin's return over the next three days, with the give-back largest for closes in the upper part of the range short of the very high.
- `098-02.g2.b1.g2_narrow-full-body-close-giveback` (from F1, F3, F6): In a rising, calm market, a narrow day that closes near its high after rising from its open across most of its range is followed by a fall over the next two days, larger the narrower the day against its recent days and the more of its range its open-to-close gain covers.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
