# The reasoning cycle: from the portfolio's gaps to ranked research directions

(Shared definition. **Status: in force 2026-12-10 (the operator: "Go for both"; proposed 2026-12-09, topic 72); built as `reasoning/cycle/`;
its directions are launched by hand with `run_brief` (topic 72).** Notion D.
**Reframed 2026-12-10 (the operator's review, R1 to R4, topic 72):** the question is standard, the output is research
directions; the layer gives direction to the research and does not challenge the workflow's rules or the portfolio
creation logic.)

## Business objective, one question
**How can we build a stronger portfolio?** (R1: the standard question, for any portfolio, any time; never a question
tied to a date or a decline.) The answer is **research directions** (`direction.md`, "A research direction"): what the
research workflow should look for next, where, with which information, and the measured gap it would fill, ranked.
Why (R2; worded by the operator, 2026-12-13): the main workflow has three moves: run a brief (the research loop, steps
1 to 7), build the portfolio (`combine`), and **what's next: define the next brief, and its box, so that the next runs
find a stronger portfolio**. The first two are out of the layer's scope (R3, R4); the third is its purpose. Until now
the next brief was written by hand (the box chooser, `--target-box auto`, gives a box, no brief), and finding where to
go next needed a step back by hand. The cycle is that step back made standard.

## What the cycle is
**The cycle is a campaign's sequence of turns. A campaign starts with one diagnosis of a portfolio version; each turn
takes one open hypothesis (where new strategies could make the portfolio stronger, `hypothesis.md`, "What the reasoning
layer writes"), plans its test with expected outcomes, runs it, reads the verdict from those outcomes, has the verdict
challenged, and adds what it learned to the list. A supported hypothesis ends in a research direction; a rejected one
sends the cycle back to another aspect.** Standard practice: the **scientific method** as a **decision tree** (each
answer chooses the next question), with a **red team** (the challenge) on every conclusion.

## The steps of a turn (one card each, `reasoning/`)
| Step | What it does | AI | Output |
|---|---|---|---|
| **diagnosis** (once per campaign) | runs the fixed diagnosis set of comparisons on the portfolio (code), then asks "how can we build a stronger portfolio?" of the facts: the first hypotheses, each a gap where new strategies could strengthen it (one model call) | yes | facts, hypotheses |
| **choose** (code, inside the cycle) | the next open hypothesis by the rule below | no | its id |
| **plan_test** | writes the test, before anything runs (one model call): a comparison (`comparison.md`: evidence on existing records that the gap and an opportunity exist) with its expected outcomes, or a pipeline plan (the research direction itself: its theme, box, information, and what the research would show if it works) | yes | the plan |
| **run** (code) | a comparison: `reasoning/comparison/`. A pipeline plan: the cycle writes the research direction file (`direction.md`), not run by the cycle | no | the result, or the direction |
| **read_test** | the verdict, by the expected outcomes; a supported hypothesis is followed by its research direction (a child of test kind `pipeline`, with the gap's size read from the result); a rejected one by hypotheses on another aspect (the step back) (one model call) | yes | the verdict |
| **challenge** | the verdict's assumptions against the checklist and the trading principles, given the hypothesis's earlier tests; checks that a gap a direction would rest on is measured on several independent cases, against a baseline, not one episode; keeps it or reopens it with a comparison that would settle it (one model call) | yes | the challenge |
The judge (`change.md`) and the replay (`replay.md`) stay tools for the operator; the layer does not plan them (R4).

## The rule that chooses the next hypothesis (one rule, no score to tune)
Among the open hypotheses (a hypothesis `out of frame` is never chosen; a `pipeline` child is chosen once its parent
is `supported`):
1. **the aspect tested least** (counted by verdicts given in this campaign: an untested aspect first). This is the step
   back built in: a line that keeps failing moves the cycle to another aspect;
2. then **a hypothesis never tested before a retest** (the first campaign, 2026-12-10: with the oldest first, retests of
   the same few hypotheses crowded out the untested ones, 12 of 30 turns);
3. then **the cheapest test**: `comparison` (reads records), then `pipeline` (writes the direction);
4. then the **oldest** (by id).
A hypothesis reopened by its challenge is open again, with the redo its challenge named.

## A verdict
`supported` or `rejected` by the expected outcome the result meets; `open` when it meets none, or when the challenge
reopens it. A verdict is never changed by hand; a new test makes a new verdict.

## The research directions, ranked (one rule)
**Each research direction is ranked by its gap size (`portfolio_gap.md`): the portfolio's loss in points of return
over its deepest falls in the market state the direction's box names, carried by the sides other than the box's own;
the largest first.** Written by code from the campaign's diagnosis (since 2026-12-11; before, read by the model, and
every direction of the third campaign had none). Ties: the oldest hypothesis id. A direction with no box is listed
after, oldest first, with "size not measured". **To review (topic 72, the operator's review, section 5):** one ranking across the four
positions of `hypothesis.md` (the gap above measures the room of a hedge or a both-ways strategy only); "rise with
cost" ranked last (rule 4 refuses a strategy related to a held one). Why this rule: the portfolio is judged on return per unit of fall; the
more of its falls a strategy can offset, the more it can strengthen it; a strategy on the side that carries the loss
falls with it (the night of 2026-12-10).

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
the aspects tested and not tested (an untested aspect is never reported as a dead end: CLAUDE.md), the hypotheses out
of the frame, the information requests (`information.md`), and **ends with the ranked research directions**, each with
its `run_brief`-ready file and command. It changes nothing that trades.

## Storage
Each step writes its outputs in its own folder, `reasoning/<step>/<campaign>_run/`, one file per hypothesis; the cycle
keeps the campaign's register (`hypotheses.json`, rebuilt from the steps' files), journal, report and research
directions (`directions/`) in `reasoning/cycle/<campaign>_run/`.
