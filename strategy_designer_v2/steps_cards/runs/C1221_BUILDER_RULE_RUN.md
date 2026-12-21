# C1221: a component rebuild never deletes another component's helper (E34, branch `c1221-builder-rule`)

## State
2026-12-21 04:20 UTC: done. One commit on `c1221-builder-rule` (from the working branch `0463b190fbd`), pushed, nothing
merged. For the designer's review, then his merge.

## For the operator
**What can go wrong today.** When the components step rebuilds a component (adds a setting to it), it cuts the old
class out of the components file and puts the new one in. It took "the class" to run up to the next class, so anything
written between the two (a shared helper function, a constant, a section's comment) was cut out with it and lost. This
happened once (2026-12-18: the lending-rate run's 3 build attempts all failed because a constant under another class
vanished). On today's file it would delete code under 3 classes: the whale constants (under GatedSmaTrendLongOnly), the
history helper `trailing_return_stds` (under DistanceFromHigh), and session B's helpers for the other coins
`_list_period`, `other_coins`, `coin_moves`, `market_moves` (under SlideAfterSharpFallDiscountedByPriorFall since the
merge), plus the section comments under several more.

**The rule, in one line.** A class ends at the first line that is not indented and not blank: whatever follows it
(another class, a helper, a constant, a comment) is never part of it.

**The proof.**
| Check | Result |
|---|---|
| A toy file (a class, then a section comment, a constant, a function, then another class), rebuilt | the comment, constant and function stay; fails on the old rule |
| Every class of the real components file (180+), rebuilt from its exact code plus one line | only that class's lines change, the rest byte for byte; on the old rule it fails (first at KeltnerBreakoutComponent: its section comment) |
| Real past builds re-applied (`components/builds/*/answer.md`, at the commit where the file first held the recorded class) | 170 builds: 6 give the recorded file exactly; 164 the recorded class with every other line of the file before kept (their commit changed the file elsewhere too: merges, several classes); **0 differ**; 12 records hold no class in that form |
| The components step's tests | 18 passed |
| The bot suite (with `test_built_components.py`) | 2,035 passed, 8 skipped, 0 failed |

**The risk.** None measured: no class of the components file has an unindented line inside its own code (measured),
so the rule never cuts a class short. If one ever did, the rebuilt file would fail its checks and the build is undone.

## The detail
- `components/helper/build_component.py` `class_source`: the class's `class` line and the blank or indented lines after
  it, up to the first top-level line that is not the class's (before: up to the next `class`). `with_class` (the write
  back) and every reader use it: one definition in the step.
- `trading-bot/tests/component_harness.py` `old_params` (the settings an older class reads, for the standard checks)
  used the same old rule (a helper's `parameters.get` below a class counted as the class's): the same rule now.
- Tests: `components/helper/test_components.py`: `test_a_rebuild_never_deletes_the_module_code_after_its_class`,
  `test_rebuilding_any_real_class_changes_only_that_class` (both fail on the old rule, pass on the new).
- Proof (d): `runs/c1221_builder_rule/reapply_builds.py`, `reapply_builds.json`.
- The constant that started this (`_YIELD_MATURITIES`, 2026-12-18) was already moved into its class (`978e01af341`); it
  can stay there.
