# The final test of 2026-12-18: the versions compared and the expected outcomes (written before the first run)

**The versions (fixed now, 2026-12-18 00:20 UTC):**
- `a1218_today`: today's rules (the set in force). Its 18 strategies and weights are v24's exactly (proof by rebuild,
  `runs/NIGHT_20261218_PORTFOLIO_RULE_RUN.md`, stage 3).
- `a1218_distinct_bets`: the new rule (admission paying or Calmar-only; the largest set of distinct bets, the
  definitions card's tie-break; equal risk contribution). 34 strategies, 13 of them shared with `a1218_today`.
Both built on the same 259 common records (148 paying + 111 Calmar-only), the 25 portfolio coins, all 32 windows.
The 10 Calmar-only books whose common records were not yet made are in neither (their records were stopped to give the
engine to this test).

**The final group:** ICP, CVX, QNT, MANA (session E, seed 20261218; branch `night20261218-coins-rules`, commits
`d1b2996c5e7` and `54eee516af4`).

**Why this draw is weak evidence (said before reading it):** 4 coins; data from 2022 to 2026 only (about 42
coin-windows per strategy, against 106 on the old final group); v8's strategies were already read on these 4 coins
outside the workflow (the live backtest of 2026-12-07, the coin selection of 2026-12-17: v8 earns less there). The
draw is fair between the two versions (neither was chosen on it), weak for both, and has little power to tell them
apart: over about 12 windows a version must win 10 or more to reach a 2 % luck by a coin toss. **The main evidence
stays stage 4 (the same coins and windows, by the honest judge); this is the second reading.**

**Expected outcomes:**
| # | Outcome | Reading |
|---|---|---|
| F1 | the new rule's Sharpe above today's on the final coins, and above in most windows | the gain carries to coins no step chose: with stage 4, the new rule is proposed for adoption (the night plan's outcome (a)) |
| F2 | about equal (Sharpe within 0.3, windows about half) | the draw cannot tell them apart (expected, given its power); stage 4 decides alone, with that said |
| F3 | the new rule clearly below today's (Sharpe lower by more than 0.3, most windows below) | the gain did not carry to new coins (outcome (b)): not adopted on stage 4 alone |
| F4 | both below holding the same coins, or below 0 | the draw is a bad stretch for both (2022-2026 holds the 2022 fall and 2026, where session 1 found the new rule below today's); read the versions against each other only |
**My expectation:** F2, leaning to F1 on Sharpe (the new rule's Sharpe was higher than today's in every frame session 1
measured), with F4 possible for both on 2026.
