# Next steps: the one list (the operator, 2026-11-24: "the next step table list is our line")

The plan, grouped by business objective, and every topic card (`NN_*.md` in this folder; `README.md`: what a topic
is). One line per step: the business objective it serves, what to do, the evidence that asks for it, its status and
the next action. A step found by a run or an analysis is added with its source. Cleaned with the operator on 2026-11-26
(after night 8): lines merged into the objective they serve, finished lines moved to "Done", lines not needed deleted
(git keeps them). Amended 2026-11-27 after night 9's review (M1 to M7, `runs/NIGHT9_RUN.md`, topic 47).

Brought up to date 2026-12-06 (the operator: "next step table list should be brought up to date"): lines A28, C6, C7, E25 to E28, F4 to F6; the "now" line.
Brought up to date 2026-12-21 (the operator: "check of next step table list is up to date. Otherwise make it updated"): the "now" order rewritten; A33, A38, A40, E28 updated; A41, E31 to E36 added; topics 78 and 79 listed.
Cleaned on 2026-12-09 (the operator: "Go for table clean up"): the live lines F4, F5, F10, F11 done and removed; the "now" order rewritten (the step back first); E28 named, E30 added; topic 69 closed. Cleaned twice on 2026-12-07 (the operator: "Cleaning up the table - go"; "F7 delete"; "Go for cleaning"). Second pass: 16 lines finished or overtaken removed (A1, A4, A12, A13, A22, A25, B23, B24, B26, C1, E11, E13, E16, E23, the night's two open rows), 18 research-direction lines moved to topic 68. First pass: finished lines removed (DONE, closed, stopped, withdrawn: 44 in sections A to E and the night's table; F0 to F3, F6, F8 done or overtaken by `live_preparation/`; F7 deleted by the operator); the "Done" section dropped; the order replaced by "Now, in order"; the topic lists brought up to date. Git keeps every removed line; each finished line's reasons stay in its run file or topic card.

**The aim:** strategies that earn on years the research never used, combined so that together they earn more for
their risk than any one alone.

**Status words (one per line)**
| Status | Meaning |
|---|---|
| **DECIDE** | waits for the operator's choice (options to weigh) |
| **GO?** | ready; built on the operator's go |
| **REVIEW** | to discuss with the operator in the review of the report named |
| **RUNNING** | in progress |
| **AFTER x** | starts when line x is done |
| **PARKED** | kept, not now; the line says when to reopen |
| **DONE** | finished; removed at the next clean-up (git keeps it) |
| **MEASURED** | a first measure made; the next action says what is left to measure |
| **MERGED** | built and merged into the working branch; the next action says when it is switched on |
| **OPEN** | taken up, no proposal yet; the next action says who works on it |

## Now, in order (the designer, 2026-12-21; the operator decides)
| Order | Line | Why |
|---|---|---|
| 1 | **A40: v27's final test on fresh dates** (the operator, 2026-12-21: "go for fresh dates test") | **RUNNING** (session A): v27 (the new rule, 37 strategies) against today's rules on the 25 coins from 2026-09-01; its result decides whether v27 replaces v8 live |
| 2 | **E31: the working branch to master** | **DONE** (2026-12-21, the operator: "E31 go"; master fast-forwarded to `15e3bdc3355`); the host's update by the live session, with the operator |
| 3 | **E32: the data cards** (the operator, 2026-12-21: "Go, then we review together") | **RUNNING** (session D): one card per business information of the list; then the review with the operator |
| 4 | **A41: two of the six stopped runs resumed** (the operator: "some - pick 2 research run session for 25usd each") | **DONE**: both finished, 0 real and paying; their claims tested and not supported (broad co-movement; funding against its own past) |
| 5 | **E33: repack the existing per-period files** | **PARKED** (the operator: "not now") |
| 6 | **E34 / E35: the components builder** (a rebuild stops at its class; the loop after a refused components call) | **DONE** (2026-12-21: E34 `8fff395b494`, E35 `892847c260e`; and the harness's gap rule `99bbecccb66`) |
| 7 | **E36: session F's clean-up** | **DONE** (2026-12-21, `1e82027183c`; 574 cards' tests pass) |

The live bot: `live_preparation/06_live.md` (live since 2026-12-09 17:00 UTC on `v8_24coins`, 538.60 USD), its own session.

