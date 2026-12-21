# Function card: select_next (orchestration, agreed 2026-11-16; met on demo_run, `validation/reading.md`)

A function card (no model of its own): what it selects, its score, where its numbers come from, how to call it.

(Sections adapted from `../../HOW_WE_DESIGN_A_CARD.md`: no model of its own, so no "The AI" and no "Variants compared".)

## Business objective, one question
Which idea should the workflow test next?

**Establish, among the ideas written in a run and not yet tested, whether step 2 wrote them from a brief or a step 7
line from another idea, the one most likely to bring the workflow closer to an idea that is real with a book that pays,
by one score fixed in advance, computed from the workflow's own recorded results, and shown with its parts.**

## Input and output
- **Input:** a run name.
- **Output:** the run's candidates, ranked: each with its score, the parts of the score, and why it is or is not a
  candidate. The first is the next idea.

## What a candidate is
**A candidate is an idea written in the run, by step 2 from a brief or by a step 7 line from another idea, not yet
tested in the run, and not a duplicate.**
- **Written in the run:** in step 2's `02_ideation/<run>/ideas/`, or in a line's `<run>/<backtest>/ideas/`.
- **Not tested:** no plan for it in the run (`03_test_plan/<run>/plans/`), or a missing-components refusal the
  components step has unblocked (every wish answered built or exists, the catalogue changed since the refusal:
  `../../components/card.md`, "Unblocking"; 2026-11-17), or an idea whose record read data since corrected, not
  tested again since (`../../common/data_use.md`, section 3, "Corrected data"; 2026-12-18).
- **Not a duplicate:** its text and its data are not those of an idea already tested or already a candidate (the same
  text on other data, a `same-idea-on:` proposal, is not a duplicate). A duplicate is listed, with the idea it repeats.
- The words (created from, line, analysis, generation) are those of `../../common/idea_created_from.md`.

## The score
In the words of `../../common/idea_created_from.md`.

**score = record of the line that wrote the idea / (1 + the idea's generation)**; **priority = score x w** after a brief's ideas (below)

| Part | What it is | Why |
|---|---|---|
| **record of the line** | the line is the step 7 line that wrote the idea (its last letter in the id), or step 2 for an idea created from a brief, or **"7.g discovery"** for an idea of a brief written from a discovery (below; B10). Over every analysis of that line with at least one tested idea (tested: it has a verdict from step 5; an idea step 3 could not plan is not evidence about the line, 2026-11-17), in every run (the same idea read by the line in two runs is two analyses; for step 2, an analysis is one brief in one run): (s + 1) / (n + 2), n the number of these analyses, s the number of them with a **success**: at least one of their tested ideas with a profitable book (step 6's "profitable enough"; operator, 2026-11-19; until then confirmed or profitable, 2026-11-16) | how often that line's analyses moved an idea towards the goal; counted per analysis, because the ideas written together are not independent; the +1 / +2 (Laplace) keeps 1 of 1 from counting as certain, and puts a line with no analysis yet at 0.5 |
| **1 + generation** | the generation is the number of analyses between the idea and its brief (0 for a brief's idea) | ideas close to the theory first; a deeper idea goes first only if its line's record is clearly better, so one thread does not take the run |

**Order (operator, 2026-11-17): a brief's own ideas first.** The candidates of generation 0 (a brief's ideas) come
first, ranked by the score among themselves; then the groups 1.5 (a run that serves a need, last section), 2 and 3
(below), each by priority = score x w; every idea on the run's subject before every discovery's idea (below). Every idea of a theory is tested
once before the workflow goes deep on one of them. Why: with the score alone, a brief's idea scored 0.09 (step 2's
record) against 0.15 to 0.33 for the lines' children, so one lineage took 26 of 30 turns in night_run and 28 of 33 in
night_013_run, and 7 unblocked RSI ideas waited behind 010-01's children (the operator's options A to D, 2026-11-17, in git: `ranking_discussion.md`, removed once ruled). **A brief written from a discovery is not in this group (the operator, 2026-11-25; next steps 1n).** Its ideas rank as
the discovery would: a follow-up of the idea it was found in, with the discovery's line, parent and generation, and
their own follow-ups count their generation from it. The link is the brief's `discovery:` field, written by code
(`run_brief`'s `write_brief`). Why: on night 7 the discovery briefs' first ideas came first, as any brief's, and took
107 of 117 ideas tested; their themes' own follow-ups were written and never run. Proof (`../../runs/NIGHT7_RUN.md`):
night 7's committed states replayed early in the night: panic after 2 turns, as it ran 033-01 and 034-01 (discovery
briefs) first and the theme's 032-02 third; with the rule 032-02, then 032-01.b1 (on the theme), then the discovery
ideas; rangefail after 7 turns, the theme's 032-02.b1.b1 moves from sixth to first.

