# Direction 17, choose: how should an idea be chosen, so that its first unseen year is good? (2026-12-24)
**Limit, first of all:** every idea was written by people and models who knew all these years, and many are children of ideas read on all of them. Only the comparison between rules means something, never the level. A measure: it changes no rule, nobody applies it.
Rules and readings were committed before any figure (`choose.py`'s header). 748 ideas ever tried with daily bars, failures included; six starting years, 2020 to 2025; each choice reads the years before only.

**Corrected on 2026-12-24, 07:45 Paris, same conclusions:** 16 of the 748 records hold a coin whose account went to 0 or under (shorts in the spikes of DOGE, XRP, TRX), after which the engine's percentages are nonsense; such a coin now loses what it had left and holds nothing to the end of its window. All rerun. The books (a) to (e2) go from 1.44, 1.62, 0.98, 1.34, 1.40, 1.47 to **1.46, 1.62, 0.99, 1.32, 1.43, 1.51**; still none of the ten differences is real; 2022 and 2025 move by 0.8 point at most. `tables/` holds the corrected figures; the tables below are the first ones.

## The answer
**No rule for choosing beats another by more than its error, nor beats keeping every idea.** Ten differences read, none real (asked: blocks of days AND the six years both exclude 0).
| Rule | Ideas a year | One idea, middle Sharpe | Book 2020 | 21 | 22 | 23 | 24 | 25 | **Book, 6 years** | 2022 and 2025; others | Worst fall at a 20 % swing | Link with the market |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (a) t of 2 on the past, today's idea | 96-369 | 0.49 | 2.38 | 2.15 | -0.05 | 0.92 | 2.19 | 0.57 | **1.44** | 0.29; 1.96 | 18 % | 0.71 |
| (b) t of 2, the market's line taken out | 60-134 | 0.58 | 2.95 | 2.07 | 1.74 | 0.38 | 1.85 | 0.39 | **1.62** | 1.21; 1.94 | 16 % | 0.39 |
| (c) t of 2, and falling months at least half as good | 33-79 | 0.46 | 0.93 | 1.73 | 1.68 | -0.40 | 1.39 | -0.01 | **0.98** | 0.95; 1.11 | 25 % | 0.05 |
| (d) no choice, every idea | 717-743 | 0.60 | 2.81 | 2.20 | -0.48 | 0.28 | 1.65 | 0.15 | **1.34** | -0.16; 1.88 | 25 % | 0.66 |
| (e1) a, best of each family | 38-116 | 0.60 | 2.22 | 2.34 | -0.28 | 1.15 | 2.02 | 0.29 | **1.40** | 0.03; 1.97 | 21 % | 0.76 |
| (e2) b, best of each family | 31-55 | 0.76 | 2.95 | 2.04 | 1.05 | 1.16 | 1.43 | 0.31 | **1.47** | 0.73; 1.88 | 18 % | 0.55 |

| Difference of the book's Sharpe | 6 years | 5 to 95 of 100 | Yearly t (2.6 needed) | Years better |
|---|---|---|---|---|
| (a) less (d): does today's choice help? | +0.10 | -0.10 to 0.32 | 1.5 | 4 of 6 |
| (b) less (d) | +0.28 | -0.13 to 0.77 | 1.3 | 5 of 6 |
| (b) less (a): take the market out? | +0.18 | -0.26 to 0.69 | 0.6 | 2 of 6 |
| (c) less (a): ask for falling months? | -0.46 | -1.23 to 0.37 | -1.0 | 1 of 6 |
| (e1) less (a); (e2) less (b): one per family? | -0.04; -0.15 | both hold 0 | -0.8; -0.4 | 2; 1 |

## What can be read, with care
1. **What makes the result is the book, not the choice.** One idea's middle Sharpe is about 0.5 to 0.8 whatever the rule; a book of many at equal risk has 1.3 to 1.6. Keeping every idea does about as well as today's bar.
2. **(b) has the best figures and is the only change worth asking for again:** highest Sharpe, smallest fall, link with the market 0.39 instead of 0.71. But its lead is 2022 alone: without that year it is 0.11 over (d), and under (a). In 2025, the other weak year, it did not help (0.39 against 0.57).
3. **Asking for good falling months does what it says and costs the rest:** no link with the market (0.05), good in 2022 (1.68), nothing in 2025, and the lowest total.
4. **The past says little of the next year, idea by idea:** rank link between t and the unseen Sharpe -0.13, 0.17, -0.10, 0.15, 0.32, 0.12; with the market out -0.01, 0.13, 0.40, 0.07, 0.01, 0.01.
5. Picked at random, as many ideas as (a): 1.23 to 1.47 (90 of 100). (a) is inside, (b) above all 300 picks; but (b) keeps fewer ideas than these picks and its lead is one year, so this is no proof.
6. At this mean and this swing from year to year, telling (b) from (d) would take about 24 starting years. **Six cannot settle such questions:** a rule for choosing must rest on its reason, not on this kind of test.

## The weak years apart, as the unseen year (`weak_years.py`; points of the year, the book sized to 20 % a year on its past swing; 5 to 95 of 100)
| Rule | 2022 (727 ideas) | 2025 (743) | 2018 (95 ideas only) | 2026 to August (171 only) |
|---|---|---|---|---|
| (a) | -0.5 (-10 to 13) | 8.0 (-11 to 31) | -1.2 | 9.7 (-14 to 21) |
| (b) | **37.1 (8 to 74)** | 4.8 (-11 to 25) | 3 ideas kept | 13 ideas kept: 13.2 |
| (c) | **39.1 (8 to 79)** | -0.1 (-26 to 30) | none kept | none kept |
| (d) | -6.5 (-17 to 9) | 2.1 (-15 to 26) | 4.7 (-8 to 15) | 14.6 (-5 to 23) |
| (e1) | -3.5 (-14 to 11) | 4.3 (-15 to 28) | -2.5 | 9.9 |
| (e2) | 21.1 (-3 to 51) | 4.5 (-14 to 23) | 3 kept | 9 kept: 15.1 |

- **2022: choosing on what is left without the market, or on falling months, paid** (37 and 39 points against -0.5 and -6.5): the only gains here whose error excludes 0.
- **2025: no rule did**, all between -0.1 and 8.0, all inside the error; today's bar is the highest.
- 2018 and 2026 test almost nothing: few ideas have a record there (2018: a past of two rising years only), another and narrower pool than the other years', and (b), (c) keep 13 ideas or fewer. They are shown, not counted.
- So one weak year says yes and one says no. "Ask new ideas to earn in weak years" is reasonable for what the portfolio lacks; **these data do not show that it works.**

## Proposed to the operator (nothing is changed)
Keep the bar as it is. Beside each idea's t, SHOW two figures: the t once the market's line is taken out, and the gain in falling months. They do not choose better; they say what kind of bet it is, which is what a portfolio lacking weak-year earners needs to know.

## Not looked at
Rules on several unseen years ahead; weights by past strength; a family read from the gains themselves (`common/distinct_bets.md`) instead of the idea's number; the 189 records of ideas tried twice.
