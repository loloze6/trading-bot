# plan_test: the exercise's reading (2026-12-10)

**Inputs:** seven hypotheses of 2026-12-09 written as a diagnosis would (`../helper/fixtures/hypotheses/`), the expected
plans written and committed before the run (`../helper/fixtures/expected_plans.json`, commit `dcf5dbb724e`). One call
each, `claude-opus-5-5`. **The tables below read run 1** (prompt sha `9f882593d016`); the second round (two prompt fixes, runs 2 and 3) is read after them, and run 3 is the validated one. Outputs (run 3): `../exercise_run/`
(plans, `score.md`, `run_log.txt`).

## Against "Done when"
| # | Criterion | Result | Held |
|---|---|---|---|
| 1 | Readable: 7 of 7, values in the lists, a supported and a rejected outcome per test | 7 of 7 at the first attempt; 0 near misses fixed; 6 of 6 plans have both | yes |
| 2 | Kind, at least 6 of 7 | 7 of 7: (a)-(d) comparison, (e)(f) change, H007 untestable (derivatives, from 2019-09-01) | yes |
| 3 | Score against the hand-made plans, at least 25 of 30, none below 3 | **29 of 30**; lowest 4 of 5 (H004) | yes |
| 4 | Rules, not readings | 17 of 17 outcomes name a count, a p value, a sign or the judge's verdict | yes |
Cost: **0.3248 USD** for the seven calls (0.03 to 0.09 each; 6 to 16 seconds each).

## Plan by plan (real numbers from the files)
| | The plan | Against the hand-made test |
|---|---|---|
| (a) H001 | strategies, mean, split market, other_part 2022-01-01, sign_across, coins old; supported if both market cells have most strategies lower with p < 0.05, rejected if neither, open if one | the EXPIRY_17 design, its three outcomes E1/E2/E3 almost word for word; it filters to old coins at once (the hand-made test did that as its second measure) |
| (b) H002 | portfolio, mean, split market × period, other_part, difference; a written decomposition: mix share = (change in the share of down days) × (up mean − down mean, before) ÷ total drop; supported at ≥ 0.5 with no cell significantly lower | the 40 % mix / 60 % same-market split of EXPIRY_17's purpose table, as a rule fixed before |
| (c) H003 | strategies, split market × period, other_part, coins old, sign_across; **the verdicts are reversed correctly**: weakening on old coins alone → rejected | as expected; "old against new" not in the vocabulary: it names the follow-up (the same spec with coins all) |
| (d) H004 | trades, best_gain, random_entry, split period × strategy, sign_across across strategies; supported if ≥ 2/3 above random from 2022 | the MOVE_KEPT comparison that found the answer (best gain against random entry, from 2022); **missed: the split by market** (the hand-made found it in falling windows only). It names the second comparison (kept, by market) for the exit half |
| (e) H005 | modify, all, keep_gain 0.5; helps → supported, does not help → rejected; band 1/3, 1/2, 2/3 named as the judge's | exact |
| (f) H006 | modify, all, own_results 60; band 40/60/90 as the judge's | exact; it notes the judge's "not higher" fall is looser than the hypothesis's "lower" |
| H007 | untestable: derivatives, the old coins, from 2019-09-01; why: funding for 2 coins from 2023-11, no open interest, the choose part not covered | the step back's conclusion ("the next aspect is other information"), as an information request, not a weaker price test |

## What the outputs show
- **Holds:** it finds the quantity that separates, picks the cheapest kind every time, names the cell each rule reads,
  counts strategies as the cases (P6), leaves the band to the judge (P5), and refuses a weaker test when information
  is missing.
- **A tendency (run 1; fixed in run 3, below):** it adds `coins: old` in 4 of the 4 comparisons, also where the hypothesis does not blame coins (H001,
  H002, H004). It holds a possible alternative constant; it costs the newer coins' data. Not fixed: one run, and the
  hand-made tests did the same as a second measure. To watch in the first campaign.
- **One claim beyond its inputs:** H006's why says the 60-day fit "already failed across windows", inferred from P5's
  source name, not from a result it was given. Harmless here (the why is not read by code); the challenge step's
  checklist is where such a claim is caught.
- **One miss (H004):** the split by market dropped; the plan answers the hypothesis's main claim (entry or exit), not
  its "mostly in falling markets". A practitioner would keep both splits (period × market) and read strategies across
  them; the vocabulary allows two splits only, so the strategy dimension would go to the test.