**The record of a discovery's brief (the operator, 2026-11-27; next steps B10).** A tested idea of a brief written from
a discovery counts as an analysis of a line of its own, **"7.g discovery"** (one per brief in a run), not of step 2: its
ideas are ranked as the discovery's (above), so its result is counted where it comes from. The ranking scores the
brief's own ideas with that record; their follow-ups keep their own line's, and 7.g's on-theme follow-ups keep "7.g". A
brief is a discovery's by its `discovery:` field, or, for a brief written before the field (nights 7 and 8), by the
loop's line that wrote it from the discovery (`loop.jsonl`). A success is the same as every line's: one of the brief's
own ideas with a profitable book (a follow-up's success is its own line's). The records before and after, every run
(`../../runs/BUILD_B10.md`):

| Line | Before | After |
|---|---|---|
| step 2 | 22 of 143, 0.159 | 5 of 61, 0.095 |
| 7.g discovery | (counted in step 2) | 17 of 82, 0.214 |
| 7.a to 7.g | unchanged | unchanged (7.g: 18 of 154, 0.122) |

The designer's 23 of 81 (0.29) counted a brief's success down its whole lineage (follow-ups of 7.b and 7.d included):
6 of the 23 briefs paid only through a follow-up, whose success is that line's. With the field alone (the older briefs
left in step 2), 2 of 29.

**Line 7.g's call (B10):** `discovery_call(run, idea)` scores the idea line 7.g would write after a test (the higher of
"7.g" and "7.g discovery", over 1 plus its generation) against the priority of the best waiting candidate (a brief's
own idea waiting goes first); `run_idea` calls the line only when it would rank first (`../../07g_patterns/card.md`,
"Entry condition").

**Real ideas unlike what we hold next (operator, 2026-11-22; topic 45; the held books, 2026-11-24, P9).** After a brief's own ideas, the order has two
more groups, each ranked by **priority = score x w**:
- **w, the parent's difference** = 1 - the share of the parent's book explained by its nearest held book (a paying book
  or one of the portfolio's: `../../common/measures.md`, "The held books"; read from `register/held.json`, topic 44's
  20 books of 2026-11-24; the similarity register,
  `../ideas_similarities_check/`), when the idea was written from a confirmed idea (step 5) that is in the register;
  **0.5, no evidence, otherwise** (as a line with no record has 0.5). A comparison made before 2026-11-24 holds its
  nearest paying book only, and that is read.
- **Group 2:** ideas written from a confirmed idea more different from the held books than no evidence (w > 0.5): real
  ideas unlike what we hold.
- **Group 3:** the others; an idea written from a confirmed idea we already hold (w < 0.5) comes after the unproven ones.

