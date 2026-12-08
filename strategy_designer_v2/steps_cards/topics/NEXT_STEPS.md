# Next steps: the one list (the operator, 2026-11-24: "the next step table list is our line")

The plan, grouped by business objective, and every topic card (`NN_*.md` in this folder; `README.md`: what a topic
is). One line per step: the business objective it serves, what to do, the evidence that asks for it, its status and
the next action. A step found by a run or an analysis is added with its source. Cleaned with the operator on 2026-11-26
(after night 8): lines merged into the objective they serve, finished lines moved to "Done", lines not needed deleted
(git keeps them). Amended 2026-11-27 after night 9's review (M1 to M7, `runs/NIGHT9_RUN.md`, topic 47).

Brought up to date 2026-12-06 (the operator: "next step table list should be brought up to date"): lines A28, C6, C7, E25 to E28, F4 to F6; the "now" line.
Cleaned twice on 2026-12-07 (the operator: "Cleaning up the table - go"; "F7 delete"; "Go for cleaning"). Second pass: 16 lines finished or overtaken removed (A1, A4, A12, A13, A22, A25, B23, B24, B26, C1, E11, E13, E16, E23, the night's two open rows), 18 research-direction lines moved to topic 68. First pass: finished lines removed (DONE, closed, stopped, withdrawn: 44 in sections A to E and the night's table; F0 to F3, F6, F8 done or overtaken by `live_preparation/`; F7 deleted by the operator); the "Done" section dropped; the order replaced by "Now, in order"; the topic lists brought up to date. Git keeps every removed line; each finished line's reasons stay in its run file or topic card.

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

## Now, in order (the designer, 2026-12-07; the operator decides)
| Order | Line | Why |
|---|---|---|
| 1 | F4: the coins the live bot trades: the operator's choice of the list (the replay done) | the traded portfolio first |
| 2 | Stage 6 before live (the operator, 2026-12-08): the hosting session builds cases 4 (retries) and 5 (hourly record), the alerts, the "stop and keep the positions" command; no liquidation guard, no replay; the trading key; then live with `v8_24coins` at 538 USD, the first hours watched | the live start |
| 3 | F5: the money given to the bot | after the coins |
| 4 | E29 / topic 68: the research's step back, before the loop is restarted (v8 is weak in 2025-26 in the final test and in the coin backtest) | the research feeds the next version |
| 5 | The coin-choice tool on the backtest's cost override (`run_protocol.py --cost-model-override`, merged into master `ba14d934645`, the operator, 2026-12-07): switched the next time the tool runs, its proof a rerun of one list (2.5 to 5 h) | today's results stand: the tool's own charge matched the engine's within 1.3 % |

## A, B, C. The portfolio, the search, trust
No open line (cleaned 2026-12-07, the operator: "Go for cleaning"). The finished ones are in git; the research-direction
questions (A5 to A7, A24, B2.2, B3, B8, B9, B21, B25, B27, C2 to C5, E14, E15, E24) are in
[topic 68](68_the-research-direction.md), weighed together in its step back (line E29).

