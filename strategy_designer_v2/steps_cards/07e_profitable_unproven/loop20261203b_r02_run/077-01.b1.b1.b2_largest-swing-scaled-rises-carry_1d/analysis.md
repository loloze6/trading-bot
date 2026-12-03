---
line: 7.e profitable but not proven
backtest: 077-01.b1.b1.b2_largest-swing-scaled-rises-carry_1d
idea tested: 077-01.b1.b1.b2_largest-swing-scaled-rises-carry
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.5337 USD
---
## Findings
- **F1:** The book's gain is the market's own rise, not timing. On the 553 choppy-calm coin-days, position × the coin's mean daily return sums to +0.497, while position × the return above that drift sums to −0.016. The book's summed daily return is +0.450, and on days in a position the coin's next-day return beat its drift by −22.3 bps (t of raw return 0.32, 289 days).
- **F2:** The gain comes from one coin in one period. Position × next-day return sums to +0.481 across all choppy-calm coin-days. With XRP's windows w13 and w14 removed, it falls to +0.0015. XRP w14 alone adds +0.373 and ETH w13 adds +0.351, and of the five coins only XRP has a sizeable sum (+0.404 against −0.019 to +0.050 for the others).
- **F3:** The gain comes from one year. Book returns on regime days sum to +1.143 in 2020, against −0.427 in 2019 and −0.269 in 2021. The coins' own next-day return on those days averaged +99.9 bps in 2020 and −23 to −41 bps in the other years.
- **F4:** The idea's swing-scaled 14-day rise does not predict the next 7 days in choppy calm. On the non-overlapping 7-day grid, its Spearman correlation with the move above drift is −0.013 (p 0.93, 51 cases). Cases with a positive scaled rise moved −1.1 % against drift (t −0.50, 31 cases).
- **F5:** The same rise turns against the idea at 14 days. On the 14-day grid, the Spearman correlation is −0.44 (p 0.047, 21 cases), the top half minus the bottom half is −16.3 % (t −2.21), and positive rises moved −8.7 % against drift (t −1.87, 15 cases).
- **F6:** Other look-backs on the long side show nothing either. The 30-day and 60-day returns give a top-minus-bottom difference at 7 days of +4.5 % (t 1.11) and +6.7 % (t 1.24). The upper half of the 30-day return is positive in only 2 of 5 coins (ETH +4.5 %, ZEC +15.7 %) and negative in BCH, XMR and XRP.
- **F7:** The only clear effect is on the short side, outside this research's box. The lowest quartile of the 30-day return kept falling: −7.3 % against drift over 7 days (t −2.99, 13 cases) and −13.7 % over 14 days (t −3.40, 6 cases).

## Ideas
- No ideas: The book earns from being long while XRP and ETH rose in 2020 (F1–F3), the coins' own drift in one period rather than any timing. None of the tested signals predicts a long-side move in choppy calm, at 7 or 14 days, by any look-back (F4–F6). The one graded effect found is a short-side continuation after falls (F7), which lies outside this research's long-only box and rests on only 6 to 13 cases.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
