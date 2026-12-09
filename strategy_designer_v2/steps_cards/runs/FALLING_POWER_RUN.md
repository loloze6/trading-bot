# Falling power: did falling-market ideas have a fair chance to be confirmed? (2026-12-09)

(Written before the measure, by a measure session for the designer. The operator, 2026-12-09: an idea that acts only
in a falling market has few cases, because falling regimes are a minority of coin-days; it may come out
"inconclusive" because it never had a chance to be confirmed, not because it has no effect. If so, real
falling-market ideas were thrown away.)

## Purpose
Measure, from existing records only (no model call, no backtest, nothing in `trading-bot/` changed), **the chance of
confirmation each step 5 verdict had, by the regime its idea acts in**, and so whether step 5's "inconclusive" on
falling-market ideas means "no effect large enough" or "no fair trial".

## The words (business definition first)
- **A verdict:** one `result.json` under `05_verification/<run>/verdicts/<plan>/` (and the step's default
  `05_verification/verdicts/`). Left out: the test sets `planted_test/` and `cut_records/` (planted or cut records, not
  market evidence) and "mismatch" (no answer on the idea). A plan rerun in several runs counts once per run: each is a
  trial it was given (the count of distinct plans is given beside it).
- **Its answer** (`common/verdicts.md`): confirmed; no effect (an old "rejected", or `effect_check.no_effect` true);
  inconclusive; not observable.
- **Its regime:** the plan's `Regime:` line (`common/regime.md`), its trend word (falling, choppy, rising) and its
  agitation word (calm, agitated). Groups: falling calm, falling agitated, falling (no agitation named), choppy, rising,
  no trend named (agitation only, or no `Regime:` line).
- **Its side:** the idea's bet (`target_box.idea_side`: its `side:` line, else its brief's "long only"/"short only",
  else `common/earlier_idea_sides.json`), read from the idea file of the plan's `idea:` id; else the plan's Fidelity
  "Outcome" line if it names exactly one of long/short; else unknown.
- **Its data use:** "from data use 2" when its backtest record holds `data_use.json` (version 2), else "before".
- **Its confirm rule:** the first t threshold of the plan's `Confirm:` line (as step 5's code reads it,
  `make_verdict.CONFIRM_T`; 2 when none is found, flagged), and the plan's minimum of cases (the number in a
  "fewer than N" of its criterion, else 30).
- **Its cases and its t:** the measure's own count of cases as step 5's code reads it (`make_verdict.count_of`: the
  smallest count whose name holds "case", else the smallest count), and its main measure's t, turned to the idea's
  direction (the sign of the confirm rule's threshold, `make_verdict.idea_direction`).
- **A typical real effect (fixed now, before any number):** the plans' main measures differ (weighted means, rank
  differences, hit rates), so the common unit is **the t per square root of one case**, `d = t_dir / sqrt(cases)`: the
  part of the evidence one case brings. The typical real effect `d*` is **the median `d` of the confirmed verdicts**.
- **The chance of confirmation (statistical power)** of a verdict, had its idea a real effect `d*`: the chance that
  its t reaches the plan's threshold `T` with its own number of cases `n`, by the normal approximation:
  `power = Φ(d*·√n − T)` when `n` reaches the plan's minimum, 0 otherwise. **The cases needed for 80 %:**
  `n80 = ((T + 0.84) / d*)²` (at least the plan's minimum).
- **A cross-check in another unit** (same-unit size, `size.json`): the idea's strength per case (its unusual move as a
  share of the coin's usual move, `common/measures.md`) and its spread (`strength / unusual_move_t`, the cases of one
  day together); typical effect = the median strength of the confirmed verdicts; power = Φ(effect / spread − 2).
  This one sees each verdict's own spread (an agitated market swings more), the first does not.

## The comparison (fixed before reading)
- **Primary:** every verdict with a t and a count, pooled over runs, sides and data uses. For each regime group: the
  number of verdicts, the median cases, the median chance, the share with a chance under 50 %, and its answers.
