# Night merge r01 LowerWick (2026-12-04): r01 and r02 both extended LowerWickComponent; combined, proven, r01 merged

Branch `night-merge-r01-lowerwick` (from the working branch `ccr-6624e33e-aakrpv` at `2f9eae86540`). Nothing merged
into the working branch; no PR; nothing written to the campaign's journal; the campaign not resumed. Scripts and
outputs: `night_merge_r01_lowerwick/`.

## Purpose and expected outcomes (written before the proofs)
The campaign `loop20261203b_campaign` stopped at 00:32 UTC: `night_merge` refused `loop20261203b_r01_run` (rule 3).
Two runs in parallel changed `LowerWickComponent`: r02 (merged) and r01. Purpose: merge r01 without losing or
changing what any run found. Expected: both changes keep the class's default output (else stop: the operator's);
their settings can be combined into one class (else stop, write why and the options); r01's files unchanged by the
merge; both test suites pass.

## 1. The case: what each run changed
Both runs answered the same wish (idea 102-01 of each run, "lower shadow in mean bar ranges"), each in two attempts
(build records `components/builds/LowerWickComponent/answer.md`, both kept).
| | r02 (`297caae7468`, merged) | r01 (`3d15f6afd6e`) |
|---|---|---|
| New settings | `base_period` (1) | `base_period` (1), `exclude_current` (0) |
| "range" | W / mean(high − low over the last `base_period` bars, bar t included) | the same; with `exclude_current` 1, the bars t−`base_period` .. t−1 |
| Mean | `np.mean(hs − ls)` | `np.sum(highs − lows) / base_period` (numpy computes the mean this way: bit-identical, proven below) |
| "close" with `base_period` ≠ 1 | refused at build | allowed, `base_period` not read |
| Bool `base_period` | `True` read as 1 | refused |

So: **the same setting name with the same meaning**, and r01 adds one more. Not the "cannot combine" case. **The
combined class is r01's** (it reads every setting of both runs). The two differences above touch no config: no
config uses "close" with a `base_period`, nor a bool (the parameter sets below).

## 2. The proofs (exact equality, or both NaN; every bar of every non-final cached Kraken coin: 32 coins on 1d)
`night_merge_r01_lowerwick/proof.py` (the parameter sets, bars and equality of `night_merge_fixes/same_output.py`).
Versions: BEFORE `860e904a7b7` (the class before both runs), R02 `2f9eae86540`, R01 r01's branch, COMBINED the merged file.
| Check | Parameter sets | Bars differing |
|---|---|---|
| R02 vs BEFORE, every existing config's parameters (`{}`, `relative_to` "range", and the spec's "close") | 3 | **0** of 244,509 |
| R01 vs BEFORE, the same | 3 | **0** of 244,509 |
| COMBINED vs BEFORE, the same | 3 | **0** of 244,509 |
| COMBINED vs R02, r02's own config (`base_period` 20) | 1 | **0** of 80,895 |
| COMBINED vs R01, r01's own configs (`base_period` 1 and 20, `exclude_current` 0) | 2 | **0** of 162,398 |
| R01 vs R02 on r02's setting (the two formulas) | 1 | **0** of 80,895 |
Output: `proof.txt` (on the merged file), `proof_combined_before_merge.txt` (the same on the combined class built
beforehand). Both defaults unchanged: nothing for the operator to decide.

One r01 config, `102-01_lower-shadow-length-rebound_1d`, asks `relative_to: "mean_range"` (its first attempt's
value). r01's own class refused it and r01 recorded the idea failed at step 4 (`loop.jsonl`, 19:32Z); the combined
class refuses it the same way ("refused by both" in `proof.txt`). Its record stands unchanged.

r01's two other extensions (`VolatilityScaledDistanceFromHighComponent`, `ReclaimedPriorLowPierceDepthComponent`,
not changed by any other run): merged by rule 1; every existing config's parameters compared, old against merged:
**0 of 1,532,877 bars differ** over 19 parameter sets (16 and 3, defaults included):
`proof_r01_other_extensions.txt`.