## E. Machinery: nights run as planned, nothing lost, master up to date
| # | Business objective | What to do | Evidence | Status | Next action |
|---|---|---|---|---|---|
| E2 (3j) | A plan the engine refuses never reaches step 4 | Step 3 runs `trading-bot/tools/validate_config.py` on its plan | Night 8, C's 068-01: an invalid regime name, 0 of 24 windows run, 0.34 USD | **REVIEW** (night 8 report, part 5) | discuss, then build |
| E3 (3e) | Parallel sessions never share a brief number | A number range per session, given by `run_brief` | Night 6; night 8: 058 to 068 used by up to 6 briefs each | **REVIEW** (night 8 report, part 5) | discuss, then build |
| E10 (new) | A run's starting brief counts as its theory (generation 0) | A brief copied into a run from another run's discovery drops its `discovery:` line (or `select_next` ignores it for a run's starting briefs) | Night 9's setup: the starting briefs kept night 8's line and were ranked deep; fixed by hand in three copies, 01:20 to 02:00 Paris | **GO?** | the designer: build with a proof |
| E8 (9) | A clean repository | Delete the merged branches | The designer's delete is refused | **DECIDE** | the operator, on GitHub's branches page: `f9-forecast-scale-s1` to `s3`, `final-coins-data`; once merged and no longer needed: `f9-forecast-scale`, `f4-coin-ranking`, `f4-live-backtest`, `live-stop-cap-writer`, `f10-leverage` (refused from the sessions) |
| E9 (6, 7, 3i, T37) | Simpler and faster runs | One Python environment for every step; a faster step 5; a smaller register (the rebuild took 38 min); jobs past the 2-hour limit | — | **PARKED** | reopen when one blocks a run |
| E29 (new, 2026-12-07; [topic 68](68_the-research-direction.md)) | The research looks where the portfolio is weak, by rules and measures that fit the objective | Extended by the operator (2026-12-07): a step back on the last nights, the improvements made and their measured impact, which decisions are mechanical or agentic and on which measure, from the objective and v8's weak points (topic 68); first idea: target the coin-days where the portfolio is idle | loop20261206 stopped by its rule (E27); topic 66: few strategies hold at once (2 of 15) | **OPEN** | the designer: the step back and a proposal |
| E28 (new, 2026-12-06) | No known flaw in the bot's libraries | GitHub reports 1 critical Dependabot alert on master: read which library, propose the update with its proof | the push messages since 2026-12-05 | **to check** | the designer |

## F. Toward live
Since 2026-12-02 the plan toward live is `live_preparation/00_plan.md` (at the repository's root), one card per stage; the rows below are the open questions it raised.
| # | Business objective | Topic | Status | Next action |
|---|---|---|---|---|
| F4 (new, 2026-12-06; the operator's next topic; [topic 69](69_choosing-the-coins.md)) | The first live bot trades coins whose live data serves its strategies | The coin choice, stage 6 of `live_preparation/00_plan.md`; inputs: the final test, each coin's live history (FET: Kraken futures' hourly candles have a hole of 3,329 hours, 2024-07-12 23:00 to 2024-11-28 17:00, measured by the stage 4 session; the research's spot file has none: FET left out of the paper run, master `4f47eb71fa5`); the question in [topic 65](65_coin-eligibility-live-history.md) (on `live-prep-hosting`), costs (evidence: the paper run refused 3 times on FET) | **DECIDE** (2026-12-07): the coin-choice mechanism built and replayed (`live_preparation/coin_choice.md`, `runs/COIN_CHOICE_REPLAY_RUN.md`, merged into the working branch): after measured costs, top 12 / 20 / 25 Sharpe 1.20 / 1.75 / 1.89 at 100 USD; from 2022 top 25 1.50 against the final test's 1.54: the number of coins and the costs matter, the choice of coins little | decided 2026-12-08 (the operator, "A, keep 40%"): the 24 tested coins (topic 69), accepted fall 40 %; account about 538 USD. Next: the designer builds the live portfolio file, then stage 5 (the mock, designed in the designer's session) |
| F5 (new, 2026-12-06; the operator) | The money given to the bot is set by a definition, not a guess | The sizing: the mechanism exists (`live_preparation/03_size.md`: one number multiplies every position); to define: the account, the worst fall accepted, the size that follows (v8 at a 20 % worst fall: ×2.69 on today's records) | **to write** (after F4) | the designer with the operator |
| F9 (new, 2026-12-07; side question, parked) | A strategy's forecast scale is the standard one | 074-01 (a block target 2.5, then 10) and 092-01 (target 1) scale their forecast differently from the other 13 (target 10): why, and should they | **MERGED** into the working branch (2026-12-07; its engine option, rejected, left out); `--scale measured` off by default | switched on when the research restarts (after topic 68) |
| F10 (new, 2026-12-07; topic 70) | Leverage used by a structure, not by accident | Measured (topic 70): ×0.34 on average, ×2.18 at the worst hour, liquidation far (−45 % against every position at once at that hour); every fall in 10 years came back (deepest 28 %). Decided (the operator, 2026-12-07): email alerts at 20 % and 30 % of fall, the safety stop at 40 %, a cap at ×3. Built and proven on `f10-leverage` (topic 70): the cap (`max_leverage`), `fall.json`, the fall alerts (`healthcheck.sh`), `stop_fall` 0.4 and `max_leverage` 3 in `v8_20coins_sized` | **MERGED** into master (`0e342c53b82`, the operator) | the operator, on the host (RUNBOOK 1.9): the two checks at healthchecks.io, `HC_FALL_ALERTS`, a new run. Open: Kraken's default margin mode (cross) to confirm in its documentation. Margin mode: **cross**, read on the account (the hosting session, 2026-12-07). `portfolio_from_research.py` writes `stop_fall` and `max_leverage`: merged into master `2ab53c58ed2` (the operator) |
| F11 (new, 2026-12-07; topic 66) | A coin's live result follows its backtest | The coin rule's second step: a coin traded only if its normal position holds at least 3 Kraken units at the account (the drift then under about 12 %); with F4's first step | **REVISED** (2026-12-07): in the first live backtest, rounding cost nothing at portfolio level (+0.01 Sharpe) with 7 of 11 coins under 3 units; units become a reading computed from each list's own sizing, not a cut (topic 69) | the operator: the account, with F4's replay |

## Open topic cards, no step yet (PARKED)
| # | Topic | Where |
|---|---|---|
| T01 | [Step 3: the noise from writing a test freely](01_step3-noise-from-writing-a-test-freely.md) | step 3 |
| T03 | [Ideas tested on data step 7 did not see](03_ideas-tested-on-data-step-7-did-not-see.md) | orchestration (in part done) |
| T04 | [Record the regime detector's values in the backtest](04_backtest-record-regime-values.md) | engine |
| T05 | [Coins without data on the reachable venue](05_coins-without-data-on-the-venue.md) | data |
| T06 | [Brief management](06_brief-management.md) | briefs |
| T07 | [Two loops calling the components step at the same time](07_two-loops-on-the-components-step.md) | components |
| T13 | [Research viewer, round 2](13_research-viewer-round-2.md) | visualizer session |
| T29 | [A model call ran away again](29_a-model-call-ran-away-again.md) | step 7, `common/lib.py` |
| T30 | [Why hourly ideas rarely pay](30_why-hourly-ideas-rarely-pay.md) | the whole workflow ([30_review/STORYLINE.md](30_review/STORYLINE.md)) |
| T31 | [Choosing and judging an idea on different data (folds)](31_choosing-and-judging-on-different-data.md) | step 7, step 5, folds (A4 reads it) |
| T32 | [How select_next weighs a step 7 line](32_how-select-next-weighs-a-line.md) | select_next |
| T35 | [A horizon in price, not only in time](35_price-horizon.md) | common, steps 2, 3; engine |
| T36 | [Settings counted in bars, carried from daily to finer timeframes](36_fixed-bar-counts-across-timeframes.md) | step 3 guide; engine defaults |
| T39 | [The idea's size against the cost, coin by coin](39_size-against-cost-per-coin.md) | steps 5, 7 |
| T48 | the trade analysis (topic 48) | trades inside a strategy |
| T56 | [Choppy markets, why no strategy pays](56_choppy-markets-why-no-strategy-pays.md) | the search (line C3) |
| T67 | [Forecast range analysis, and progressive entry against allocation steps](67_do-weak-forecasts-pay.md) | measured 2026-12-07 (allocation steps: no gain); the designer's proposals (a read-out per version; follow-ups to topic 68) await the operator |
| T68 | [The research direction](68_the-research-direction.md) | line E29 |
| T71 | [Why the coin ranking was not used](71_why-the-coin-ranking-was-not-used.md) | parked 2026-12-08: remove, enhance or use the ranking, after the live start |
| T69 | [Choosing the coins](69_choosing-the-coins.md) | line F4 |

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
| 34 | [Why a real idea does not pay, and an idea that pays for its trip](34_an-idea-must-move-more-than-a-trip.md) | built into the steps (size in step 5, size against cost in step 7); the diagnosis kept as a tool in `34_review/` |
| 38 | [The backtest's cost of a trade against real Kraken futures](38_cost-of-a-trade-against-kraken-futures.md) | built 2026-11-20 (an estimate at a 10k USD order); refinement and maker parked |
| 40 | [Repository clean-up, night 3](40_repository-clean-up-night-3.md) | closed 2026-11-21 (all done) |
| 41 | [Is a paying book a new source of profit, or one we already have?](41_does-the-idea-add-beyond-its-filter.md) | built and proven (`ideas_similarities_check`); its reader and its call by run_idea to decide |
| 42 | [Two more measures for step 6: standard deviation and total profit](42_two-more-measures-for-step-6.md) | built 2026-11-22 (two informative measures) |
| 43 | [The findings register](43_the-findings-register.md) | closed 2026-11-21: switched off and deleted |
| 46 | [An idea's id grows past the file name limit](46_idea-ids-grow-past-the-file-name-limit.md) | built 2026-11-23 (option A) |
| 49 | [Ideas name the market profile they act in](49_ideas-name-their-market-profile.md) | built 2026-11-24 (option A) |
| 50 | [Follow-ups stay on their brief's theme](50_follow-ups-stay-on-the-theme.md) | built 2026-11-24 (option A) |
| 51 | [A position smaller than the rebalance band is never closed](51_small-positions-are-never-closed.md) | built on the working branch 2026-11-25 (option A, proven); merge into master: the operator's go |
| 08 | [An idea proven and profitable: what next](08_proven-and-profitable-what-next.md) | closed 2026-11-26 (redundant: A1, A4, F1 to F3) |
| 15 | [The GitHub security warning](15_github-security-warning.md) | closed 2026-11-26 (`claude-agent-sdk` raised to 0.2.180) |
| 45 | [Why the research finds almost only long momentum](45_why-the-research-finds-only-long-momentum.md) | closed 2026-11-26 (its decisions built; the long lean carried by 1t, A2, B2) |
| 63 | [A book admitted or dropped by the sign of a tiny return](63_admitted-by-the-sign-of-a-tiny-return.md) | decided 2026-12-06 (rule 2 on evidence, t ≤ −2) |
| 64 | [Merging the index files record by record](64_merging-index-files-record-by-record.md) | built 2026-12-06 (night_merge rule 9) |
| 66 | [Sizing a coin's money](66_sizing-a-coin-s-money.md) | closed 2026-12-07 (`common/sizing.md`) |
| 70 | [Structuring leverage](70_structuring-leverage.md) | built and merged 2026-12-07 (`common/leverage.md`); on the host: line F10 |
