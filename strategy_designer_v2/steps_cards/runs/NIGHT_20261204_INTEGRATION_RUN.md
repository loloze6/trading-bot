# Night of 2026-12-04, integration: the night's tested fixes brought in, the rest recorded (build record)

**Asked by the designer (2026-12-04), on the operator's go ("go for 2"):** bring the night's adopted fixes onto one
branch, `night-20261204-integration` (from `ccr-6624e33e-aakrpv` at 7f105b2602e), with their cards, tests and run
records; bring the rejected tests as records only; record every decision; prove on v8 and the latest version. Not
merged into the working branch (a campaign runs on it): the designer merges through the loop's conductor. Nothing in
`trading-bot/`.

## Purpose and expected outcomes (written before the proof)
| # | Outcome | Shown by |
|---|---|---|
| P1 | v8 and v13 (the latest) rebuilt with the branch: `boxes.csv`, `portfolio.json`, `measures.json` and the analysis's `periods.csv`, `supply.csv`, `direction.json` identical byte for byte (fix 1 flips nothing; fix 2 moves no need on v8 to v13: their first book on each coin-day is a daily one) | `night_20261204_integration/proof.md` |
| P2 | Only the analysis's `contributions.csv.gz` and `analysis.md` differ, by (a) alone: "no box" becomes "regime not ready" and "regime unknown", the same coin-days and money, every other row the same | the same |
| P3 | The cards' tests pass | pytest, pinned venv |