Why the held books, not only the paying ones (operator, 2026-11-24, P9): on night 6, 8 of the 10 families re-found
effects the portfolio already holds (the next-day rebound after a fall, trend continuation), through confirmed books
that do not pay alone: against the paying books only, they looked new.
Proof (2026-11-24): the order of the 38 named runs computed before and after, on the register rebuilt with the held
books: 302 of 3,492 ranked ideas get a new difference, 66 of them move from group 2 to group 3 (for example an idea
of 002-03's line, its parent 76 % explained by a portfolio book: w 0.51 to 0.24); every other move follows from
those. Tests: the parent's difference reads the nearest held book, and an older comparison its nearest paying book.

Why: the research rediscovered momentum (topic 45: 33 of 35 paying books in one family; real ideas unrelated to every
paying book left untested). Three orders compared on every named run, the first 10 candidates after a brief's ideas
(270 places), against the old score:

| Order | From a confirmed idea | ... unlike what we earn (w > 0.5) | ... we already earn (w < 0.5) | Mean w |
|---|---|---|---|---|
| old: score | 46 | 27 | 14 | 0.52 |
| A: every confirmed parent first, then score x w | 249 | 173 | 30 | 0.64 |
| B: one priority, score x w | 100 | 92 | 4 | 0.60 |
| **C, kept: the confirmed parents unlike what we earn first, then score x w** | **190** | **185** | **2** | **0.67** |

A put first every confirmed parent, those we already earn too; B let unproven ideas at w 0.5 pass the slightly different
real ones; C keeps the real ideas unlike what we earn first and puts those we already earn after the unproven ones, with
no line but the neutral 0.5.

**The run's subject first (next steps A33, "a direction's run spends its money on its direction"; session E,
2026-12-18).** A run's subject is the themes of the briefs it was started with (`../../common/theme.md`, "A run's
subject"); a discovery's brief is off it, and so is every idea written from it. **Every idea of a discovery's brief,
and every follow-up of one, ranks after every idea on the run's subject**; among themselves, the same groups and
priorities. Nothing is dropped: a discovery's ideas are tested when the subject's are used up, and they wait in the run
otherwise. **A run with no idea of its subject left takes the discoveries' ideas, in their own order**: the
same groups (2 then 3) and priorities among themselves, so a run never stops while a discovery's idea waits. Line 7.g's call follows the same order: while an idea on the subject waits, only an on-theme follow-up
(record "7.g") could be next, so its score uses that record, and after an idea already off the subject it is not called.
- **Why:** on 2026-12-17 the funding run (brief 133, funding) had, after its brief's ideas, 5 price-only ideas of two
  discovery briefs (134, 135) at priority 0.0261 (score 0.0522), ahead of its own funding follow-ups 133-06.c2 and
  133-06.c3 at 0.0152 (score 0.0304); the designer ordered them by hand, and 133-06.c3 was the run's one real and
  paying find (replayed on the run's commit `3ce5f916919`).
- **Not changed here:** the box's ideas a boxed run takes from earlier runs (`../loop/card.md`, B13) are in its box,
  part of its theme (`target_box.md`): on its subject, ranked as before. What a run does once its subject is used up
  (A33's evidence: 40 of a night's 111 turns on those taken ideas, none paying directly; its options: the run ends, or
  step 1 writes another brief on the same direction) stays A33's open choice for the operator.
- **What it costs:** a discovery's record was 0.157 on 2026-12-18 (20 of 132 analyses), below step 2's 0.239, 7.b's
  0.225 and 7.d's 0.285: putting it after the subject gives up little in expected finds (2026-12-21: 0.166, 23 of 143;
  step 2 0.228, 7.b 0.219, 7.d 0.280).
