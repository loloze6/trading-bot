# Topic 60: the research loop (runs, portfolio, direction, runs again, by itself)

Status: **built and launched** (built 2026-12-02: `orchestration/research_loop/`, `runs/RESEARCH_LOOP_BUILD_RUN.md`; launched in 3 campaigns: `night20261203` (4 runs), `loop20261203b` (10), `loop20261206` (4, stopped by its rule 2026-12-07); `loop20261203` stopped before any launch: the campaigns' `journal.jsonl`; decisions below)  
Where: `orchestration/` (a new function, the conductor, above `run_brief`, `loop`, `night_merge`, `combine/update.py`,
`portfolio_analysis`)  
Opened: 2026-12-02, by the operator: "we run multiple research workflows in different sessions; at some point a new
portfolio is created and analysed; the analysis gives a direction for a new research workflow; a new research workflow
is run automatically; etc. in a loop. I miss a couple of points to automate this: how to avoid that research workflows
are all piling; when to create and test the portfolio (which trigger) and in which session; how to manage that research
workflows run in parallel sessions; other."

## Question
**How do idea runs, the portfolio's versions and the direction follow one another by themselves, in parallel sessions,
so that each run searches where the portfolio lacks money, nothing piles up, and the operator keeps the decisions that
are theirs?**

## Seen
**What exists today (2026-12-02), each called by hand by the designer:**
| Piece | Tool | What it does |
|---|---|---|
| A run | `run_brief --target-box auto`, then `loop` (`--budget`) | a brief's ideas through steps 3 to 7, then the next idea by `select_next`, until the budget |
| Joining runs | `night_merge` | each run's branch merged into the working branch; the register rebuilt; `update.py` called |
| A version | `combine/helper/update.py` | a new version when the candidates or the rules change; then its analysis |
| The direction | `portfolio_analysis` (`direction.json`) | the box (regime x side) with the most money left on every window, the days step 6 judges a book on (`common/direction.md`, by money since 2026-12-02, on every window since 2026-12-03; the weak windows shown beside, not in the score) |
| Sessions | the designer's session starts others (`create_session`) | each run on its own branch; records pushed every 20 minutes (lesson of 2026-11-29) |

**The paper simulation (2026-12-02), from the 63 past runs with 5 ideas or more** (`orchestration/run_idea/*/table.md`,
the register, v8):
| Per run | |
|---|---|
| Ideas tested | 23.2 |
| Model cost | 27.1 USD |
| Duration | 3.6 h (1 to 7 h) |
| New candidates | 0.98 |
| Strategies in v8 | 0.17 |
| Runs with no candidate | 43 of 63 (68 %) |
For 4 runs at once: at least one new candidate about 80 % of the time, at least one new portfolio strategy about 50 %,
nothing at all about 20 %.

**What the simulation showed in a first design (cycles of 4 runs merged together):**
1. A new version almost every cycle (the candidates change 80 % of the time), the portfolio unchanged half the time.
2. The same target forever: an unchanged portfolio gives an unchanged direction, and the money-based score does not
   count failed attempts (falling calm long had 9 ideas tried, 0 confirmed, before 2026-12-02).
3. Waiting for the slowest run (1 to 7 hours) leaves about half the session time idle.
4. "Stop when a cycle adds no candidate" would rarely trigger (20 %); the signal is "the portfolio stopped changing".
5. (Corrected 2026-12-02: the price files are in git; what sessions lack is the records' window bars, below.) Price files were missing in sessions (the 13 four-hour ideas skipped; hourly files missing for 4 final
   coins; the register's full rebuild stops on 24 hourly books without bars).
6. About 110 USD of model cost per round of 4 runs, plus 10 to 20 USD of sessions: about 180 USD per new portfolio
   strategy.
7. Every version is chosen on the same 25 coins: the more versions, the more chance one is lucky; the final test (once
   per group of 7 coins) is the guard.

## Why it matters
Without it, every run, merge and version waits for the designer, and parallel runs can chase the same box or pile up.

## The design (2026-12-02, decided points marked)
| Part | Rule |
|---|---|
| **Slots** | a fixed number of runs at once (decided: **4**); each run on its own branch, one brief, one target, a budget (decided: **30 USD**, see "The budget of a run") |
| **Targets** | each running slot gets a different box: the direction's ranking, skipping boxes another slot is searching. A box's score is divided by (1 + the ideas already tried in that box that did not become candidates) (decided; the counts are the direction's visibility table: no new record) |
| **Merging** | rolling, one at a time: when a run ends, its branch is merged (`night_merge`), the register rebuilt, `update.py` called (a version when the candidates or the rules change: today's rule, decided), the analysis written, the direction renewed. Only the merge writes the shared files; a run writes only its branch |
| **The conductor** | a scheduled task every hour (decided) starts a short session that reads the state from git (runs running, finished, merged; slots free), merges what is finished, launches what is due, writes one line of journal, and stops. No memory of its own: a dead session loses nothing |
| **Stopping and reporting** | a daily budget (the operator's amount); after 4 runs in a row without the portfolio's strategies changing (decided: one round of slots), the conductor stops and reports (the operator's rule: a dead end means step back) |
| **Data** | the price files a run needs are in git (`trading-bot/local_data/`, `coverage.yaml`); a missing file is fetched and committed like the others (`runs/DATA_COINS_RUN.md`). No setup script (corrected 2026-12-02 by the designer: the files are tracked). What a fresh container lacks is the backtest records' window bars, which the register's full rebuild needs for 24 hourly books: a blocker for an automatic merge (`orchestration/research_loop/card.md`, precondition 2) |
| **Models** | each step's default (decided; revisited after a first round with the costs) |
| **Stays the operator's** | the final test, any rule change, the budget, restarting after a stop |

## The budget of a run (2026-12-02, the operator: "a default that allows to still deep dive into a run without overfocusing on that")
Measured on the 55 past runs of 5 ideas or more (`orchestration/run_idea/*/table.md`, the cumulative USD at each idea;
an idea paying = step 5 confirmed and step 6 profitable enough as recorded then): 117 paying ideas from 65 families
(a family: the ideas descending from one first idea of a brief).
| Budget | Families with a paying idea already found | Paying ideas already found |
|---|---|---|
| 15 USD | 48 % | 35 % |
| 20 USD | 62 % | 52 % |
| 25 USD | 82 % | 70 % |
| **30 USD** | **98 %** | 89 % |
| 35 USD | 100 % | 100 % |
- A new family (a new bet) is found by 30 USD in 98 % of cases; what comes after is mostly more variants of families
  already found, which the portfolio's similarity rule (rule 4) keeps one of: the deep dive is kept, the over-focus cut.
- Limit: the past runs stopped at their own budgets (median spend 31.7 USD, at most 53.5): what lies beyond 35 USD is
  not observed.

## How it lives beside today's way of working
The loop encapsulates today's tools; it replaces none. A run started by hand (`run_brief`, `loop`, a budget chosen by
the operator, in a session started by hand) works as today. The conductor manages only the runs it launched (marked in
their journal); a run started by hand is merged by hand as today, and the conductor reads the version it produced
from git like any other. Stopping the loop leaves the manual way untouched.

## Not decided, on purpose
- The "regime or strategy" diagnostic (`../orchestration/regime_or_strategy/`) choosing the kind of run per box
  (a specialist where the money is on labels that held, an idea for the turn where it is on late labels): on demand
  only today (2026-12-02); to reconsider after reading it on a few versions.
- The backlog run (next steps B27): could fill a free slot with written, untested ideas; parked.

## Options
| Option | Gain | Risk |
|---|---|---|
| A. Rolling slots with an hourly conductor (the design) | runs never wait for each other; a dead session loses nothing | a merge per run (each about an hour of register rebuild today) |
| B. Cycles: N runs, merged together, then the next N | simplest to read (one report per cycle) | half the time idle; the same target each cycle |
| C. Keep it by hand | no build | every step waits for the designer |
Recommended: **A**, after one supervised round by hand on this design.

## Decisions
| Date | Decision | By | Why | Rejected, and why |
|---|---|---|---|---|
| 2026-12-04 | **Decided: changes 1 and 3.** (1) A loop run's session runs its loop and its 20-minute push as tracked background tasks of the session (2 hours at most each), never detached: the session is notified when the loop ends and is not idle while it runs; with no stop line, it restarts `loop.py` (resume from files). (3) A stall = a restart with no new finished idea since the previous one; after 3 in a row the session stops the run (`done --stalled`, the spend read from the loop's journal); the conductor merges it like a finished run and reports it (card, rule 13). Built: `../runs/LOOP_RUN_KEEPALIVE_STALL_BUILD_RUN.md` | the operator | r09 (row below): an idle container killed a detached loop every 20 minutes; restarts with no progress cost the session about 95 USD for 14.41 USD of research. On r09's files, the stall rule stops it at 15:48 UTC instead of about 20:20 UTC | change 2, a resumable step 4 (not chosen); a lighter keep-alive with no reread (the tracked task removes the wakes); a host that does not sleep (later, stage 4) |
| 2026-12-04 | **Seen, to decide (the operator):** keeping a long run alive in a cloud session can cost more than the run. loop20261203b_r09 (falling agitated long): its container restarted about every 20 minutes when idle, killing the loop; the session restarted it at each wake, turn 15 never finished (17:33 to 21:20 Paris); the session's own usage reached about 95 USD for 14.41 USD of research (each wake rereads the whole conversation). Stopped by the designer, partial work merged. Earlier the same week: r01 waited 5 hours for a person's go after a safety check refused its background start. Options to discuss: a run session gives up after N restarts with no new turn and marks itself stalled (the conductor reports it); a lighter keep-alive (no reread of history); runs on a host that does not sleep (stage 4's host) | the designer | the run's budget counts only the workflow's model calls; the session's own cost is not counted anywhere | |
| 2026-12-03 | Campaign `loop20261203b_campaign`: 8 slots, 500 USD a day (about 1,000 USD until the next morning). Only 5 boxes had money left, so 5 runs, all long; 3 slots free. The hourly conductor runs in the designer's session: a fresh scheduled session had no clone of the repository and no `create_session` tool (seen 2026-12-03), so it cannot launch runs | the operator ("I have some budget to spend until tomorrow morning"; 8 at once, chosen) | spend the operator's budget; the conductor where the tools are | a fresh session per hour (cannot launch, today) |
| 2026-12-02 | The daily budget: 250 USD (about 8 runs of 30 USD a day) | the operator ("we could even raise budget to 250") | the operator's amount | 150 USD, used for the first night's single round |
| 2026-12-02 | Slots 4; 30 USD per run (from the measure above; 25 USD first proposed: 82 % of families found); stop after 4 runs without the portfolio changing; an hourly conductor; data by the environment's setup script; models as today | the operator ("I favor simplicity and standardization, even if we change after based on observation") | the simplest standard choices; numbers from the paper simulation | 2 or 6 slots; a run-end trigger (a dead session would stop the loop) |
| 2026-12-02 | A box tried without success: score / (1 + ideas tried there that did not become candidates) | the operator, on the designer's simplified proposal | the counts already exist; without it the loop chases one box forever | a count of failed runs since the portfolio last changed (a new record to keep); no rule |
| 2026-12-02 | Versions: today's rule (the candidates or the rules change) | the operator, on the designer's review | identical versions are clutter, not harm; the rule is built and tested | a version only when the strategies change (a new comparison to build) |

## Status and next
**Built, not launched** (2026-12-02): the card `orchestration/research_loop/card.md`, the failed-tries rule in
`common/direction.md` (`target_box.py`: also every `--target-box auto`), `helper/conductor.py` and its tests; proof in
`runs/RESEARCH_LOOP_BUILD_RUN.md` (on today's v8, `auto` moves from falling calm short, 17 failed tries, to rising
agitated short). Next, the operator's: (1) precondition 2, the register's full rebuild in a fresh container (24 hourly
books without bars: a blocker for an automatic merge); (2) the daily budget; (3) one supervised round by hand, `tick`
run by hand; (4) the scheduled task (its prompt is in the card).

## Links
`common/direction.md`, `common/target_box.md`, `orchestration/night_merge/card.md`, `orchestration/combine/card.md`,
`orchestration/loop/card.md`, `orchestration/run_brief/card.md`, `topics/NEXT_STEPS.md`.
