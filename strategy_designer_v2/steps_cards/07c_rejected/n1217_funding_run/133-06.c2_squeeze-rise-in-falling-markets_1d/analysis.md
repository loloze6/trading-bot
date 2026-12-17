---
line: 7.c no effect
backtest: 133-06.c2_squeeze-rise-in-falling-markets_1d
idea tested: 133-06.c2_squeeze-rise-in-falling-markets
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3783 USD
---
## Findings
- **F1:** The tested idea shows no effect, and its graded part points the wrong way: 822 cases on 301 days gave a mean 3-day excess return of +0.015 % (t +0.03, cases of one day pooled), the slope on the forecast was negative (-3.7e-05), and the total move per case of +0.05 % is 0.2 times the 0.33 % cost of a trade.
- **F2:** When the coin rose over the last day, a larger funding gap was followed by a worse move, which is the opposite of the squeeze. On the explore half, all regimes together, the Spearman correlation between the funding gap z (90-day mean minus today's funding, over its standard deviation) and the excess return was -0.302 over the next 5 days (229 non-overlapping cases, p < 0.001) and -0.392 over the next 10 days (128 cases, p < 0.001). After a down day the same correlations were +0.020 over 5 days and +0.154 over 10 days (p 0.11).
- **F3:** Gaps in funding on both sides were followed by moves that continued with the crowd, not against it. In the explore half, the quintile with funding most above its average was followed by +1.7 % over 3 days (t 0.98, 161 cases), +5.3 % over 5 days (t 1.58, 96 cases) and +6.6 % over 10 days (t 0.91). The quintile with funding most below its average was followed by +0.5 %, -0.2 % and -0.9 %.
- **F4:** The continuation is clearest in a rising market. The gap-to-return correlations there were -0.115 over 3 days (325 cases, p 0.039), -0.181 over 5 days (195 cases, p 0.011) and -0.209 over 10 days (97 cases, p 0.040). In the falling market the correlations were near zero (-0.025, -0.038, +0.043), and in the choppy market they were mixed (+0.028, -0.129, -0.069).
- **F5:** Inside the falling market, the strongest cases came from the side opposite to the plan, though they are few. An up day with funding above its average was followed by +5.8 % over 5 days (t 3.00, 19 cases on 11 days) and +9.8 % over 10 days (t 2.71, 8 cases on 4 days). The plan's own situation (an up day with funding below its average) was followed by +1.5 % over 3 days (t 1.38, 101 cases, all in 2021) and +0.3 % over 5 days (t 0.19).
- **F6:** The negative link is not steady across periods. At 3 days the correlation was -0.193 in w16 (p 0.011) and -0.129 in w17 (p 0.047), but +0.052 in w15 and +0.050 in w18. By coin it was small and mostly negative: 7 of 10 coins were below zero, and none was significant.

## Ideas
- `133-06.c2.c1_crowded-rise-keeps-rising` (from F2, F3, F5, F6): When a coin has risen over the last day while its funding sits above its own 90-day average, the coin rises further over the next 5 days, and falls when the up day comes with funding below its average; the larger the funding gap from its own past, the larger the move.
- `133-06.c2.c2_rising-market-funding-continuation` (from F4, F3): In a rising market, the further a coin's funding sits above its own 90-day average, the more the coin rises over the next 5 days, and the further it sits below, the more it falls.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
