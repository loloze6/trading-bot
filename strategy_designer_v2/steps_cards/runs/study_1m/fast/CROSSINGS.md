# Crossings: do two investigations speak to each other? (the operator, 2026-12-24)

Written BEFORE any is measured, each with its reason. Three kinds, told apart: **condition** (one signal says when another is used), **model** (several weak signals in one model, direction 2), **side by side** (separate strategies in one book).
Rules: years to 2021 choose (to 2024 when late data is needed); every crossing is a variant, the bar rises with the count (BRIEFS.md rule 4), counted over all crossings together plus the variants its two parts had been chosen from; one final reading; then the checker.

| # | Crossing | Kind | Why it could pay | Waits for |
|---|---|---|---|---|
| 1 | Panic (3: long the most fallen, short the least) x limit orders (5) | condition | the gain is made in the first minutes and the cost is its weak point: orders waiting below the price are paid for the panic instead of paying for it | ready: `limits/sim.py` (two fills: a tick, and 20 bps beyond) |
| 2 | Panic (3) x large move expected (1, 8) | condition | a panic when the forecast says "large" should come back by more; one when it says "small" does not cover its cost | ready: both shared |
| 3 | 15-minute return (1) x limit orders (5) | condition | a sure return worth 1 to 12 bps, under 19 at market, above 4 with two filled limit orders | ready: `limits/sim.py` (two fills: a tick, and 20 bps beyond) |
| 4 | Any signal of direction (1, 2, 4) x large move expected (1, 8) | condition | how often one must be right falls from 61 to 57 of 100 at 1 h, from 56 to 53 at 4 h | signals of 2 and 4 |
| 5 | Return under 4 hours (1) x the bot's trend strategies | condition | the two hold at once: enter the slow bet after the fast return, not before. Costs nothing more: the trade is made anyway | the study session, on the bot's own trades |
| 6 | Twin coins (9) x limit orders (5) | condition | four trades a round trip: 38 bps at market, 8 with filled limit orders | 9 and 5 |
| 7 | Panic (3) x twin coins (9) | condition | a gap opened by fear closes, a gap opened by news does not | 9 |
| 8 | Gap between perpetual and spot (7) x panic or return (3, 5) | condition | the gap tells a fall forced by borrowed money from a fall that was wanted | 7 |
| 9 | A dated event (6) x move size (8) | condition | the size is known in advance, the way is not | 6 and 8 |
| 10 | Chart figures (4) x the scale's own habit (1) | condition | a break at 1 h comes back, a break at 16 h goes on: the same figure may need two readings | 4 |
| 11 | All weak signals together (all) | model | each too weak alone | shared signals of at least 4 directions |
| 12 | Everything that survives the checker | side by side | unlinked gains add up: n equal ones multiply the Sharpe by the square root of n | the checker |

**2026-12-24, 00:25 Paris:** the panic rule alone failed on the coins most traded at the time (gone within 15 minutes there). So crossing 1 (limit orders, already waiting when the panic comes) keeps its reason and is judged on that list; crossing 2 (only when a large move is expected) does not cure a gain that dies in 15 minutes: not measured unless 1 shows something; 7 and 8 wait likewise.

**State, 2026-12-24, 00:50 Paris:** 4 measured by direction 8: the state (calm, agitated) sorts the rules of direction 4 as predicted; now tried on the bot's own bets. 5 measured by direction 10: nothing. 8 measured by direction 7: sharp falls gain 323 bps when the perpetual is cheaper than spot, 140 otherwise (2020 and 2021); next on direction 5's fills. 9: starts weak (the hour after the central bank 57 of 100, inflation 50, jobs 49). 10: dropped, direction 4's figures fail by a wide margin. 11: running in direction 2.

**Correction, 2026-12-24, 01:00 Paris:** crossing 4's good result (follow rules better out of agitation) was our 25 coins on Kraken; on the coins most traded at the time it helps none of 4 named signals and hurts three. On the bot's own bets: nothing to drop, it earns most in agitation. 7 (gap to twins x panic): following or waiting adds nothing. 8 on direction 5's fills: nothing at equal distance. 11: 115 signals add nothing to direction 2's model. Left: 6 (twins' hour by waiting orders) and 12 (survivors side by side).
