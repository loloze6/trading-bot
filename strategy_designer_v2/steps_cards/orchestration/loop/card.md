# Function card: loop (orchestration, agreed with the operator 2026-11-16; met on demo_run, `validation/reading.md`)

A function card, not a step card: no model of its own, so no prompt, no model variants. It has what a step card
has not: the turn of the loop, the selection of the next idea, stop rules, failures, where its state lives.

## Business objective, one question
Which ideas should the workflow try next, and what did it learn from them?

**Establish, from one starting idea (or the ideas already written in the run), a chain of tested ideas in which each next idea is one the analysis lines
proposed, chosen by one rule fixed in advance, until a stop rule is met, so that the workflow follows its own leads
towards ideas that are real and books that pay.**

## Input and output
- **Input:** a starting idea (step 2's or step 7's format) with its brief, optional when the run already holds ideas
  (how `run_brief` calls it), a run name, and an optional budget.
- **Output:** every idea it ran, each run by `run_idea` (its row, journal, logs); the queue (every idea proposed in
  the run, with its place in the order and what happened to it); the run's consumption.

## What a loop is
**A loop is a sequence of `run_idea` calls in one run: the first on the starting idea (when one is given), each next one on the idea the
selection rule picks among those the step 7 lines proposed in the run and not yet tested, until a stop rule is met.**

- **It chooses; the steps judge.** The only decision it makes is which idea comes next, by a rule written here.
- **One idea at a time.** Not "test everything": each turn picks one.
- **Its state is the run's files.** Nothing is kept anywhere else, so a loop stopped for any reason resumes.

## One turn
0. Turn every new discovery of the run into a brief (below).
1. Ask `select_next` for the run's candidates, ranked.
2. Check the stop rules; if one is met, stop and say which.
3. Call `run_idea` on the first candidate; go to 1.

## The selection of the next idea
Delegated to `select_next` (`../select_next/card.md`): the run's candidates ranked by the run's subject, then group,
then priority (score x w, the score being the record of the line that wrote the idea / (1 + its generation)), the
first is the next idea. The loop writes the ranking it used in its queue.

## Duplicates
Found by `select_next`: an idea already tested or already a candidate (same text, same data) is not run again.

## Stopping (operator, 2026-11-16)
The loop has no natural end (every tested idea brings new ones) and no default limit. It stops when:
- **the operator stops it:** it can be stopped at any time and resumed, nothing is lost, and the journal shows the
  spend after every idea;
- **a budget is given and reached** (`--budget USD`, optional): an idea already started is finished;
- **no candidate is left.**

An idea **confirmed with a profitable book** is marked in the queue ("GOAL REACHED"); the loop goes on.

## The components step (2026-11-17)
Between two ideas (after an idea's step 7, before the next is chosen), when the run has open wishes (components step 3
could not find), the loop calls the components step (`../../components/card.md`) on the run's open wishes:
- **every 10 turns** since its last call (counted from `loop.jsonl`, so restarts and resumes count right);
- **before stopping for "no candidate left"**: what it builds can unblock ideas, which `select_next` counts as candidates
  again, and the loop goes on.
It is never called twice without a turn between in one call of the loop, nor once the budget is reached. Its cost
counts in the run's spend. Each call is one line in `loop.jsonl` (`"components"`).

**A call that did not answer is asked again once (E35; the operator, 2026-12-21: "go if no risk of loop hole";
`../../runs/E1221_RUN.md`).** When the loop would stop for "no candidate left", open wishes remain, no turn has run since
the last components call and that call did not answer (refused by the model service, or ended in an error: its line's
outcome is not "ok"), the loop calls the components step again: **at most once per call of the loop**. It answers: the
ideas it unblocks are tested. It does not: the loop stops with the cause, the service's refusal
("not run: the model service refused a call (the components step: <its message>; resume the loop later)") or
"the components step did not answer (<outcome>): <its message>", never "no candidate left", and never a second call.
Why: on 2026-12-18 the leaders run's call was refused by the usage limit; resumed twice, the loop stopped "no candidate
left" with 8 wishes open (the step was then called by hand).

