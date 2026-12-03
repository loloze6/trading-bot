---
line: 7.c no effect
backtest: 098-02.g2.b2_big-rise-strong-close-fade_1d
idea tested: 098-02.g2.b2_big-rise-strong-close-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4519 USD
---
## Findings
- **F1:** The tested situation does not produce a give-back. In rising calm, the cases with a rise of at least 1 usual move and a close in the top quarter return +75 bp short-signed over 2 days (t 1.00, 43 case-days, 63 cases) on the explore half, and −0.02 % (t −0.05, 226 case-days) over every window in step 5. At 1 day they return +40 bp (t 0.71), and at 3 days +21 bp (t 0.20). The result is never near t 2, at any horizon.
- **F2:** In rising calm the close-location gradient over 2 days is real, slope −0.124 usual moves per standard deviation (t −2.41, 230 days), but it comes from the low end, as the brief's source warned. In the lower half the slope is −0.157 (t −2.46). In the upper half, where the tested idea lives, it is −0.073 (t −1.21). Days closing in the bottom quarter are followed by a 2-day rise of 252 bp over drift (short-signed −252 bp, t −2.02, 35 days).
- **F3:** Past 2 days, the market does the opposite of the idea. Over 5 days the top rise quintile returns +422 bp over drift (t 1.81, 30 cases). The top stretch tercile, rise times close location, returns −239 bp short-signed (t −1.41, 39 days). The top quintile of the 5-day scaled return returns +303 bp (t 2.38). Inside the upper half, the 5-day run predicts a further rise over 3 days (slope +0.131, t 2.00). Strong uptrend pushes extend; they do not fade.
- **F4:** What little short edge exists at 1 to 2 days is not stable. At 1 day, the top-stretch short earns +154 bp on XMR and −409 bp on ZEC, and +139 bp in 2019 against −37 bp in 2016 and −39 bp in 2021. A strong close on a small rise does no better: +29 bp at 2 days (t 0.51) and +113 bp at 3 days (t 1.34).
- **F5:** Outside rising calm, the same big-rise strong-close cases do not fall either: −46 bp short-signed over 2 days (t −1.06, 135 days) and −113 bp over 5 days (t −0.86, 48 days). The fade is not hidden in another regime.
- **F6:** The size cannot pay even where it looks best. The tested idea's unusual move is 0.006 of a usual 2-day move. The total move per case is −1.0 times the 0.30 % cost of a trade. The best short reading, about +60 to +75 bp over 2 to 3 days at t near 1, would have to be several times surer before it could be told from zero.

## Ideas
- No ideas: In rising calm markets, strong closes after large rises are not followed by a fall at any horizon from 1 to 10 days (F1, F4, F5). The gradient that exists runs through rebounds after low closes over 2 days (F2) and continuation after big rises over 5 days (F3), both long-side, so on this research's short side the theme's effect is not in the data.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
