# Audit of `live_preparation/`: what is not true today (2026-12-21)

Read-only, branch `f1221-clean-up` at `0463b190fbd` (its parent `15e3bdc3355` = master per NEXT_STEPS:31). Checked against
`deploy/trading_bot/`, `trading-bot/live/`, `trading-bot/main.py`, `trading-bot/portfolios/`, the run records and the
code. Line numbers are the card's own. "Dated" = the sentence was true on its date and is written as present or as a
to-do; it is listed because the clean-up's aim is "only what is true today". Nothing was run but `git`, `grep`, `ls`
and small `python3 -c` readers of JSON files.

## 0. The question first: has a real order been sent?

**By every record written after 2026-12-09: yes, since 2026-12-09 17:00 UTC.** Today `06_live.md` and NEXT_STEPS
agree; the disagreement the brief mentions is from the 2026-12-18 clean-up branch (its NEXT_STEPS:40 and T71 said
"not settled: 06_live.md says no real order sent"); master's live-session commits (`8d5d4e411ef`, 2026-12-18) were
merged into the working branch on 2026-12-21 (`15e3bdc3355`), and the two now agree.

| Says real orders were sent | Says no real order / nothing trades |
|---|---|
| `06_live.md`:5, 25, 28, 206-211 (run log: ALGOUSD +3 filled at 0.09676 with a Kraken order id; 11 orders at 2026-12-10 00:00) | `03_live_mode.md`:7 "No real order has been sent" |
| `topics/NEXT_STEPS.md`:38 "live since 2026-12-09 17:00 UTC on `v8_24coins`, 538.60 USD" | `00_plan.md`:3 "Nothing here trades" |
| `README.md`:42, `00_plan.md`:28, `03_bot_parameters.md`:29 | `CLAUDE.md`:5 on disk "Nothing here trades live." (and `strategy-research/CLAUDE.md`:19) |
| commit messages `8d5d4e411ef`, `15e3bdc3355` | the CLAUDE.md text loaded into this session (not the file on disk): "runs the portfolio in paper mode on its host (`deploy/trading_bot/`, whose service never sends a real order)" |
| `deploy/trading_bot/trading-bot.service`:6-8, 27: the unit passes `$ORDERS`; `run.env` with `MODE=live` + `ORDERS=--orders on` sends (RUNBOOK "The switch to live") | `runs/NIGHT_20261218_*` (dated records of the earlier disagreement) |

Limit of the evidence: no file of the host's runs is in git (no `live_runs/live_v8_24coins/`, no `fills.csv`, no
`summary.md`; `git ls-files` finds none, though `02_records.md`:46 says `summary.md` is committed). The only evidence
is the cards' text and the code's capability. The service file proves the claim "the service never sends a real
order" false as a statement about the code.

---

## README.md (index)

