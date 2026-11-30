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

## Reading
(2026-11-30, about 06:25 Paris; `topics/57_review/regime_retest/after/` (one file per idea), `read.py`; 24 sessions,
no model call in the measure; 0 idea failed)

**466 of the 466 daily ideas were reread** (the 13 four-hour ideas left out). Coin-windows run: 97 % of before (the
new rule's longer history). Step 6's checks and thresholds are the same before and after for all 466.

**Outcome: none of R1, R2, R3 as written. Not R1 (the old rule did not hide paying books among these ideas); not R3
(the days are there). Closest to R2, and stronger: under the new rule these ideas, unchanged, pay less often.**

Step 6, does the book pay (valid under both rules):
| Ideas naming | Ideas | Pay before | Pay after | Kept | Lost | New | Median Sharpe before → after |
|---|---|---|---|---|---|---|---|
| **all** | 466 | **45** | **25** | 17 | 28 | 8 | 0.31 → 0.12 |
| falling (alone or with an agitation) | 221 | 25 | 10 | 7 | 18 | 3 | 0.32 → 0.05 |
| ... falling agitated | 100 | 15 | 1 | 0 | 15 | 1 | 0.41 → -0.35 |
| ... falling alone | 57 | 9 | 9 | 7 | 2 | 2 | 0.37 → 0.17 |
| ... falling calm | 64 | 1 | 0 | 0 | 1 | 0 | 0.22 → 0.18 |
| choppy (alone or with an agitation) | 146 | 0 | 5 | 0 | 0 | 5 | 0.16 → 0.04 |
| rising (alone or with an agitation) | 43 | 11 | 6 | 6 | 5 | 0 | 0.80 → 0.42 |
| an agitation alone | 56 | 9 | 4 | 4 | 5 | 0 | 0.52 → 0.36 |
| a trend alone | 133 | 16 | 14 | 11 | 5 | 3 | 0.16 → 0.07 |
| an agitation (alone or with a trend) | 333 | 29 | 11 | 6 | 23 | 5 | 0.35 → 0.13 |
The Sharpe is higher after for 129 ideas of 466.

- **The loss is in the agitation, and above all in "falling agitated":** 15 books paid, 1 does. They are mostly
  "rebound after a sharp fall" ideas. The ideas that name a trend alone barely move (16 → 14).
- **The choppy ideas gain:** none paid before, 5 do (3 of them "choppy agitated" rebounds, Sharpe 0.4-0.65 → 1.05-1.16).
- **8 books pay that did not** (listed by `read.py`); their "is it real" answer is not valid yet (below).

Step 5, is the idea real: **not readable tonight.** 424 of the 466 stored criteria carry the old rule (they recompute
the 60-day reading or the 30-day swing rank); under the new rule 62 answer "mismatch" (6 before). On the 42 criteria
that do not carry it: confirmed 6 → 1, no effect 21 → 31: too few to conclude. The "before" was read with today's
"no effect" rule (in code since 2026-11-27, after nights 7 and 8), so that change of step 5 is not counted.

## Step back
**What does it show?**
1. **The two rules do not name the same days.** On the 25 coins since 2016 (closes only): of the days the old rule
   called falling, 71 % are falling under the new one; rising 63 %; **choppy 28 %** (45 % of the old choppy days are
   in a new falling regime). The old rule read a recent move (60 days, a state lasting 3 to 4 days); the new one a
   lasting state.
2. **These ideas were written for the recent move.** "A coin that fell hard in an agitated market rebounds" needs the
   fall and the agitation now (the 30-day swing), not a market that has been below its long mean for 20 days with a
   90-day swing above its median. The idea's situation and the market's regime are two notions; the old profile
   served as both, and the ideas used it as the first.
3. **The "before" is a selected best:** these ideas are chains of refinements tuned run after run under the old rule
   (thresholds, graded forms). A swap of the gate cannot keep what the tuning found. So "pays less often" is expected
   in part, and does not say the new regime is the wrong notion.
4. **What the night does not say:** whether ideas WRITTEN for the new regime pay (none exists yet); whether these
   ideas are real under the new rule (step 5 needs a new criterion: one model call per idea).

**What one change would a practitioner make?** Keep both notions, each where it belongs:
- **the regime** (`common/regime.md`, the new rule): the lasting state, given by the workflow, the same for every idea;
- **the idea's situation** (the recent move: "fell 10 % in 60 days", "its swing is high this month"): part of the
  idea itself, built from components by step 3 like any other condition. The bot already has them
  (`PriceEvolutionComponent`, `VolatilityPercentileRegimeComponent`).
Then the test this night could not make: new ideas written for a regime (a brief per regime), judged inside it.

**Untested / left out:** the 13 four-hour ideas (prices not in the containers); step 5 under the new rule; the
portfolio (the build's own comparison: the same 11 strategies kept, Sharpe 1.91 → 1.90, +21.0 % → +15.5 % a year,
worst fall 9.7 % → 7.5 %, weights adding to 1.33 instead of 1.87, cause not found: to check before any merge).

---

# The element check (2026-11-30, written before the run)

**The operator (2026-11-30):** "do the check you proposed instead of guess".

## Purpose
15 "falling agitated" ideas paid under the old rule and no longer do under the new one. **Which element causes it: the
trend's new rule, the agitation's, or only the two together?** The designer's guess to test: the agitation (its 90-day
swing held 20 days comes late and stays long).

