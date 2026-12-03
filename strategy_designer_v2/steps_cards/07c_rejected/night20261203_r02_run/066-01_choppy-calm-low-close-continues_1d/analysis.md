---
line: 7.c no effect
backtest: 066-01_choppy-calm-low-close-continues_1d
idea tested: 066-01_choppy-calm-low-close-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3846 USD
---
## Findings
- **F1:** In choppy calm markets the market did the opposite of the idea. Closes nearest the day's high (lowest quintile of close location, mean 0.10, 97 cases) were followed by the largest de-drifted next-day fall, -1.41 %. Closes nearest the low (quintile 4, mean 0.88, 96 cases) were followed by only -0.50 %. Low-minus-high Welch t was +1.20 at 1 day and +2.19 at 2 days (244 non-overlapping cases). Rank correlation of close location with the next return was +0.11 at 1 day and +0.17 at 2 days, the wrong sign for the idea.
- **F2:** Every close-location quintile in choppy calm was followed by a de-drifted fall that grows with the horizon: -0.2 % to -1.4 % at 1 day and -3.9 % to -7.1 % at 10 days. Low closes fell -3.78 % over 5 days (day-clustered t -2.71, 24 cases), but high closes fell as much (-5.07 %, Welch t +0.40). The weakness belongs to the regime as a whole, not to the low close.
- **F3:** Within low closes in choppy calm, the next day tracks the size of the day's fall. The deepest-fall tercile (day return -7.0 %, 33 cases) fell a further -1.47 %; the middle tercile (-3.1 %) fell -0.87 %; the mild-fall tercile (-0.9 %) rose +0.84 %. Only a low close made by a large one-day fall continues.
- **F4:** Low closes on narrow days continued; low closes on wide days did not. The narrowest third of ranges relative to their 20-day mean (0.57×) fell -0.79 % the next day and -1.85 % over 3 days. The widest third (1.81×) fell -0.12 % and rose +0.65 % over 3 days.
- **F5:** The brief's contrast with agitated markets has the right sign, but the calm side is near zero. Low closes (location > 0.8) in choppy agitated markets rebounded +2.21 % the next day against +0.15 % after other closes (67 cases). In choppy calm, low closes gave -0.76 % against -0.42 % (83 cases).
- **F6:** Where the low-close effect shows is uneven:
- **F7:** The tested idea's total move per case (-0.25 %) is smaller than a trade's cost (0.34 %), so no change of holding or sizing makes that book pay. The opposite case is about four times the cost: the -1.41 % next-day fall after closes near the high (F1), and -2.9 % over 2 days.

## Ideas
- `066-01.c1_choppy-calm-high-close-fades` (from F1, F2, F7): In a choppy calm market, the higher a coin closes within its day's range, the larger its fall over the next two days.
- `066-01.c2_choppy-calm-sharp-fall-low-close` (from F3, F5): In a choppy calm market, when a coin closes near the bottom of its day's range, the larger its fall that day, the larger its fall over the next day.
- `066-01.c3_narrow-range-low-close-continues` (from F4, F5): In a choppy calm market, when a coin closes near the bottom of its day's range, the narrower that day's range against its last 20 days' ranges, the larger its fall over the next three days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