## 3. The merge (`night_merge_r01_lowerwick/merge_r01.py`, commit `ff3e5ec4abe`)
night_merge's rules, with the resolution for this class (as `merge_r02.py` did on 2026-12-03): this side's
LowerWickComponent block and catalogue row read as r01's before the rules run; the classing row by rule 4 (per-setting
rules joined: `base_period=20:0;base_period=20&exclude_current=0:0`, direction 0 both); the spec is r01's, its
SETTINGS gaining r02's (4 settings); the build record keeps both runs' records. The components file's checks (nothing
lost, nothing repeated) run on the three real sides with this one class set apart, and the merged class is asserted
equal to r01's. **21 conflicts**, none left.

**A second gap found by the merge:** `orchestration/common_record/INDEX.md` (one line per common record; r01 and the
working branch each added lines at the same place) had no rule: night_merge would have stopped there too. It is a file
sessions append to: merged by rule 2 here, and **added to rule 2 in `night_merge`** (one line in `LINES`, the card's
rule 2, a test `test_the_common_records_index_is_merged_line_by_line` that fails without it; 11 tests pass).

**Nothing lost:** of the 12,296 files r01 changed, every one is identical at the merged head except the shared files
(brief index, catalogue, classing, component index and journal, build record, common records' index, components file,
spec), the register's files and the portfolio's versions (rule 7). In the shared files every line each side added is
present (`lines_kept.txt`), except by design: the working branch's LowerWick block, catalogue row, classing row and
spec hand computation (replaced by r01's, combined), and the catalogue's class count (derived: 156 classes).

## 4. Register and portfolio
- `ideas_similarities_check.py --all`: exit 0, **436 books** (433 before; r01's 3 joined); **no nearest relative
  changed** (`register_change.txt`); commit `375283bd6a7`.
- `combine/helper/update.py`: exit 0, **v13 built** (131 candidates, v12 had 130: r01's `076-02.b1` joined); Sharpe
  2.173 (holding 1.058), as v12. **The portfolio's strategies did not change**: the same 17 books, the same weights.
  No v13 book and no v12 book uses LowerWickComponent. Commit `f89a8817bb4`.
- Brief numbers used by more than one brief (next steps 3e: reported, not renumbered): 55, one more than before
  this merge: **105**, now used by r01's `105_choppy-agitated-range-bottom-rebound` and the working branch's
  `105_falling-agitated-fresh-low-rebound`.

## 5. Tests (pinned venv `/home/user/venv`)
- Cards: **344 passed** (`pytest -q strategy_designer_v2/steps_cards`, 7 min), with the new night_merge test.
- Bot: **1704 passed**, 16 skipped, 75 deselected (`cd trading-bot && pytest -q`, 3.5 min).

## 6. For the morning (the operator's)
1. On the working branch, clean tree, no loop running on it:
   `git checkout ccr-6624e33e-aakrpv && git pull && git merge --no-edit origin/night-merge-r01-lowerwick`, then push.
   Not a fast-forward: the working branch moved after this branch started (`e2f439b155f` tick, `de3a2564830`
   reported: 3 lines of the campaign's journal only). Checked at 01:45 UTC: the merge is clean (no conflict).
2. `VENV_PYTHON strategy_designer_v2/steps_cards/orchestration/research_loop/helper/conductor.py record --campaign loop20261203b_campaign --run loop20261203b_r01_run merged`
   (it reads v13: strategies unchanged, so the stop rule's count of unchanged merges goes up by one).
3. `VENV_PYTHON strategy_designer_v2/steps_cards/orchestration/research_loop/helper/conductor.py resume --campaign loop20261203b_campaign`

## Step back
The second night in a row two parallel runs extended the same class, and again with the same setting (both answered
the same wish from the same box). The components card's open rule A would merge this case by itself (r02's class
stands; r01's configs with `exclude_current` 0 give the same values), but would drop `exclude_current` until asked
again; taking the class that reads both runs' settings, when one is a superset proven equal on every config, keeps it.
Proposal for the operator, not built: rule A plus "when one side's class reads every setting of the other and gives
the same values on both sides' configs, it stands".
