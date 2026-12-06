# Night merge fixes (2026-12-03): the first research-loop round merged, its two component extensions checked, the loop's two defects fixed

Branch `night-merge-fixes` (from the working branch `ccr-6624e33e-aakrpv` at `b6e14aa32af`). Nothing merged into the
working branch; no PR. Scripts and outputs: `night_merge_fixes/`.

## Purpose and expected outcomes (written before the proofs)
The campaign `night20261203_campaign` stopped at its second merge. Purpose: merge the four runs without losing or
changing what any run found, by rule; fix the rules that broke. Expected: r03's two extensions keep every existing
config's output (else stop: the operator's decision); r02 and r03 can be combined (else stop and ask); each run's
own files unchanged; v8's records unchanged; both test suites pass.

## 1. r03's two extensions against the components card
| Class | New settings | Build record | Proof: old class (`4941c052f0d`, before the night) against new, every bar of every non-final coin, every parameter set an existing config uses, exact equality |
|---|---|---|---|
| `FallCloseLocationComponent` | `side` ("down" default, "up" the rise-side mirror) | `components/builds/FallCloseLocationComponent/answer.md`: every check passed, bot's suite 1694 passed | 5 parameter sets on 1d (including the defaults `{}`): **0 of 401,115 bars differ** |
| `MeanBarRangeRatioComponent` | `range` ("absolute" default, "relative"), `form` ("ratio" default, "expansion") | `.../MeanBarRangeRatioComponent/answer.md`: every check passed | 6 sets on 1d, 2 on 4h (16 coins): **0 of 881,512 bars differ** |