## Discoveries become briefs (operator, 2026-11-24; topic 50)
A discovery is a pattern off a brief's theme that line 7.e or 7.g found (`../../common/theme.md`), written in its
analysis's `discoveries/` folder. Before each turn, the loop turns every discovery of the run not yet handled into a
brief: `run_brief`'s step 1 with the discovery as its source (the brief gets its own number and its own theory), then
its step 2 (the brief's first ideas, in the run). `select_next` ranks those ideas as follow-ups of the idea the
discovery was found in (next steps 1n), and after every idea on the run's subject (next steps A33, 2026-12-18). Once per
discovery: one line in `loop.jsonl` (`"discovery"`: its file, the brief, the number of ideas, or why none). Not once
the budget is reached; a refused model call stops the loop, and the discovery is handled when it resumes. Steps 1 and
2 count in the run's spend.

**Corrected data (2026-12-18):** at its start (and on resume), the loop checks its run's tested ideas
(`../../common/corrections.py`; after taking a boxed run's ideas, before any turn, in every run): an idea whose step 4
record read rows the data files no longer hold is listed in `corrections.json` (written only when one is found, or to
clear an earlier file) and one line in `loop.jsonl` (`"corrections"`); `select_next` offers it again and `run_idea` tests
it again from step 4 (`../../common/data_use.md`, section 3, "Corrected data"). Code only.

**In a run with a target box** (`../../common/target_box.md`, written by `run_brief --target-box`; next steps B2.1,
the operator 2026-11-27): the box is part of the brief's theme, so the steps that write ideas keep to it (their prompt
says so); the loop adds no filter. Visibility, not control: each turn's line in `loop.jsonl` (the starting idea, a
resumed idea, a ranked idea) carries `in_box` (true or false: the idea's `regime:` line holds the box's regime and its
own side is the box's side: the idea's `side:` line, else its brief's "long only" or "short only", else unknown and
counted outside; next steps A12), so the reading counts the ideas written outside the box. Without a box, the
lines are as before.

**A boxed run starts from the ideas already written in its box** (next steps B13, the operator 2026-11-27;
`../../common/target_box.md`): before its first turn (and again on resume, for ideas not yet in the run), the loop takes
the untested ideas (no step 5 answer in any run) of every other run whose `regime:` line is the box's regime word for
word and whose own side is known and is the box's side (the same reading as `in_box`; before 2026-11-27 the brief's side
was read, and a brief without a side line counted as both: pilot A4's long box took ideas betting short). Each is copied into the run's step 2 folder with `taken-from: <its run>`
(its id and brief kept; its brief copied into the run's briefs), one line in `loop.jsonl` each (`"taken"`, `"from"`);
`select_next` then ranks them with the run's own ideas by its groups and priority, unchanged; each of their turns carries
`taken_from`.

## When a step fails
An idea whose `run_idea` call fails (a helper error, a step that writes nothing) is marked "failed at step N" with its
log, and the loop goes on with the next idea. It is not retried.

**A refused model call is not a failure of the idea** (2026-11-21, night 3: the account's usage limit refused every
call; the loop marked 138 untested ideas failed in minutes, and turned one idea about 4,000 times). A helper whose model
call the service refused (it never ran: a usage limit, an outage; `common/lib.py`, exit code `SERVICE_REFUSED`) stops
`run_idea` with that code; the loop then writes "not run: the model service refused a call", marks nothing failed, and
stops; the idea is picked again when the loop is resumed. The components step refused the same way stops the loop too.
An idea's **latest** outcome line counts: a "retry" line written after a failure, with its reason, makes it a candidate
again (used once, for the ideas the usage limit marked failed on night 3). The budget holds before every
`run_idea` call, a resumed idea's included (2026-11-21: 29 re-admitted ideas counted as unfinished ran before the
budget check, 58 USD on a 35 USD budget).

