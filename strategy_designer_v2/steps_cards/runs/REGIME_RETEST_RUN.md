# The regime retest (night of 2026-11-29 to 30): the past ideas that named a regime, unchanged, under the new rule (written before the run)

**The operator (2026-11-29):** "Go" for a mechanical night in place of a paid one; "delegate to various sessions to
have results at 7am Paris, or the most progressed we could".

## Purpose
One question: **were real ideas hidden by the old rule?** 479 past ideas named a market profile, have a backtest and a
stored criterion (485 named one; 6 lack a file). Under the old rule their regime lasted 3 to 4 days. Each is rerun with
one change: the regime its config carries is the new rule's (`common/regime.md`, proposed). Same idea, same config
otherwise, same coins and windows as its own run, same stored criterion (step 5's `--measure`: no model call), same
step 6. No model call at all; engine time only.

## How (`topics/57_review/regime_retest/retest.py`)
- The config: the old profile's components and vetoes are taken out; the new ones put in by the same mechanism (a veto
  of the regime detector sends the strategy to its flat slot outside the idea's regime). The trend: the bot's
  `MovingAverageAgeComponent` (200 days, capped at 20 days; proven equal to the rule on 11,236 days). The agitation:
  the component the B23 build adds; ideas that name an agitation wait for it.
- Lengths in days, times the bars per day for 4h and 1h ideas (as the old profile did).
- Order: night 11 first, then back in time, shared between sessions round-robin, so a night cut short still covers
  every night evenly. Each idea writes one small file (`after/<run>__<idea>.json`): before and after, step 5 and 6.
- WHY THIS CANNOT LEAK: the new components read closes up to the bar's own; steps 4, 5, 6 run unchanged, with the
  holdout guard. Coins: each run's own research coins (no final coin).
- Proof before launch: one idea rerun; in its record, no position on a day outside the new regime.

## Expected outcomes
| # | Outcome | Shown by |
|---|---|---|
| R1 | The old rule hid real ideas | clearly more ideas confirmed than before among the same ideas (and among the falling ones: some that pay) |
| R2 | About the same | the counts barely move: the regime's rule was not the fault for these ideas; next aspect: B21 |
| R3 | Too thin to read | most ideas turn "inconclusive" with far fewer trades: the new regime leaves too few days on these coins; the test's size is next |
Known before the run: the new rule needs 220 days of history (the old trend 60), so some early coin-windows drop;
counted in the reading. An idea's criterion was written by a model that had seen the old profile's wording, not its
values (1 stored criterion in the nights 10-11 names a profile component: reported apart).

## Proof before launch (2026-11-30, about 01:25 Paris)
Three daily ideas that trade, one per trend state, rerun by the tool; `check_gate.py` recomputes the rule from each
coin's closes and reads the record's bars:
| Idea's regime | Bars outside it | ... with a target position | Bars inside it | ... with a target position |
|---|---|---|---|---|
| falling | 21,373 | **0** | 13,570 | 2,745 |
| choppy | 25,790 | **0** | 9,153 | 3,491 |
| rising | 11,216 | **0** | 6,308 | 3,266 |
The gate holds on 58,379 bars. Coin-windows run: 287 against 306 before for two of them (the 220 days of history), 144
against 144 for the third. A first try on a 4-hour idea proved nothing (it never trades, and this container lacks
4-hour prices for some coins): **the night runs the 466 daily ideas; the 13 four-hour ideas are left out** (their
prices are to fetch first).

## The agitation (2026-11-30, about 01:55 Paris)
The B23 build delivered `VolatilityMedianAgeComponent` (additive: 58 lines added to the bot's components file, none
changed; its proofs in `runs/B23_BUILD_RUN.md` on branch `b23-regime-build`: 0 bar differs from the rule on the real
engine for agitated, calm and falling calm). The retest's configs were compared with the build's own (`add_regime`) for
the 11 regimes on daily and 4-hour bars: same components, same parameters, same vetoes (22 of 22). The ideas that
name an agitation run from branch `regime-retest-base` (the working branch plus that one component file; the build
itself is not merged tonight).

## Found during the run (2026-11-30, about 02:10 Paris): step 5's stored criterion carries the old rule
The first results showed "mismatch" (2 of 4). Cause, read in the verdict: an idea's stored criterion (`measure.py`,
written by step 5's model for that idea) recomputes the OLD profile from prices ("choppy = 60-bar change within 10 %")
to check that the strategy acts in the idea's situation, and often to measure the effect. Under the new rule the
strategy acts on other days (64 % agreement in that case), so the stored criterion says "mismatch", or measures the
idea on a blend of both rules. A crude count: about 9 in 10 of the stored criteria of ideas naming a trend mention the
60-day reading.
**What stays valid tonight, and what does not:**
| Step | Under the new rule, with no model call |
|---|---|
| 4, the backtest | valid (the gate is proven) |
| 6, does the book pay (computed from the record alone) | valid |
| 5, is the idea real (the stored criterion) | **not valid** where the criterion recomputes the old profile: recorded, read apart, not counted |
The runs go on unchanged (the backtest is the long part; the tool records both steps). The reading will count step 6
before and after, and step 5 only for the criteria that do not carry the old rule. A fresh step 5 (one model call per
idea) is the operator's decision in the morning, for the ideas whose book pays under the new rule.