- **The test of the question:** falling (calm, agitated and plain together) against rising.
  - **(1) No fair trial** if the falling group's median chance is under 50 % **and** at least 15 points below the
    rising group's.
  - **(2) Fair trial** if the gap (rising minus falling) is under 15 points **and** the falling group's median chance
    is at least 50 %.
  - **(3) Mixed** otherwise (for example a 15-point gap but falling above 50 %, or both low), or when long and short,
    or the two data uses, give different outcomes by the same rule.
- **Secondary:** the same table long and short apart, and before / from data use 2 apart, where a group holds at
  least 10 verdicts; the cross-check in `size.json`'s unit; the sensitivity at half the typical effect (`d*/2`: the
  confirmed verdicts' median `d` is inflated, since a confirmation needs a large t).
- **Counted:** the falling-market verdicts that are inconclusive with a t pointing the idea's way (t_dir > 0), and
  the list of those with a chance under 50 %: idea id, run, t, cases, chance (the possibly thrown-away candidates).

## Expected outcomes (one of)
1. **Falling-market ideas never had a fair trial:** most had a chance under 50 % at a typical real effect, clearly
   lower than rising-market ideas.
2. **They had a fair trial:** a chance comparable with the others; then their "inconclusive" means no effect large
   enough.
3. **Mixed.**

## What is not tested (known before reading)
- **Cases overlap in time:** coin-days of one regime spell move together; a plan's t (often day-clustered) takes part
  of it into account, `d` inherits whatever the plan's t did. Not re-measured here.
