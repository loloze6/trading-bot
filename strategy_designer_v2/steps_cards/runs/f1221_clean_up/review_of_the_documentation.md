# f1221 clean-up review: added or changed sentences that are not true today

Commits: be5cdf400d0, 257e91a79f9, 0daa96a7d5e, 97ed44ca072 (branch f1221-clean-up, HEAD 97ed44ca072). Read only.
Lines are as they stand at HEAD. Errors only, most important first.

| # | file:line | the added sentence | what is true | evidence |
|---|---|---|---|---|
| 1 | live_preparation/00_plan.md:3 (also README.md:20, README.md:40, 03_live_mode.md:7) | "Stage 6 trades real money since 2026-12-09 17:00 UTC" (replaces "Nothing here trades"); "Real orders sent since 2026-12-09 17:00 UTC" | No record in the repository shows this. The clean-up itself says so elsewhere (06_live.md:22, :200, Open: "No record of a host run is in the repository"). CLAUDE.md, which the clean-up did not change, still says "Nothing here trades live yet: the bot ... runs the portfolio in paper mode ... whose service never sends a real order". So the plan's status line now states a deployment as fact without a record, and it contradicts the project's top-level instructions. Either CLAUDE.md or these lines is wrong. The operator's "go live today" decision is recorded only as text in 06_live.md's Decisions table. | `git ls-files trading-bot/live_runs`: only 5 stage 2 runs; no host run file; CLAUDE.md "What this repository is"; deploy/trading_bot/install.sh:84-88 writes `MODE=paper`, `v8_20coins` |
| 2 | live_preparation/02_market_data.md:40; live_preparation/02_portfolio_config.md:76 | "on master since 2026-12-20"; "since 2026-12-20 on master (branch `night20261218-market-raw`, the operator's go)" | The market layer was merged into the **working branch** on 2026-12-20 (`da444b6fb8a`, "operator's go, 2026-12-20"). It reached **master on 2026-12-21** (E31, master fast-forwarded to `15e3bdc3355`, 03:24 UTC). The 2026-12-20 go was for the working branch, not for master. | `git merge-base --is-ancestor da444b6fb8a c1e526370a3` (master parent of 15e3bdc3355): no; working parent e4e3c390: yes; topics/NEXT_STEPS.md:34, :73 (E31 DONE 2026-12-21) |
| 3 | strategy_designer_v2/steps_cards/common/data_available.md:113 | "step 7's `analyse.py` takes the coins a line may name from every word of 2 to 5 capital letters in this card: 19 coins, and words that are not coins" | The regex finds **22 coins** (AAVE ADA ALGO AVAX BCH BTC DOGE ETH FIL INJ LINK LTC NEAR ONDO SOL SUI TAO TRX UNI XMR XRP ZEC) and 8 words that are not coins. The 07_common card in this same clean-up (97ed44ca072) says 22. The two cards disagree. | 07_common/helper/analyse.py:210 run on data_available.md: 30 words, 22 with a Kraken file |
| 4 | strategy_designer_v2/steps_cards/04_backtest/card.md:159 | "the repository holds Kraken caches for 66 coins daily and 66 hourly (2026-12-21) ...; six cover all four folds (BTC, ETH, LTC, XMR, XRP, ZEC: step 3's default)" | With 66 coins, **nine** have daily data in all four folds (BCH, DASH and ETC too; their daily files start 2017-08-01, 2017-04-12 and 2016-07-27, and the folds start 2018-01). The 03_test_plan card in this same clean-up (0daa96a7d5e) says so. The changed line kept the old "six". | trading-bot/local_data/kraken_*USD_1d.csv first and last rows; trading-bot/config/folds.yaml; 03_test_plan/card.md, "data-instruments" |
| 5 | live_preparation/README.md:53 | "`sizing_factors_proof/` ... (cited by no card)" | It is cited by `strategy_designer_v2/steps_cards/orchestration/night_merge/card.md:178` ("The same copy is in `live_preparation/sizing_factors_proof/drive_components.py`"), which the clean-up added in 97ed44ca072. | `grep -rn sizing_factors_proof --include=*.md` |
| 6 | live_preparation/03_coin_scaling.md:7 | "it is on master (in `15e3bdc3355`, `topics/NEXT_STEPS.md` E31)" | It is on master, but **not because of** 15e3bdc3355/E31. Coin scaling was already on master before that merge: master's side of the merge, `c1e526370a3` (2026-12-18), has `Portfolio.multiplier`. The citation suggests it reached master at E31 on 2026-12-21. | `git show c1e526370a3:trading-bot/live/portfolio.py` has `def multiplier` |
| 7 | live_preparation/06_live.md:36 | "passes `--mode ${MODE}` and **never `--orders on`** ... (`...trading-bot.service`; since L3, 2026-12-09, it passes `$ORDERS`)" | The added parenthesis makes the row contradict itself. Today the unit passes `$ORDERS`, which `run.env` can set to `--orders on`. "Never `--orders on`" was true only on 2026-12-08, the table's date. | deploy/trading_bot/trading-bot.service, ExecStart and its header comment |
| 8 | strategy_designer_v2/steps_cards/orchestration/run_brief/card.md:107 | "`auto` ... takes the first box of its ranking with a ranked value above 0 ..., and its kinds of idea" | The analysis's kinds are taken only when the top-ranked box is the analysis's own box. When the failed tries rank another box first, `kinds` is set to `{}` and `kinds_from` gives the reason. | common/target_box.py, `start`: `if d and top != (d["regime"], d["side"]) ...: out["kinds"] = {}` |