## How
The 15 ideas (`topics/57_review/regime_retest/element_check.json`), each rerun twice by the same tool (`--only`), no
model call: (a) the trend on the new rule, the agitation on the old profile's; (b) the agitation on the new rule, the
trend on the old profile's. Step 6 is read (does the book pay; its Sharpe), with the two results already held: both
old (15 pay), both new (0 pay). Results in `after_trend_only/` and `after_swing_only/`.

## Expected outcomes
| # | Outcome | Shown by |
|---|---|---|
| E1 | The agitation's rule is the cause | (a) most of the 15 still pay; (b) most do not |
| E2 | The trend's rule is the cause | (a) most do not; (b) most still pay |
| E3 | Each alone costs a part | both between: fewer pay in (a) and in (b), neither near 0 nor near 15 |
| E4 | Only the two together | (a) and (b) both mostly still pay |

## Reading of the element check
(2026-11-30, about 10:55 Paris; `topics/57_review/regime_retest/after_trend_only/`, `after_swing_only/`,
`element_read.py`; 30 reruns of 30, 0 failed, no model call in the measure)

**Outcome: E3, leaning to E2. Each element alone costs; the trend's new rule costs the most. The designer's guess
(E1, the agitation) was wrong.**

The 15 books (medians; a book pays when it passes step 6's six checks):
| "Falling" by | "Agitated" by | Books that pay | Sharpe | Calmar | Trades per day | Mean daily return in a position |
|---|---|---|---|---|---|---|
| the old rule | the old rule | 15 | 1.05 | 0.80 | 0.069 | 25 bps |
| **the new rule** | the old rule | **1** | 0.79 | 0.47 | 0.049 | 17 bps |
| the old rule | **the new rule** | **6** | 0.77 | 0.72 | 0.051 | 16 bps |
| the new rule | the new rule | 0 | 0.76 | 0.47 | 0.036 | 12 bps |

- **The trend's new rule alone loses 14 of the 15**, and brings Calmar to the value it has with both new (0.47).
- **The agitation's new rule alone loses 9 of the 15**; Calmar stays close to its bar (0.72 against 0.75): several fail
  by little (0.72, 0.72).
- **Each element alone removes about a quarter of the trades** (0.069 → 0.049 and 0.051), **and lowers what a trade
  day earns by about a third** (25 → 17 and 16 bps). The two together: half the trades, half the return a day.
- **The Sharpe is the same in the three changed versions** (0.76 to 0.79): the books stay positive; Calmar is what
  fails, as in the whole retest.
- Caution: the 15 are not 15 independent books. Several are the same book under different names (three show the
  same numbers to the third decimal, two others too): about 12 distinct. Rebound-after-a-fall ideas only.

## Step back
**What does it show?** For these rebound ideas, the days that pay are the days the OLD "falling" names (a coin down
more than 10 % over 60 days) more than the days the new "falling" names (under its 200-day mean for 20 days). A sharp
fall inside a market that is not yet "falling" by the new rule is traded by the old rule and not by the new one; those
days carried a good part of the return. The same holds, less strongly, for the agitation. So it is not one element's
rule that is too slow: **the recent move, for both elements, is what these ideas feed on.** That is the "idea's
situation" of the first step back, now measured on 15 books instead of guessed.

**What one change would a practitioner make?** Not to tune the regime's rule on these results (a number chosen from a
strategy's results is what `common/regime.md` forbids, and the rule was chosen for stability). Keep the regime as it
is, and let an idea state its own situation (the recent fall, the recent agitation) as part of the idea: both exist
as components. Whether a rebound idea then also needs a regime is for its author to say and for a run to test.

**Not measured:** which days exactly carry the return (the old-falling days outside the new falling regime): the
records were not kept; a rerun of 2 or 3 of these books on the build, which writes each day's regime, would show it.
