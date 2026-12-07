# Run files: one line per file (`runs/`)

A run file holds a run's purpose and expected outcomes, written before it starts, then its reading and the step
back (`TEMPLATE.md`). The title is each file's own first line. Kinds: **night** (a night of research sessions, and
`NIGHT_RULES.md`, the standing rules), **run** (one run or test through the steps), **measure** (no model call: a
question answered from records or by the backtest), **build record** (what a build changed and its proof),
**handover** (the state passed to a new designer session). A new file adds its line here.

| Kind | File | Its title |
|---|---|---|
| measure | `A17_RUN.md` | A17 (2026-11-29): is a strategy a candidate by what it does on the common data? (written before the measure) |
| measure | `A2_PICTURE_RUN.md` | A2's picture (2026-11-29): what the portfolio becomes when real effects that fail Calmar alone are admitted |
| measure | `A2_TEST_RUN.md` | A2's test (2026-11-29): the portfolio with the real effects that fail Calmar alone, on the common records (written before the run) |
| measure | `B21_RUN.md` | B21 (2026-11-30): what do our tested ideas watch? (written before the census) |
| measure | `B20_RUN.md` | B20 (2026-11-29): is the market's state known in advance? (written before the measure) |
| measure | `B22_RUN.md` | B22 (2026-11-29): do our strategies earn in one state of the market and lose in the other? (written before the measure) |
| measure | `B15_RUN.md` | B15 (2026-11-28): can a run's test confirm an effect that is real? (written before the run) |
| measure | `B16_RUN.md` | B16 (2026-11-28): does an effect between coins exist in the falling years? (written before the measurement) |
| measure | `B17_RUN.md` | B17 (2026-11-28): on which coins does a strategy work, and could we have known? (written before the measurement) |
| measure | `B18_RUN.md` | B18 (2026-11-28): do the short strategies confirm and pay on the calmer coins? (written before the run) |
| measure | `B19_RUN.md` | B19 (2026-11-28): the mirror test: do the rising-market strategies work on prices turned upside down? (written before the run) |
| run | `BOOK_REFLECTS_IDEA_RUN.md` | Book reflects the idea, phase A (topic 47, item 1a; operator's go 2026-11-23) |
| build record | `BUILD_A12.md` | Build A12, parts 1 to 3 (2026-11-27): a run is given data that exists, and its box is held by the idea itself |
| build record | `BUILD_A4_COMMON.md` | Build A4, part 4: step 9, a candidate's common record (2026-11-26) |
| build record | `BUILD_A4_JOIN.md` | Build A4, step 1: the three parts and the six shards joined (2026-11-27) |
| build record | `BUILD_A4_PORTFOLIO.md` | Build A4, part 5: portfolio versions by rule, readiness, the final test (2026-11-26, night 9) |
| build record | `BUILD_A4_RESEARCH.md` | Build A4, part 3: a research run in the new data use (2026-11-26) |
| build record | `BUILD_A8_A10.md` | Build A8, A10, A11: a run judged by what it adds; one holding bar; the return at a 20 % fall (2026-11-27) |
| build record | `BUILD_A9.md` | Build A9: the forward record of a portfolio version (2026-11-27) |
| build record | `BUILD_B10.md` | Build B10: a discovery is asked for when it would be tested, and counted where it comes from (2026-11-27) |
| build record | `BUILD_B11_B12.md` | Build B11 and B12 (2026-11-27, branch `build-b11-b12`) |
| build record | `BUILD_B2_1.md` | Build B2.1: a run has a target box and keeps to it (2026-11-27, branch `build-b2-1`) |
| build record | `BUILD_B_JOIN.md` | The search rules joined: B10, B11, B12, B2.1, B13 (2026-11-27) |
| build record | `BUILD_IDEA_SIDES.md` | Build: the earlier ideas' sides (next steps B13 and A12; the operator's go, 2026-11-28) |
| build record | `PINNED_PYTHON_BUILD_RUN.md` | PINNED_PYTHON_BUILD (2026-12-02): does a step's result still depend on which Python started it? (E16: every helper checks the pinned environment first, starts again under `--python` or refuses; proof: a fixed run whose step 6 differs under pandas 3.0.5, identical files when started with `python3`) |
| run | `COMBINE_TEST_RUN.md` | Run brief: combining two strategies (2026-11-22, written before the test) |
| run | `COMBINE_V1_RUN.md` | combine v1 on the unseen coins (2026-11-25; written before the run) |
| run | `DATA_COINS_RUN.md` | Data coins: the daily Kraken files of 20 more coins (2026-11-26, branch `data-coins`) |
| run | `DEMO_RUN.md` | Run brief: demo_run (written after the run, 2026-11-16) |
| run | `D_LINE_1H_RUN.md` | Run brief: d_line_1h_run (2026-11-19, written before the run) |
| run | `D_LINE_1H_V2_RUN.md` | Run brief: d_line_1h_v2_run (2026-11-19, written before the run) |
| run | `ENGINE_E12.md` | Engine E12: an hourly book on gapped bars ran for more than a day (2026-11-27) |
| run | `FULL_DATA_RUN.md` | Run brief: the full-data run (2026-11-11) |
| handover | `HANDOVER_2026-11-28.md` | Handover to a fresh designer session (2026-11-28, the operator's go: "Go for all") |
| run | `HOLD2_AND_PILOT_RUN.md` | Run brief: the corrected holding rule and the `standardise` pilot, 2026-11-20 |
| run | `HOLDING_NIGHT_RUN.md` | Run brief: the holding period, night of 2026-11-20 (written before the runs) |
| run | `HOURLY_RUN.md` | Run brief: the hourly run (2026-11-10) |
| run | `I1_STEP2_AB_RUN.md` | Run brief: does "a move worth several round trips" change the ideas step 2 writes? (2026-11-20, before the run) |
| measure | `MEASURE_UNIVERSE_RUN.md` | Measure the universe: every coin Kraken trades against USD (2026-11-28, branch `measure-universe`) |
| run | `MORE_COINS_1H_RUN.md` | Run brief: volatile evening-fall on more coins (2026-11-20, written before the run) |
| night | `NIGHT10_RUN.md` | Night 10 (2026-11-28): four boxed runs in the new data use, fed first by the earlier untested ideas (written before the runs) |
| night | `NIGHT11_RUN.md` | Night 11 (2026-11-28 to 29): the short versions of the effects the mirror test confirms (PREPARED, not launched) |
| night | `NIGHT3_4H_DATA.md` | Night 3: the 4-hour Kraken files, built from the hourly ones (2026-11-21, before `night3_4h_run`) |
| night | `NIGHT3_RUN.md` | Night 3 (2026-11-21): five briefs side by side, one cloud session each (written before the runs) |
| night | `NIGHT4_RUN.md` | Night 4 (2026-11-22): five briefs aimed at the days momentum does not trade or loses, and one short-horizon brief (written before the runs) |
| night | `NIGHT5_PATHS.md` | Night 5: the path of each loop |
| night | `NIGHT6_RUN.md` | Night 6 (2026-11-23): four new daily briefs for portfolio candidates, under today's rules (written before the runs) |
| night | `NIGHT7_RUN.md` | Night 7 (2026-11-24): four briefs aimed at market profiles, under topics 49 and 50 (written before the runs) |
| night | `NIGHT8_RUN.md` | Night 8 (2026-11-25): one session per market regime, the side free (written before the runs) |
| night | `NIGHT9_RUN.md` | Night 9 (2026-11-26): data-first briefs aimed at the empty boxes (written before the runs) |
| run | `NIGHT_1H_RUN.md` | Night run on hourly bars (brief written 2026-11-18, before the run) |
| night | `NIGHT_RULES.md` | Night rules: how a research night runs (standing; each night's run file says only what is new) |
| night | `NIGHT_RUN.md` | Run brief: night_run (2026-11-17, written before the run) |
| run | `PAYING_RERUN_RUN.md` | Run brief: the paying books rerun on today's engine (2026-11-21, written before the run; topic 41, plan step 3) |
| run | `PILOT_A4_RUN.md` | Pilot A4 (2026-11-27): the whole new chain, watched, in two short runs (written before the runs) |
| run | `PILOT_CHAIN_RUN.md` | Pilot of the changed chain (2026-11-25): 1n, 1q and 1l together, before any night (written before the run) |
| run | `PORTFOLIO_UNSEEN_RUN.md` | Portfolio unseen run: does a fixed portfolio of real books hold on dates the research never used? (plan, 2026-11-23) |
| run | `RETEST_RUN.md` | Night 5 (2026-11-22): the new chain retested on briefs that had real non-momentum ideas (written before the runs) |
| run | `RETRO_DIAGNOSIS_RUN.md` | Run brief: the book's diagnosis on every past record (2026-11-20, written before the run) |
| run | `SECOND_NIGHT_RUN.md` | Run brief: the second night (2026-11-18, written before the run) |
| run | `SEEDED_A4_RUN.md` | Seeded run A4 (2026-11-27): the three pieces the pilot never reached, on real data, with no model call (written before the run) |
| run | `SHORT_1D_RUN.md` | Short side, daily bars (2026-11-22, written before the run) |
| run | `STEP3_SITUATION_RUN.md` | Step 3: the book trades the idea's situation (topic 47, N3; the operator's go 2026-11-23) |
| run | `STEP7_SIZE_AB_RUN.md` | Run brief: does step 7 propose larger ideas once it sees the idea's size? (2026-11-20, written before the B run) |
| run | `TOPIC51_IMPACT_RUN.md` | 1l's effect on our books (2026-11-25): steps 4 and 6 before and after topic 51's change (written before the run) |
| run | `UNBLOCKED_RUN.md` | Run brief: the unblocked ideas (2026-11-17, written before the run) |
| run | `UNSEEN_COINS_RUN.md` | Unseen coins run: does a book that is real and pays on its coins still hold on coins it was never tested on? (plan, 2026-11-25) |
| run | `UNSEEN_RUN.md` | Unseen run: do the paying ideas still pay on dates the research never saw? (plan, 2026-11-18) |
| run | `VALIDATION_RUN.md` | Run brief: validation_run (written after the run, 2026-11-16) |
| run | `VOLUME_RUN.md` | Run brief: volume_run (2026-11-17, written before the run) |
| measure | `WEAK_YEARS_RUN.md` | The weak years' diagnosis (2026-11-29): where, inside 2022, 2025 and 2026, does the portfolio earn nothing? (written before the measure) |
| measure | `REGIME_PICTURE_RUN.md` | The regime's picture (2026-11-29): which rule gives a regime that lasts? (written before the measure) |
| measure | `REGIME_RETEST_RUN.md` | The regime retest (night of 2026-11-29 to 30): the 466 daily ideas that named a regime, unchanged, rerun under the new rule; no model call |
| measure | `REGIME_REPLAY_RUN.md` | The regime replay (night of 2026-11-30 to 12-01): the 466 past ideas on the merged workflow (new regime, step 6 on the days of the regime), their records kept; no model call |
| run | `REPLAY_FOLLOWUP_RUN.md` | REPLAY_FOLLOWUP (2026-12-01): do the replay's paying books, judged real and run on the common data, raise the portfolio on calendar days? (74 pay, 25 real, 11 hold on 25 coins, 5 enter; not better at equal risk; step 6's pandas fault found and fixed) |
| measure | `PORTFOLIO_RULES_QUICK_RUN.md` | Quick calculation (2026-12-01): the portfolio on one generation of strategies (the 97 naming no market + the replay's 25), rule 3 dropped, rule 4 on the shared box's days at bars 0.5 to 0.8; the 25 alone; nothing published |
| run | `OLD_STATE_MARK_RUN.md` | OLD_STATE_MARK (2026-12-02): the 479 plans made under the old state carry `regime-method: old-state` in their header; nothing moved; tests and v7 unchanged |
| measure | `BOX_RULES_TIME_TEST_RUN.md` | Box rules across time (2026-12-02): option A (earns in every box) read on 2016-2021 still helps on 2022+ (+40.4 % against +28.9 % at a 20 % fall, 10 of 14 windows); option B (trade only in earning boxes) fails (3 of 14) |
| build | `COMBINE_RULES_ADMISSION_WEIGHTS_RUN.md` | COMBINE_RULES_ADMISSION_WEIGHTS (2026-12-02): rule 2 on the common record's step 5 and per box, rule 5 with a risk factor read on the past; v8 measured in memory, not published (written before the proofs) |
| build | `COMBINE_RULES_BUILD_RUN.md` | COMBINE_RULES_BUILD (2026-12-01): the portfolio's rule 3 dropped, rule 4 on the days of the shared boxes at a provisional 0.6, and its proofs (written before the proofs) |
| build | `REGISTER_ONE_GENERATION_RUN.md` | REGISTER_ONE_GENERATION (2026-12-01): the register reads one generation of strategies, by rule (written before the rebuild) |
| build | `REGIME_CONTRACT_RUN.md` | REGIME_CONTRACT (2026-11-30): the regime declared once, computed once in the record, read everywhere (written before the proofs) |
| build | `A18_BUILD_RUN.md` | A18_BUILD (2026-11-30): step 6 judges a strategy on the days of its regime, and its proofs (written before the proofs) |
| build | `B23_BUILD_RUN.md` | B23 built (2026-11-29): the regime in the workflow, and its proofs (written before the proofs) |
| run | `B23_PROOF_RUN.md` | b23_proof_run (2026-11-29): one idea that names a regime, through run_idea end to end (written before the run) |
| build record | `DIRECTION_BY_MONEY_BUILD_RUN.md` | The direction by the money (2026-12-02): build and proof |
| build record | `DIRECTION_EVERY_WINDOW_BUILD_RUN.md` | The direction read on every window (2026-12-03): build and proof |
| build record | `REGIME_OR_STRATEGY_TOOL_BUILD_RUN.md` | Regime or strategy, the tool (2026-12-02): a label's later verdict, the split of any result, a function called on demand (`orchestration/regime_or_strategy/`); build and proof |
| measure | `FINAL_TEST_PREP_RUN.md` | Final test prep (2026-12-02): the final coins' missing hourly files, and a dry check of v8's final test (dates only) |
| build record | `RESEARCH_LOOP_BUILD_RUN.md` | The research loop (2026-12-02): build and proof (`orchestration/research_loop/`; topic 60, E23) |
| build record | `FINAL_TEST_REPORT_BUILD_RUN.md` | The final test's report (2026-12-02): one plan rule with step 9, a report, the operator decides; build and proof |
| build record | `REGISTER_RETURNS_IN_GIT_RUN.md` | The register's returns in git (2026-12-02/03): every book's returns committed (operator's option A); the 24 hourly books rerun at their records' commits; the rebuild proven in a fresh clone (research loop, precondition 2) |
| measure | `SHORT_IDEAS_PICTURE_RUN.md` | Short ideas, a picture (2026-12-03): do ideas that trade short pay less often here, and where did the night's short ideas lose? (written before the measure) |
| build record | `NIGHT_MERGE_FIXES_RUN.md` | Night merge fixes (2026-12-03): r03's two component extensions proven (defaults unchanged), the classing's one row per class, r04/r01/r02 merged (r02 and r03's same `side` setting combined, proven), the loop's two defects fixed (journal committed by the helper; sessions keep themselves alive) |
| build record | `NIGHT_MERGE_R01_LOWERWICK_RUN.md` | Night merge r01 LowerWick (2026-12-04): r01 and r02 both extended LowerWickComponent; combined, proven, r01 merged |
| build record | `MERGE_MECHANICS_BUILD_RUN.md` | Merge mechanics (2026-12-04): rule A built in night_merge (rule 8); approved branches merged by the conductor |
| measure | `NIGHT_ADMISSION_GAIN_RUN.md` | Admission gain (night of 2026-12-03): would a test "does the portfolio get better with it?" help? No: chosen on 2016-2021 (leave-one-out or greedy), the set does worse on 2022+ than the rule-admitted one in v8 and v10 (3 to 6 of 14 windows); 103-02, refused by such a test, helped on 2022+ (9 of 14) |
| measure | `NIGHT_FIX_ROUNDING_REGIME_SOURCE_RUN.md` | Night fix (2026-12-04): (1) a rule reads the unrounded number, rounding only in a file (5 places in combine: rule 2 in update and combine.py, step 11's ready, step 12's bar; 0 flips on v8/v11); (2) the need reads the coin's daily regime, whatever books (19 book sets: 2 need tables before, 1 after; v8/v10/v11 unchanged; the loop's target unchanged); v8, v10, v11 rebuilt: 24 of 24 files identical; X1 named (4.4 points of hourly/4h supply in another box); recommendation: adopt both |
| measure | `NIGHT_LONG_SHORT_MIX_RUN.md` | Night: v8's long/short mix (2026-12-04): v8's mix is about the best (short sleeve x 1 to 1.25; the first half chooses x 1, still first on the second); more shorts is insurance (13 of 14 falling windows better, a net loss at equal risk). The direction offers no short box by construction: a short box's need is minus the long box's |
| measure | `NIGHT_LOOP_AIM_RUN.md` | The loop's aim (night of 2026-12-03): why did 103-02 make v10 no better, and does a box's money left predict a strategy that helps? (written before the measure) |
| measure | `NIGHT_READINGS_A25_B28_RUN.md` | Night readings A25 (a), A25 (c), B28 (2026-12-04): the unknown-regime coin-days (half warm-up, half agitation unsettled), "no position at the close" (the daily books' entry costs, not closing days), how the regime's names are read (the forward picture is the same in every regime; draft wording, a proposal) |
| measure | `NIGHT_TEST_ADMISSION_SHARPE_DIRECTION_RUN.md` | Two amendments tested out of sample (night of 2026-12-03): admission by the Sharpe condition (worse on windows 19-32: 5 and 3 of 14) and the direction read on the recent half (predicts no better); options with defaults proven, not adopted |
| measure | `NIGHT_TEST_ENTRY_DAY_BOX_RUN.md` | Night test (2026-12-04): an entry day in the box of the position it opens (c), and "no box" split in two (a); default proven unchanged (16 of 16 files); (c) flips 5 candidates at rule 2 (2 of v8 out, its working short among them), portfolio worse and not carried across time (5 of 14), target unchanged; (a) half warm-up, half unsettled; item 8 by the contract; recommendation: (a), not (c) |
| measure | `RULE5_BOX_OF_THE_DAY_RUN.md` | Rule 5 "box of the day" (2026-12-03): each day, a strategy's weight read in the box it trades that day; v8's 15 strategies: Sharpe 2.22 against 2.16, +77.4 % against +80.1 % at a 20 % fall, 17 of 32 windows (all 14 falling ones); 2022 on the same; outcome R2; rejected by the operator, rule 5 kept |
| build record | `NIGHT_20261204_INTEGRATION_RUN.md` | The night of 2026-12-04 integrated (the operator: "go for 2"): fix 1 (a rule reads the unrounded number), fix 2 (the need reads the coin's daily regime), (a) "no box" split into warm-up and unsettled as the standard; (c), the admission tests, the recent direction and rule 5 box of the day recorded as rejected; v8 and v13 rebuilt, the differences named |
| measure | `TOPIC62_WARMUP_REGIME_RUN.md` | Topic 62 (2026-12-04): a regime strategy's warm-up already includes its regime's (in its own `regime_detector`, so in the bot's required bars; step 4 leaves a coin out of a window it cannot warm): 0 not-ready coin-days in the regime books' records (v8, v13, the register: 1.75 million coin-days); no measure changes; found: the warm-up is twice the regime's need (950 days, not 475), 89 of 391 coin-windows lost; closed as "already so", the doubling proposed as a question |
| measure | `TOPIC62_STEP1_FIRST_READY_BAR_RUN.md` | Topic 62 step 1 (2026-12-04, read only): is the wrapper's 2 x required_bars needed? Every plan is ready at exactly required_bars (6 plans x 4 coins; 475 for a regime, not 950: Parked B removed the doubling's reason); with required_bars loaded, 2 of 3 books naming no regime give other forecasts (standardise ready at min_periods, stable at its full window); with "stable bars" (periods + window - 1) loaded: identical on every bar. Proposed, not built: load stable bars instead of twice (regime books 950 -> 475 days) |
| build record | `TOPIC62_STABLE_BARS_BUILD_RUN.md` | Topic 62 build (2026-12-04, operator's go, shared code, on branch `topic62-stable-bars`, not merged): the backtest loads `stable_bars` bars before each window (max(required bars; each component's periods - 1 + the history values it needs before its value is final: a standardise op its window + 1)), in bars past a hole, not 2 x required_bars in days; step 4 asks the same. Proof on 3 plans x 25 coins: shared coin-windows byte-identical (457, 302, 332), +8, +89, +73 coin-windows, 0 stopped; found and fixed: the readiness guard bar, the load in days, the reach-back across a hole; found, not fixed: RSIPullbackComponent reads its whole buffer. Rerun (operator's go): v14's 17 books' common records 6,264 -> 6,641 coin-windows, 16 verdicts unchanged, 047-01.b1 confirmed/paying -> inconclusive/not on its 89 added windows; v14 (= v15) measured again Sharpe 2.173 -> 2.122 (holding 1.064), still ready; the rules would swap 2 books (Sharpe 2.125); v8's analysis rewritten (2.161 -> 2.126). Left: the other 294 common records |
| build record | `LOOP_ALTERNATING_VARIETY_BUILD_RUN.md` | Loop alternating variety (2026-12-04): the kinds the portfolio lacks and a variety run defined; the research loop alternates variety and normal runs (`--variety alternate`, default off); the observation per variant in `status` (topic 61) |
| build record | `LOOP_RUN_KEEPALIVE_STALL_BUILD_RUN.md` | A loop run's session keeps its machine awake, and a run that stalls stops (2026-12-04): loop and push as tracked tasks, never detached; 3 restarts in a row with no new finished idea stop the run (`done --stalled`), merged and reported by the conductor |
| build record | `TOPIC62_STABLE_BARS_BUILD_RUN.md` | Topic 62 build (2026-12-04, operator's go, shared code, on branch `topic62-stable-bars`, not merged): the backtest loads `stable_bars` bars before each window (max(required bars; each component's periods - 1 + the history values it needs before its value is final: a standardise op its window + 1)), in bars past a hole, not 2 x required_bars in days; step 4 asks the same. Proof on 3 plans x 25 coins: shared coin-windows byte-identical (457, 302, 332), +8, +89, +73 coin-windows, 0 stopped; found and fixed: the readiness guard bar, the load in days, the reach-back across a hole; found, not fixed: RSIPullbackComponent reads its whole buffer. Plan: rerun the 311 common records (+8,773 coin-windows), v14's 17 books first, then register and portfolio |
| build record | `FIX_RSIPULLBACK_HISTORY_RUN.md` | Fix RSIPullback history (2026-12-04, operator's go "fix or delete", shared code, branch `fix-rsipullback-history`, not merged): fixed (3 portfolio candidates and 5 register books use it): Wilder's RSI over the last 10 x period + 1 closes, required and stable at that window. Its forecasts with 2 load sizes: 0 differing bars on 6 books (base 3 % to 78 %). 6 books rerun base vs fix: the 3 daily candidates keep confirmed and profitable (t within 0.05); the 1h books trade 70-79 % less, 010-03.e1 1h becomes profitable (Sharpe -0.53 -> 1.21) |
| measure | `T67_FORECAST_RANGES_RUN.md` | T67 (2026-12-07): forecast range analysis, and progressive entry against allocation steps (topic 67): the return per unit rises faster than the forecast (v8 pooled +3, +11, +24, +54 bps per unit-day in 0-5 to 15+; hit rate flat at 50 %); stable pooled (11 of 11 years), noise per strategy (own shape between halves −0.09, −0.61); steps at equal risk: dead zone and 0/half/full equal progressive (±0.03), on/off loses (1.88 against 2.01, 9 of 11 years), none cuts the orders (about 150 per coin a year at 500 USD). Recommended: keep progressive; the range table as a read-out of each portfolio version, never a per-strategy decision |
