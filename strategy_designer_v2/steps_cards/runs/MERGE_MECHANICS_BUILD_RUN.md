# Merge mechanics (2026-12-04): rule A built in night_merge (rule 8); approved branches merged by the conductor

Branch `merge-mechanics-rule-a-approved` (from the working branch `ccr-6624e33e-aakrpv` at `7f105b2602e`). The
operator's go (2026-12-04, "go for 1 and 3"). Nothing merged into the working branch; no PR; the running campaign's
folder (`loop20261203_campaign`) not touched. Scripts and outputs: `merge_mechanics_build/`.

## Purpose and expected outcomes (written before the proofs)
1. **Rule A** (`night_merge`, an existing class both sides changed differently): the two real cases, replayed from
   their commits, merge by rule with the class the hand resolution kept (FallCloseLocation: r03's, already merged;
   LowerWick: r01's, the branch's); a case whose values differ stops. Every other real merge of the two nights,
   replayed with the new code, gives the files its merge commit has.
2. **Approved branches** (`research_loop`'s conductor): an `approve` line in the journal; `tick` prints its merge after
   the finished runs, in approval order; recorded as a run's merge; a failed one stops the campaign; never counted in
   the stop rule's streak. The dry campaign's expected journal unchanged (it has no approval).
3. Both test suites pass on the pinned venv.

## 1. Rule A, built as night_merge's rule 8
**The business definition** (night_merge card, "What a merged night is", and rule 8): when both sides changed the same
existing class, the version already merged stands, unless one side's class reads every setting of the other (then
that one is the candidate); it is kept only if, on the daily bars of every non-final coin, it gives every config that
uses the class the values that config's results were computed with. Then the other side's block, catalogue row and
classing row are read as the kept one's (the classing row's per-setting rules joined, this side's first); the spec is
the kept side's, its `SETTINGS` the union of both; the build record keeps both records. Otherwise: stop, as before.

**One reading changed from the go's wording, for the operator to confirm.** The go said "gives exactly the values of
each side's class for every config". Measured on the FallClose case, that reading **stops**: r02's class computes the
std move as (close[t] − close[t−1]) / close[t−1], r03's (kept) as close[t] / close[t−1] − 1. They differ in the last
digits (at most **1.6e-11 relative**, on about half the bars: 4,773 of 10,192 on 4 coins at the defaults) on the
configs from before, the defaults included. No result was ever computed with r02's class on those configs. Built
instead: a config from before is compared with **the class before both changes**, a side's own new config with
**that side's class**. That is the comparison the two hand proofs made (`NIGHT_MERGE_FIXES_RUN.md`,
`NIGHT_MERGE_R01_LOWERWICK_RUN.md`). LowerWick merges under either reading. The literal reading is a small change
in `class_kept`, should the operator prefer it.

**The two real cases replayed from their commits** (`merge_mechanics_build/replay_rule8.txt`; the test
`test_rule8_replays_the_two_real_cases_to_the_class_the_hand_resolution_kept`, 2 passed):
| Case | Before the hand merge → branch | Kept by rule 8 | Bars compared (32 coins, 1d) | Bars differing | Files differing from the hand merge |
|---|---|---|---|---|---|
| night20261203_r02 (FallCloseLocation) | `adabba7c723` ← `01a4da698d3` | this side's (r03's), as by hand | 481,658: 5 parameter sets from before, 2 this side's own, 1 r02's own | **0** | 1: the build record's heading line for r02's record (words, not content) |
| loop20261203b_r01 (LowerWick) | `2f9eae86540` ← `88aaca714fb` | the branch's (r01's), as by hand | 243,901: 2 from before, 1 r02's own, 3 r01's own | **0** | 1: the same heading line |
The class, its spec's `SETTINGS`, its catalogue row and its classing row are the hand merge's in both.

**Two defects found by the replays and fixed before they passed:**
- the file check counted lines with the other side's block replaced, so a line this side had removed elsewhere looked
  kept ("line lost"); now the check runs on the three real sides with the rule 8 class set apart, and the class is
  checked to be the kept side's exactly (as `merge_r01.py` did by hand);