## When the loop is stopped mid-idea
An idea whose turn started but whose `run_idea` call did not finish (the operator stopped the loop, the machine
restarted) is finished first when the loop resumes: `run_idea` is called on it again and skips the steps already done.
Without this, its plan would make it count as tested and it would never get its backtest and verdict (found by
night_run, 2026-11-17). The resumed call is written in `loop.jsonl` ("resumed").
**Finished** = the idea's row in `run_idea`'s table was written after its latest turn started (the row's `finished_at`).
So an idea turned again after a row, a refusal the components step unblocked, is unfinished until `run_idea` writes its
row again (2026-11-19: 017-02 was read as finished from its old refusal row, and finished by hand). A row written before
rows carried their end time counts as finished, as before. Proof: the unfinished ideas of all 12 runs, old rule against
new, identical; a test of the 017-02 sequence.

## Where its state lives
Nothing of its own but the queue's rendering: the ideas tested are `run_idea`'s table; the ideas proposed are the step 7
lines' `ideas/` folders in the run, and step 2's for the run's briefs (its own, and its discoveries'); an idea's line and generation are read from its id (`common/idea_created_from.md`). A resumed loop rebuilds
the queue from these files.

## Visibility
- **The queue** (`<name>_run/queue.md`, `queue.json`): every idea written in the run: its line, generation, record,
  score, rank (its parent is its id; not its group, priority or w), and what happened (tested: its step 5 and step 6, a
  goal marked; candidate: waiting; duplicate of; excluded: its call failed; not testable: its id is too long).
- **The turns** (`<name>_run/loop.jsonl`): one line per turn: the idea picked, why (its score and its parts; not the
  group or priority that decided it), the run's USD so far (in a boxed run, `in_box`); one line per call of the
  components step (its summary); one line per discovery turned into a brief; also `stop`, `resumed`, `taken`,
  `corrections` lines, and an idea's outcome when its call failed (`failed: ...`) or the model service refused it.
- **What each idea did:** `run_idea`'s table, journal and logs, unchanged.

## Storage
```
orchestration/loop/
  card.md                    this card
  helper/loop.py, test_loop.py
  validation/reading.md      once validated
  <name>_run/
    queue.md, queue.json     every idea proposed in the run and what happened to it
    loop.jsonl               one line per turn
    data_use.json            a run in the new data use (run_brief --data-use 2)
    target_box.json          a run with a target box (run_brief --target-box; common/target_box.md)
    need.json                a run that serves a need (run_brief --need)
    corrections.json         its tested ideas whose records read data since corrected (common/corrections.py)
(the ideas' own runs: orchestration/run_idea/<name>_run/ and the steps' <name>_run/ folders)
```

## How to call it
```
python3 orchestration/loop/helper/loop.py --run NAME_run --python VENV_PYTHON [IDEA_FILE [--brief BRIEF]]
    [--budget USD] [--model MODEL]
```
- The environment (`common/pinned_environment.md`, E16, 2026-12-02): the helper runs only on the pinned venv; started with another Python and `--python VENV_PYTHON`, it starts again on the venv, so every step it starts with its own interpreter runs there too; with no `--python` (a helper that takes none) it refuses.
Without `IDEA_FILE`, it continues with the ideas already in the run (a resumed run, or the brief's ideas `run_brief`
wrote). No limit unless `--budget` is given.

## Checks in code
Refused before any call: a run name not ending in `_run`; a new run with no starting idea and no idea written in it
(`run_brief` writes the brief's ideas first, then calls the loop without a starting idea); a budget that is not a
positive number.

## Done when
On a fixed starting idea, with a small budget: every turn picks the idea `select_next` ranks first, no duplicate is
run, the loop stops on the budget and says so, the queue and the turns say what happened, and a resumed call continues
where it stopped.
Status: **met** on demo_run, budget 4 USD (`validation/reading.md`); the duplicate rule met by the tests only (no
duplicate in that run).

## What this function does not do
It does not judge an idea, change a step, test on data the analysis did not see, or start from a brief.