## A, B, C. The portfolio, the search, trust
The research-direction questions (A5 to A7, A24, B2.2, B3, B8, B9, B21, B25, B27, C2 to C5, E14, E15, E24) are in
[topic 68](68_the-research-direction.md), weighed together in its step back (line E29). Open lines:
| # | Business objective | What to do | Evidence | Status | Next action |
|---|---|---|---|---|---|
| A29 (new, 2026-12-09; the operator: "on strategy applied on 1h, the regime is calculated on 1h bar? If so is it to be considered the same box than daily strategies") | A box means the same market state whatever a strategy's bar size | Today a strategy on hourly (or 4-hour) bars gets its regime from the price file of its own bar size: the same rule in days (200-day mean held 20 days; 90-day swing against the past year's), counted in bars (x 24 on hourly, `common/regime.py`, `per_day`); its agitation reads the swing of hourly returns, and its state can change at any hour. The portfolio places it in the same twelve boxes as the daily strategies, read at the previous day's close (`common/contribution.md`, `combine/card.md`). Whether an hourly "falling calm" is the same state as a daily one is not measured | the operator's question; v8 holds three hourly strategies (026-04, 018-05, 026-03: weight 0.4 of 1.97) and one 4-hour (092-01) | **MEASURED, first pass (2026-12-10)** | on the same coin-days, the daily label against the hourly label at the day's last hour (`regime.bar_states`, both known): same box on BTC 94.9 % of 3,099 days, ETH 94.6 % of 2,549, ADA 96.9 % of 1,810 (trend 97-98 %, agitation 97-98 %). The other 21 coins not measured yet |
| A30 (new, 2026-12-10; the operator: "each daily strategy could be potentially calculated on hourly bar, and then we will have a unique frequency overall the portfolio") | One frequency for the whole portfolio: every strategy decides on the same clock | Today v8 mixes 11 daily, 3 hourly and 1 four-hour strategy; their regimes use the same rule in days, counted in bars (A29). Measured on BTC, ETH, ADA over every hour: the hourly box equals the daily box in force (the previous close's) on 94.7 to 96.9 % of hours; 94 to 96 % of days agree on all 24 hours, about 1 % are mixed, so disagreements are whole days (likely a regime change seen a few days earlier or later: not checked). Not measured: what a daily strategy's own signals become on hourly bars (its indicators would read hourly closes and it could act every hour: a different strategy, to be tested as one) | A29's measure; the operator | **PARKED** | when reopened: (1) A29 on the 24 coins, by state; (2) one daily strategy run on hourly bars, its records compared with its daily ones (trades, return, step 5's verdict) |
| A31 (new, 2026-12-11; the operator after the night of 2026-12-10: "idea repeated") | The research finds strategies the portfolio does not already hold | Of the night's 6 real and paying strategies, 5 repeat a bet the portfolio holds (rule 4: related to the held 001-01, correlation 0.72 to 0.89, or to 122-02.d1); run c2a kept writing follow-ups of the same bet (127-01.e1.e1.e1 is the third generation). The research learns it only at admission (`runs/NIGHT_20261210_REASONING_DIRECTION_RUN.md`, "Step back") | REVIEW | options to weigh with the operator (e.g. rule 4's check read by step 7 or `select_next` once a strategy is real and paying) |
| A32 (new, 2026-12-11; the operator: "budget spent unnecessarily OR not enough leverage of created ideas") | Research money buys tests, not ideas left unread | Step 7 took 57 of 118 USD over the night's five runs; line 7.c wrote about 105 ideas for 24 USD, 1 tested; 7.g about 93 for 17.7 USD, 12 tested; none real and paying. 7.g is already called only when its idea would come next (night 9) | DECIDE | two readings: write fewer (7.g's rule for every line) or use more of them; the operator's choice |
| A33 (new, 2026-12-11; the operator: "inequal spending per run") | A direction's run spends its money on its direction | When a direction's own ideas are used up, `loop` takes the box's waiting ideas from earlier runs: 40 of the night's 111 turns, 39.8 USD, 0 real and paying directly (c2c: 23 of 36 turns) | **PART DONE** | options: the run ends, or asks step 1 for another brief on the same direction. **Part built and merged** (session E, 2026-12-18; working branch 2026-12-20): a run's subject defined (`common/theme.md`); a discovery's ideas rank after the subject's (`select_next`, "The run's subject first") |
| A34 (parked 2026-12-11; the operator, 2026-12-10: "a big change of the portfolio ... not helping to give direction to research") | (a protection) keep part of a gain | The judge: keep the gain helps at ⅓, ½ and ⅔ (49.5 to 50.1 % a year at the accepted fall, against 46.72 %); a change of what held strategies do, outside the reasoning layer's frame (R4) | PARKED | none until the operator reopens it |
| A35 (parked 2026-12-11; the operator, 2026-12-10: "we were trying to refactor the portfolio creation rule (selection) not to play with the weights") | (selection) a portfolio rule read on a strategy's stable traits | The exposure cap (c = 4/3, 2, 3) changes weights, not the choice of strategies; the selection question stays open: stable traits (how often in the market 0.97; share of the falls 0.84) are some of the principles a rule could use (`runs/STRATEGY_TRAITS_RUN.md`) | PARKED | none until the operator reopens it |
| A36 (new, 2026-12-14; the reasoning layer v2 tests, `runs/REASONING_LAYER_V2_TEST_RUN.md`) | The research history says how often research succeeds in each box | 1,606 of 2,039 tried ideas have no book in the register, so their boxes (rule 1, where a record holds positions) cannot be known afterwards; the layer's chance per box falls back to the overall rate (A6). The records exist when an idea is tested (step 4) and are not kept (only summaries are committed) | GO? | record each tested book's rule-1 boxes in its summary at test time (a field written by `run_idea`, level 1: the operator's go); then the chance per box becomes measurable |
| A37 (new, 2026-12-15; the operator: "held strategies never change ... would accumulate strategies"; [topic 73](73_a-variant-replaces-its-parent.md)) | A flaw found in a held strategy can be fixed by a variant | Combine's rule 4 takes strategies in brief order: a later variant related to a held strategy (correlation above 0.6) never enters, even when better; the why step on v8 points at held strategies' holding periods (keep 82 % of their long exposure before market falls) | PARKED | reopen after the reasoning layer's need and direction steps; first measure whether a variant better on windows 1-18 is better on 19-32 |
| A38 (new, 2026-12-16; reopened the same day with a step back on portfolio creation; [topic 74](74_admitting-a-strategy-that-reduces-the-cause.md)) | A strategy that reduces the portfolio's cause of loss can enter it | Combine's rule 2 refuses a strategy shown to lose in one of its boxes and rule 4 one related to a held strategy; a hedge earns in the falls and may lose the rest of the time; none of the judge's 18 can enter v24 (10 not paying alone, 3 related to a strategy found earlier, 5 not real on the portfolio coins) | **DONE** (2026-12-20) | the new rule \"distinct bets\" (in force since 2026-12-20, the operator's Q1) admits a real strategy on step 6 without Calmar: the direction run's strategy that reduces v8's loss enters v27 |
| A39 (new, 2026-12-16; the operator's design of the why's costs chain; [topic 75](75_the-costs-path-of-the-why.md)) | The why measures a loss carried by the costs | Level 1 stops at once when the costs carry the loss; the chain agreed: costs / gross gain, turnover, turnover by source (forecast, volatility rescaling, holding end, gate); the need: the fees paid; the fix is a variant (topic 73) | PARKED | reopen when a why reaches the costs, or with topic 73 |
| A40 (new, 2026-12-20; session A, building v25; [topic 79](79_the-final-test-when-the-coins-run-out.md)) | A new version is tested on data never used to choose it before it trades | Every universe coin is now in a group; the rule's draw gives one coin (STX). Proposals: A, fresh dates (2026-09-01 to now, then monthly); B, liquidity read on the futures venue (7 coins) | v27: honest +67.6 % against +39.4 %; clean +54.5 % against +38.4 %; 2026 against it | **RUNNING** (A chosen, 2026-12-21; the first run incomplete: the 1h and 4h files stopped 2026-11-17) | the operator: \"fill the data first, then rerun fresh dates\": session A fills the price files to the last finished day, then reruns both versions |
| A41 (new, 2026-12-21) | Research money is spent where it can still find | Six runs of the night of 2026-12-18 stopped by the usage limit: market trend (3.13 USD left), coins moving together (14.99; its core ideas unblocked), leaders (16.1), funding corrected (14.35; its claim needs one component), price of leverage (14.69; its two ideas wrongly tested before the engine fix), US rates (12.6; 2 records to retest) | the runs' results files, `runs/night_20261218/` | **DONE** (2026-12-21) | two resumed, 25 USD more each (the operator: "some"): coins moving together finished (30.33 USD: 16 ideas tested incl. its 4 core ones, all no effect, 0 paying: broad 5-day moves neither revert nor continue); funding finished (31.20 USD: its claim, funding against its own past, tested on 3 ideas, all no effect, 0 paying); the four others stay stopped |

