# research_loop: runs, merges and the direction following one another by themselves (designed 2026-12-02; 4 campaigns started, 3 launched runs)

(Function card, `../../HOW_WE_DESIGN_A_CARD.md`. No model call of its own, so no prompt or model sections; like `loop`
it has what a step card has not: its turn (the tick), its rules, failures, where its state lives. Its design and the
operator's decisions: `../../topics/60_the-research-loop.md`. It encapsulates `run_brief`, `loop`, `night_merge`
(which calls `combine/helper/update.py` and `portfolio_analysis`) and the direction (`../../common/direction.md`); it
replaces none of them.)

## Business objective, one question
**Which runs should be going now, on which boxes, and which finished runs should be merged now, so that each run
searches where the portfolio lacks money, nothing piles up, the money spent stays within the operator's daily budget,
and the operator is told when the portfolio stops changing?**

## The words (each defined before a rule uses it)
| Word | What it is, in plain words |
|---|---|
| **A loop run** | one run of the research workflow the campaign launched: `run_brief` on one target box, then its `loop`, until its budget; in its own session, on its own branch named after the run. Marked as the campaign's by a `launch` line in the campaign's journal: **a run started by hand is not a loop run** (no such line), whatever its name or branch |
| **A slot** | a place for one loop run at a time. The campaign has a fixed number (default **4**). A slot is **held** from the run's launch until its merge, **free** otherwise |
| **A campaign** | the conductor's whole work from `start` to its stop: its parameters (set once, `campaign.json`) and its journal (`journal.jsonl`), under `orchestration/research_loop/<campaign>/`. One name, chosen at start, ending in `_campaign` |
| **A target** | the box (`../../common/regime.md`: a regime and a side) a loop run searches, given to `run_brief --target-box` in words. Chosen by the direction's ranking (below) |
| **The direction's ranking** | the twelve boxes of the last portfolio version's analysis (`portfolio_analysis/<v>/direction.json`, the money left: need minus supply), each score divided by (1 + the box's failed tries), highest first (`../../common/direction.md`, "The failed tries"; `target_box.ranking`) |
| **A box's failed tries** | the ideas tried in the box (a step 5 verdict and a config, placed in the box as the direction's visibility table places them: the plan names the box's regime exactly, the idea's side is the box's or both) whose book is not a candidate of the last version |
| **Finished** | a loop run whose session wrote its done mark on its branch (`done/<run>.json`, by `conductor.py done`) at the end of its loop, or when it stalled |
| **A finished idea** | an idea of the run with its row in `run_idea`'s table (the turn's result: the loop's own reading of "finished", `loop`'s `unfinished`). The loop's journal (`loop.jsonl`) has the turn lines but not their result, so the row is read |
| **A restart** | the run's session starts `loop.py` again because its loop task ended with no stop line in the loop's journal (its 2-hour time limit, or it died); recorded by `conductor.py restart` on the run's branch (`restarts/<run>.jsonl`) |
| **A stall** | a restart with no new finished idea since the previous restart (since the launch, for the first one). **A stalled run**: 3 stalls in a row; its session stops it (`done --stalled`). The operator, 2026-12-04 |
| **A merge** | a finished loop run's branch brought into the working branch by `night_merge` (the register rebuilt, then `update.py`: a new version when the candidates or the rules change, and its analysis); recorded `merged` only when `night_merge` ended without fault |
| **An approved branch** | a branch the operator approved for the conductor to merge into the working branch (a fix, a build, a hand merge prepared on its own branch), between two run merges: a line `approve <branch> by the operator <date> <why>` in the campaign's journal (`{"kind": "approve", "branch", "by": "the operator", "at", "why"}`), written by `conductor.py approve`, run by the designer on the operator's go (the operator, 2026-12-04: rule 3 of the morning report). Not a loop run: it holds no slot and has no target or budget. Approved until its `merged` line; approved again by a new `approve` line after that |
| **The portfolio's strategies** | the keys of the books in the last version's `portfolio.json` (`books`). **Changed** by a merge: the list after it differs from the list before it |
| **A tick** | one turn of the conductor: read the state from files, decide what is due now, record it, print it. Started by the hourly conductor session, and again after each action it executes |
| **The day's budget** | the operator's amount in USD per UTC day. **Spent on a day**: the budgets of the loop runs launched that day (a run's budget counts in full when it is launched: its real spend is known only at its end, on its branch; counted so, the runs launched on a day can never be allowed more than the day's budget) |
| **A stop** | the end of launches: no loop run is launched any more; the runs already going finish and are merged (their cost is committed, their work kept). Decided by the stop rule, by a failed merge, or by the operator. Only the operator restarts (`resume`) |
| **A pause** | the day's budget spent: no launch until the next UTC day; merges go on. Not a stop |