The defaults are unchanged: nothing for the operator to decide. (`proof_r03_defaults.txt` also lists r02's own `side: up`
config, which the old class cannot read: 80,256 bars differ there, as they must.) Note: the components step's own defaults check uses 3
coins and a 1e-9 tolerance; this proof uses every non-final coin, every config's parameters and exact equality.
One remark: r03's class now refuses `exclude_current: true/false` (a bool), which the old class accepted as 1/0. No
config uses a bool (checked by the proof's parameter sets). Outputs: `proof_r03_defaults.txt`,
`proof_existing_configs.txt` (the same check against the final merged class).

## 2. The classing file: one row per class
- r03's build had **replaced** the two classes' rows (FallCloseLocation: 6 strategy configs, direction -1, "today's fall
  times how low the close sits in the bar" became 0 configs, +1, other words). Both rows restored as they were;
  r03's new setting written as the file's format does: `side=up:+1` in `direction_by_setting`. MeanBarRangeRatio's new
  settings keep its direction (0): nothing to add.
- **Line endings: LF.** The file was the only CRLF text file of the cards (written once by a CSV writer's default);
  the components step writes LF, so does every other file. The four runs had already rewritten it in LF; kept.
- **The rule in code:** `components/helper/build_component.py`, `with_classing`: a new class adds its row; an existing
  class keeps its row, and what the new setting changes (direction, information, source when the row's source is "by
  setting") is added as a rule on the new settings (`new_settings_of`: the settings the old class does not read).
  Test: `test_an_extended_class_keeps_its_row_and_its_new_setting_goes_in_the_per_setting_columns`; the existing test
  that expected the replacement now expects the row kept. The prompt says so in one line. Card: Checks in code.

## 3. The merges (on this branch)
| Run | How | Conflicts |
|---|---|---|
| r03 | already merged (`2a541967d58`) | |
| r04 | `night_merge`, new rule 4 (the classing's rows keyed by class) | 4, by rule (component index, classing, brief index, journal) |
| r01 | `night_merge` | 6, by rule (+ the components file, the catalogue) |
| r02 | stopped by `night_merge` as expected (FallCloseLocation changed on both sides); merged by `night_merge_fixes/merge_r02.py`: night_merge's rules, with r02's version of the class, its catalogue row and its classing row read as the merged one | 8 |

**r02 and r03 combined:** both added **the same setting**, `side` ("down" default, "up" the mirror), same formulas
(r02 writes the std move as (close[t] − close[t-1]) / close[t-1], r03 as close[t] / close[t-1] − 1: equal up to the
last bit; r03's keeps the old default exactly). So the combined class is r03's, already merged. The spec gains r02's
setting; the build record keeps both runs' records. Proof (exact equality, every non-final coin):
| Check | Parameter sets | Bars differing |
|---|---|---|
| every existing config, merged class vs before the night | 13 | **0** |
| r02's own config (`097-03`, `side: up`, `mean_bar_range`), merged class vs r02's class | 1 | **0** |
| r03's own configs (3: FallCloseLocation ×2, MeanBarRangeRatio relative/expansion), merged vs r03's class | 3 | **0** |

**Each run's results unchanged by the merge:** of the files each run wrote (r01 16,480, r02 13,359, r03 13,595, r04
14,478), every one is identical at the merged head except the shared files the runs append to (brief index, component
index and journal, catalogue, classing, components file, spec, build record) and the register's derived files; in those,
every line each run added is present, except r02's catalogue row of the combined class (replaced by r03's, by design).
Each run's new classes have their classing row, unchanged: 151 classes, 151 rows. The components file: only the two
extended classes changed against the night's start; 5 new classes.

The register's rebuild (`--all`) and the portfolio update (`update.py`): see "Register and portfolio" below.

## 4. The loop's two defects
- **(b) the dirty tree.** Rule 10 of the research loop's card: whoever writes the journal commits it, at once. Every
  `conductor.py` subcommand that writes the campaign's folder (start, tick, record, done, stop, resume) commits that
  folder, and only it, before returning; nothing pushed. In the helper, not the session's prompt: one place for every
  caller; a prompt step can be skipped. The conductor session's prompt step 5 becomes "push". Test:
  `test_every_subcommand_commits_what_it_wrote_so_the_merge_finds_a_clean_tree`; the dry campaign's merge stand-in now
  asserts a clean tree with no commit by hand.
- **(a) keep the session alive.** `session_prompt`: run_brief in the background; the session wakes itself every 20
  minutes (send_later); at each wake, the loop's stop line means done, otherwise a dead loop is restarted in the
  background. Test: `test_a_loop_run_session_keeps_itself_alive_until_the_loop_stops`. The card's prompt text updated.
- **The dry campaign's expected journal is unchanged** (the commits change no journal line): the proof passes as is.

## 5. The rule for the future (not built)
In `components/card.md`, "Open": recommended **A**, at the merge the version already merged stands and the later run's
configs that use the class are checked against it on real bars (today's proof made a helper); all equal: merged and
its setting re-asked as an open wish; any difference: stop for the operator. Alternatives B (refuse while another
run is in flight: a gate) and C (a new class: breaks one component per measure).

## v8's records
v8's strategies use neither extended class (checked). One v8 book's common record rerun on the merged code:
`night6_yearlow_run/031-01.g1_weekly-gains-carry-into-saturday_1d`, BTC, its 32 windows: **32 of 32 rows identical**
to the committed `run.md` (trades, forecast vs next return, net return). Output: `v8_rerun.txt`.

## Register and portfolio
- `ideas_similarities_check.py --all`: exit 0, **418 books compared** (r01's new book joined; its returns committed);
  commit `7b9dbb9e33a`, 419 files. No nearest relative changed; the comparisons' numbers moved in the 4th to 6th
  significant digit (e.g. a share explained 0.0010072 -> 0.0010072), and `made_utc`.
- `combine/helper/update.py`: exit 0, "the list of candidates (122) and the rules are those of v8: no new version".
  So the night's four runs gave **no new candidate**: for the campaign's stop rule, all four merges leave the
  portfolio's strategies unchanged.

## Tests (pinned venv)
- Cards: **342 passed** (`pytest -q strategy_designer_v2/steps_cards`, 9 min), with the new ones: components 1,
  night_merge 1, conductor 2.
- Bot: **1707 passed**, 8 skipped (`cd trading-bot && pytest -q`, 4 min).

## Not done / for the operator
- The campaign is stopped (rule 3, r04's failed merge). This branch holds the four merges; merging it into the working
  branch, recording the merges (`record merged` for r04, r01, r02) and `resume` are the operator's.
- Rule A of section 5 is a proposal.
