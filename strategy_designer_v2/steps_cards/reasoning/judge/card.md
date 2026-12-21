# judge: does one change (add, modify, remove) help the live portfolio, whatever its exact setting?

**Status: built and proven 2026-12-10 (topic 72, the night build, branch `reasoning-judge`): P0 to P8 held, the
references of 2026-12-09 reproduced exactly (`validation/reading.md`); for the operator's review.** On 2026-12-21, its 12 tests
pass (`test_the_frame_sizes_today_as_the_live_file` failed on 2026-12-18; since 2026-12-20 it reads the records the live file
was made on, `common/live_file_records.py`: one of them, 001-01.a1.c1's common record, was rerun on 2026-12-15). The change judge (the
operator's tool), not the reasoning chain's judge (`../check/`). Function card (`../../HOW_WE_DESIGN_A_CARD.md`; no model call, so the AI section says why
it has none). Notion C, `../../common/change.md`: this card applies that definition; it adds no rule of its own.

## Business objective, one question
**Does this change make the money the account earns, at the fall it accepts, larger, on years not used to choose it
and whatever the exact setting?** (`change.md`, word for word.)
Why: on 2026-12-09 a protection fitted at 60 days looked like a gain until 90 days was read (`../../runs/
OWN_RESULTS_WINDOW_CURVE_RUN.md`), a strategy that expired could not leave, and each protection was measured by its
own script in its own frame (fast_vol re-measured the coin factors, the others did not). One tool, one frame, one rule.

## Input
- **A change file** (`helper/judge.py`'s docstring): `{"kind": "add|modify|remove", "portfolio": path or null,
  "strategies": [keys or short names] or "all", "modifier": {"name": "...", "setting": value} or null,
  "candidate": key or null}`.
  - `modify`: `modifier` names one function of `helper/modifiers.py` and its setting; `strategies` the held strategies
    it is added to (`"all"`: every held one).
  - `remove`: `strategies` the held strategies that leave.
  - `add`: `candidate` a register book's key (`orchestration/ideas_similarities_check/register/books.json`, read by
    `Book`) that the portfolio does not hold (one already held is refused), joined on the portfolio's coins.
- **The portfolio** (default the live file `trading-bot/portfolios/v8_24coins/portfolio.json`), read by
  `../../common/portfolio_book.py`'s `Book` at 538 USD: its strategies' common records per (coin-day, strategy), its
  multipliers, the venue's measured costs.
- **The coins' daily closes** (`trading-bot/local_data/kraken_<coin>USD_1d.csv`), for the modifiers that read prices.

## Output
One result file (`--out RESULT.json`), the shape of `change.md`, "The result": the change, the band, one row for "none"
and one per setting, the verdict and the row that decided it, the run time.

## What a judgement is
**A judgement is the portfolio computed with and without the change, at every setting of the change's band, in one
frame, and the verdict of `change.md`'s rule: the change helps only if, at every setting, the return at the accepted
fall is higher on all years and on the judge part** (the rule since 2026-12-10; before, a higher Calmar and a worst fall
at the factors not higher).
- **The frame** (`change.md`, since 2026-12-10): each portfolio sized as a version with its weights would be: its coin
  factors, correlation factor and worst fall at the factors measured again (`Book.version_factors`, `sizing.factors` on
  the common records), its size 0.40 ÷ (2 × that fall); every measure read on that sized portfolio. A test checks that today's
  weights give the live file's figures, on the records the file was made on (`live_file_records.pinned()`; it passes on 2026-12-21: Status).
- **What each kind changes in `Book`:** `modify`: a scale per (coin-day, strategy) from the modifier, on the targeted
  strategies (1 elsewhere); a change of scale on a held position is a trade charged at the measured cost (`Book.daily`).
  `remove`: the weights, given again by the version's weight rule to the strategies that stay. `add`: the candidate's
  coin-days joined to the book, and the weights given again by that rule to the held strategies and the candidate.
- **The version's weight rule** (2026-12-21: one rule, every tool that builds or judges a portfolio reads the rules of
  the version it is given, never a rule written in itself): `update.parts_of(version)` reads the version's rule set
  (its `rule_set`, or its `rules` matched to `update.RULE_SETS`; "brief_order" before 2026-12-20), `update.weigh`
  gives its weights: equal risk contribution on each strategy's daily return alone on the common records
  (`combine.erc_weights`, "distinct_bets"), or rule 5 (`combine.rule5`, on the boxes read by `combine.boxes_of`:
  each strategy's weight is 1 ÷ the largest number of chosen strategies sharing one of its boxes, rule 1's boxes,
  `update.cells`; "brief_order"). Only the weights: the admission rules are not applied, since the judge replaces
  them for a change (`change.md`; topic 72, switch 1). Checked (`test_judge.py`): the rule of v24 gives v24's weights
  and the rule of v27 gives v27's; rule 5 on v8's 15 held strategies gives the live file's weights, as the
  leave-one-out of `runs/WORST_FALLS_RUN.md` did. `weights_check` in a result says the same for the file judged.

## The fields of a result (three lines each)
- **`change`**: the change file as read, with the strategies' full keys.
  - For: what was judged. Used by: the reader. Without it: a verdict without its subject.
- **`band`**: the settings judged, the modifier's band rule and the setting (`[null]` for add and remove).
  - For: P5, "a band of settings". Used by: the reader. Without it: a verdict at one lucky setting.
- **`rows`**: one per setting plus `none`, each: `calmar_all`, `calmar_judge`, `yearly_all`, `yearly_judge`,
  `worst_fall_all`, `worst_fall_judge` (the series' deepest falls), `sharpe_all`, `sharpe_judge`,
  `factors_fall` (the worst fall at the factors, all years), `factors_fall_judge`, `size`, `yearly_accepted_all`,
  `yearly_accepted_judge` (the return at the accepted fall), `acts` (the share of held strategy-coin-days whose
  position the change alters: modify, scale below 1; remove, the leaving strategies'; add, the candidate's),
  `falls` (the five deepest), `weights` (add and remove), `helps` (this row against `none`).
  - For: the numbers behind the verdict. Used by: the reader. Without them: a verdict that cannot be
    checked.
- **`verdict`**: `helps` or `does not help`; **`decided_by`**: the first setting that failed (and which test), or
  `every setting` when it helps.
  - For: the one answer. Used by: the operator. Without it: each reader applies his own rule.
- **`seconds`**: the run time (loading, then per setting).
  - For: knowing what a judgement costs in time. Used by: the operator. Without it: a slow tool found late.

## Storage and naming
```
reasoning/judge/
  card.md
  helper/judge.py          the judge (CLI: VENV judge.py CHANGE.json --out RESULT.json)
  helper/modifiers.py      one function per modifier, its setting, its band, its "why it cannot leak"
  helper/test_judge.py     the fast tests on hand-made books
  validation/changes/      the proofs' change files;  validation/reading.md their reading, with every number
  validation/results/      their result files (not committed: `.gitignore`, `**/results/`; rebuilt in 10-30 s each)
  <campaign>_run/H001.json a campaign's results (`second_20261210_run/`, from the earlier designs; no step writes here today)
```

## The modifiers (`helper/modifiers.py`; ported from the measures of 2026-12-09, their rule unchanged)
| Name | What it does (per strategy and coin) | Setting | Band rule | Source |
|---|---|---|---|---|
| `keep_gain` | halve a position once it has given back the setting's share of its best gain (best gain ≥ the coin's 20-day daily volatility), until it ends, changes sign or makes a new best close | the share given back, ½ | share: ⅓, ½, ⅔ | `runs/protect_keep_gain/` (branch `protect-keep-gain`) |
| `own_results` | halve every position of a strategy while its own result over its last N days (sum of its daily record returns, all coins) is below 0 | N days, 60 | length: 40, 60, 90 | `runs/protect_own_results_strategy/` |
| `fast_vol` | scale a coin's positions by swing 60 ÷ max(swing N, swing 60) of its daily returns | the short window N, 10 | length: 7, 10, 15 | `runs/protect_fast_vol/` |
| `stretch` | halve a position while its coin is stretched in its direction (Bollinger z over 20 closes beyond ± the setting) | the z threshold, 2 | threshold: ⅔, 1, 3⁄2 of it (proposed, see Open): 1.33, 2, 3 | `runs/protect_stretch/` |
A length's band is rounded to whole days (10 → 6.67 → 7). A share at the scale's end has one neighbour (⅓ → ⅓, ½).
Why they cannot leak (each function's docstring says it in full): the scale of day d reads closes to day d-1's close,
record returns to day d-1, and the position held at close d-1 (the record's `prev_pos` of day d); proven by
`test_judge.py` (data changed from day d on leaves every scale to day d unchanged).

## The AI
None: the judge is arithmetic on records by one rule. Choosing which change to judge, and reading the verdict,
are the operator's.

## Quality criteria
- The baseline reproduces the live file: `common/test_portfolio_book.py` (3,864 days, worst fall at the factors 21.38 %).
- The measures of 2026-12-09 reproduced exactly in this frame (P1, P2, P5, P6), the differences of frame explained (P7).
- The same change file gives the same result file (no randomness).

## Fixed inputs for the iterations
The live file (v8, 24 coins, 15 strategies), 538 USD, the accepted fall 40 %, the judge part from 2022-01-01
(`data_use.md`'s check half), the change files of `validation/changes/`.

## Variants compared
None: one rule (`change.md`). The proofs compare the judge with the scripts of 2026-12-09.

## Who judges the output
The rule decides the verdict; the operator reads it before anything goes to a change plan (`change.md`).

## Done when (the proofs, written before they ran; results and counts in `validation/reading.md`)
Every number of a reference is the reference script's own output (branches of 2026-12-09); "exact" means equal at the
reference's rounding (Calmar 3 decimals, falls 4 decimals, size 4, yearly 4).
| # | Change file | What the proof must show |
|---|---|---|
| P0 | (the tests) | `test_judge.py` passes: a modifier's scale for day d unchanged when data from day d on changes (4 modifiers); the band rule (length, share, threshold, the edge of the share scale); the verdict needs every setting; remove's weights by the version's weight rule (hand-made boxes); v24 and v27 weighed by their own rules. Fast: under 10 s |
| P1 | `keep_gain.json` (½, all) | the ½ row: Calmar 2.763 (all) / 1.600 (2022-26), factors fall 0.2054, size 0.9737, return at the accepted fall 0.4711 / 0.2731. **Exact.** Baseline row: 2.711 / 1.521, 0.2138, 0.9355, 0.4672 / 0.2624 |
| P4 | `keep_gain.json` (band ⅓, ½, ⅔) | ⅓ row: 2.768 / 1.597, 0.2028 (exact). ⅔: reported, not known. Verdict: whatever the ⅔ row gives; expected "helps" if ⅔ is like ⅓ and ½ (both helped), the expectation is not a proof |
| P2 | `own_results.json` (60, all) | the 60 row: 3.123 / 1.753, factors fall 0.1703, size 1.1744, accepted 0.5217 / 0.2904. **Exact** |
| P3 | `own_results.json` (band 40, 60, 90) | 90 row: 2.207 / 1.154, factors fall 0.2351 (exact to the reference's rounding). 40: reported. **Verdict "does not help", decided by 90** (or by 40, if 40 also fails and comes first: the verdict is the same) |
| P5 | `remove_018-05.json` | the weights: rule 5 (v8's rule) on the 14 others equals the leave-one-out's; Calmar (all) 3.036, factors fall 0.1905, size 1.0499 (exact, `runs/worst_falls/loo.csv`). Calmar 2022-26 and the accepted return: reported (not in the reference) |
| P6 | `stretch.json` (2, all) | the 2 row: 2.460 / 1.264, factors fall 0.2230, size 0.8969, accepted 0.3576 / 0.1859 (exact). Band 1.33, 3: reported; verdict "does not help" (2 already fails) |
| P7 | `fast_vol.json` (10, all) | the 10 row: Calmar 2.314 / 1.230 and factors fall 0.2342, size 0.8540: **the same as that session's**, since its Calmar is at the file's multipliers and its factors fall is the same function. **Different:** the return at the accepted fall: that session 0.3811 / 0.1642 (coin factors re-measured on the scaled records, engine costs only); the judge's, the file's multipliers × 0.854 ÷ 0.9357, after measured costs, expected near 0.368 × 0.913 ≈ 0.34 (all years). Verdict "does not help" (factors fall higher) |
| P8 | `add_candidate.json` | runs end to end on one candidate of v8 (the first not held with a box); its numbers reported, nothing expected. Untested against a reference: none exists |
| T | timing | one setting's run time recorded (expected: loading the book about 10 s, one setting about 5 s) |
Status: see `validation/reading.md`.

## Open (for the operator)
1. **The band of a threshold** (`stretch`'s z). `change.md` defines a band for a length and for a share only. Proposed
   wording for `change.md`, "a band": *"for a threshold on a standardized measure (a z, a number of standard
   deviations): the setting and one quarter of a standard deviation either side (2 → 1.75, 2, 2.25)"*, because a z is
   already in units of the measure's swing, so a step is additive, not proportional; ⅔ and 3⁄2 of 2 (1.33 and 3) are
   two different rules (one acts on a quarter of the days, the other almost never). Meanwhile the judge uses ⅔, 1, 3⁄2,
   as asked, and says so in `band.rule`.
2. **Combining modifiers** (e.g. own results and keep the gain together, measured on 2026-12-09): the change file
   holds one modifier. Proposed: `modifier` may be a list, the scales multiplied, the band the product of the bands?
   That multiplies the settings (3 × 3 = 9); a simpler rule is each modifier's band with the other at its setting
   (5 settings). Not built: no run asked for it yet.
3. ~~**The judge part** from 2022 for every change~~: done 2026-12-10, an optional `"judge_from": "YYYY-MM-DD"` in the
   change file (used by the replay tool, whose rule may choose on 2022 and after).
4. **`add` on v8's 5 coins without a common record** (XLM, SOL, UNI, LINK, SHIB: the final coins of v8's final test,
   in the portfolio group since 2026-12-18): a candidate has records on the 19 common coins only (the held strategies have
   records on all 24); on the 5 others it does not trade. Said in the result (`candidate_coins`).
5. **An equal return at the accepted fall** counts as not higher (strict), compared at 4 decimals (0.01 point a year).
6. ~~**The frame keeps the coin factors**~~ **decided 2026-12-10 (the operator: "fix the judge's frame"): the frame measures them again, as a version does.** My recommendation below (keep it) was wrong: it misled twice on 2026-12-10 (`runs/STRATEGY_TRAITS_RUN.md`). Kept for the record: `change.md` keeps the coin and
   correlation factors and moves only the size; but `sizing.md` says the coin factors are "computed again when the
   portfolio's strategies or weights change", and principle P4 says the sizing scales a calmer portfolio back up. A
   change built as a version would get new coin factors. For a modifier that shrinks positions on average (fast_vol:
   mean factor 0.92), the judge's frame reads a larger loss than the version would make (P7: 33.2 % against 38.1 % in
   the re-measured frame). The verdict's Calmar and factors fall are the same in both on P7, but not in general (coin
   factors reweight the coins). Proposed for `change.md`, "the frame": *keep it (one frame, comparable, cheap), and
   say that the return at the accepted fall is a lower bound for a change that shrinks positions; a change that helps
   is confirmed in the version's own frame (its change plan, the final test).* I recommend keeping it: the verdict
   should not depend on the re-measurement, and every helpful change goes through the version anyway.

## What this function does not do
It does not build a component, write a version, run a backtest or switch the live bot.
