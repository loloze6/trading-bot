# Hypothesis: a stated reason why the portfolio is weak, or could be better

(Shared definition. **Status: proposed 2026-12-09 (topic 72), for the operator's review; used by the reasoning layer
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
| Aspect | What it covers | Example (2026-12-09) |
|---|---|---|
| **market** | what the market did: its mix of rising and falling periods, an effect that faded | "more falling windows since 2022 explain the flat years" |
| **data drawn** | which coins and years the research reads | "the analysts explore 2016-2021 only" |
| **information** | what a strategy can read (`information.md`) | "the losses come from crowded rises that only funding shows" |
| **regime** | how a period's kind is labelled | "no regime holds the portfolio's drawdown" |
| **ideas** | the briefs and the ideas written from them | "the ideas are textbook patterns, crowded" |
| **test** | step 5: whether an idea is real | "regime-limited ideas rarely get a fair chance" |
| **judge** | what decides whether a strategy enters, changes or leaves the portfolio (`change.md`); not a trade's entry, which is execution | "a strategy that cuts falls is refused for not paying alone" |
| **portfolio** | which strategies are held, their weights | "one held strategy expired" |
| **sizing** | how a forecast becomes money at work (`sizing.md`) | "the sizing scales a calmer portfolio back up" |
| **execution** | what a strategy does with a move: a trade's entry, its exit, its holding, its costs | "the strategies give back the move" |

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
  test is the rule replayed on existing results, side by side, and the rule is the operator's: CLAUDE.md, shared code).
  - For: the cost and route of its test. Used by: the cycle's choice (cheapest first). Without it: a brief is written
    for what a table would answer.
- **`rests_on`**: the facts the hypothesis cites (a table and row of the diagnosis's facts, or a result file).
  - For: a hypothesis that rests on something measured. Used by: the reader, the challenge. Without it: a hypothesis
    from nowhere.
- **`source`**: `diagnosis`, `reading` (written by the reader of another hypothesis's test), `operator`.
  - For: where it came from. Used by: the operator. Without it: no track of the reasoning.
- **`status`**: `open` (not tested, or reopened), `supported`, `rejected`, `untestable` (needs information that does
  not exist: an information request, `information.md`).
  - For: the list's state. Used by: the cycle. Without it: a hypothesis tested twice, or never.

## In prompts
A prompt pastes the aspects (names and what each covers) and the fields, never the examples column: the examples are
findings of 2026-12-09, for the reader of this card.

## Storage
One JSON file per hypothesis in the step that wrote it (`reasoning/diagnosis/<campaign>_run/hypotheses/`, or
`reasoning/read_test/<campaign>_run/` for a child); the campaign's register is rebuilt from them by the cycle
(`reasoning/cycle/<campaign>_run/hypotheses.json`), never edited by hand.

## What a hypothesis is not
Not an idea to trade, not a test, not a verdict; it chooses nothing by itself.
