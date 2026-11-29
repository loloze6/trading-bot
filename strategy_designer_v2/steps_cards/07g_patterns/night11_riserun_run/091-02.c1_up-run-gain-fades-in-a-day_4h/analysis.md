---
line: 7.g patterns
backtest: 091-02.c1_up-run-gain-fades-in-a-day_4h
idea tested: 091-02.c1_up-run-gain-fades-in-a-day
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4494 USD
---
## Findings
- **F1:** The tested idea's grading is absent. In the falling regime, the 6-bar excess return after an up-run does not grow with the run's length: −0.25 % (t −1.28, n 773) for 1 bar, −1.27 % (t −4.27, n 348) for 2, −0.29 % (t −0.71, n 163) for 3, −0.40 % (t −0.73, n 76) for 4 and −0.00 % (t −0.00, n 17) for 6 or more. Over 18 bars, runs of 2 to 5 bars give −1.5 % to −2.3 %, with no t beyond −2.01. This matches step 5's slope t of +0.36.
- **F2:** The book's small shorting gain comes from the falling-calm profile's own drift, not from the runs. Across all falling-calm grid bars, the 6-bar excess return is −0.41 % (t −2.81, n 1309), against −0.13 % (t −0.57, n 619) in falling agitated. It is +0.23 % (t 1.26, n 1428) in rising calm. The map already holds this cell (falling calm short, 11 strategies).
- **F3:** Inside the falling regime the fall gets weaker as the coin's 30-day volatility rises. The 6-bar excess return is −0.61 % (t −4.34, n 946) in the lowest volatility tercile, −0.25 % (t −1.59, n 1140) in the middle and +0.09 % (t 0.45, n 871) in the highest. This is the same falling-calm continuation as F2, already held.
- **F4:** In a falling market, an ordinary one-day rise (bars mixed) fades about as much as an unbroken run. A one-day gain of 1 to 2 usual moves is followed by −1.04 % (t −2.61, n 133) in calm and −1.52 % (t −2.59, n 72) in agitated. A larger gain is followed by −0.33 % (t −0.39, n 70) and −1.43 % (t −1.62, n 53): not graded. This contradicts the brief's third condition, that runs fade more than ordinary rises of the same size, and repeats the held falling-short bounce-fade family (074-01).
- **F5:** In falling agitated, a one-day fall larger than one usual move rebounds +1.51 % over the next day (t 2.98, n 147). This is the falling-agitated long cell, already held by 16 strategies.
- **F6:** The 4-hour bar opening at 20:00 UTC rises more than the others. The next-bar return after the 16:00 bar is +0.22 % (t 7.21, n 6815) outside falling and +0.08 % (t 2.07) inside it. The other hours range from −0.07 % to +0.15 %. It is positive in every year (t 0.97 to 4.31) and on every coin (t 0.61 to 5.20). It is a calendar effect, not a graded situation, and its excess of about 0.13 % per bar is about half the 0.24 % cost of a trade.
- **F7:** The book's daily return is lowest on Wednesday (−0.10 %, t −2.08) and Sunday (−0.10 %, t −2.94), against coin returns that are positive on every weekday. Among roughly 150 cells examined, this does not stand out from chance.

## Ideas
- No ideas: The only patterns that stand out are already held by the map (F2, F3, F4 and F5 repeat the falling-calm and falling-agitated cells), the theme's graded run effect is absent (F1), and the one robust new pattern is an ungraded time-of-day effect too small to cover a trade (F6). So none supports a new graded idea, on the theme or off it.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