- **Options weighed:** (A, kept) the subject first, the discoveries after: one key in the order, nothing dropped;
  (B) a share of the budget for discoveries: a limit nobody asked for, and a number to choose; (C) discoveries handed
  to a run of their own, untested here: a pool, a new hand-over in `loop` (more effort; possible later, as their
  briefs already exist); (D) the run ends when its subject is used up (A33's first option): a stop rule, not asked.
- **Proof** (`../../runs/NIGHT_20261218_COINS_RULES_RUN.md`, task 3; `runs/night_20261218/coins_rules/rank_all_runs.py`):
  every named run ranked before and after: 49 of 96 the same; in the 47 others (each with a discovery's ideas waiting)
  the subject's ideas keep their order among themselves and the discoveries theirs, only their interleaving changes;
  the first idea changes in 28. Test: `test_the_run_s_subject_first`.

**Ties:** the lower number first (the order in which the brief or the line wrote them).

**An idea whose plan's files cannot be written is not offered** (2026-11-23, night 5; topic 46): the longest file name its test
writes over the 255-byte limit: step 3's config (`<id>_<bar>_config.json`) or the similarity register's returns
(`<run>__<id>_<bar>.csv.gz`). Step 3, or the register after step 6, would fail on it ("File name too long"), the idea
marked failed after its model calls. Its status says so in the ranking ("not testable: its id is too long for a file
name"). Topic 46 was built on 2026-11-23; the check stays.

**Why a success is a book that pays, not a confirmation (operator, 2026-11-19; `topics/30_why-hourly-ideas-rarely-pay.md`).**
The goal is an idea that is real and pays. On hourly bars a small effect is confirmed easily (a short horizon's random
move is small) and is too small to pay its costs: in slow_1h_run and intraday_1h_run, 7.g's ideas were often confirmed
and never profitable, so its record rose to 0.80 and it took the runs, while line 7.d's 80 ideas (why a book does not
pay, and what would) were never tested. Under the new rule, every run's records and rankings compared with the old
(2026-11-19, every named run and intraday_1h_run):

| Line | Analyses | Successes before | Record before | Successes after | Record after |
|---|---|---|---|---|---|
| 7.g | 62 | 50 | 0.797 | 4 | 0.078 |
| 7.e | 10 | 7 | 0.667 | 5 | 0.500 |
| 7.c | 3 | 3 | 0.800 | 1 | 0.400 |
| 7.b | 12 | 7 | 0.571 | 4 | 0.357 |
| 7.d | 10 | 4 | 0.417 | 3 | 0.333 |
| 7.a | 2 | 0 | 0.250 | 0 | 0.250 |
| step 2 | 16 | 9 | 0.556 | 1 | 0.111 |

The next 10 candidates of each run: before, mostly 7.g in 10 of 11 runs; after, 7.d and 7.b (slow_1h_run: 10 of 7.b;
intraday_1h_run's next 20: 10 of 7.b, 8 of 7.d, 2 of 7.c). The first candidate changes in 9 of 11 runs.

**Where the numbers come from:** the ids, and each tested idea's verdict and check, in every named run; computed
afresh at every call, so the records grow with every run and the order adapts by itself.

**Not in the score:** step 7's own numbers (inflated by its search), a model's opinion (cost, not auditable).

**The records on 2026-11-16** (every named run, after the loop's test on demo_run; ideas renamed by hand during the overnight run,
`N2-04` and the like, do not follow the id convention and are left out):

| Line | Analyses | With a success | Record |
|---|---|---|---|
| 7.e | 3 | 3 | 0.80 |
| 7.b | 2 | 2 | 0.75 |
| 7.c | 1 | 1 | 0.67 |
| 7.g | 2 | 1 | 0.50 |
| 7.d | 4 | 2 | 0.50 |
| 7.a | 2 | 0 | 0.25 |
| step 2 | 3 (brief 001 in hourly_run; brief 002 in hourly_run and in full_data_run) | 0 | 0.20 |

On 2026-12-21 (`select_next.records()`, successes of analyses): 7.e 93 of 120, 0.770; 7.d 77 of 277, 0.280; step 2
32 of 143, 0.228; 7.b 97 of 445, 0.219; 7.g discovery 23 of 143, 0.166; 7.g 28 of 222, 0.129; 7.a 0 of 9, 0.091;
7.c 1 of 33, 0.057.

**Simulated** (2026-11-16; a new brief with 4 ideas, assumed results, 8 turns): the brief's ideas are tested at turns
1, 6 and 8 (the fourth would come at turn 9), mixed with the best leads; no thread is followed down more than two
analyses. Without the generation in the score, it dived down one thread for 7 turns and never came back to the brief.

## Storage
```
orchestration/select_next/
  card.md                    this card
  helper/select_next.py, test_select_next.py
  validation/reading.md      once validated
(it writes nothing of its own: loop writes its choice and the ranking in its queue)
```

## How to call it
```
VENV_PYTHON orchestration/select_next/helper/select_next.py --run NAME_run [--top N]
```
- The environment (`common/pinned_environment.md`, E16, 2026-12-02): the helper runs only on the pinned venv; it takes no `--python`, so started with another Python it refuses.
Prints a line of the records, then the ranking, the first `--top` rows (default 20): rank, idea, line, generation,
record, score, group, parent's difference, priority, status (candidate, tested, duplicate of, excluded: an idea the
caller leaves out, `loop`'s failed ones; not testable: its id is too long; unreadable). `loop` imports it.

## Checks in code
A run name not ending in `_run` is refused. An idea file it cannot read is listed as "unreadable", not ranked.

## Done when
On a run with known proposals: every candidate is listed with its score parts, the duplicates are found, the ranking
follows the score, and a second call on the same files gives the same ranking.
Status: **met** on demo_run (`validation/reading.md`); the duplicate rule met by the tests only (no duplicate in that
run).

## What this function does not do
It does not test an idea, judge one, or change a step.

## In a run that serves a need (2026-12-16, the operator)
The follow-ups of an idea the judge says reduces the cause (`reasoning/check/helper/in_run.py`, `reduces`) come right after the brief's own ideas (group 1.5), ranked by the same priority. No new number. A run without a need: unchanged. Line 7.g's call treats only group 1 as a brief's own idea (a group 1.5 idea waiting does not by itself keep 7.g from being called).

## Open
- Open (found 2026-12-21, not decided): the held books are read from `register/held.json`, frozen at topic 44's 20
  books (2026-11-24), not from the portfolio in force: of portfolio v27's 37 strategies 3 are in it, and 17 of its 19
  confirmed (Calmar-only) books are held books for no comparison here.
