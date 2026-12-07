---
line: 7.c no effect
backtest: 107-02.e2_recent-up-close-share-continuation_1d
idea tested: 107-02.e2_recent-up-close-share-continuation
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4234 USD
---
## Findings
- **F1:** Inside rising calm, the 10-day share of up closes adds nothing once the 20-day rise is controlled: the share's t with the past 20-day return in the regression is 0.56 at 10 days (114 cases) and 0.72 at 5 days (231 cases), against 1.78 and 1.69 alone. The step-5 slope t is 0.53 on 299 grid cases, and its supporting slope turns negative (-0.00048).
- **F2:** Longer windows of the same share do worse, not better. The 20-day share's t once the rise is controlled is 0.35 at 10 days and 0.18 at 5 days; the 30-day share's is -1.17 and -1.07. Meanwhile the 20-day rise keeps a t of 2.95 at 10 days beside the 30-day share.
- **F3:** What the market rewarded instead is the size of the 20-day rise, and the rise measured in units of the coin's own daily swing (the 20-day return over the 20-day volatility times √20) is the strongest reading of all: t 3.02 at 10 days (114 cases, corr 0.27) and t 3.12 at 5 days (231 cases, corr 0.20). The raw 20-day rise reaches only t 2.38 and 2.26.
- **F4:** The 10-day horizon is graded by the 20-day rise from the bottom quartile to the third and then flattens: the quartiles go -5.3 %, +0.9 %, +4.7 % and +5.1 % beyond drift. That slope's day-clustered t is only 1.59 on 67 days, so the evidence is thin.
- **F5:** The 20-day efficiency of the rise (net log move over the summed absolute daily moves, a "steadiness of path" measure) has a t of 2.87 at 5 days and 2.67 at 10 days. It carries the same information as the swing-scaled rise: with the raw 20-day rise beside it, efficiency keeps t 1.76 and 1.20 while the rise drops to t 0.07 and 0.26.
- **F6:** The up-close share is not graded. Next-10-day returns beyond drift by share bucket are +3.1 % (0.35–0.45, 29 cases), -2.3 % (0.45–0.55, 43), -4.7 % (0.55–0.65, 30) and +9.9 % (above 0.65, 32). Only the top bucket stands out.
- **F7:** Rises concentrated in one big up day are followed by slightly weaker returns, but not reliably: the 10-day concentration has t -1.16 at 10 days, and -1.42 with the 20-day rise beside it.
- **F8:** The share's effect is unstable across coins and years. By coin the 10-day correlation is XRP 0.83 and LTC 0.59, but BCH -0.58 and ZEC -0.15. By year it is 2016 0.42 and 2021 -0.21.
- **F9:** The book's profit is mostly the coin's drift, not the signal. The total move per case is +2.89 %, of which the unusual move is only +1.15 % (t 0.81, 182 days), a strength of 0.058.

## Ideas
- `107-02.e2.c1_swing-scaled-rise-continues` (from F1, F3, F5): In a rising, calm market, the larger a coin's 20-day return measured in units of its own daily swings over those 20 days, the more the coin rises over the next 5 days.
- `107-02.e2.c2_efficient-20-day-path-continues` (from F3, F4, F5, F2): In a rising, calm market, the larger the share of a coin's daily moves over its last 20 days that added up to net rise rather than cancelling out, the more the coin rises over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
