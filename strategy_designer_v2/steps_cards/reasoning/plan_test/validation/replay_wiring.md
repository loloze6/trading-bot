# Replay wiring: plan_test writes replays, the cycle runs them, the cheapest test first (2026-12-10)

The operator, 2026-12-10: checking a rule is a replay (`common/replay.md`), run like any test; only adopting it is
theirs. And when a comparison or a change can separate a hypothesis, those come first (the cheapest test).
Branch `replay-wiring`.

## What changes
| Where | Before | After |
|---|---|---|
| plan_test | kind `rule`: `{"what", "replay"}` in words, never run | kind `replay`: a spec of `common/replay.md` (`part`, `portfolio`, `setting`, `band_on`, `setting_kind`, `chosen_on`), checked by the frame's own rules; the prompt says a comparison or a change comes first whenever one separates |
| cycle | a `rule` plan "awaiting the operator", never run | a `replay` plan run by `replay.py SPEC --out replay/C_run/T.json`, then read and challenged; a part not built yet: listed ("awaiting the part"), not an error; a replay that helps is listed for the operator to adopt |
| choice rule | comparison, change, then rule and pipeline alike | comparison, change, replay, then pipeline |
| read_test, challenge | read a comparison or a judge's result | also a replay's result (verdict, decisions, judge's rows); a challenge's redo may be a replay |

## The proof (expected outcomes written before it ran)
plan_test run again, one model call each (`claude-opus-5-5`), in parallel, on the 9 hypotheses whose plan today is a
`rule` (first_20261210_run: H004, H006, H008, H010, H029; second_20261210_run: H005, H006, H008, H015), copied into
`reasoning/plan_test/wiring_20261210_run/` (the committed campaigns are not touched). Then the frame
(`replay.py`) on each replay spec written, to show what the cycle would get.

| # | Expected outcome | Holds when |
|---|---|---|
| E1 | Readable: 9 of 9 plans written; every replay spec passes the frame's checks (a part of the four, `chosen_on` ends before the last day, a valid band) | 9 of 9 |
| E2 | No plan of kind `rule` any more | 0 of 9 |
| E3 | A comparison or a change when the hypothesis's `if_true` / `if_false` name a quantity the records hold or a change gives: first H004 (the correlation of two strategies inside the deepest falls: `correlation` split by `fall`), first H029 (one strategy's trades, before and from 2022, against a random entry), second H008 (the same pair's correlation in the falls, or a change on the pair) | at least 2 of 3 |
| E4 | A replay when the separating quantity is a decision a rule of the workflow would make differently: first H006 (sizing), first H008 (regime), first H010 (step5), second H005 (admission), second H006 (step5), second H015 (admission) | at least 5 of 6 |
| E5 | The replay's part is the one the hypothesis blames (the list in E4) | every replay of E4 |
| E6 | Each plan's `why` says why the kind was chosen (why no comparison or change separates, for a replay) | 9 of 9, read by hand |
| E7 | The frame on each replay spec: "not built yet" (no part is built on this branch), which the cycle lists, not an error | every replay |
| E8 | Cost | under 5 USD (expected about 1.5) |

Tests: plan_test's spec check (the frame's rules), the cycle with a stub part (inside the test, never in `parts/`)
and with a part not built; read_test and challenge reading a replay result. Run:
`VENV -m pytest -q strategy_designer_v2/steps_cards/reasoning strategy_designer_v2/steps_cards/common/test_pinned.py`.

## What was found
(after the run)
