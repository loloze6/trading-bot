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
  - **(2) Fair trial** if the falling group's median chance is at least 50 % **or** within 15 points of the rising
    group's... and not (1): precisely, (2) if the gap (rising minus falling) is under 15 points and falling's median is
    at least 50 %.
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
`runs/falling_power/measure_falling_power.py` (the script), its outputs beside it (`verdicts.csv`, `summary.md`).

## Reading
(to be written after the measure)