### Status column against each card's own status line
| README line | README says | Card's status line says | What is true today | Evidence |
|---|---|---|---|---|
| 17 | header "Status (2026-12-04)" | | rows are dated up to 2026-12-09; the date is wrong for the column | README:40-42 |
| 19 | `00_plan.md` "agreed 2026-12-02" | `00_plan.md`:3 "Nothing here trades" | stage 6 trades real money | section 0 |
| 34 | `03_bot_parameters.md` "built 2026-12-04" | `03_bot_parameters.md`:3-5 "agreed, specified one at a time ... Branch `live-prep-bot-parameters`. Nothing in `trading-bot/` changes before the operator's go" | built and merged 2026-12-04 (the card's own decision row 80) | card:80 |
| 35 | `03_size.md` "built 2026-12-04" | `03_size.md`:4-5 "On the working branch; merging into master stays the operator's go" | merged (stages 2 and 3 merged 2026-12-04; `size` read on master) | `03_bot_parameters.md`:80; `live/portfolio.py` `scale(..., size)` |
| 36 | `03_coin_scaling.md` "built 2026-12-07 ...; **not merged**" | `03_coin_scaling.md`:7 "on the working branch `coin-scaling`; merging into master stays the operator's go" | merged: `Portfolio.multiplier` is on master; the live file `v8_24coins` has coin scaling on | `git merge-base --is-ancestor 01a4dcfe720 15e3bdc3355`; `live/portfolio.py`:86 |
| 37 | `03_operations.md` "agreed, built 2026-12-04 (except `live` and hosting)" | same (`03_operations.md`:4-6) | `live` built 2026-12-04, hosting 2026-12-06; case 12 built; case 3's restart and alert built | `portfolio_paper.py`:83, 290, 372; `trading-bot.service` `Restart=on-failure`; `healthcheck.sh` |
| 38 | `03_safety_stop.md` "built 2026-12-04" | `03_safety_stop.md`:5-7 "On the working branch; merging into master stays the operator's go" | merged 2026-12-04 | `03_bot_parameters.md`:80 |
| 39 | `03_live_mode.md` "built 2026-12-04, tested on a fake Kraken" | `03_live_mode.md`:7 "**No real order has been sent**" | sending real orders since 2026-12-09 | section 0 |
| 41 | `05_mock_paper_trading.md` "**open**" | `05_mock_paper_trading.md`:6 "**done 2026-12-08**" | done (rehearsal counts as stage 5); `00_plan.md`:27 says done too | card:6, 147 |
| 20 | `01_funding_check.md` "done; the operator's reading to come" | same | consistent; no reading recorded anywhere (card's Decisions: "(none yet)") | card:128 |
| 40, 42 | `04_hosting.md`, `06_live.md` | same | consistent | |

### Entries missing or pointing to nothing
| README line | Entry | What is true today | Evidence |
|---|---|---|---|
| 16-42 | (card list) | **`coin_choice.md` not listed** (built 2026-12-07; an unnumbered card) | `ls live_preparation` |
| 44-49 | (folder list) | **not listed: `04_hosting/`** (3 scripts), **`06_live/`** (7 scripts, 3 results), **`coin_choice/`** (helper, tests, git-ignored `records/`), **`leverage_cap_proof/`** (topic 70's proof, cited by `04_hosting.md`:190), **`sizing_factors_proof/`** (the live tool's sizing proof: cited by no card at all) | `ls`; `git grep sizing_factors_proof` finds only its own script |
| 4 | "one feature card per mechanism (`NN_<feature>.md`)" | `coin_choice.md` has no number | `ls` |
| 9 | `steps_cards/HOW_WE_DESIGN_A_CARD.md` | resolves only from `strategy_designer_v2/` | path |
| 5-6 | "`trading-bot/live/card.md` maps each file to the card here" | its map has no row for `proof/daily.py`, `tools/run_report.py`; its status (2026-12-04) says coin scaling "not merged" | `trading-bot/live/card.md`:53-66, 101 |
| all paths listed | | every listed card and folder exists | `ls` |

### The earlier audit (2026-12-17, Part 4), re-checked
| Its row | Today |
|---|---|
| README:17 status column stale: `03_coin_scaling.md` "not merged", `05_mock_paper_trading.md` "open" | **still true** (README:36, 41; card `03_coin_scaling.md`:7 still says not merged) |
| README:16-49: `coin_choice.md` and folders `04_hosting/`, `coin_choice/`, `leverage_cap_proof/`, `sizing_factors_proof/` not listed | **still true**, and **`06_live/` is now missing too** (it came with the live session's merge) |
| `00_plan.md`:3 "Nothing here trades" (contradicted by NEXT_STEPS, agreed with `06_live.md` "no order") | **still there**; now contradicted by **both** `06_live.md` and NEXT_STEPS:38, which today agree that it trades |

---

## 00_plan.md
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 3 | "Nothing here trades" | stage 6 trades real money since 2026-12-09 | section 0; the card's own row 28 |
| 43 | "the rule for replacing a traded version is to be written before stage 6" | stage 6 is running; no such rule written (`06_live.md` L8 covers changing coins or size, and says a new strategy only "after its final test"); A40 (v27's final test, "decides whether v27 replaces v8 live") is running without it. An **Open** line | `06_live.md`:198; NEXT_STEPS:30 |
| 26 | stage 4: "paper trading for 2 to 3 days" | decided as the tests then 24 h (one day), D11 | `04_hosting.md`:415 |

## 01_funding_check.md
No sentence found false. See "found" for the Kraken funding files now in `trading-bot/local_data/`.

## 02_bot_portfolio.md
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 5 | "Branch `live-prep-bot-portfolio`." | merged into master 2026-12-04 | `03_bot_parameters.md`:80 |
| 41 | "**Today:** the bot trades **1 coin with 1 strategy**" | the bot runs a portfolio (24 coins × 15 strategies live) | `live/portfolio_paper.py`; `06_live.md`:25 |
| 105-106, 146-154 | "the live branch keeps exactly this"; A.5's reuse table: `live/runner.py` `build_book`, "orders are off on the live branch", "the live branch's run folder (`candles.csv`, `local_book.csv`)" | `live/runner.py` removed 2026-12-04; `build_book` is in `live/instance.py`:49; orders are sent in `live` | `ls trading-bot/live`; `03_bot_parameters.md`:47 |
| 175 | B.9 "**in progress** ... `live` to discuss" | `live` built 2026-12-04 and trading; `03_bot_parameters.md`:44-46 claims this exact stale status was fixed: it was not | `03_live_mode.md` |
| 210 | B.7 "`paper`'s simulated account saved every hour" | dropped the same day: `paper` reads the real account | `02_modes.md`:22; `02_stop_restart.md`:50 |
| 209 | B.7 "A stop closes every position" | except `stop_keep` (2026-12-08) | `deploy/trading_bot/stop_keep.sh`; `portfolio_paper.py`:322-331 |
| 227 | parked: "Account-level risk limits (a stop on a fall, a cap on exposure)" | both built: safety stop (2026-12-04), cap `max_leverage` (2026-12-07) | `live/safety.py`; `live/portfolio.py`:232 |
| 229 | parked: "Order refused, partly filled, exchange down" | refused or partly filled: counted in `summary.md`, retried at a stop (3 × 30 s), *broken* alert | `portfolio_paper.py`:46, 83, 290, 336 |
| 238 | "Replacing a traded portfolio ...: rule to write before stage 6" | not written; stage 6 running (as `00_plan.md`:43) | |
| 289 | E.3 "The live branch `live-kraken-futures` (2026-11-18, not merged)" | merged 2026-12-03 (`02_build.md` step 1), then its one-strategy path removed | `02_build.md`:7; `03_bot_parameters.md`:50 |
| 284-287 | E.2 "This branch's live path (`main.py run_bot`)" | `run_bot` no longer exists | `main.py`:22-28 |

## 02_slice.md
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 4, 20-24 | "the research's own portfolio arithmetic ... rules 5 and 6"; "The weight: how the research sets it (rule 5)": 1 ÷ the fullest box | that is the rule set "brief_order" (v8 to v24, and the live v8). **Since 2026-12-20 the set in force is "distinct_bets": rule 5 = equal risk contribution** | `orchestration/combine/card.md`:29, 56-64; `combine.py` `erc_weights` |
| 81-82 | "the `live-kraken-futures` branch keeps exactly this for its one strategy" | that branch's path is removed | as above |
| 89-93 | Open: a weight per box, "sent to the research designer; not ruled" | the research replaced rule 5 for new versions (ERC, 2026-12-20); the Open line does not say so | combine card:64 |

## 02_portfolio_config.md
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 9-12 | "Today: The live branch ... `python main.py run_live`" | `run_live` removed 2026-12-04 | `main.py`:22-28 |
| 42-48 | "The fields": `coins`, `strategies[].config/.bar/.weight` | the file also takes `size`, `stop_fall`, `max_leverage`, `coin_scaling`, `sizing_source` (all in `v8_24coins`) | `live/portfolio.py`:73-118 |
| 73-80 | "Refused at start" list | also refused: a bad `size`, `stop_fall`, `coin_scaling` block, `max_leverage` | `live/portfolio.py`:115-118 |
| 74-77 | the other coins "since 2026-12-18 on branch `night20261218-market-raw`, awaiting the operator's go" | merged 2026-12-20 (`da444b6fb8a`), on master | `live/portfolio.py`:156-158; `git merge-base` (`a32f3d6902c` in `15e3bdc3355`) |

## 02_market_data.md
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 13-18 | "Today ... **The live branch** (one strategy, one coin) asks Kraken Futures every 60 s" | that path is removed; the portfolio bot fetches 3 s after each hour, one retry 5 s later | `portfolio_paper.py`:48-49 |
| 39 | "(2026-12-18, branch `night20261218-market-raw`; awaiting the operator's go)" | merged 2026-12-20, on master (the host still runs `4342b228232`, which predates it) | as above; `06_live.md`:26 |

## 02_warm_up.md
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 42-44 | "Example (v8 on its 25 coins, today): ... TAO ... waits until about mid-February 2027" | dated 2026-12-03; the live file has 24 coins without TAO | `portfolios/v8_24coins/portfolio.json` |
| 49 | "the run stops (`core/backtester.py:367`)" | line 367 is now funding-accrual code; the reference points to nothing | `sed -n 360,372p core/backtester.py` |
| 51 | "The live branch (one instance)" row | removed path | |

## 02_target_per_coin.md
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 43-44 | "`live/kraken.py`, `account_snapshot`" | no such function: it is `kraken.account` | `live/kraken.py`:88 |
| 42 | "At 00:00 UTC, once a day ... the account's **total** is read" | in `paper` and `live` the total is read every hour (the safety stop and the cap need it); only the scales are set at 00:00 | `portfolio_paper.py`:197, 223; `02_paper_mode.md`:31 |

## 02_execution.md
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 12-13 | "Today: The live branch sends no order ...; This branch's Binance order code ... goes with the merge" | `live` sends orders; the Binance code was removed 2026-12-03 | `kraken.send_market_order`; `02_build.md`:11-13 |
| 43 | "`live/kraken.py`, `account_snapshot`" | `kraken.account` | `live/kraken.py`:88 |
| 49 | parked: "An order refused, partly filled" | counted and alerted in `live` (see `02_bot_portfolio.md`:229) | |
| 29-35 | the hourly mechanism: target − position → order | between target and order the cap scales every target when leverage exceeds `max_leverage` (not mentioned) | `portfolio_paper.py`:241; `portfolio.py`:232 |

## 02_clock.md
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 20 | step 3 "**at 00:00 only:** read the account's total" | `paper`/`live` read the total (and positions) every hour; the safety stop checks it every hour | `portfolio_paper.py`:197; `03_safety_stop.md`:21 |
| 16-22 | the cycle's five steps | missing today's steps: the cap (hourly), the safety stop's check, `alerts.json`, records written after the orders | `portfolio_paper.py`:203, 241, 255-280 |
| 41 | parked: "A cycle longer than an hour (to measure ...)" | measured on the host: decisions 16 to 28 s after the hour | `04_hosting.md`:386; `06_live.md`:29 |

## 02_stop_restart.md
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 14-15 | "Today: ... The live branch: a stop closes its record's position" | removed path | |
| 26-27 | "**At a stop:** every coin's position is closed" | except after `stop_keep` (decision row 49 records it, the rule is not updated) | `stop_keep.sh`; `portfolio_paper.py`:322-331 |
| 43 | Options not taken (parked): "A stop that keeps positions open on purpose" | built 2026-12-08 (`stop_keep`, without the replay) | card's own row 49 |
| 26-27 | (in `live`) | a stop also re-reads the account and resends at most 3 times, 30 s apart | `portfolio_paper.py`:46, 336 |

## 02_records.md
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 9-14 | "Today: ... The live branch writes `live_runs/<NAME>/`: `live_config.json`, ... `local_book.csv`" | removed path | |
| 18-34 | the run folder's tree | missing files written today: `fills.csv`, `cap.csv`, `alerts.json`, `alerts_proof.json`, `fall.json`, `keep_positions`, `proof.json`, `report.md` | `grep '_write("'` in `portfolio_paper.py`; `safety.py`; `proof/daily.py` |
| 21 | "`run.log` local the log, appended by every start" | no `run.log` is written; the log is `trading-bot/logs/portfolio_<mode>.log` | `main.py`:57; `04_hosting.md`:306 |
| 31-32 | `coins.csv` "... the order sent, its fill (quantity, price, fee), the rounding gap left" | paper/live `coins.csv` = hour, decided_utc, coin, target, position, order, mark, sent; fills are in `fills.csv` | `portfolio_paper.py`:248, 291 |
| 46-47 | "**Committed:** only the portfolio's copies and `summary.md`" | no host run (connectivity, paper, live) is committed; only the five stage 2 test runs | `git ls-files trading-bot/live_runs` |

## 02_modes.md
No sentence found false.

## 02_backtest_mode.md
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 45 | P2 "every coin's position within one step of its target" | the proof passes at **half** a step (`<= 0.5`); its docstring also says "one step" | `live/proof/portfolio_proof.py`:12, 408 |

## 02_mock_mode.md
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 45 | P2 "every coin within one step, every hour" | the proof's pass is half a step (as `05_mock_paper_trading.md`:73 says) | `portfolio_proof.py`:408 |
| 4-5 | "Stage 5 ... uses it on the last month" | stage 5 played 98 days (2026-09-01 to 2026-12-07) | `05_mock_paper_trading.md`:121 |

## 02_paper_mode.md
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 43-44 | "There is none in this session: `paper` is tested here on a simulated clock ...; its first real run is stage 4's" | stage 4's real paper run happened 2026-12-06 to 2026-12-08; the host then ran paper until the live switch | `04_hosting.md`:314-344; `06_live.md`:35 |
| 38 | "At a stop (Ctrl+C): ... the closing orders computed and recorded, not sent" | true for `paper`; a stop is also `SIGTERM`, and `stop_keep` records no closing order at all | `safety.py` `stop_on_sigterm`; `portfolio_paper.py`:322 |

## 02_build.md (a build record; pointers that now lead nowhere)
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 9 | "`live_runs/` (its three paper runs' settings and summaries)" | those three run folders were removed 2026-12-04 | `git ls-files trading-bot/live_runs` (5 test runs only); `03_bot_parameters.md`:50 |
| 9, 14, 34 | `trading-bot/live/` "(runner, kraken, proof)"; `live/runner.py`; "`runner.build_book`" | `runner.py` removed; `build_book` in `instance.py` | `ls trading-bot/live` |
| 12 | `main.py` "(`run_live`, `live_check`)" | `run_live` removed; `live_check` kept | `main.py`:22-28 |

## 02_report.md
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 3 | "**nothing merged into master**" | stages 2 and 3 merged 2026-12-04 | `03_bot_parameters.md`:80 |
| 79-85 | "Open, for the next session": `live` mode, the merge, a real `paper` run | all three done (2026-12-04, 2026-12-04, 2026-12-06) | `03_live_mode.md`; `04_hosting.md` |

## 03_bot_parameters.md
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 3-5 | "Status: mechanisms agreed ..., specified one at a time ... Branch `live-prep-bot-parameters`. Nothing in `trading-bot/` changes before the operator's go" | built and merged 2026-12-04 (its own row 80) | card:80 |
| 21 | "Stop by hand: a stop closes every position" | plus `stop_keep` (2026-12-08) | `stop_keep.sh` |
| 23-29 | "What is missing: three mechanisms" (size, stop, cap, live) | coin scaling (`03_coin_scaling.md`, built 2026-12-07) is not in the table | `03_coin_scaling.md` |
| 36 | `paper`: "built and tested offline (no real run yet)"; still needed "the read-only key and the host (stage 4)" | real runs on the host 2026-12-06 to 2026-12-09 | `04_hosting.md`:319-344 |
| 37 | `live`: still needed "the trading key and the host ...; stages 4 and 5 passed" | all done; live since 2026-12-09 (row 29 says so; row 37 does not) | `06_live.md`:5 |
| 44-46 | "Fixed already: stale statuses in `02_bot_portfolio.md` (... B.9 "in progress")" | `02_bot_portfolio.md`:175 still says "**in progress**" | |
| 47 | "Proof: `cleanup_proof/` (below ...)" | no folder `cleanup_proof/` exists | `ls live_preparation` |

## 03_size.md
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 4-5 | "On the working branch; merging into master stays the operator's go" | merged 2026-12-04 | `03_bot_parameters.md`:80 |
| 41-43 | "At size 1 v8 uses at most 70 % of the account; above about 1.4, the positions can exceed the account" | true without coin scaling; the live file has coin scaling on (multiplier about 1.9) and the cap at 3 | `v8_24coins/portfolio.json`; `05_mock_paper_trading.md`:128 |

## 03_coin_scaling.md
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 7 | "It is on the working branch `coin-scaling`; merging into master stays the operator's go" | merged; on master; trading live | `01a4dcfe720` ancestor of `15e3bdc3355`; `v8_24coins` |
| 48-49 | values "`coin_scaling_active.json` on branch `ccr-6624e33e-aakrpv`" | the file is on this branch too | `runs/f5_sizing/coin_scaling_active.json` exists |

## 03_safety_stop.md
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 5-7 | "On the working branch; merging into master stays the operator's go" | merged 2026-12-04 | `03_bot_parameters.md`:80 |
| 29-30 | `fall.json` "read by the host's fall alerts at 20 % and 30 %" | also 40 % (the safety stop's own level, `HC_FALL_ALERTS` 0.40) | `06_live.md`:67, 114; `install.sh`:101 |
| 50-51 | "at size 1 v8 uses at most 70 % of the account" (as the reason liquidation is the last line) | the live file runs with coin scaling and a cap at 3 (×3 is the bound, `06_live.md` case 6) | `v8_24coins`; `06_live.md`:135-138 |

## 03_live_mode.md
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 7 | "**No real order has been sent**: the first one is stage 6's" | first real order 2026-12-09 17:00 UTC | section 0 |
| 29-30 | the fill "recorded in `coins.csv`: `sent = True`, the order's id, the quantity filled, the average price, the fee ...; in a file of their own, `fills.csv`" | `coins.csv` has `sent` only; id, filled, price, fee, error are in `fills.csv`; the **fee is empty in live** (Kraken's reply carries none) | `portfolio_paper.py`:248, 291; `06_live.md`:208 |
| 34-35 | "The stop ... sends the closing orders" | except after `stop_keep`; in `live` it re-reads and resends up to 3 times 30 s apart | `portfolio_paper.py`:322-339 |
| 60-61 | "Untested until stage 6: Kraken's real replies to an order" | tested live: no fee in the reply; `tooManySmallOrders` refusal under 0.01 USD | `06_live.md`:208, 215 |
| 66 | Open: "One key for `paper` and another for `live`?" | decided (L2, 2026-12-08), trading key installed 2026-12-09 | `06_live.md`:192, 205 |
| 67 | Open: "Kraken's smallest order in money? I do not know" | known: 0.01 USD; built (`kraken.MIN_ORDER_VALUE`) | `live/kraken.py`:23 |
| 68 | Open: "`truststore` ... stage 4: check on the host's system" | the host has run since 2026-12-06; the code comment still says "this PC's ... Windows certificate store"; no card records the check's result | `live/kraken.py`:35-36 |

## 03_operations.md
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 4-6 | "case 12 comes with `live` mode; case 3's automatic restart and alert with hosting (stage 4)" | both built | `portfolio_paper.py`:83, 290; `trading-bot.service`:28; `healthcheck.sh` |
| 22-25 | "The one rule ...: **No case keeps positions across a change of code, setting or portfolio**" | `stop_keep` (2026-12-08) keeps them for a planned change of code, size, strategy or coin | `06_live.md`:72-87; RUNBOOK:474 |
| 30 | case 1: "`summary.md` says "stopped by the operator"" | it says "Stopped: the records closed; the closing orders sent/recorded" | `portfolio_paper.py`:383 |
| 32 | case 3: "restart and alert: stage 4" | built | as above |
| 36 | case 7: "the replacement rule: `00_plan.md`, to write before stage 6" | not written; stage 6 running | `00_plan.md`:43 |
| 37 | case 8: "clean stop, update the code, restart the **same** run" | the planned way is now `stop_keep` + pull + `install.sh` (positions kept); the clean-stop way still exists in RUNBOOK | `06_live.md` L7/L8; RUNBOOK:439, 474 |
| 39 | case 10: money withdrawn: "the slices follow from the next 00:00; nothing else" | with a stop fall, a withdrawal reads as a fall and can trip the safety stop; `03_safety_stop.md`:47-48 says stop, withdraw, new run. The two cards disagree | `03_safety_stop.md`:46-48 |
| 41, 52 | case 12 "to build with `live` mode" | built 2026-12-04 | `portfolio_paper.py`:372-374 |
| 43 | case 13: "recorded in `run.log`" | no `run.log`; `logs/portfolio_<mode>.log` | `main.py`:57 |
| 53 | "Automatic restart and alert (case 3) | stage 4" | built | |

## 04_hosting.md
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 50 | D5 "**decided**: read-only [key], in a protected file on the host" | the key on the host is the trading key since 2026-12-09 (L2) | `06_live.md`:192, 205 |
| 55 | D10 "about 100 USD on the account" | the account holds about 538 USD since 2026-12-08 | `04_hosting.md`:342; `06_live.md`:27 |
| 111 | D3 "Updating the code: one command: `git pull`, then a restart of the same run" | RUNBOOK: stop, pull, `install.sh`, start; for a planned change `stop_keep` | RUNBOOK:439-454, 474-493 |
| 139 | "The bot is given 120 s to stop cleanly before it is killed" | **300 s** (`TimeoutStopSec=300`, since 2026-12-08) | `trading-bot.service`:33; `06_live.md`:93 |
| 190 | D7: the timer signals "one check per level in `HC_FALL_ALERTS` (20 % and 30 %)" | also 0.40, and the `HC_ALERTS` checks *broken* and *high exposure* from `alerts*.json` (the bot's and the daily replay proof's) | `healthcheck.sh`:8-25, 105-122 |
| 203 | D8 `status` prints (list) | it also prints the lines `Alerts` and `Replay proof` | `status.py`:102-118 |
| 285 | "## Build (2026-12-04, branch `live-prep-hosting`; ...)" | merged (the host pulls master) | `04_hosting.md`:322 |
| 306 | the bot's log "is `trading-bot/logs/portfolio_paper.log`" | in `live` it is `logs/portfolio_live.log`; `status` reads `portfolio_<MODE>.log` | `main.py`:57; `status.py`:13 |
| 340 | "an instance writes its `record.csv` at its session's stop" | since 2026-12-08 each record is written whenever it decides (case 5) | `06_live.md`:96-99 |
| 365 | "`install.sh` sets the deploy key after its first fetch ... To fix in `install.sh` and `RUNBOOK.md`" | fixed: `install.sh` sets `core.sshCommand` before `sparse-checkout set` | `install.sh`:47-56 |
| 373, 395 | "merging is the operator's go"; "fixed on the branch (the operator's go to merge)" | merged: `cf2f315f9e0`, `c4a80947ec8` are in master | `git merge-base --is-ancestor` |

## 05_mock_paper_trading.md
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 9, 138 | P3 rounding "built on branch `p3-rounding`, merging the operator's go" | merged: `portfolio_proof.rounding` is on master | `portfolio_proof.py`:272 |
| 118 | "its daily comparison with this run is stage 6's to specify" | specified: L6 and L9 | `06_live.md`:196, 199 |
| 113-114 | the report shows per coin "fees" (and line 118: in live "fills from `fills.csv`") | in live, `fills.csv`'s fee is empty (Kraken's reply has none): an **Open** line missing | `06_live.md`:208 |

## 06_live.md
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 5 | "'closely watched' until about **2026-01-06**" | **2027-01-06** (4 weeks after 2026-12-09; L9 says "about 6 January") | card:199 |
| 19 | *Broken* = "... an order refused hour after hour, ..., a cycle missing" | the code raises *broken* only for: not flat after a stop, positions off target (>10 % of the account, 2 hours), a P1 difference or a proof that cannot run. An order refused every hour (SHIB, 2026-12-18) and a missing cycle are not *broken* (the latter is *bot down*). An **Open** line | `portfolio_paper.py`:255-276; `proof/daily.py` |
| 26, 29 | the host on `4342b228232`; "Open: SHIBUSD's order refused every hour" | the 0.01 USD rule was built 2026-12-18 (row 216) and needs a restart on the host; no row records the restart; NEXT_STEPS:31 (2026-12-21): "the host's update by the live session" still to do. Live code changed since `4342b228232` (6 files, +194 −34: the minimum, the other coins) | `git diff --stat 4342b228232 HEAD -- trading-bot/live` |
| 36 | "The service ... **never `--orders on`**" (table "Before live, 2026-12-08") | dated; today the unit passes `$ORDERS` | `trading-bot.service`:6-8, 27 |
| 58 | case 5, "What happens today": "`record.csv` is written at the stop" | dated; written as each record decides since 2026-12-08 | card:96-99 |
| 141 | "### The build (2026-12-08, branch `live-prep-hosting`; merging into master is the operator's go)" | merged 2026-12-09 (row 228) | card:228 |
| 152 | "33 files of 35 identical" | the result file says 37 files before, 39 after, 33 identical | `06_live/fixed_run_result.json` `compare` |
| 163-164 | "On the host, before live: pull master once merged, then `install.sh` ...; add the checks" | done (live since 2026-12-09; L4) | card:194, 206 |
| 173-175, 216 | proofs "6 of 6 identical each" (12-09) and "37 of 37 files identical" (12-18) | no result file holds them: `fixed_run_result.json` is the 2026-12-08 run's (last changed `ba7f2614a1c`, 2026-12-08) | `git log -- 06_live/fixed_run_result.json` |
| 180-181 | "the host's current paper run (`paper_v8_20coins_sized`)" | the host runs `live_v8_24coins` | card:25 |
| 196 | L6: `run_report.py RUN --expected runs/stage5_mock/expected_range_28d.json` | the file is `strategy_designer_v2/steps_cards/runs/stage5_mock/...`, which the host's code set (`trading-bot/`, recorder, `deploy/`) does not hold | `install.sh`:55-56 |
| 216 | "(paper and live; `backtest` and `mock` unchanged ...: an open point)" | `mock` applies it since the next row (217) | `portfolio_run.py`:436 |
| 218 | run-log row "2026-12-10 17:00" | placed after the 2026-12-18 rows: the log is not in time order | card:214-218 |
| (none) | no **Open** section | open points are scattered in the log: the record rewrite growing with the run (160-162), `backtest` has no minimum (216), the fee missing from Kraken's reply (208), the host's pending restart (216) | |

## coin_choice.md
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 3-4 | "Status: built 2026-12-07 ...; the cut is the operator's decision" | the coins were decided (the 24 tested coins, `v8_24coins`, F4 done 2026-12-09) **without the ranking**: topic 71 "Why the coin ranking was not used", parked | NEXT_STEPS:78, 106 |
| 5-7 | "the input of stage 3 ...; next steps F4, F11" | F4 and F11 done and removed from NEXT_STEPS | NEXT_STEPS:78 |

---

## Counts per card
| Card | Lines listed |
|---|---|
| README.md | 9 status rows disagreeing or stale (17, 19, 34-39, 41) + 9 index findings (1 card and 5 folders not listed; line 4's naming, line 9's path, the live/card.md map) |
| 00_plan.md | 3 |
| 01_funding_check.md | 0 |
| 02_bot_portfolio.md | 11 |
| 02_slice.md | 3 |
| 02_portfolio_config.md | 4 |
| 02_market_data.md | 2 |
| 02_warm_up.md | 3 |
| 02_target_per_coin.md | 2 |
| 02_execution.md | 4 |
| 02_clock.md | 3 |
| 02_stop_restart.md | 4 |
| 02_records.md | 5 |
| 02_modes.md | 0 |
| 02_backtest_mode.md | 1 |
| 02_mock_mode.md | 2 |
| 02_paper_mode.md | 2 |
| 02_build.md | 3 |
| 02_report.md | 2 |
| 03_bot_parameters.md | 7 |
| 03_size.md | 2 |
| 03_coin_scaling.md | 2 |
| 03_safety_stop.md | 3 |
| 03_live_mode.md | 7 |
| 03_operations.md | 10 |
| 04_hosting.md | 11 |
| 05_mock_paper_trading.md | 3 |
| 06_live.md | 14 |
| coin_choice.md | 2 |
| **Total** | **133** (115 card lines + 18 README rows and entries) |

Rules the code does differently (to become "Open" lines): P2 at half a step, not one (`02_backtest_mode`, `02_mock_mode`, the proof's docstring); *broken*'s definition vs the alerts built (`06_live`:19); withdrawals (`03_operations` case 10 vs `03_safety_stop`); "committed: `summary.md`" with no host run committed (`02_records`:46); the replacement rule promised before stage 6 (`00_plan`:43, `03_operations` case 7, `02_bot_portfolio`:238).

---

## Found, not documentation
| What | Evidence |
|---|---|
| **The host runs older code than master.** It is on `4342b228232` (2026-12-10); master now has the 0.01 USD minimum (2026-12-18) and the market layer; no record says the host was updated or restarted since 2026-12-09 | `06_live.md`:26, 216; NEXT_STEPS:31; `git diff --stat 4342b228232 HEAD -- trading-bot/live` |
| **No record of any host run is in git** (connectivity, `paper_v8_20coins_sized`, `paper_v8_24coins`, `live_v8_24coins`): every live fact (orders, fills, account, 212 cycles) exists only as card text | `git ls-files trading-bot/live_runs` (5 stage 2 test runs only) |
| **`CLAUDE.md` loaded in this session differs from the file on disk.** The loaded text says the bot "runs the portfolio in paper mode on its host (`deploy/trading_bot/`, whose service never sends a real order)"; the file on disk (= HEAD, last changed `ad27024cddb`) says "Nothing here trades live." Both contradict `06_live.md`, NEXT_STEPS:38 and `trading-bot.service` | `git diff HEAD -- CLAUDE.md` empty; `trading-bot.service`:6-8, 27 |
| `trading-bot/live/card.md` (README's map of the code): status 2026-12-04, coin scaling "not merged", `live` "first real orders at stage 6"; no rows for `proof/daily.py`, `tools/run_report.py`; `paper`'s real run "stage 4" | `trading-bot/live/card.md`:9-11, 53-66, 99-103 |
| `sizing_factors_proof/` (the live tool's sizing proof, 5 files) is cited by no card and no README | `git grep sizing_factors_proof` |
| The daily report's expected-range files are outside the host's code set: L6's weekly report cannot run on the host as written | `install.sh`:55-56; `06_live.md`:196 |
| `trading-bot/local_data/` now holds Kraken funding files for 48 coins from 2020 (`krakenfutures_*_funding_1h.csv`, the capture tool's stand-in history, 2026-12-17); `01_funding_check.md` (2026-12-02) priced funding from `funding/data/` and says the bulk Kraken export is "on the operator's machine only" (still true; the new files are a stand-in) | commit `b696186f6af`; `ls trading-bot/local_data/*funding*` |
| `live/kraken.py`:36 still says "this PC's HTTPS needs the Windows certificate store" while the bot runs on Debian | code comment |
| `live_preparation/coin_choice/helper/__pycache__/` exists on disk (untracked) | `ls` |
| The repository is a shallow clone: branches named in the cards (`live-prep-*`, `coin-scaling`, `p3-rounding`, `live-kraken-futures`) are not present to check; merges were checked through commits that are in HEAD | `git rev-parse --is-shallow-repository` = true |
