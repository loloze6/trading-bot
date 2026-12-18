# Step card: hypotheses (the reasoning layer's step 2; built 2026-12-13 on the decided design)

**Replaced by today's chain (facts → why → need → direction → check; the operator, 2026-12-15, topic 72: "the layer's order: fact, why, need, how"); nothing in today's chain calls it; kept until the clean-up list (`../../runs/NIGHT_20261218_CLEAN_UP_RUN.md`, b1).**

(Sections of `../../HOW_WE_DESIGN_A_CARD.md`. The definition is `../../common/hypothesis.md`, the decided part (above
"Read by the code until the rebuild"); this card applies it and adds no rule of its own. Variants compared: none yet,
one model; said, not skipped.)


**Since 2026-12-14 (adjustments A1 and A4, `../../runs/REASONING_LAYER_V2_TEST_RUN.md`, decided by the designer): step
3 (the need, `../room/card.md`) checks the room of every (box, position) pair first (`../room/C_run/pairs.json`), each
pair with room given to the model with its need sentence; this step writes one hypothesis for
each pair with room, its box and position set by code (the model writes statement, behaviour, information, if_true,
if_false, rests_on); `information` lists only the kinds the strategy needs. No step back: a pair without room is never
given; the chain calls again for pairs left unwritten. Where the sections below say the model chooses the position or
the box, or describe the step back, this paragraph rules.**

## 1. Business objective, one question
**What new strategy should the research look for next, so that adding it raises the portfolio's return at the accepted
fall?** (`hypothesis.md`, word for word.)

## 2. Input
- The campaign's diagnosis facts: `reasoning/diagnosis/C_run/facts.md` (step 1, unchanged).
- Pasted in the call (closed book): the decided definition (`hypothesis.md`'s business objective, what a hypothesis
  is, its words, the rule, the position grid, the address, the fields, the room rules, "Out of the step"), **without
  examples**: every sentence naming a date, a strategy or a version (a finding of a past campaign) is dropped, and every
  table's example column (`lib.without_examples`); the information catalogue's summary (`../information/catalogue.md`,
  its "By kind" table); every hypothesis the campaign already wrote.
- A step back (`--step-back`): also the hypotheses step 3 found without room and no step back has answered yet, each
  with its rule and its numbers (`reasoning/room/C_run/H<nnn>.json`).

## 3. Output
```
reasoning/hypotheses/C_run/H001.json ...   one file per hypothesis (the fields below)
reasoning/hypotheses/C_run/call_<turn>.json the call: turn, kind (first, step back), model, prompt sha256, cost, seconds,
                                           the hypotheses written, the answers set aside with their reason, the minor
                                           deviations fixed, counts by position, the information requests
reasoning/hypotheses/C_run/answer_<turn>.txt the model's raw answer (audit)
```

## 4. What a hypothesis is
`hypothesis.md`: one sentence that names a strategy the portfolio does not have, says how adding it would raise the
return at the accepted fall (its **position**: both ways, rise without cost, rise with cost, hedge) and where the
research should look for it (its **address**: box, market behaviour, information).

## 5. The fields (`hypothesis.md`, "A hypothesis's fields")
`id`, `parent`, `statement`, `position`, `box`, `behaviour`, `information`, `if_true`, `if_false`, `rests_on`,
`source`, `status`; plus `information_request` when the status is `needs information`.
- **`id`**: `H` and three digits, numbered on in the campaign across turns. For: one name in every file. Used by: steps
  3 and 4, the chain. Without it: a verdict that cannot be traced.
- **`parent`**: a step back's hypothesis names the rejected one it replaces (code keeps it only if that one was given
  as rejected). For: the reasoning's trace. Used by: the chain (a rejected hypothesis is answered once). Without it:
  the same rejection answered again and again.
- **`source`**: `diagnosis` (turn 1) or `reading` (a step back: written from step 3's verdicts).
- **`status`** at writing: `open`, or `needs information` when the information names a kind no data read by the
  workflow provides (`../information/catalogue.json`: rows available and read by the workflow; today price, volume,
  calendar), or names no kind of the eight. Step 3 then sets supported / rejected; the chain, research direction.

## 6. Storage and naming
One JSON file per hypothesis in `C_run/`, the campaign's register rebuilt by the chain (`../directions/C_run/hypotheses.json`).

## 7. The AI
- **What it does:** writes 6 to 12 hypotheses from the facts (turn 1), or others from another position or address (a
  step back). One call per turn, closed book (`../../common/lib.py` `call`: no tools, no files, empty folder).
- **Model:** `claude-opus-5-5` by default (`--model`). **Prompt:** `helper/system_prompt.md` (the role, the question,
  what a good hypothesis is, the answer's JSON shape; no example).
- **Checks in code** (minor deviations fixed and recorded, never refused; only an unreadable answer is sent back once):
  - a position written in another case or with `_`/`-` is fixed; a box is read by `target_box.parse_box` (one of the
    twelve) and written as `box_name`;
  - **exactly one of the four positions and a full address** (box, behaviour, information), else set aside
    (`incomplete`);
  - **no two hypotheses of the campaign share (box, position)**: the later one set aside;
  - **nothing out of the step (R4):** a statement whose words act on the held strategies (remove, drop, retire,
    exclude, re-weight, protect, stop-loss on held / existing / current ones) or change a rule (rule, threshold,
    admission, sizing, label, bar) is set aside with its words (`OUT_OF_STEP`, one list);
  - **information:** each kind named is read against the catalogue; a kind no data provides gives `needs information`
    with the kinds as its `information_request`.
- **Cost:** about 0.3 to 1 USD a call (recorded in `call_<turn>.json`).

## 8. Quality criteria
Every hypothesis with one position and a full address; none sharing (box, position); none out of the step; each resting
on cited facts; several positions and boxes covered when the facts allow it (counted, not required).

## 9. Fixed inputs for the iterations
The facts of `diagnosis/fourth_20261211_run/` (equal to step 1's rerun, `../diagnosis/validation/reading.md`).

## 10. Variants compared
None yet (one model). Said, not skipped: a comparison of models is the operator's matrix.

## 11. Who judges the output
Code (the checks above), then step 3 (room), then the research (steps 5 and 6) for the behaviour.

## 12. Done when
Its tests pass (`helper/test_hypothesize.py`) and the validation call meets `validation/expected.md`
(`validation/reading.md`). Status: see the reading.

## 13. Open
- The out-of-step check reads words: a statement can slip past it or be set aside wrongly; every set-aside answer is
  kept with its words in `call_<turn>.json`, and the validation reads the written ones by hand.

## 14. What this step does not do
It does not check room (step 3), rank (step 4), or test the market behaviour (the research).