- **The effect-size choice:** the median of the confirmed is inflated (winner's curse); `d*/2` is shown beside it.
- **The normal approximation** to the t distribution, and the supporting check and the direction check, which can
  turn a confirming t into "inconclusive": the chance here is an upper bound of the plan's chance.
- **The same `d*` for every regime:** a falling-market effect may be smaller or larger per case; not knowable from
  the data without the answer we test.

## Files
`runs/falling_power/measure_falling_power.py` (the script), its outputs beside it (`verdicts.csv.gz`, `summary.md`).

## Reading (2026-12-09, after the measure)
**Outcome (2): falling-market ideas had a fair trial, as fair as rising-market ones and fairer.** By the rule fixed
above, (2) on all five slices (all, long, short, before data use 2, from it). The premise does not hold: falling is
not a minority of coin-days. In `common/regime.md`'s table, falling calm and falling agitated hold 17,816 of 39,162
coin-days (45 %), rising 32 %, choppy 23 %.

What was read: 2,602 verdicts (mismatch and the test sets left out), 2,581 with a t and a count of cases. A typical real
effect `d*` = 0.0953 (the median of 956 confirmed verdicts). At the threshold t = 2, a plan needs **889 cases** for an
80 % chance.

| Trend of the idea | Verdicts (plans) | Median cases | Median chance | Chance < 50 % | confirmed / inconclusive / no effect / not observable |
|---|---|---|---|---|---|
| falling (calm 103, agitated 229, plain 108) | 440 (312) | 468 | **52 %** | 206 (47 %) | 90 / 217 / 106 / 27 |
| choppy | 286 (246) | 251 | 31 % | 210 (73 %) | 52 / 165 / 64 / 5 |
| rising | 277 (212) | 258 | **32 %** | 196 (71 %) | 71 / 118 / 74 / 14 |
| no trend named | 1,578 (956) | 1,094 | 88 % | 508 (32 %) | 743 / 717 / 31 / 87 |

| Slice | Falling: median chance | Rising: median chance | Outcome by the rule |
|---|---|---|---|
| all | 52 % (440) | 32 % (277) | 2 |
| long | 50 % (149) | 31 % (168) | 2 |
| short | 52 % (244) | 24 % (56) | 2 |
| before data use 2 | 52 % (298) | 50 % (101) | 2 |
| from data use 2 | 53 % (142) | 26 % (176) | 2 |

- **One weaker corner:** falling calm alone, 45 % (103 verdicts); falling calm long, 37 % (19 verdicts, 1 confirmed,
  12 no effect). Small, and not below rising (31 % long).
- **From data use 2, falling ideas mostly read "no effect":** 100 of 142 (5 confirmed). With a chance comparable with
  the others, that "no effect" (t below 1 in the idea's way) is a measured absence, not a missed trial.
- **The cross-check in `size.json`'s unit** gives the same order, lower everywhere: falling 21 %, rising 15 %,
  choppy 21 %, no trend named 43 %. At half the typical effect: falling 17 %, rising 11 %.
- **The effect-size choice does not work against falling** (added after reading, not in the plan): the confirmed
  falling verdicts' own median `d` is 0.119 (90), above the overall 0.095; rising 0.134 (71), choppy 0.141 (52),
  no trend named 0.086 (743). Using each trend's own `d*` would raise every regime's chance.

**The falling-market inconclusive verdicts:** 217 of 440; with t pointing the idea's way 190 (148 with t ≥ 1); of
these, 74 verdicts (68 plans) had a chance under 50 %, 50 of them with t ≥ 1. Why they are inconclusive: t under the
threshold 54, supporting check failed 19, direction check disagreed 1. The full list, with run, t, cases and chance, is
in `falling_power/summary.md` (last table); the top of it:

| Plan | Run | t (idea's way) | Cases | Chance | Why inconclusive |
|---|---|---|---|---|---|
| 074-01_falling-market-run-break-fade_1d | night9_fallcalmfade_run | 3.54 | 406 | 47 % | supporting check failed |
| 070-01.g1.d1_deep-slide-calm-run-break-fade_1d | replay_night9_fallcalmfade_run | 3.01 | 59 | 10 % | supporting check failed |
| 058-01.b1.b1.b1_rally-giveback-over-twenty-days_1d | night8_fallingagitated_run | 2.92 | 112 | 16 % | supporting check failed |
| 060-02.d1.d3_shrinkage-short-in-moderate-falls_1d | night8_fallingcalm_run | 2.62 | 386 | 45 % | direction check disagreed |
| 050-02.b1.d2_scaled-rise-strong-case_1d | night10_fallcalmlong_run | 2.39 | 297 | 36 % | supporting check failed |

The ones with t above the threshold were not lost for lack of cases: their supporting check failed, or (060-02.d1.d3) the check years pointed the other way.

**What it shows, and the step back.** The operator's fear is not what the records show for falling markets. They show
something wider: **every idea limited to a regime had a low chance** (median 31 % to 52 %, against 88 % for ideas with
no regime named), because a regime keeps about a quarter to a half of the cases, while a typical real effect needs about
900. Rising and choppy ideas are the worst off (7 in 10 under 50 %). So an "inconclusive" for a regime-limited idea
says little: about one real idea in two (falling) or in three (rising, choppy) would have read inconclusive too.

**What is untested:**
- Cases overlap in time (coin-days of one spell move together): `d` inherits whatever each plan's t did (often
  day-clustered); not re-measured.
- `d*` from the confirmed is inflated (a confirmation needs a large t); half of it is shown, and gives lower chances
  everywhere.
- The chance ignores the supporting check and the direction check: it is an upper bound.
- 1,091 verdicts have no known side (mostly "no trend named"; 47 falling); 26 plans were not found (their regime reads
  "no trend named"); 27 confirm rules had no t threshold (2 taken).
- Reruns of a plan count once per run (440 falling verdicts are 312 plans).

**Proposal only (the operator decides; step 5 unchanged):** next to an "inconclusive", step 5 could record the chance
of confirmation at a typical real effect and the cases that would be needed for 80 % (one line, by code, as the effect
check), so that 7.b and the operator can tell "a sign, under-tested" from "a sign, tested enough". It adds no gate.
Where the gain is: rising and choppy ideas, more than falling ones.