## Second round (2026-12-10, the designer's review): two prompt fixes, two reruns
The designer asked for two fixes: (1) split or filter only by what the hypothesis names or what separates, all coins by
default; (2) `coin_age` is now a split of `comparison.md` (merged from `ccr-6624e33e-aakrpv`), and (c) should use it.
The expected plan for (c) was changed accordingly (split includes `market` and `coin_age`; no filter), after run 1.
| Run | Prompt change | Score | Plans filtered to old coins | (c) uses `coin_age` | Cost |
|---|---|---|---|---|---|
| 1 | (the first prompt, sha `9f882593d016`) | 29 of 30 | 4 of 4 | no (not in the vocabulary yet) | 0.3248 USD |
| 2 | fix 1 in the "split and filter" lines | 27 of 30 | 3 of 4 | no (filter old) | 0.8152 USD |
| 3 | + step 1's "hold constant" narrowed to what `if_false` names (its list of examples named "a different set of coins": the cause) | **29 of 30** | **0 of 4** | **yes** (split `coin_age` × `market`, verdicts read on the old-coin cells, the right way round) | 0.8299 USD |
| 4 | the modifiers read from the judge's registry (`reasoning/judge/helper/modifiers.py`, merged; `helper/modifiers.json` removed) and `comparison.md`'s new rule "the subject is what the statement names" (merged) | **29 of 30** | 0 of 4 | yes | 0.7428 USD |
| 5 | the definitions of `d93a97ef2f6` merged: plan kind `rule` (prompt and checks), measure `correlation`, split `bars_held`, filter `period` (read from the file), the line "a test needing a measure, split or filter not in this list, or a step to rerun, is not a comparison" | **28 of 30** | 0 of 4 | yes | 0.8177 USD |
Run 5 is the last run, on the current prompt (`../exercise_run/`). Its two misses: (d) as before (split `strategy`, now
with filter `period: from`, no market); (b) split `market` alone with baseline `other_part` 2022: the same before
against from-2022 reading per kind of market, but not the split `market` × `period` written in the expected plan, so
not scored (run 2 did the same; runs 1, 3, 4 split by both). (e) adds an `open` outcome. 19 of 19 outcomes are rules
(counted by hand); 7 of 7 readable at the first attempt, 0 fixes. No hypothesis of the exercise asks for a `rule`
plan: that kind is untested with the model (checks unit-tested).
Run 4 was the validated one before it (`../exercise_run/`; the prompt sha differs per plan only by the hypothesis pasted). The
same plans as run 3 in kind, subject, baseline, test and modifier; (a) now splits `market` × `period` with `other_part`.
Run 4: 18 of 18 outcomes are rules (counted by hand), 7 of 7 readable at the first attempt, 0 fixes. Run 3 (prompt sha `7b4f52852f43`, commit `7698060a4cd`). Its only miss is still (d): split
`period` × `strategy`, no `market`. Run 3 also: (b) split `market` × `period` with a written mix-share rule; (f) adds an
`open` outcome when the judge says `helps` but the worst fall is equal, not lower (the gap between the judge's "not
higher" and the hypothesis's "lower"). 17 of 17 outcomes are rules; 7 of 7 readable at the first attempt, 0 fixes.
The code also changed: a value list no longer takes the backticked words inside a value's explanation (`coin_age`'s
`old` and `new`); a test checks it (17 passed).
Total model cost of the five runs: **3.53 USD** (runs 2 and 3 cost more per call: each changed prompt is written to the
cache again).

## A limit of the exercise
The trading principles name their sources, runs of 2026-12-09, so in this exercise they hint at answers (run 1, H006:
"the 60-day fit already failed", from P5's source). In real use that is knowledge, so the sources stay; the exercise's
score may be higher than on hypotheses the principles say nothing about.

## Untested
- Hypotheses from a real diagnosis or read_test (fixtures only); a child hypothesis (no parent pasted).
- Whether `reasoning/comparison/` and `reasoning/judge/` (built in parallel) accept these plans: the shapes follow the
  README, not their code.
- A `pipeline` plan from the model (none of the seven asked for one); the retry path and the near-miss fixes with a real
  answer (0 occurred; unit-tested only, `test_plan_test.py`, 17 passed).
- The real information catalogue and the judge's own modifier list (fixtures meanwhile).
