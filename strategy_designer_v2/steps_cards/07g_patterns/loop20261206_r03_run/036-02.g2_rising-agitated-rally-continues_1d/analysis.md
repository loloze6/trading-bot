---
line: 7.g patterns
backtest: 036-02.g2_rising-agitated-rally-continues_1d
idea tested: 036-02.g2_rising-agitated-rally-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3919 USD
---
## Findings
- **F1:** In rising agitated bars (1,834 bars, 615 three-day grid cells), the one-day range-scaled return, which is the tested idea's own signal, barely ranks the next 5 days' unusual move (Spearman 0.072, p 0.24). Its top quintile earns +1.45 % (t 0.92, 53 cases) against +2.94 % for the quintile below it, so the move does not grow with the signal.
- **F2:** A five-day range-scaled rise in the same regime ranks the next 5 days no better (Spearman 0.073, p 0.23). Over 3 days its quintiles are flat (top +1.33 %, t 1.17; bottom +1.07 %, t 0.97; Spearman 0.019, p 0.69). A twenty-day scaled rise shows nothing either (Spearman 0.025, p 0.68), so no rally length carries a graded continuation here.
- **F3:** Closes nearest their 20-day high (top quintile) are followed by +3.39 % over 5 days (t 2.05, 60 cases) and +2.32 % over 3 days (t 2.14, 100 cases), but the four lower quintiles are not ordered (Spearman 0.074, p 0.20). This regime and side are already held by 034-01 ("rising nearness to high rises"), so it is not a discovery.
- **F4:** The day's range against its 30-day mean range has a negative rank with the next 5 days (Spearman -0.138, p 0.025), with the widest quintile at -3.08 %. That falls to t -1.17 once same-day cases are clustered (42 days). Over 3 days the sign flips (Spearman +0.046, p 0.33), the effect is absent across all regimes (Spearman -0.002, p 0.96), and the widest-range cases beat the rest in only 6 of 13 windows. It is not a stable pattern.
- **F5:** The narrow-range up-day cell earns +3.89 % over 5 days (t 2.52, 47 cases), but it is one of 6 cells in that table and is +1.26 % (t 1.12) over 3 days. The body-to-range middle quintile shows -4.9 % (t -3.05) between positive neighbours and is not graded. Among the roughly 20 angles examined (also close location, volume ratio, weekday and coin), neither stands out from multiple testing.
- **F6:** The book was in the market on 360 coin-days with a mean of +0.21 % a day. Its best 5 % of those days carry 203 % of its total gain, so the rest of its days together lose money and its profit hangs on a few days.

## Ideas
- No ideas: Across one-day, five-day and twenty-day scaled rises, nearness to the high, range width, close location, body, volume, weekday and coin in rising agitated markets, nothing graded or stable stands out beyond what that many looks produce by chance, and the one near-significant pattern (nearness to the 20-day high) is already held in this regime and side.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