## Checked and found true (not listed above)
- combine/card.md: 290 candidates / 160 paying; 291 books with a common record; v25 to v27 and the a1218 versions'
  `rule_set`, a1218_today without it; both final tests and their decisions; test counts 31/5/3/2; the CLI lines;
  the pinned rule; `addition.py` on brief_order; the judge's `rule5_check`; judge_unseen read for v1, v2, v2b only.
- select_next/card.md: the records of 2026-12-21; held.json's 20 books; v27 37 strategies, 3 held, 17 of 19 Calmar-only not held;
  `--top` 20; the 7.g group-1 rule.
- run_brief/card.md: "already indexed", the step 1 log folder, `.gitignore` `logs/`, the `--need` refusals and print, the direction parts.
- live_preparation: P2 at half a step; `broken` in the code; the sparse checkout; `v8_24coins` 24 coins, no TAO,
  coin scaling on; fixed_run_result.json (37 before, 39 after, 33 identical); 48 funding files; stop summary text;
  live_runs content; L-decisions as recorded in the card; 2027-01-06 date fix.
- common/coins.md, data_use.md: 39 universe, FINAL 4, portfolio group 35, RECORDED 25, 31 drawable (not SUI, ONDO, TAO,
  PEPE), 8 by category + 4 of 23, 16 coins before 2022 (recomputed with the 475-day warm-up).
- data_available.md: 66 coins, end dates of daily, hourly and 4h files; `feed_columns` reads bitcoin, the last 90 days.
- reasoning: judge 12 of 12 tests pass (run), replay 43 collected; information card's catalogue time and `762984d5b46`.
- portfolio_rule_judge: 11 rule names, `--workers 3`, `--without-run`, 62 of 291 out of the universe, figures per version.
- components: 16 tests, `--model claude-opus-5-5`, `not_built/` path, the " | " wish at 089-03.

## Not checked (cannot be checked here)
- Everything about the host (cycles, account, orders, restart, `run.env`): there is no record in the repository.
- "merged into master" for 2026-12-04 and 2026-12-09: no master branch in this clone. I checked only that the content
  is on master's side of 15e3bdc3355.
- data_map.md and extra_series.md: the measured numbers (correlations, row counts, dates of sources). I checked only
  the code names (`_coarser_on_grid`, `FEED_SCOPE`, `other_coins.py`, the components, the live feed refusal).
- The figures in "the records on 2026-12-18" and the measures in distinct_bets.md dated 2026-12-18.
