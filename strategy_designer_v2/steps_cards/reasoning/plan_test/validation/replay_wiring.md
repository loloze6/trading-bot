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

## What was found (2026-12-10, after the run)
The 9 plans: `reasoning/plan_test/wiring_20261210_run/{first,second}/H*.json` (their hypotheses copied beside them,
`hypotheses/`; the calls' lines in `run_log.txt`). 9 calls in parallel, 49.6 s for the slowest.

| Campaign, hypothesis (aspect) | Plan today | Kind now | Part, setting kind, `chosen_on` | Why (from the plan's `why`, shortened) | USD |
|---|---|---|---|---|---|
| first H004 (portfolio) | rule | **replay** | admission, none, 2016-2021 | the comparison's `correlation` pairs a member with the subject or the baseline, never two strategies; removing one of the pair is predicted by neither if_true nor if_false | 0.18 |
| first H006 (sizing) | rule | **replay** | sizing, length (window 365 d: 243, 365, 548), 2023-12-30 to 2025-06-30 | the records hold one sizing only; no modifier re-estimates the coin factors | 0.15 |
| first H008 (regime) | rule | **replay** | regime, length (history 180 d: 120, 180, 270), 2016-2024 | the comparison's `coin_regime` split uses today's label, so the unlabelled days stay blind; no modifier changes the label | 0.16 |
| first H010 (test) | rule | **replay** | step5, none (windows from 2022-01-01), 2022-2024 | the count of strategies failing step 5's bar is a decision of the rule; a Sharpe before / from 2022 cannot say whether it crosses the bar | 0.16 |
| first H029 (test) | rule | **comparison** | trades, mean, split strategy and `market_regime.agitation`, against a random entry, before 2022 | the trades' records hold the edge; no measure drops the 5 largest trades, so two rules bound it; a third outcome stays `open` | 0.28 (2 calls) |
| second H005 (judge) | rule | **replay** | admission, length (last 1096 d: 731, 1096, 1644), 2022-2024 | removing the 4 named strategies would choose and judge on the same years; only the admission's rule can name them on 2022-2024 and be judged from 2025 | 0.17 |
| second H006 (test) | rule | **replay** | step5, none (windows from 2022-01-01), 2022-2024 | the count of ideas losing step 5's significance is not in the records; a daily mean is a nearby quantity | 0.16 |
| second H008 (portfolio) | rule | **comparison** | strategies, `share_of_losses`, split fall and strategy | the pair's share of losses inside each of the 5 falls against their share outside measures the concentration directly; no modifier halves a weight | 0.17 |
| second H015 (judge) | rule | **replay** | admission, none (an added bar: return against holding in up windows), 2016-2021 | which strategies the bar removes or lets in is a decision of the rule; a comparison would show the lag, not the decision | 0.16 |

| # | Expected | Found | Held? |
|---|---|---|---|
| E1 | 9 of 9 readable, every replay spec passes the frame's checks | 9 of 9 written; 7 replay specs pass the check (part, band, `chosen_on` before the last day); 1 answer refused once and asked again (first H029: a split `market_regime.agitation` refused by plan_test though `comparison.md` and the comparison tool accept it: a defect of plan_test's check, fixed and tested after the run) | yes |
| E2 | 0 of 9 of kind `rule` | 0 | yes |
| E3 | at least 2 of 3 a comparison or a change (first H004, first H029, second H008) | 2 of 3: first H029 and second H008 comparisons; first H004 a replay, with a reason that holds (the comparison has no correlation between two members; `comparison.md`, `correlation`) | yes |
| E4 | at least 5 of 6 a replay | 6 of 6 | yes |
| E5 | the part blamed | 6 of 6 (sizing, regime, step5, admission, step5, admission) | yes |
| E6 | each `why` says why the kind | 9 of 9 (read by hand: each replay's `why` names the comparison or change that does not separate, and why) | yes |
| E7 | the frame on each replay spec: "not built yet" | 7 of 7: `replay: the part <part> is not built yet` (no part is on this branch); the cycle lists it ("awaiting the part") | yes |
| E8 | under 5 USD | 1.58 USD | yes |

**What the plans show beyond the outcomes (for the parts' builders and the designer)**
- **The setting's keys are free text** (`window_days`, `min_history_days`, `from`, `demotion_bar_last_days`,
  `return_vs_holding_in_up_windows`, `correlation_measured_on`): no part is built, so no part says which keys it
  takes. Once the parts are built, a part that does not know a key will stop at run time. Proposed: each part declares
  its setting's names (one line in its module), and plan_test's check and prompt read them, as they read the judge's
  modifiers. **Adopted by the designer (2026-12-10) and built after this proof:** each part declares `SETTINGS`;
  plan_test pastes them and refuses an undeclared name or a different kind (a test with a fake part; no model run).
- **A setting with no number gets a band of one** (first H004, H010; second H006, H015: four of seven). The plans say
  so (first H010: "a supported result should be checked again with a second start date").
- **`setting` and `chosen_on` overlap for step5** (first H010, second H006: windows `from` 2022-01-01, `chosen_on`
  2022-2024): the replayed rule must read only the windows inside `chosen_on`, else it reads the judge part. The step5
  part must cut its windows at the end of `chosen_on`; to say in its card.
- **Expected outcomes name numbers a replay holds** (counts of decisions that differ, the replay's verdict, the coin
  factors), except a few conditions that name a record the result may not carry (first H008 E1: "its admission
  record names a coin regime and side where it loses"); read_test then says the number is missing (outcome `none`).

## Tests
`VENV -m pytest -q strategy_designer_v2/steps_cards/reasoning strategy_designer_v2/steps_cards/common/test_pinned.py`:
**166 passed** (15 s). New or changed: plan_test 10 (the spec check, the request, a regime element), cycle 4 (a stub
part with the real frame; a part not built; an old `rule` plan; the choice order), read_test 1, challenge 1.

## Untested
- No replay result was read by the real read_test or challenge (no part is built: no result exists). Their code reads
  a replay result in the tests; their prompts' replay paragraphs are untested on a model call.
- The cycle with the real plan_test and a built part: not run (no part built).
