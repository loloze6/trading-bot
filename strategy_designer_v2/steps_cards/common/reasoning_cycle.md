# The reasoning cycle: from the portfolio's weakness to tested hypotheses

(Shared definition. **Status: in force 2026-12-10 (the operator: "Go for both"; proposed 2026-12-09, topic 72); built as `reasoning/cycle/`;
runs side by side with the research loop until the operator switches (topic 72, switches 2 and 3).** Notion D.)

## Business objective, one question
**What should we test next to explain and fix where the portfolio is weak, and what did each test teach us?**
Why: on 2026-12-09 the step back reached in one day what the loop had not reached in several nights (the weakness is
in falling markets, at the entry, not the exit; no regime holds the losses; one strategy expired; one protection helps
modestly; the next aspect is other information) by diagnosing first, writing hypotheses with predictions, testing the
cheapest one that separates them, and letting each verdict choose the next question.

## What the cycle is
**The cycle is a campaign's sequence of turns. A campaign starts with one diagnosis of a portfolio version; each turn
takes one open hypothesis, plans its test with expected outcomes, runs it, reads the verdict from those outcomes, has
the verdict challenged, and adds what it learned to the list.** Standard practice: the **scientific method** as a
**decision tree** (each answer chooses the next question), with a **red team** (the challenge) on every conclusion.

## The steps of a turn (one card each, `reasoning/`)
| Step | What it does | AI | Output |
|---|---|---|---|
| **diagnosis** (once per campaign) | runs the fixed diagnosis set of comparisons on the portfolio (code), then writes the first hypotheses from the facts (one model call) | yes | facts, hypotheses |
| **choose** (code, inside the cycle) | the next open hypothesis by the rule below | no | its id |
| **plan_test** | writes the test: a comparison specification (`comparison.md`), a change (`change.md`), a replay (`replay.md`) or a brief for the pipeline, and its expected outcomes, before anything runs (one model call); the cheapest kind that separates the hypothesis, even when it blames a rule of the workflow | yes | the plan |
| **run** (code) | `reasoning/comparison/`, `reasoning/judge/` or `reasoning/replay/` (a rule of the workflow run again: checking a rule is a test like any other; adopting it is the operator's, 2026-12-10); a replay whose part is not built yet waits for it, listed in the report; a `pipeline` plan is handed to `run_brief` (not run by the cycle until the operator's switch 3) | no | the result |
| **read_test** | the verdict, by the expected outcomes, and the new hypotheses the result suggests; a supported cause is followed by a candidate fix (a `change`) when a modifier fits, since the cycle's objective is to explain and fix (one model call) | yes | the verdict |
| **challenge** | the verdict's assumptions against the checklist and the trading principles, given the hypothesis's earlier tests; keeps it or reopens it with a test that would settle it and that none of the earlier tests already ran (one model call) | yes | the challenge |

## The rule that chooses the next hypothesis (one rule, no score to tune)
Among the open hypotheses:
1. **the aspect tested least** (counted by verdicts given in this campaign: an untested aspect first). This is the step
   back built in: a line that keeps failing moves the cycle to another aspect;
2. then **a hypothesis never tested before a retest** (the first campaign, 2026-12-10: with the oldest first, retests of
   the same few hypotheses crowded out the untested ones, 12 of 30 turns);
3. then **the cheapest test**: `comparison` (reads records), then `change` (simulates a component on the
   portfolio), then `replay` (runs a rule of the workflow again; a hypothesis's test kind `rule`), then `pipeline`
   (builds and backtests a new strategy);
4. then the **oldest** (by id).
A hypothesis reopened by its challenge is open again, with the redo its challenge named.

## A verdict
`supported` or `rejected` by the expected outcome the result meets; `open` when it meets none, or when the challenge
reopens it. A verdict is never changed by hand; a new test makes a new verdict.

## The checklist (the challenge reads every verdict against it)
| Item | The question |
|---|---|
| sample | How many independent cases (episodes, strategies, coins) carry the result, not days? |
| period | Was anything chosen on the years it is judged on? |
| baseline | Is it compared with what would have happened otherwise (holding, a random entry, without the change)? |
| setting | One setting, or a band? |
| lookahead | Is every decision made on data known at the previous close? |
| frame | Is the measure in the frame that decides (the size follows the worst fall at the factors)? |
| aspect | Does the conclusion follow for the aspect the hypothesis names, or for another one? |
And every principle of `trading_principles.md`.

## Stop, and the report
A campaign stops on the operator, its budget, or no open hypothesis. Its report lists every hypothesis with its verdict,
the aspects tested and not tested (an untested aspect is never reported as a dead end: CLAUDE.md), the information
requests (`information.md`), the changes the judge found helpful and the rules a replay found helpful (adopting a
rule is the operator's: shared code), and the replays waiting for their part, for the operator. It changes nothing that
trades.

## Storage
Each step writes its outputs in its own folder, `reasoning/<step>/<campaign>_run/`, one file per hypothesis; the cycle
keeps the campaign's register (`hypotheses.json`, rebuilt from the steps' files), journal and report in
`reasoning/cycle/<campaign>_run/`.
