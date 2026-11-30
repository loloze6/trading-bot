---
line: 7.g patterns
backtest: 036-02.g1_falling-agitated-rally-fades_1d
idea tested: 036-02.g1_falling-agitated-rally-fades
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5430 USD
---
## Findings
- **F1:** In falling agitated coins, the tested situation, a large range-scaled up-day, is not followed by a fall. Over 3 days the unusual move per case is -0.68 % in the short direction (t -0.78, 78 days, 129 cases), and the larger half of the cases does 3.5 % worse than the smaller half. In my next-day grid, the top s1 quintile inside falling agitated is -0.76 % (t -1.61, 68 cases), and over 3 days it is +0.74 % (t 0.67, 23 cases); neither can be told from 0.
- **F2:** Across all regimes, the size of an up-day measured in its 30-day mean range predicts nothing for the next day. On up days the Spearman correlation is -0.005 (p 0.84, 2049 cases), and the top s1 quintile's next-day unusual move is +0.03 % (t 0.13, 815 cases). The same holds over 3 days (+0.11 %, t 0.18) and 7 days (+1.4 %, t 0.74). Continuation is no more visible than the fade.
- **F3:** The only pattern that stands out is the mirror. The lowest quintile of the range-scaled 1-day return, the large down-days, is followed by a next-day unusual move of +0.73 %, with t 2.26 when cases of one day are taken together (425 days). Inside down days it is graded: Spearman -0.108, p 1e-6, 2018 cases. It fades by 2 days (+1.02 %, t 1.58, 207 days) and is gone by 3 days (+0.89 %, t 1.41).
- **F4:** That rebound does not hold up across subsets:
- **F5:** The other angles show nothing that survives the number of looks:

## Ideas
- No ideas: The only pattern that stands out (F3, F4), a next-day rebound after a large down-day measured in the coin's own range and stronger when volatility is high, is already held in the regime map (044-02 "agitated down day range rebound", 039-02.d1 "wide range low close next day rebound"), so it is not a discovery. Its t of 2.26 is too thin, over the many angles examined (F2, F5), to add a narrower version, and nothing else, the tested rally fade included (F1), can be told from chance.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
