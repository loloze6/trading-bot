# Hypothesis: a stated reason why the portfolio is weak, or could be better

(Shared definition. **Status: in force 2026-12-10 (the operator: "Go for both"; proposed 2026-12-09, topic 72); used by the reasoning layer
`reasoning/`.** The operator, 2026-12-09: "think step by step implementation, business definition for each,
standardization". Notion A of topic 72.)

## Business objective, one question
**What exactly do we believe is wrong (or could be better) in the portfolio, and what would we see if we were right?**
Why: on 2026-12-09 the step back went from "the portfolio is flat since 2022" to findings by listing reasons, each with
what it predicts, and testing the one that separates them best. Without a stated prediction, a test can only confirm.

## What a hypothesis is
**A hypothesis is one sentence saying why the portfolio is weak or could be better, the aspect of the work it blames,
and what we would observe if it is true and if it is false, observable by one comparison or one change.**
Standard practice: the **scientific hypothesis** (falsifiable: it says what would prove it wrong) as used in
**performance diagnosis**: every claim about a result names the evidence that would refute it.
- A hypothesis is about the portfolio and the work that builds it, never about one idea: "the high-RSI idea continues"
  is an idea (`idea_definition.md`); "the portfolio loses in falling markets because its entries lost their edge there"
  is a hypothesis.
- It is written before its test, and its prediction is not changed after the test is read.

## The aspects (a fixed list: the objective taken word by word)
Every hypothesis blames exactly one aspect. The list is complete and fixed (CLAUDE.md, "a dead end means step back").
Each aspect has a business definition and the line where it stops ("Not this"): a hypothesis is filed under the
aspect whose definition names what it blames.
| Aspect | Business definition | Not this | Example (2026-12-09) |
|---|---|---|---|
| **market** | what the market itself did: its mix of rising, falling and choppy periods, and whether an effect still exists in prices, whatever our work does | how we label periods (regime) | "more falling windows since 2022 explain the flat years" |
| **data drawn** | which coins and which years the research reads to explore, choose and judge ideas | what kind of information a strategy reads (information) | "the analysts explore 2016-2021 only" |
| **information** | the kinds of information a strategy can read to decide (price, volume, funding, other coins...), with their history, granularity and live availability (`information.md`) | which coins or years (data drawn) | "the losses come from crowded rises that only funding shows" |
| **regime** | how a period is labelled (trend and agitation, of a coin or the market), and what the label lets a strategy or a rule do | what the market did (market) | "no regime holds the portfolio's drawdown" |
| **ideas** | what the research proposes to test: the briefs, their themes, the ideas written from them (steps 1, 2, 7) | how an idea is found real (test) | "the ideas are textbook patterns, crowded" |
| **test** | how the workflow decides an idea is real (step 5): its measure, its threshold, its years, its chance to confirm | whether it pays (judge) | "regime-limited ideas rarely get a fair chance" |
| **judge** | how the workflow decides a strategy enters, changes or leaves the portfolio (step 6, the admission rules, the judge of `change.md`) | a trade's entry or exit (execution) | "a strategy that cuts falls is refused for not paying alone" |
| **portfolio** | which strategies are held together, at what weights, and how they overlap | the money each gets per coin (sizing) | "one held strategy expired" |
| **sizing** | how a forecast becomes money at work: the multipliers, the size, the cap, the safety stop (`sizing.md`) | which strategies are held (portfolio) | "the sizing scales a calmer portfolio back up" |
| **execution** | what a strategy does with a move once it decides: its trades' entries, exits and holding, their costs and fills | whether it is admitted (judge) | "the strategies give back the move" |

## What the reasoning layer writes: hypotheses whose remedy is a research direction (R1-R4; the operator, 2026-12-10)
The layer's question is standard: **"How can we build a stronger portfolio?"** (R1), for any portfolio, any time, never
tied to a date or a decline. Its one output is research directions (`direction.md`, "A research direction"): it gives
direction to the research workflow, and does not challenge the workflow's rules or the portfolio creation logic (R4).
So **the layer writes only hypotheses whose remedy is a research direction**: a hypothesis says **where new
strategies could make the portfolio stronger** (a gap: money the portfolio does not take, a market state, a side or a
kind of information it does not cover, a loss no held strategy offsets) and what we would observe if that gap and an
opportunity in it exist. The aspect list above stays as defined (in force); the layer's hypotheses blame one of:
| Aspect in the frame | Why it is in the layer's frame |
|---|---|
| **market** | what the market offers where the portfolio does not take it: an opportunity for new strategies |
| **regime** | a market state (a box) where the portfolio is weak or absent: the direction's box |
| **information** | a kind of information no held strategy reads that could serve there: the direction's information |
| **ideas** | a kind of idea (a source of return, a horizon) the research has not proposed: the direction's theme |
| **portfolio** | what the portfolio holds lacks something (a source of return, a side, a counterweight in its falls) that a new strategy would add; never a change of its composition by hand |
**Out of the frame:** `data drawn`, `test`, `judge`, `sizing` (they change how the workflow or the portfolio creation
logic decides: rules, R4) and `execution` (it changes what held strategies do: a change of the portfolio, not a
direction). A hypothesis written on them, or whose test kind is `change` or `rule`, is recorded with status
`out of frame`, listed in the report, never tested by the layer (the judge and the replay stay the operator's tools).
**The layer's test kinds:** `comparison` (evidence on existing records and market data that the gap and an opportunity
exist) and `pipeline` (the direction itself, written as a brief for `run_brief`); `untestable` stays (an information
request, listed, never blocking).

## The fields (three lines each)
- **`id`**: `H` and three digits, in its campaign (`H001`); a child's id is its own number, with `parent` naming the
  hypothesis it came from.
  - For: one name in every file of its test. Used by: every reasoning step. Without it: verdicts that cannot be traced.
- **`aspect`**: one value of the list above.
  - For: the step back (which aspects were tested). Used by: the cycle's choice. Without it: a dead end looks final.
- **`statement`**: one sentence: what is wrong or could be better, and why.
  - For: what is tested. Used by: the test plan, the reader. Without it: the test drifts to what is easy to measure.
- **`if_true`** and **`if_false`**: what we would observe in each case, in measurable words (a sign, a count, a
  difference against a baseline, a portfolio measure with and without a change).
  - For: a test that can say no. Used by: the test plan (its expected outcomes). Without it: every result "supports".
- **`test_kind`**: `comparison` (a reading of existing records, `comparison.md`), `change` (a change judged on the
  portfolio, `change.md`), `pipeline` (needs a new strategy or component built: a brief for steps 1 to 7), or `rule`
  (a change to how the workflow decides: an admission rule, step 5's or step 6's bar, the sizing, the regime label; its
  test is a replay, `replay.md`: the rule run again with one setting changed, side by side with today's, judged by the
  judge's rule; checking it changes nothing, adopting it is the operator's: CLAUDE.md, shared code). The kind is the
  author's guess: the test plan takes a comparison or a change first whenever one separates the hypothesis.
  - For: the cost and route of its test. Used by: the cycle's choice (cheapest first). Without it: a brief is written
    for what a table would answer.
- **`rests_on`**: the facts the hypothesis cites (a table and row of the diagnosis's facts, or a result file).
  - For: a hypothesis that rests on something measured. Used by: the reader, the challenge. Without it: a hypothesis
    from nowhere.
- **`source`**: `diagnosis`, `reading` (written by the reader of another hypothesis's test), `operator`.
  - For: where it came from. Used by: the operator. Without it: no track of the reasoning.
- **`status`**: `open` (not tested, or reopened), `supported`, `rejected`, `untestable` (needs information that does
  not exist: an information request, `information.md`), `out of frame` (outside the reasoning layer's frame, above).
  - For: the list's state. Used by: the cycle. Without it: a hypothesis tested twice, or never.

## In prompts
A prompt pastes the aspects (names, business definitions, "Not this") and the fields, never the examples column: the examples are
findings of 2026-12-09, for the reader of this card.

## Storage
One JSON file per hypothesis in the step that wrote it (`reasoning/diagnosis/<campaign>_run/hypotheses/`, or
`reasoning/read_test/<campaign>_run/` for a child); the campaign's register is rebuilt from them by the cycle
(`reasoning/cycle/<campaign>_run/hypotheses.json`), never edited by hand.

## What a hypothesis is not
Not an idea to trade, not a test, not a verdict; it chooses nothing by itself.
