---
line: 7.c no effect
backtest: 133-05_negative-funding-precedes-rise_1d
idea tested: 133-05_negative-funding-precedes-rise
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3999 USD
---
## Findings
- **F1:** Deeply negative funding barely occurs on these coins, and when it does nothing follows: funding was negative on only 6.6 % of the 5-day grid cases. The forecast was positive on exactly those 55 cases and on no other, and they returned -0.59 % against the coin's normal 5-day drift (t -0.24, 35 days). This matches step 5's unusual move of -0.08 % (t -0.19) and its strength of -0.007.
- **F2:** The market did the opposite of the brief's claim on the high side: positioning persisted. Measured on funding against its own recent absolute size, the cases with high funding rose more than usual over 5 days: +4.4 % for a scaled funding of 1 to 2 (126 cases, t 1.28) and +1.9 % above 2 (123 cases, t 0.70). Ordinary positive funding (0.3 to 1) gave -0.96 % (356 cases). The rank correlation of scaled funding with the 5-day excess return was positive at every horizon from 1 to 20 days (0.021, 0.029, 0.056, 0.077, 0.003).
- **F3:** The persistence after high funding is clearest in a falling market. There the cases with scaled funding above 1 rose +3.3 % above the normal 5-day drift (47 cases, t 2.27). Funding more than 1 standard deviation above its 60-day mean gave +4.1 % (18 cases, 11 days, t 2.33). In a choppy market the same cases gave -1.5 % (56 cases, t -0.95), and in a rising market +4.9 % (146 cases, t 1.27).
- **F4:** The high-funding gain is uneven across agitation and time. It was +6.7 % in an agitated market (112 cases, t 1.59) against +0.04 % in a calm one (64 cases). Most of it came from window w16 (+15.5 %, 42 cases), while w14, w17 and w18 were near 0 (-1.0 %, +0.1 %, +0.2 %). By year it was +4.7 % in 2021 against -0.5 % in 2020.
- **F5:** The low side was measured in the wrong place: the plan read funding's sign, not its distance below its usual level. Funding more than 1.5 standard deviations below its 60-day mean gave +8.4 % over 5 days (14 cases, 10 days, t 1.94) and +20.5 % over 10 days (9 cases, 5 days, t 3.95). Ordinary funding (within 0.5 standard deviations) gave -1.3 % over 5 days (357 cases, t -1.27). These samples are thin.
- **F6:** The rise after funding far below its usual level does not hold on every coin. Over 5 days it was +7.4 % on XMR (8 cases, t 3.27) and +3.9 % on TRX (3 cases), but -15.4 % on DOGE (5 cases, t -1.88).

## Ideas
- `133-05.c1_high-funding-persists-falling` (from F2, F3, F4): In a falling market, the higher a coin's perpetual funding over the last day stands above its own usual level of the past two months, the more the coin's price rises over the next 5 days.
- `133-05.c2_funding-below-usual-precedes-rise` (from F1, F5, F6): The further a coin's perpetual funding over the last day falls below its own usual level of the past two months, the more the coin's price rises over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