- the classing row: rule 4 took r02's rewritten FallClose row (0 configs, direction +1, new words: r02's build
  rewrote rows, a defect of the components step fixed 2026-12-03). It is now the kept side's row, its per-setting
  rules joined this side's first.

**Tests** (`test_night_merge.py`, 17): the two real replays; LowerWick and FallClose in small (kept, spec joined, both
records kept, commit message); a difference on a side's own config stops the merge (19 of 20 bars, the final coin
never read); neither side reading all settings stops it.

## 2. Every other real merge of the two nights, replayed with the new code
| Merge | Conflicts | Against its merge commit (`replay.txt`) | Before this build vs now (`old_vs_new.txt`) |
|---|---|---|---|
| night20261203 r03, r04, r01 | 0, 4, 6 | **identical** | |
| loop20261203b r03 | 0 | 10 files differ: the portfolio's v9 (rule 7, added after that merge) | **identical** (0 files) |
| loop20261203b r02, r05, r04 | 16, 25, 22 (10, 19, 16 then) | 1 file differs: the register's `INDEX.md` (derived, rebuilt after every merge; rules added after those merges) | **identical** (0 files each) |
(`replay.txt`'s last two lines, the rule 8 cases, predate the two fixes of section 1; their current replay is `replay_rule8.txt`.)
So where no rule 8 case exists, the build changes nothing. The differences from the old merge commits come from rules
added before this build.

## 3. Approved branches merged by the conductor
**Business definition** (research_loop card, words): an approved branch is a line `approve <branch> by the operator
<date> <why>` in the campaign's journal, written by `conductor.py approve --campaign C --branch B --why TEXT`. The
designer runs it on the operator's go. Rule 2: merges first, the finished runs in finishing order, then the approved
branches in approval order. New rule 11: the same `night_merge`; recorded `merged`/`failed` with `--branch`; a failed
one stops the campaign (and is printed again after `resume`); it never counts in the stop rule's streak, neither adding
to it nor restarting it; the next run's merge is compared with the version it left. Card: words, rules 2 and 11,
calls, the actions table, the conductor session's prompt (step 4: `--branch B` for an approved branch), precondition 4.
Tests (`test_conductor.py`, 18): runs first, then approved branches in approval order, no launch beside a due merge,
printed again and not repeated, never in the streak; a failed one stops, reported, and is due again after `resume`;
recording an unapproved branch refused; an approval without the go's words refused. **The dry campaign's expected
journal is unchanged** (no approval in it; the tick line gets an `approved` field only when one is pending).

## 4. CLAUDE.md, proposed wording (not edited)
"**Never merge into the working branch while a loop runs on it**, except through the loop's conductor: a finished
run, or a branch the operator approved (`conductor.py approve`, `orchestration/research_loop/card.md`, rule 11)."

## 5. Tests (pinned venv `/home/user/venv`, built in this container from `trading-bot/requirements.txt`)
- Cards: **352 passed** (`pytest -q strategy_designer_v2/steps_cards`, 26 min, the two real replays included; 344
  before: + 6 night_merge, + 2 conductor).
- Bot: **1712 passed**, 8 skipped, 75 deselected (`cd trading-bot && pytest -q`, 3 min). No file of `trading-bot/`
  changed.

## Not done / for the operator
- Confirm the reading of rule 8 (section 1): "the values a config's results were computed with" (built), or "each
  side's class on every config" (literal; FallClose would have stopped).
- The real-case tests take minutes each (32 coins, every bar) and skip in a shallow clone (their commits are needed);
  the cards' suite is that much longer.
- CLAUDE.md's wording (section 4) is the operator's to apply. Merging this branch into the working branch: through
  the conductor itself, once approved (`approve` needs this branch's code on the working branch first, so this first
  merge is by hand, with no loop merging at that moment).

## Step back
Both hand resolutions are now one rule. The replay found what reading the code would not have: the literal wording stops
the case it was meant to solve, on last-digit differences no result ever used. The rule now compares a config with
the class its results came from.