## E. Machinery: nights run as planned, nothing lost, master up to date
| # | Business objective | What to do | Evidence | Status | Next action |
|---|---|---|---|---|---|
| E2 (3j) | A plan the engine refuses never reaches step 4 | Step 3 runs `trading-bot/tools/validate_config.py` on its plan | Night 8, C's 068-01: an invalid regime name, 0 of 24 windows run, 0.34 USD | **REVIEW** (night 8 report, part 5) | discuss, then build |
| E3 (3e) | Parallel sessions never share a brief number | A number range per session, given by `run_brief` | Night 6; night 8: 058 to 068 used by up to 6 briefs each | **REVIEW** (night 8 report, part 5) | discuss, then build |
| E10 (new) | A run's starting brief counts as its theory (generation 0) | A brief copied into a run from another run's discovery drops its `discovery:` line (or `select_next` ignores it for a run's starting briefs) | Night 9's setup: the starting briefs kept night 8's line and were ranked deep; fixed by hand in three copies, 01:20 to 02:00 Paris | **GO?** | the designer: build with a proof |
| E8 (9) | A clean repository | Delete the merged branches | The designer's delete is refused | **DECIDE** | the operator, on GitHub's branches page: `f9-forecast-scale-s1` to `s3`, `final-coins-data`; once merged and no longer needed: `f9-forecast-scale`, `f4-coin-ranking`, `f4-live-backtest`, `live-stop-cap-writer`, `f10-leverage` (refused from the sessions) |
| E9 (6, 7, 3i, T37) | Simpler and faster runs | One Python environment for every step; a faster step 5; a smaller register (the rebuild took 38 min); jobs past the 2-hour limit | — | **PARKED** | reopen when one blocks a run |
| E29 (new, 2026-12-07; [topic 68](68_the-research-direction.md)) | The research looks where the portfolio is weak, by rules and measures that fit the objective | Extended by the operator (2026-12-07): a step back on the last nights, the improvements made and their measured impact, which decisions are mechanical or agentic and on which measure, from the objective and v8's weak points (topic 68); first idea: target the coin-days where the portfolio is idle | loop20261206 stopped by its rule (E27); topic 66: few strategies hold at once (2 of 15) | **OPEN** | the designer: the step back and a proposal |
| E28 (new, 2026-12-06) | No known flaw in the bot's libraries | The critical Dependabot alert is on `claude-agent-sdk` (the operator, 2026-12-09): pinned (0.2.180) only in `strategy-research/config/requirements-mac.txt`, the earlier campaign's Mac file; not in `trading-bot/requirements.txt`, not imported by the live bot or `deploy/` | the push messages since 2026-12-05; the alert page (the designer's access refused, 403) | **OPEN** | the pin removed 2026-12-09 (master `003880a898b`), but every push still reports 1 critical alert on master (2026-12-21): which package, read on the alert page by the operator (the designer's access is refused) |
| E30 (new, 2026-12-09) | Components built by a run reach master | RiseTimesBelowAverageRunYouth, EfficiencyWeightedReturn, DayOfMonth, DaysToMonthEnd, SameWeekdayVolumeRatio: built by night20261208's runs under the standing go, on the working branch, build records in `components/builds/` | `runs/NIGHT_20261208_RUN.md` | **GO?** | the operator's go, then the designer merges with the build records |
| E31 (new, 2026-12-21) | Master holds what is proven | The working branch holds the night of 2026-12-18's work and the builds of 2026-12-20 (the new rule, the market layer, the data mechanism, P3, packing, the data cards): bot suite 2,022 passed, 0 failed; cards 683 passed, 2 failed (the night_merge replays need commits absent from a clone) | `runs/NIGHT_20261218_RUN.md` | **DONE** (2026-12-21) | master `15e3bdc3355`; the host's update by the live session |
| E32 (new, 2026-12-21) | Each information a strategy could read is known: what it is, where it comes from, how good | One card per business information (`common/data_card.md`); 4 done, 31 to fill | `common/data/`, `common/data_map.md` | **RUNNING** (session D) | the review with the operator |
| E33 (new, 2026-12-21) | Git stays fast | New records are packed (one file per record); the 1.65 M existing per-period files are not | session E, `runs/E1220_RUN.md`: repacking all: 1.79 M files to about 144 k, git status about 5 s to 0.35 s, +2.4 GB on GitHub (history keeps the old files) | **PARKED** | the operator, 2026-12-21: \"not now\" |
| E34 (new, 2026-12-18; session C) | A component rebuild never deletes another component's helper | The components step rewrites a class up to the next class; a module-level helper between two classes is deleted (it happened to C's YieldChange; three older helpers are exposed) | `runs/C1220_MECHANISM_RUN.md`; `runs/NIGHT_20261218_DATA_MECHANISM_RUN.md` | **DONE** (2026-12-21, `8fff395b494`) | one rule: a class's source stops at the first top-level line that is not the class's |
| E35 (new, 2026-12-18; the leaders run) | A run whose components call was refused by the usage limit asks again | After a refused components call, the loop stops "no candidate left" instead of calling the components step again (the leaders run called it by hand) | `runs/night_20261218/n1218_leaders_run.md` | **DONE** (2026-12-21, `892847c260e`) | the loop calls the components step again when open wishes remain |
| E36 (new, 2026-12-18) | The documents say only what is true today | Session F's clean-up (`night20261218-clean-up`): 72 documents made true, 12 replaced reasoning folders removed, 15 faults listed; made before the night's merges | `runs/NIGHT_20261218_CLEAN_UP_RUN.md` (on its branch) | **DONE** (2026-12-21, `1e82027183c`) | refreshed on today's working branch by F, then the operator's go |
| E37 (new, 2026-12-21; session F, g5) | Step 7's lines may name any coin that has data | `07_common/helper/analyse.py` reads 22 coins from `data_available.md`'s words, while 66 coins have data | `runs/F1221_CLEAN_UP_RUN.md` | **RUNNING** (session E) | first the check the operator asked (2026-12-21): is the card's coin list a pre-check of the data, or coverage only? If coverage: one list derived from the data, the card and step 7 reading it; if a pre-check: the card stays |
| E38 (new, 2026-12-21; session F, g6) | Step 3 knows what steps 1 and 2 know about the other coins | Step 3's prompt does not derive "the other coins of the run's list" from `data_available.md` as steps 1, 2 and the components step now do | `runs/F1221_CLEAN_UP_RUN.md` | **RUNNING** (session B, the operator's go 2026-12-21) | the same derivation in step 3's prompt |

