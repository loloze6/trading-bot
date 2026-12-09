---
line: 7.e profitable but not proven
backtest: 114-01.b1.e2_agitated-smooth-rise-continues_1d
idea tested: 114-01.b1.e2_agitated-smooth-rise-continues
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.5961 USD
---
## Findings
- **F1:** Most of the book's gain is a handful of days. On the 3467 agitated coin-days it earns 14.8 bps a day (t 2.88). Of that, 6.9 bps is the coins' own rise and 8.0 bps is timing (t 1.55, not sure). Leaving out its 30 best days, the mean falls to 0.48 bps; those 30 days carry 4.98 of a 5.15 total.
- **F2:** One period and two coins carry the gain. 2017 alone gives 3.26 of the 5.15 total (54 bps a day, while the coins rose 109 bps a day), and 11 of the 30 best days are BTC or LTC in 2017. LTC (2.57) and BTC (1.57) together make 4.14 of the 5.15. 2018 lost (-11.8 bps) and 2019 to 2021 earned only 4 to 11 bps a day.
- **F3:** Smoothness, the idea's own ingredient, points the wrong way in agitated markets. Among rising coins, the 28-day efficiency has negative slopes on later excess returns:
- **F4:** The size of the 28-day move, without smoothness, leans the right way in agitated markets, but weakly. The volatility-scaled 28-day return has slopes with t 0.98, 1.19 and 1.38 at 7, 14 and 28 days (385, 180 and 90 cases). On the 14-day grid, excess returns rise across 28-day-return quintiles from -1.1 % (mean -33.5 %) to +7.6 % and +5.8 % for the top two. In calm markets every quintile's excess is negative (-1.2 % to -2.9 %), with no slope (t -0.36 at 14 days).
- **F5:** The clearest effect is on the side the book never takes: falls carry on in agitated markets. Among falling coins, the slope of later excess return on the 28-day return is positive, so a deeper fall is followed by a weaker return:
- **F6:** A signal from the forecast helps most in choppy agitated markets, on few cases. On the 14-day grid in choppy agitated bars, cases with a positive forecast gained +9.3 % excess against -2.3 % without (24 and 28 cases). In rising agitated bars it was +2.4 % against -5.9 % (95 and 43 cases).

## Ideas
- `114-01.b1.e2.e1_agitated-fall-keeps-falling` (from F5, F4): In an agitated market, the deeper a coin has fallen over the past 28 days, the more it keeps falling over the next 28 days.
- `114-01.b1.e2.e2_agitated-jumpy-rise-continues` (from F3, F4, F1): In an agitated market, the larger a coin's 28-day rise and the fewer, larger jumps it came in, the more it keeps rising over the next 14 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
