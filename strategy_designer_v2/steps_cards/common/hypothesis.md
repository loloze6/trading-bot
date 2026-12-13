# Hypothesis: a new strategy the portfolio lacks, and why adding it would make the portfolio stronger

(Shared definition. **The design below: decided 2026-12-13 (the operator's review of the reasoning layer, section 3:
"Ok, go"); built: not yet.** Until the layer is rebuilt on it (the operator's go, with its proof), the layer's code
reads the earlier frame, kept at the end of this card under "Read by the code until the rebuild". Notion A of topic 72.)

## Business objective, one question
**What new strategy should the research look for next, so that adding it raises the portfolio's return at the accepted
fall?** "Stronger" is the judge's measure (`change.md`): the yearly return once the account's size is set from the
portfolio's own worst fall, higher over all years and from 2022. The question holds for any portfolio, at any time
(R1); the remedy is always a new strategy found by the research (R4).

## What a hypothesis is
**A hypothesis is one sentence that names a strategy the portfolio does not have, says why adding it would raise the
return at the accepted fall (its position, below), where the research should look for it (its address), and what past
records would show if it were false.**
Standard practice: the **scientific hypothesis** (it says what would prove it wrong), applied to the standard rule of
**portfolio construction** for adding an asset (below).

## The rule it rests on
**A new strategy strengthens the portfolio when what it earns is larger than what it costs during the portfolio's
falls.** The two terms are the judge's measure split in two: the return it adds (at any time; most of it while the
portfolio rises, as the portfolio rises most of the time) and what it does to the worst fall, which sets the size
(`sizing.md`). It is the standard rule for adding an asset to a portfolio (its own return against what it adds to the
portfolio's risk), with the portfolio's falls as the risk, because our size is set by the worst fall.
| Word | What it is |
|---|---|
| **the portfolio's falls** | its deepest falls, peak to trough, read on the portfolio sized as the judge sizes it (open point 1) |
| **the rest of the time** | every day outside those falls |

## Its position: what the new strategy would do during the falls and the rest of the time
| | **During the falls: earns** | **During the falls: stays out** (no position, or flat) | **During the falls: loses** |
|---|---|---|---|
| **The rest of the time: earns** | **both ways**: helps on both terms | **rise without cost**: any return it earns helps | **rise with cost**: helps only if it earns more than it adds to the falls |
| **The rest of the time: earns nothing, or loses** | **hedge**: helps if the fall it removes outweighs what it costs the rest of the time | adds nothing: not a hypothesis | harms: not a hypothesis |
Four positions can strengthen the portfolio; every new strategy is in exactly one cell. Seen on the live portfolio
(v8, 2026-12-13, branch `night20261210_phase_d`, `runs/night20261210_phase_d.md`): 11 of its 15 strategies are "rise
with cost" (018-05.b1: +85.6 points the rest of the time, −16.9 in the 5 falls), 4 stay out of the falls, none earns
in them; `122-02.d1` is "rise without cost" (+5.31 points the rest of the time; +0.45 in one fall, out of the four
others).

## Its address: where the research should look
| Part | What it is | Becomes |
|---|---|---|
| **box** | a market state and a side (`regime.md`) | the research run's target box |
| **market behaviour** | how the market behaves there, why money is there, and what would prove it wrong | the theme of the brief |
| **information** | what the strategy would read (`information.md`) | said in the theme; a kind not provided is an information request |
The address is not a category of hypotheses: every hypothesis gives one.

## A hypothesis's fields (decided 2026-12-13)
| Field | What it holds | Why it is needed |
|---|---|---|
| `id`, `parent` | `H` and three digits; the hypothesis it came from | one name in every file of its test |
| `statement` | the one sentence | what is tested |
| `position` | both ways, rise without cost, rise with cost, or hedge | how the portfolio would get stronger, and so which check of the place applies |
| `box`, `behaviour`, `information` | its address | where and with what the research searches |
| `place` | what the portfolio does in that box, measured from the diagnosis: its points in the falls and the rest of the time, its share of positions, what its held strategies earn there | shows that the position is open in that box |
| `if_true`, `if_false` | what the checks would show in each case, written before they run | a test that can say no |
| `rests_on`, `source` | the facts it cites; diagnosis, reading of another test, or operator | traces the reasoning |
| `status` | open, supported, rejected, untestable (needs information that does not exist), research direction | the list's state |

## The checks before any research (comparisons on past records, `comparison.md`)
1. **The place**, by its position: **hedge, both ways**: the portfolio loses in that box during its falls (a loss to
   cut). **Rise without cost**: money the portfolio does not take in that box the rest of the time, and its side there
   does not lose during the falls. **Rise with cost**: what the held strategies earn in that box against their loss
   in the falls (the bar a new one must beat).
2. **The opportunity:** the market behaviour shows in most episodes (each episode one case), against a baseline
   (holding, a random entry), before 2022 and from 2022.
- Both met: **supported**, followed by its research direction (`direction.md`: theme, box, position).
- One not met: **rejected**; the next hypothesis is taken from another position or another address (the step back).

## Out of the step (R4)
Removing, re-weighting or protecting held strategies, and changing a rule of the workflow or of the portfolio creation:
the operator's matters, with the judge (`change.md`) and the replay (`replay.md`) as tools.

## Open points (doubts; the designer's suggestion; the operator decides)
| # | Doubt | Suggestion |
|---|---|---|
| 1 | Which falls: only the single worst fall sets the size, but one fall is one case | the 5 deepest falls (as the diagnosis set defines them), with the worst shown beside (P6: one case supports nothing) |
| 2 | A strategy that does not exist yet: a full position in the box is a poor stand-in for a selective strategy (`122-02.d1` earns where a full long would lose) | the opportunity check reads the market behaviour the hypothesis names, not a full position; when the comparison tool cannot express it, open point 3 |
| 3 | Hypotheses no comparison can test (H015, the night of 2026-12-10's success, came this way) | kept, labelled "not tested by the layer", ranked after the tested ones: the research run is their test |
| 4 | One ranking across positions: a hedge removes fall, a rise without cost adds return; today two rules choose a box (the gap, the box chooser) | both converted into the judge's unit, the gain in return at the accepted fall; one ranking; the doubt: rough estimates |
| 5 | "Rise with cost": rule 4 refuses a strategy related to a held one (5 of the night's 6 real and paying strategies) | allowed, ranked last; its evidence must show the behaviour earns more there than the held strategies, per point of fall |
| 6 | Where "stays out" ends | no number in the definition: the position is the hypothesis's aim; the judge's verdict on the strategy found decides |
Noted, not a doubt: adding a strategy to a shared box lowers the weights of the strategies there (rule 5); only the
judge counts it.

# Read by the code until the rebuild (the frame of 2026-12-10; replaced by the design above when the layer is rebuilt)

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