## F. Toward live
Since 2026-12-02 the plan toward live is `live_preparation/00_plan.md` (at the repository's root), one card per stage. F4 (the coins: the 24 tested, topic 69), F5 (the money: 538 USD, accepted fall 40 %), F10 (leverage: built, on the host) and F11 (units: a reading, not a cut) are done (2026-12-09 clean-up; git keeps them).
| # | Business objective | Topic | Status | Next action |
|---|---|---|---|---|
| F9 (new, 2026-12-07; side question, parked) | A strategy's forecast scale is the standard one | 074-01 (a block target 2.5, then 10) and 092-01 (target 1) scale their forecast differently from the other 13 (target 10): why, and should they | **MERGED** into the working branch (2026-12-07; its engine option, rejected, left out); `--scale measured` off by default | switched on when the research restarts (after topic 68) |
| F12 (new, 2026-12-09; the operator: "park an idea ... making the bot placing maker order") | A trade costs less | The live bot places maker orders (limit orders resting in the book) instead of taker orders: a lower fee, and no half spread or slippage paid; the risk is an order not filled, or filled late, so a position off its target | Today's cost of a trade = taker fee + half the spread + the slippage (`live_preparation/coin_choice.md`; topic 38, where the maker option was already parked) | **PARKED** | reopen after the first live weeks, with the live fills (`fills.csv`) as evidence of what is paid |

## Open topic cards, no step yet (PARKED)
| # | Topic | Where; status (from the card) |
|---|---|---|
| T01 | [Step 3: the noise from writing a test freely](01_step3-noise-from-writing-a-test-freely.md) | step 3 |
| T02 | [Duplicate ideas: a rule on the plan](02_duplicate-ideas-a-rule-on-the-plan.md) | select_next; open |
| T03 | [Ideas tested on data step 7 did not see](03_ideas-tested-on-data-step-7-did-not-see.md) | orchestration (in part done) |
| T04 | [Record the regime detector's values in the backtest](04_backtest-record-regime-values.md) | engine |
| T05 | [Coins without data on the reachable venue](05_coins-without-data-on-the-venue.md) | data |
| T06 | [Brief management](06_brief-management.md) | briefs |
| T07 | [Two loops calling the components step at the same time](07_two-loops-on-the-components-step.md) | components; overtaken since 2026-12-03 (loops on their own branches, `night_merge` merges class by class); left: two loops on one working tree |
| T09 | [Futures candles for a pre-live check, and the short side](09_futures-candles-and-the-short-side.md) | research and live; open; in part: the funding cost measured (`live_preparation/01_funding_check.md`, 2026-12-02) |
| T13 | [Research viewer, round 2](13_research-viewer-round-2.md) | visualizer session; open: `run_viewer/` exists but is out of date (32 runs in `runs.html`) |
| T14 | [A viewer of the live bot](14_a-viewer-of-the-live-bot.md) | live; open, in part: `status` and the alert on the host (`deploy/trading_bot/`); no viewer |
| T29 | [A model call ran away again](29_a-model-call-ran-away-again.md) | step 7, `common/lib.py` |
| T30 | [Why hourly ideas rarely pay](30_why-hourly-ideas-rarely-pay.md) | the whole workflow ([30_review/STORYLINE.md](30_review/STORYLINE.md)) |
| T32 | [How select_next weighs a step 7 line](32_how-select-next-weighs-a-line.md) | select_next |
| T35 | [A horizon in price, not only in time](35_price-horizon.md) | common, steps 2, 3; engine |
| T36 | [Settings counted in bars, carried from daily to finer timeframes](36_fixed-bar-counts-across-timeframes.md) | step 3 guide; engine defaults |
| T37 | [Long runs without the two-hour limit](37_long-runs-without-the-two-hour-limit.md) | how runs are launched (line E9); open (parked); in part done 2026-12-04 (`runs/LOOP_RUN_KEEPALIVE_STALL_BUILD_RUN.md`) |
| T39 | [The idea's size against the cost, coin by coin](39_size-against-cost-per-coin.md) | steps 5, 7 |
| T47 | [Why most real effects give a book that does not pay](47_why-real-books-do-not-pay.md) | steps 1 to 6, select_next; open (measured 2026-11-23; for the operator's decision on which step to develop) |
| T48 | the trade analysis (topic 48) | trades inside a strategy |
| T52 | [Decide-next as an agent step that reads why each idea exists](52_decide-next-as-an-agent-step.md) | select_next; parked (the operator, 2026-11-25) |
| T53 | [Which coins, grouped how, weighted how](53_which-coins-grouped-and-weighted-how.md) | coins and weights; parked (the operator, 2026-11-25); the grouping answered in `../common/data_use.md` |
| T54 | [The regime calculation, and a verdict on it against what the market really did](54_regime-calculation-against-the-market-s-reality.md) | the regime (`../common/regime.md`; the engine's detector); parked (the operator, 2026-11-25) |
| T56 | [Choppy markets, why no strategy pays](56_choppy-markets-why-no-strategy-pays.md) | the search (line C3) |
| T57 | [What the falling years hold, and whether a run's test can see it](57_what-the-falling-years-hold.md) | the search (B15 to B19, night 11); open, waiting for the operator |
| T67 | [Forecast range analysis, and progressive entry against allocation steps](67_do-weak-forecasts-pay.md) | dispatched 2026-12-07 to its own session (the card); no record of its result on this branch (no run record, no `67_review/`) |
| T68 | [The research direction](68_the-research-direction.md) | line E29 |
| T71 | [Why the coin ranking was not used](71_why-the-coin-ranking-was-not-used.md) | parked 2026-12-08: remove, enhance or use the ranking; to reopen after the live start (the card); live since 2026-12-09 (`live_preparation/06_live.md`) |
| T72 | [The research reasons like the step back](72_the-research-reasons-like-a-step-back.md) | `../reasoning/`; built 2026-12-09, rebuilt 2026-12-13 and 2026-12-16 (facts → why → need → direction → check); open items in the card |
| T78 | [A coin without a candle in the last hour of a period](78_a-coin-without-a-candle-in-the-last-hour.md) | parked 2026-12-20 (the operator: "to note and park") |
| T81 | [A measure undefined on a real day](81_a-measure-undefined-on-a-real-day.md) | decided 2026-12-21: A (no value, as topic 77); built by session C (`c1221-undefined-day`), for the designer's merge |
| T80 | [A record column added after a live session started](80_a-record-column-added-after-a-live-session.md) | decided 2026-12-21: A (replay with the session's own commit); the live session builds it |
| T79 | [The final test when the coins run out](79_the-final-test-when-the-coins-run-out.md) | line A40 |
| T82 | [The backtest's per-window files fill the repository](82_backtest-records-fill-the-repository.md) | step 4, "records stay small"; open (2026-12-18, the clean-up): 96 % of the tracked files; measure who reads what first |
| T76 | [Reading the market: what is left](76_reading-the-market-what-is-left.md) | step 5 (a relative-value idea scored on the coin's own return), the bot (another coin's own bars), step 1 (its refusal); opened 2026-12-17, night session 3 |
| T73 | [How a variant of a held strategy can replace it](73_a-variant-replaces-its-parent.md) | combine's rule 4, the reasoning layer; open (line A37) |
| T74 | [Admitting a strategy that reduces the portfolio's cause of loss](74_admitting-a-strategy-that-reduces-the-cause.md) | combine's rules 1 to 6; reopened 2026-12-16, for the operator's decision (line A38) |
| T75 | [The why's costs path (fees and slippage)](75_the-costs-path-of-the-why.md) | the reasoning layer's why; open (line A39) |

## Closed topics (decided, built, solved or dropped; the card keeps the reasons)
| # | Topic | Status |
|---|---|---|
| 16 | [Data gathering separate from the backtest](16_data-gathering-separate-from-the-backtest.md) | closed (2026-11-18) |
| 17 | [The data's bar deduced from the trading bar](17_data-bar-from-the-trading-bar.md) | closed (2026-11-18) |
| 18 | [Holes of up to one day ignored](18_holes-up-to-one-day-ignored.md) | closed (2026-11-19) |
| 19 | [The 0.2 rule kept](19_the-0-2-rule-kept.md) | closed (2026-11-18) |
| 20 | [The unseen-dates test made standard](20_unseen-dates-test-made-standard.md) | closed (2026-11-18) |
| 21 | [Speed fixes of the engine](21_engine-speed-fixes.md) | closed (2026-11-18) |
| 22 | [Run briefs in one folder](22_run-briefs-in-one-folder.md) | closed (2026-11-19) |
| 23 | [Built components not merged afterwards](23_built-components-not-merged-afterwards.md) | closed (2026-11-19) |
| 24 | [Components step: a cut build undone; the proof backtest removed](24_components-step-cut-build-and-proof.md) | closed (2026-11-19) |
| 25 | [Loop: when an idea is finished](25_loop-when-an-idea-is-finished.md) | closed (2026-11-19) |
| 26 | [Ideas stay free: no forced long and short](26_ideas-stay-free-long-and-short.md) | closed (2026-11-19) |
| 27 | [Dropped or solved in the review of 2026-11-19](27_dropped-or-solved-in-the-review.md) | closed (2026-11-19) |
| 28 | [Topics kept as cards](28_topics-as-cards.md) | closed (2026-11-19) |
| 33 | [A second round of engine speed work](33_engine-speed-second-round.md) | built 2026-11-20 (A to D); in master since 2026-11-22 (PR 577) |
| 34 | [Why a real idea does not pay, and an idea that pays for its trip](34_an-idea-must-move-more-than-a-trip.md) | decided 2026-11-20 and built into the steps (size in step 5, size against cost in step 7); the diagnosis kept as a tool in `34_review/` |
| 38 | [The backtest's cost of a trade against real Kraken futures](38_cost-of-a-trade-against-kraken-futures.md) | built 2026-11-20 (an estimate at a 10k USD order); refinement and maker parked |
| 40 | [Repository clean-up, night 3](40_repository-clean-up-night-3.md) | closed 2026-11-21 (all done) |
| 41 | [Is a paying book a new source of profit, or one we already have?](41_does-the-idea-add-beyond-its-filter.md) | built 2026-11-22 (`ideas_similarities_check`); `run_idea` calls it for every confirmed idea; `select_next` and the operator read it |
| 42 | [Two more measures for step 6: standard deviation and total profit](42_two-more-measures-for-step-6.md) | built 2026-11-22 (two informative measures) |
| 43 | [The findings register](43_the-findings-register.md) | closed 2026-11-21: switched off and deleted |
| 46 | [An idea's id grows past the file name limit](46_idea-ids-grow-past-the-file-name-limit.md) | built 2026-11-23 (option A) |
| 49 | [Ideas name the market profile they act in](49_ideas-name-their-market-profile.md) | built 2026-11-24 (option A) |
| 50 | [Follow-ups stay on their brief's theme](50_follow-ups-stay-on-the-theme.md) | built 2026-11-24 (option A) |
| 51 | [A position smaller than the rebalance band is never closed](51_small-positions-are-never-closed.md) | built on the working branch 2026-11-25 (option A, proven); merge into master: the operator's go |
| 10 | [Several coins in one bot](10_several-coins-in-one-bot.md) | built: one bot runs a portfolio on several coins (`live_preparation/02_bot_portfolio.md`, 2026-12-03; `live` mode 2026-12-04) |
| 11 | [Hosting the bot](11_hosting-the-bot.md) | done: on netcup since 2026-12-06, connectivity run passed 2026-12-08 (`live_preparation/04_hosting.md`) |
| 12 | [Live operations](12_live-operations.md) | specified and built 2026-12-04 to 08 (`live_preparation/03_operations.md`, `03_safety_stop.md`, `04_hosting.md`) |
| 31 | [Choosing and judging an idea on different data (folds)](31_choosing-and-judging-on-different-data.md) | decided 2026-11-24 (built: 795d4409a6, caf071fb1b); read again once change 1 has profitable ideas and their unseen tests |
| 44 | [Combining strategies in one bot](44_combining-strategies-in-one-bot.md) | built: `orchestration/combine/` (versions v1 to v24) and one bot running a portfolio (`live_preparation/02_bot_portfolio.md`); the rules' open questions: topics 73, 74 |
| 55 | [Which data each research step uses, and what moves a strategy to the next step](55_data-use-and-stage-moves.md) | design agreed 2026-11-26 (the card: "not built"); built since as `common/data_use.md` (parts 1 to 5 joined 2026-11-27, `runs/BUILD_A4_JOIN.md`) |
| 58 | [Judging a regime specialist on the days of its regime](58_judging-a-regime-specialist.md) | built and proven 2026-11-30 (`runs/A18_BUILD_RUN.md`); in step 6 |
| 59 | [The portfolio's analysis by period, box and category](59_portfolio-analysis-by-period-box-and-category.md) | built 2026-11-30 (`orchestration/portfolio_analysis/`); proofs and first analysis in `runs/B24_BUILD_RUN.md` (the card's status line still says "awaiting the designer's proof") |
| 60 | [The research loop](60_the-research-loop.md) | built 2026-12-02; launched in 3 campaigns (`orchestration/research_loop/*_campaign/journal.jsonl`) |
| 61 | [Our ideas are almost all alike (price, trend)](61_our-ideas-are-almost-all-alike.md) | decided 2026-12-04 (try and observe, alternating) and built; launched 2026-12-06 (`loop20261206_campaign`); its impact: topic 68, item 2 |
| 62 | [A strategy's warm-up includes its regime's](62_a-strategy-s-warm-up-includes-its-regime-s.md) | answered "already so"; stable bars built 2026-12-04 (`runs/TOPIC62_STABLE_BARS_BUILD_RUN.md`), on the working branch (`trading-bot/tests/test_stable_bars.py`; the card says "not merged") |
| 65 | [Which coins can trade: the live history against the longest warm-up](65_coin-eligibility-live-history.md) | answered by F4's decision (2026-12-08, topic 69) |
| 08 | [An idea proven and profitable: what next](08_proven-and-profitable-what-next.md) | closed 2026-11-26 (redundant: A1, A4, F1 to F3) |
| 15 | [The GitHub security warning](15_github-security-warning.md) | closed 2026-11-26 (`claude-agent-sdk` raised to 0.2.180) |
| 45 | [Why the research finds almost only long momentum](45_why-the-research-finds-only-long-momentum.md) | closed 2026-11-26 (its decisions built; the long lean carried by 1t, A2, B2) |
| 63 | [A book admitted or dropped by the sign of a tiny return](63_admitted-by-the-sign-of-a-tiny-return.md) | decided 2026-12-06 (rule 2 on evidence, t ≤ −2) |
| 64 | [Merging the index files record by record](64_merging-index-files-record-by-record.md) | built 2026-12-06 (night_merge rule 9) |
| 66 | [Sizing a coin's money](66_sizing-a-coin-s-money.md) | closed 2026-12-07 (`common/sizing.md`) |
| 69 | [Choosing the coins](69_choosing-the-coins.md) | decided 2026-12-08 (the 24 tested coins, accepted fall 40 %) |
| 70 | [Structuring leverage](70_structuring-leverage.md) | built and proven on `f10-leverage` 2026-12-07 (`common/leverage.md`); on the working branch (`trading-bot/live/portfolio.py`) and on the host (`live_preparation/06_live.md`); merge into master: the operator's go (the card), not checkable here |
| 77 | [A transform without its history gives a value, not a refusal](77_a-transform-without-its-history.md) | built 2026-12-20 (`c1220-mechanism`): no value, never 0; held and counted |