## What was brought, from where
| Branch (its top) | Brought | Not brought |
|---|---|---|
| `night-fix-rounding-regime-source` (c0d75cde256) | **fix 1** (a decision reads the unrounded number; rounding only in a file: `boxes.table` / `for_file` / `shown`, `combine.sharpe`; 5 places), **fix 2** (the need reads the coin's daily regime, `boxes.daily_regimes`); their tests; wording in `common/direction.md`, the combine and analysis cards, now "adopted 2026-12-04"; the run file and folder (final state: the two 0.65 MB tables it committed then removed are not in this branch's history) | its branch history (files taken at the final state, one commit) |
| `night-test-entry-day-box` (48b066d7436) | **(a) as the standard**, not an option: one rule in `common/contribution.md` ("No box: regime not ready or regime unknown"), two groups in place of "no box" in `analyse_portfolio.py` (one more column in the analysis's window table); `regime_or_strategy.py` reads both as no box; the full history from `regime.history_bars` (475 days) rather than a number written in; the run file and folder | **(c)** (an entry day in the box it opens): rejected, its code (`read_book(entry_day)`, `cells`/`select`'s pass-through, `weighted`'s branch, `close_regime`, the CLI flags) and its test not brought |
| `rule5-box-of-the-day` (e4b0d384930) | the combine card's decision row, the run file and folder, the INDEX line | (the option was already removed there) |
| `night-measure-admission-gain`, `night-measure-long-short-mix`, `night-reading-loop-aim`, `night-readings-a25-b28`, `night-test-admission-sharpe-direction` | run files, run folders, INDEX lines | every code change of `night-test-admission-sharpe-direction` (options `fit` / `fit_filter` and `recent` / `recent_half`, their tests): both rejected |
Scripts in a run folder that need a removed option say on which commit they ran (6: `night_fix_rounding_regime_source/
rebuild.py`; `night_test_entry_day_box/rebuild.py`, `rule2.py`; `night_test_admission_sharpe_direction/a1_admission.py`,
`a2_direction.py`, `a2c_first_box.py`). The decisions: `topics/NEXT_STEPS.md` (section A, "The night of 2026-12-03/04"),
and the combine card's Decisions (rule 5 box of the day; the gain test and the Sharpe-condition test with their
out-of-sample numbers, the operator's decision 2026-12-04).

## The proof (`night_20261204_integration/`: `rebuild.py`, `proof.py`, `proof.md`)
v8 and v13 rebuilt (rules 1 to 5 from their own candidates, step 11, the analysis) by the same script, once on the
working branch's code (7f105b2602e: the five helpers put back, then restored) and once on this branch's.
| Version | Files | Identical, byte for byte | Differing |
|---|---|---|---|
| v8 (15 books, Sharpe 2.161 both) | 8 | 6 | `analysis/contributions.csv.gz`, `analysis/analysis.md` |
| v13 (17 books, Sharpe 2.173 both) | 8 | 6 | the same two |
The differences, all from (a):
- `contributions.csv.gz`: every row outside "no box" identical; "no box" split, the same coin-days and money by
  window, book and category (to the file's rounding, 1e-8): v8 67.30 points over 180,253 coin-days = regime not ready 32.91 +
  regime unknown 34.38; v13 67.29 over 193,715 = 32.91 + 34.37 (the night test's v8: 32.9 / 34.4).
- `analysis.md`: the "no box" line becomes two in each box table (6 lines more), and the table by window and group gets
  one column more (its 33 rows rewritten, values unchanged).
**Outcomes: P1 and P2.** Fix 2 moves nothing on v8 and v13 (`direction.json`, `supply.csv` identical); fix 1 flips
nothing (`boxes.csv`, `portfolio.json`, `measures.json` identical).

## Tests
`/home/user/venv/bin/python -m pytest -q strategy_designer_v2/steps_cards` on this branch: **350 passed** (8 min 0 s; venv `/home/user/venv` made from `trading-bot/requirements.txt`). **Outcome P3.** The bot's own tests were not run: nothing in `trading-bot/` changed.

## The diff against the working branch (`git diff ccr-6624e33e-aakrpv...HEAD --stat`, summarised)
- Code and tests (9 files): `combine/helper/` `boxes.py`, `combine.py`, `final_test.py`, `update.py`, `test_boxes.py`,
  `test_update.py`; `portfolio_analysis/helper/` `analyse_portfolio.py`, `test_analyse_portfolio.py`;
  `regime_or_strategy/helper/regime_or_strategy.py` (one line).
- Cards: `common/contribution.md`, `common/direction.md`, `combine/card.md`, `portfolio_analysis/card.md`,
  `topics/NEXT_STEPS.md`, `runs/INDEX.md` (9 lines).
- Records: 9 run files (the 8 brought and this one) and their 9 folders under `runs/` (`night_fix_rounding_regime_source`
  12 files, `night_test_entry_day_box` 60, `rule5_box_of_the_day` 9, `night_admission_gain` 8, `night_long_short_mix` 8,
  `night_loop_aim` 35, `night_readings_a25_b28` 17, `night_test_admission_sharpe_direction` 13,
  `night_20261204_integration` 3). Nothing else.
Not done: v8 to v13's stored analyses in `portfolio_analysis/<v>/` are not rewritten here (they still say "no box");
the next analysis written by `combine/update.py` after the merge carries the split. Rewriting them is one command per
version, the designer's or the operator's call.

## The names (the operator, 2026-12-04, relayed by the designer)
The two groups were first written "no box, warm-up" and "no box, unsettled"; the operator named them **"regime not
ready"** (fewer bars of history than the regime's rule needs) and **"regime unknown"** (the history is enough, the
agitation has not settled). Renamed in `common/contribution.md`, `analyse_portfolio.py` (`NOT_READY`, `UNKNOWN`,
`NO_BOX`; `regime_or_strategy.py` reads the tuple `NO_BOX`, no change there), its test, the analysis card,
`NEXT_STEPS.md` and this file. **No rule changed**: the split is still at the regime's full history, 475 days.
`common/regime.md`, "What a regime is": the single "unknown" state is now the two words, one sentence each (a strategy
written for a regime holds no position in either), and the table's "Both" row is two rows.
**Every place that reads "unknown", checked** (names only changed):
| Place | What "unknown" means there | Changed |
|---|---|---|
| `regime.py` (`UNKNOWN`, the states, `bar_states`, the later verdict), `combine/helper/boxes.py` (`day_regimes`, `daily_regimes`), `analyse_portfolio.py` (no regime: "no box") | the one value the records' columns and the code write for "no regime at this bar", either cause | no: a stored value of every record; `regime.md` now says the value covers both words |
| `regime.md`: the later verdict ("an agitation still unsettled then"), time in each regime, a box's presence | the value `unknown` / no regime | wording: "regime unknown" where only an unsettled agitation is meant; "`unknown` (regime not ready or regime unknown)" where both are |
| `contribution.md`, "no box" | no regime that day | wording: "regime not ready or regime unknown" |
| `backtest_record.md` (the columns' values) | the column value `unknown` | no (the value's name) |
| `target_box.md`, `earlier_idea_sides.py`, `ideas_similarities_check.py` | an idea's **side** unknown: another notion | no |
**Proof:** v8 and v13 rebuilt again with the names: against the earlier rebuild, `boxes.csv`, `portfolio.json`, `measures.json`, `periods.csv`, `supply.csv`, `direction.json` identical byte for byte; `analysis.md` differs only by the two names; `contributions.csv.gz` holds the same rows with the two names (its rows sorted by group name, so their order moves). Cards' tests after the rename: **350 passed** (7 min 42 s).