## Inputs
- The launch parameters, set once at `start` and recorded in `campaign.json`:
  | Parameter | Default | |
  |---|---|---|
  | `--daily-budget USD` | **none: required** (the operator's) | the day's budget |
  | `--slots N` | 4 | the number of loop runs at once (topic 60, decided) |
  | `--run-budget USD` | 30 | each loop run's `--budget` (topic 60, "The budget of a run") |
  | `--stop-count N` | the number of slots | the stop rule's count (topic 60: one round of slots) |
  | `--python PATH` | required | the pinned venv's interpreter in the sessions (`../../common/pinned_environment.md`) |
  | `--branch NAME` | the branch checked out | the working branch: where runs start from and are merged into |
  | `--variety off\|alternate` | off | rule 12: `alternate` launches variety and normal runs in turn (topic 61); off: as before, nothing recorded |
- The state, read from git only: the journal on the working branch; each loop run's branch and its done mark; the last
  portfolio version and its analysis (`combine/portfolios/`, `portfolio_analysis/`); the tried ideas (the direction's
  visibility table's own reading).

## Outputs
- `campaign.json` (written once) and `journal.jsonl` (one line per action, appended), committed on the working branch.
- What `tick` prints: one JSON object, `{"campaign", "at", "state", "actions": [...]}`; each action carries the exact
  commands the conductor session runs (below).

## The rules
1. **State from files only.** A tick reads the journal, the branches and the portfolio's files; the conductor session
   keeps no memory. A dead session loses nothing: the next tick reads the same files.
2. **Merges first, one at a time, in order.** The finished loop runs not yet merged are merged in the order they
   finished (the time in their done mark; a tie by name); then the approved branches not yet merged, in the order of
   their approval (rule 11). A tick that finds one due prints that merge only, and no
   launch: a free slot's target waits for the direction the merge renews. The conductor session runs `tick` again
   after each action.
3. **A failed merge stops the campaign, merges included** (the shared files may be half-changed: the operator looks).
   Recorded, reported. After `resume`, the failed merge is printed again (the operator fixed its cause), unless the
   operator recorded it merged by hand (`record merged`).
4. **Free slots get distinct targets.** For each free slot, in turn: the first box of the direction's ranking whose
   divided score is above 0 and that no held slot searches (a slot is held from its run's launch to its merge, so a
   finished run's box is skipped until its tries are merged). No such box left: the slot stays free, said in the tick's
   line (the direction recommends no box when no money is left: `direction.md`).
5. **The day's budget.** A launch is decided only when the day's spent budget plus the run's budget is within the day's
   budget; otherwise the campaign pauses until the next UTC day, said once in the journal that day.
6. **The stop rule.** After the stop count of merges in a row whose merge did not change the portfolio's strategies,
   the campaign stops and the operator is told (the operator's rule: a dead end means step back, never a conclusion).
   Counted over merges recorded since the start or the last `resume`.
7. **Only the campaign's runs.** A run started by hand (no `launch` line in this campaign) is never merged, counted,
   waited for or stopped by the conductor; its version, once merged by hand, is read from git like any other.
8. **Nothing done twice.** A decision not yet recorded as done is printed again, identical, by the next tick: a launch
   whose branch already exists is recorded as launched (found), not launched again; a merge already in the working
   branch makes `night_merge` change nothing and `update.py` write nothing new. A launch keeps its run name and target
   until it is done.
9. **No gate the operator did not ask for.** No timeout on a run; one retry limit, the operator's (2026-12-04): a run
   that stalls 3 times in a row is stopped by its own session (rule 13). A run whose session died holds its
   slot until the operator resumes it or marks it done by hand (`conductor.py done`); `status` shows, for each held
   slot, the time of its branch's last commit (visibility).
10. **Whoever writes the journal commits it, at once** (2026-12-03). Every subcommand that writes the campaign's folder
   (`start`, `tick`, `record`, `done`, `stop`, `resume`) commits that folder before it returns ("research_loop:
   <name>, <what>"), and only that folder; it pushes nothing. So the action `tick` prints starts from a clean tree.
   - Why in the helper, not in the session's prompt: one place, the same for every caller; a prompt step can be
     skipped (night20261203: `tick` wrote its line, the session acted at once, `night_merge` refused the dirty tree
     and the merge was recorded failed).

11. **An approved branch is merged by the conductor, like a finished run** (the operator, 2026-12-04). CLAUDE.md: never
   merge into the working branch while a loop runs on it; the loop now runs all the time, so the only way in is the
   conductor's. `tick` prints a `merge` action for the first approved branch not yet merged when no finished run is due
   first (rule 2), through the same `night_merge` and its rules; the session records it `merged` or `failed` with
   `--branch`. A failed one stops the campaign as a run's does (rule 3); after `resume` it is printed again. Its
   `merged` line records the version, as a run's, and never counts in the stop rule's streak, neither adding to it nor
   restarting it (rule 6: it is not a run); the next run's merge is compared with the version it left.
   - For: a fix or a hand merge (night20261203's, loop20261203b_r01's) waited for the operator to merge by hand with
     no loop running; with the loop always on, there is no such moment.
   - Without it: an approved fix waits until the campaign stops, or is merged by hand under a running loop.

12. **Variety and normal runs in turn, when the campaign asks** (topic 61; the operator, 2026-12-04: "try it and
   observe it, alternating"). A campaign started with `--variety alternate` gives each launch a variant by its launch
   count in the campaign: **odd (1st, 3rd, ...) = a variety run, even = a normal run**, recorded as `variant` in the
   launch line. A variety run's launch line also records the kinds the version in force lacks (`lacked`),
   those kept because the workflow's data can provide them (`kept`) and the version (`lacking_from`):
   `common/direction.md`, "A variety run"; its session prompt gives the kept kinds to `run_brief` beside the
   box (`--target-box "<box>; lacking information: ...; lacking source: ..."`); its theme (`--theme`) still names the
   box only. A normal run's prompt is today's. The box is chosen by rules 4 and 5 for both, unchanged.
   `--variety off`, the default: no `variant`, no `lacked` or `kept`, `campaign.json` and every line as before (the dry
   campaign's journal unchanged).
   - Why by the launch count: one rule, read from the journal (rule 1), the same on a restart; the two variants are
     launched in the same period, on the boxes the ranking gives at the time, so a difference between them is not
     the market's or the direction's.

13. **A stalled run is merged like a finished one, and reported** (the operator, 2026-12-04). Its done mark says
   `stalled: true` (`done --stalled`); `tick` merges it in its turn (rule 2: its work is kept) and prints a `report`
   action naming the run, once (until a `reported` line with `run`); `tick`'s state lists it in `stalled`, `status`'s
   row says `stalled: true`. A run's report is not the stop's: it neither reports nor replaces a stop.
   - Why: r09 (2026-12-04) restarted its loop every 20 minutes for about 4.5 hours with no idea finished after its last
     one, at about 95 USD of session for 14.41 USD of research. On its files, the rule would have stopped it at its
     third stall (restarts after its last finished idea at 14:44 UTC: 15:03, 15:25, 15:48 UTC), not at the designer's
     hand stop near 20:20 UTC.
   - The done mark's spend: the loop's stop line's, else the loop's journal's last `spent_before` (a turn in progress
     is not counted). This also gives a run stopped by hand a spend (before: none).

## The split of work
A Python helper cannot start a cloud session; a Claude session can. So:
- **`helper/conductor.py`** (deterministic, tested) decides and records; it starts nothing and merges nothing.
- **The conductor session** (a short Claude session started every hour by a scheduled task, created by the operator)
  runs `tick`, executes exactly the actions it prints, records each result with the helper, commits and pushes the
  journal, and stops.
- **A loop run's session** runs `run_brief` then its loop on its own branch, as tracked background tasks, pushes every
  20 minutes, restarts its loop when it ends with no stop line, writes its done mark at the end (or when it stalled), and
  stops.

## Storage and naming
```
orchestration/research_loop/
  card.md                        this card
  helper/conductor.py, test_conductor.py
  <name>_campaign/
    campaign.json                the launch parameters, the start's version and strategies (written once)
    journal.jsonl                one line per action: start, tick, launch, launched, approve, merge, merged, failed, pause, stop, reported, resume
    done/<run>.json              a loop run's done mark (written on the run's branch; arrives with its merge)
    restarts/<run>.jsonl         a loop run's restarts, one line each: its finished ideas, a stall or not (the run's branch)
```
- A loop run: `<name>_r<NN>_run` (`NN`: 01, 02, ... in the order of the launches), on the branch of the same name, from
  the working branch's head at launch. Its records are the workflow's usual ones (`orchestration/loop/<run>/`, ...).
- Times in UTC (files); the operator is told in Paris time.

## How to call it (`VENV_PYTHON`, the pinned venv; `pinned.ensure()` first, as every helper)
```
VENV_PYTHON orchestration/research_loop/helper/conductor.py start  --campaign NAME_campaign --daily-budget USD --python VENV_PYTHON [--slots 4] [--run-budget 30] [--stop-count N] [--branch BRANCH] [--variety off|alternate]
VENV_PYTHON orchestration/research_loop/helper/conductor.py tick   --campaign NAME_campaign
VENV_PYTHON orchestration/research_loop/helper/conductor.py record --campaign NAME_campaign --run RUN (launched [--session ID] | merged | failed --why TEXT)
VENV_PYTHON orchestration/research_loop/helper/conductor.py record --campaign NAME_campaign --branch B (merged | failed --why TEXT)   (an approved branch)
VENV_PYTHON orchestration/research_loop/helper/conductor.py record --campaign NAME_campaign [--run R] reported   (--run: a stalled run's report)
VENV_PYTHON orchestration/research_loop/helper/conductor.py approve --campaign NAME_campaign --branch B --why TEXT   (the designer, on the operator's go)
VENV_PYTHON orchestration/research_loop/helper/conductor.py done   --campaign NAME_campaign --run RUN [--stalled]   (in the run's session, on its branch)
VENV_PYTHON orchestration/research_loop/helper/conductor.py restart --campaign NAME_campaign --run RUN   (in the run's session: prints stalled true or false)
VENV_PYTHON orchestration/research_loop/helper/conductor.py status --campaign NAME_campaign
VENV_PYTHON orchestration/research_loop/helper/conductor.py stop   --campaign NAME_campaign [--why TEXT]   (the operator)
VENV_PYTHON orchestration/research_loop/helper/conductor.py resume --campaign NAME_campaign               (the operator, after a stop)
```
(paths from `strategy_designer_v2/steps_cards/`). `tick` runs `git fetch origin` first when the repository has an origin.

### The actions `tick` prints
| Action | Fields | The conductor session does |
|---|---|---|
| `merge` | `run`, `branch`, `command` | runs `command` (`night_merge.py <branch> --python VENV_PYTHON`, from the repository root, on the working branch); exit 0: `record --run R merged`; else `record --run R failed --why "<last lines>"`; pushes the working branch |
| `merge` of an approved branch | `branch`, `approved: true`, `command` (no `run`) | the same, recorded with `--branch B` in place of `--run R` |
| `launch` | `run`, `branch`, `target`, `budget`, `session_prompt` | starts one cloud session (`create_session`, the same repository, `outcome_branch` = `branch`, the prompt = `session_prompt`); then `record --run R launched --session <id>`; on a failure, `record --run R failed --why ...` |
| `report` | `why` | tells the operator (`send_message` to the operator's session, or the scheduled task's notification), then `record reported` |
| `report` of a stalled run | `run`, `why` | the same, then `record --run R reported` |

### The conductor session's prompt (the scheduled task's, ready to paste; the operator creates the task)
```
You are the research loop's conductor for campaign <NAME>_campaign, on branch <WORKING_BRANCH> of this repository.
Read CLAUDE.md, then strategy_designer_v2/steps_cards/orchestration/research_loop/card.md. Do only this:
1. If <VENV_PYTHON> does not exist: python3 -m venv <VENV_DIR> && <VENV_DIR>/bin/pip install -q -r trading-bot/requirements.txt
2. git checkout <WORKING_BRANCH> && git pull --ff-only origin <WORKING_BRANCH>
3. From strategy_designer_v2/steps_cards/: <VENV_PYTHON> orchestration/research_loop/helper/conductor.py tick --campaign <NAME>_campaign
4. Execute exactly the actions it prints, one at a time, as the card's table "The actions tick prints" says, recording
   each result with conductor.py record (--run R for a run, --branch B for an approved branch). Change nothing else;
   decide nothing yourself.
5. Push <WORKING_BRANCH> (conductor.py commits its own journal lines; night_merge commits its merges).
6. Go back to 3 until tick prints no action, or an action failed. Then stop.
Never merge anything but what tick prints; never start a run tick did not print; never change the cloud environment.
```

### A loop run's session prompt (`session_prompt`, filled by `tick`)
```
You run loop run <RUN> of the research loop's campaign <NAME>_campaign. Read CLAUDE.md first and obey it.
A task below is a TRACKED background task: the Bash tool with run_in_background and timeout 7200000 (2 hours). Never detach (no nohup, setsid or &): this session must be told when a task ends, and stays awake while it runs.
1. If <VENV_PYTHON> does not exist: python3 -m venv <VENV_DIR> && <VENV_DIR>/bin/pip install -q -r trading-bot/requirements.txt
2. git fetch origin <WORKING_BRANCH> && (git checkout <RUN> 2>/dev/null || git checkout -b <RUN> origin/<WORKING_BRANCH>); git push -u origin <RUN> at once.
3. The records task (tracked): while true; do sleep 1200; git add -A strategy_designer_v2 && git commit -q -m "<RUN>: records" ; git push -q origin <RUN>; done
4. The loop task (tracked), output to /tmp/<RUN>.log: python3 .../run_brief/helper/run_brief.py --run <RUN> --python <VENV_PYTHON>
   --data-use 2 --target-box "<BOX>" --theme "The run's target box: <BOX>." --budget <BUDGET>
5. Wait for the tasks' notifications. When the loop task ends:
   - if orchestration/loop/<RUN>/loop.jsonl has a line with "stop": go to 7;
   - else (its time limit, or it died): from strategy_designer_v2/steps_cards/: <VENV_PYTHON> .../conductor.py restart --campaign <NAME>_campaign --run <RUN>
     If it prints "stalled": true, go to 6. Else start the loop task again (tracked), output to /tmp/<RUN>.log: python3 .../loop/helper/loop.py --run <RUN> --python <VENV_PYTHON> --budget <BUDGET>
   When the records task ends while the loop runs, start it again.
6. A stalled run (3 restarts in a row with no new finished idea): stop the loop task and the records task; <the records' commit and push>;
   then <VENV_PYTHON> .../conductor.py done --campaign <NAME>_campaign --run <RUN> --stalled ; go to 8.
7. When the loop has stopped: stop the records task; <VENV_PYTHON> .../conductor.py done --campaign <NAME>_campaign --run <RUN>
8. Commit and push <RUN>. Never merge, never push another branch. Then stop.
```
Why tracked tasks (the operator, 2026-12-04; before: a detached loop and a `send_later` wake every 20 minutes, from
2026-12-03): a session ends its turn when it has nothing left to do, and a loop started in the foreground dies with it
(night20261203). The detached loop with a wake kept the run going but not the machine: r09's container restarted about
every 20 minutes while the session was idle between wakes, killing the loop each time; each wake reread the whole
conversation (about 95 USD of session for 14.41 USD of research). A tracked task keeps the session busy (not idle)
while it runs and notifies it when it ends, so no wake is needed and a time limit or a death is seen at once. A
restart resumes the run from its files (`loop`, "resume"); 3 stalls in a row stop it (rule 13).
**The limit:** that a session with a running tracked task is not restarted as idle was observed in the designer's
session, not guaranteed by the platform. If a container restarts all the same and the session is not notified, the run
holds its slot (rule 9) and `status` shows its last commit.

## Preconditions (the operator's, before the first launch; none is built here)
1. **The price files a run needs are in git** (`trading-bot/local_data/`, `coverage.yaml`: 85 files on 2026-12-02); a
   missing file is fetched and committed like the others (`../../runs/DATA_COINS_RUN.md`). No cloud setup script is
   needed for prices.
2. **The register's full rebuild in a fresh container: met (2026-12-03).** Every book's returns are committed with the
   register (operator's option A, 2026-12-02): 417 of 417 books, 114.7 MB; the 24 hourly books that had no record
   left were rerun once at their records' own commits (each record given back, 3,618 windows). In a fresh clone of
   `register-returns-in-git`, `--all` runs to the end (417 books, 30 min) and `night_merge` runs
   (`../../runs/REGISTER_RETURNS_IN_GIT_RUN.md`). Met on the working branch: 470 returns files for 470 books (2026-12-18).
3. The pinned venv: each session builds it from `trading-bot/requirements.txt` (the prompts' first line; a few minutes).
4. The working branch is the conductor's: no loop runs on it by hand while the campaign runs, and nothing is merged into
   it but by the conductor: a finished run, or a branch the operator approved (rule 11). Merging it into master stays
   the operator's go.
5. The scheduled task (hourly, a fresh session each time, the prompt above), created by the operator after review.

## Reading a variety campaign (rule 12)
`status` adds, for a campaign with variety, `variants`: for each variant (variety, normal) its runs launched, its runs
merged, **candidates** (keys `<run>__<idea>` of its runs among the version in force's candidates), **admitted** (those
among the version's strategies, `admitted_keys`), **merges that changed** the portfolio's strategies and the
**strategies added** by its merges (from the `merged` lines), and the first and last day its runs were launched; each
run's row says its variant.
- **When to read it:** after **about 12 merged runs per side** (24 runs, about 720 USD at 30 USD a run; about three
  days at 250 USD a day). Why 12: a third of loop runs give a candidate (`../../runs/RESEARCH_LOOP_BUILD_RUN.md`), so 12
  runs give about 4 candidates a side, the fewest on which a difference of a few admissions can be seen at all. Read
  before that, a side's count is mostly luck.
- **How to read it:** per side, candidates per merged run, admitted per merged run, merges that changed. The variety
  side is better when it gives more admitted strategies per run, not more candidates only. 12 per side sees only a
  large difference (2 admissions against 0, not 3 against 2); anything closer is "not yet known", and a second
  round of 12 per side is the next step, not a conclusion (CLAUDE.md, a dead end means step back).
- **Compare only within the same period:** runs of one variant are compared only with runs of the other launched in
  the same period (`launched_from`, `launched_to`), never with runs of an earlier campaign: the portfolio, the boxes
  ranked and the rules change between periods. Alternation gives this by construction; a campaign stopped and resumed
  much later is read in two periods.
- **What else to look at in the variety runs' files** (not counted by `status`): how many of their ideas are of a
  lacked kind (`run_idea`'s `table.json`, field `category`), and how many were blocked at step 3 for a component that
  cannot be built (the components step's answers).

## Quality criteria
- Every action has its line in the journal; a run's whole life (launch, launched, merge, merged) can be read there.
- Two held slots never search the same box; a box's failed tries lower its rank.
- No day's launched budgets above the day's budget.
- The same files give the same tick (deterministic); a tick after a dead session neither loses nor repeats an action.
- A run started by hand is never touched.

## Fixed inputs (the proof)
Hand-made campaigns in temporary git repositories (`helper/test_conductor.py`; 2026-12-04, the approved branches:
two tests, and the dry campaign's expected journal unchanged, as it has no approval): a scripted history of fake runs
(branches with done marks, versions with given strategies, a given ranking), its journal compared with the expected
one; and `--target-box auto`'s ranking on today's v8 (`../../runs/RESEARCH_LOOP_BUILD_RUN.md`). 2026-12-04, rule 12: the
same dry campaign with `--variety alternate`, its journal compared with
`../../runs/loop_alternating_variety_build/dry_campaign_alternate_expected.jsonl`, and the one with `--variety off`
unchanged (`../../runs/LOOP_ALTERNATING_VARIETY_BUILD_RUN.md`).

2026-12-04, the keep-alive and the stall (`../../runs/LOOP_RUN_KEEPALIVE_STALL_BUILD_RUN.md`): the prompt's text, the
restarts and the stall count, `done --stalled` and its spend, a stalled run's merge and report; both dry campaigns'
journals unchanged (the prompt is not recorded in the journal).

## Who judges
The operator: the campaign's reading after a first round; the stop's report. The designer: the build's proof.

## Decisions (topic 60, the operator, 2026-12-02)
| Decision | Here |
|---|---|
| 4 slots, 30 USD per run | the defaults of `--slots`, `--run-budget` |
| A box's score / (1 + ideas tried there that did not become candidates) | the direction's ranking (`direction.md`), also for any `--target-box auto` |
| Stop after 4 runs in a row without the portfolio's strategies changing (one round of slots) | rule 6, `--stop-count` (default: the slots) |
| An hourly conductor | the scheduled task, the prompt above |
| Versions: today's rule (the candidates or the rules change) | `night_merge` calls `update.py` unchanged |
| Models: each step's default | the commands name no model |
| The manual way stays | rule 7 |
| The daily budget is the operator's | `--daily-budget`, required, no default |
| Data in git, not by a setup script (the designer's correction, 2026-12-02) | precondition 1 |
| Variety runs, to try and observe, alternating (the operator, 2026-12-04, topic 61) | rule 12, `--variety alternate` (default off) |

## Open (for the operator)
- **Kinds for every slot.** The analysis names kinds of idea for its own top box only; the conductor gives each slot a
  box only, no kinds. Giving kinds to every slot needs the analysis to write them for each box (a change to
  `portfolio_analysis`).
- **A run whose session died** holds its slot (rule 9): an automatic rule (a time without a commit) is not built. A
  run whose session lives but whose loop makes no progress stops itself (rule 13, 2026-12-04).
- Open (found 2026-12-18, not decided): the session prompt starts `run_brief` without `--need` (`conductor.py`,
  step 4 of the prompt), so no loop run serves a need and the judge (`../../reasoning/check/helper/in_run.py`) judges
  none of its ideas.

## Done when
The cards' tests pass on the pinned venv; the dry campaign's journal equals the expected one; `--target-box auto` on
v8 gives the box it gave before when no box has failed tries, and its box with today's counts is recorded.
Status: built 2026-12-02 (`../../runs/RESEARCH_LOOP_BUILD_RUN.md`); on 2026-12-18, 4 campaigns have run, each stopped
(their `journal.jsonl`): `night20261203_campaign` (4 runs launched, 4 merged), `loop20261203_campaign` (none launched),
`loop20261203b_campaign` (10 launched, 15 merges, 5 of them approved branches), `loop20261206_campaign` (4 launched, 4 merged).

## What this function does not do
It does not start a session, merge a branch, create the scheduled task, change the cloud environment, run the final
test, change a rule, or touch a run started by hand.
