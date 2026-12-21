# Live preparation: the plan

Status: agreed with the operator, 2026-12-02 (this card). Stage 6 trades real money since 2026-12-09 17:00 UTC (`06_live.md`; the host's run records are not in the repository)
(`06_live.md`); each stage below says what it needs and who decides.  
Where: this folder, `live_preparation/`, one card per stage (`NN_<subject>.md`) with its files beside it. The research
workflow stays in `strategy_designer_v2/steps_cards/`; its next steps (section F, "Toward live") point here.

## Business objective, one question
**How does a portfolio that passed its final test reach live trading with small money, closely watched, with each
risk checked before it is taken?**

## What is in force before this plan starts
- Portfolio v8 (`strategy_designer_v2/steps_cards/orchestration/combine/portfolios/v8/`): 15 strategies on the 25
  portfolio coins; Sharpe 2.16 (holding the coins: 1.06), yearly +21.6 %, worst fall 6.6 %; ready for the final test
  (step 11).
- The final test (step 12, `orchestration/combine/card.md`): v8's strategies, unchanged, at its weights, on the 7
  final coins never used, once.

## The stages, in order
| # | Stage | What | Decided by | Card |
|---|---|---|---|---|
| 0 | **The final test** | v8 on the 7 final coins, once (each strategy's plan found as step 9 finds it; a version with a plan not found is refused before the group is used). Its report (`orchestration/combine/final_tests/<group>/report.md`): (a) every profitability check of step 6 on the portfolio's daily returns at its weights, each with its value, bar and passed or not, beside holding the same coins; (b) the portfolio's analysis on the final coins (windows and weak windows, contributions by box and side, the windows' table; no direction); (c) the same checks of v8 on the portfolio coins, side by side. The workflow's bar (Sharpe above 0 and above holding) is shown as information. Then the final group is redrawn (step 13: `common/coins.md`'s rule, a new seed, by the operator or on the operator's go); research does **not** restart by itself | **the operator**: go or no-go for this plan, from the report, written by hand in the record's `decision` field (`final_tests/<group>.json`) | `strategy_designer_v2/steps_cards/orchestration/combine/card.md`, "The final test" |
| 1 | **Funding** | a quick check of what perpetual futures' funding would cost v8 (spot prices are the backtests' stand-in; the futures-price topic is not reopened: judged not decisive earlier) | the operator, on the check | `01_funding_check.md` |
| 2 | **The bot runs a portfolio** | the bot's features for several strategies on several coins at once, at fixed weights, as the portfolio is built (`combine.py`, rule 6); what exists, what is missing | discussed with the operator first | `02_bot_portfolio.md` (specified and built for backtest, mock, paper, 2026-12-03; report `02_report.md`; `live` mode moved to stage 3) |
| 3 | **The bot's parameters** | the mechanisms that let the bot be set and trade: the size, the safety stop, `live` mode (sending orders); what happens in every operational case. Mechanisms, not values (the operator, 2026-12-03) | the operator | `03_bot_parameters.md` (built 2026-12-04: size, safety stop, `live` mode, the operational cases) |
| 4 | **Hosting, then a connectivity run** | where the bot runs; then paper trading for one day after the tests (D11 in `04_hosting.md`, planned 2 to 3 days): the bot connects, reads prices, places paper orders, keeps its state; nothing judged on profit | the operator | `04_hosting.md` (specified and built 2026-12-04; installed on netcup 2026-12-06; the connectivity run passed 2026-12-08) |
| 5 | **Paper trading, mocked and fast-forwarded** | the bot as it will trade (v8_24coins, 538 USD, its stop and cap) played fast on the unseen months (2026-09-01 to the day before the run), its decisions replayed by the backtest engine, its result read in a standard report against the expected range. In parallel with stage 4 | the operator, after stage 2 | `05_mock_paper_trading.md` (**done 2026-12-08**: built and rehearsed, replay 360 of 360, +12.35 % on the unseen months against holding's −26.1 %; the rehearsal counts as stage 5, no host mock or paper day, the operator: "Go for all") |
| 6 | **Live, small money, closely watched** | the bot trades real money at a small size; daily checks against the expected results | the operator | `06_live.md` (**live since 2026-12-09**: `v8_24coins` on 538.60 USD, as `06_live.md` says (the host; no record in the repository); which file the host trades is open there) |

Stages 4 and 5 run in parallel once stage 3 is done; stage 6 needs both.

## Why this order (the designer's reading, 2026-12-02)
- The final test first: nothing after it is worth doing if v8 does not hold on coins nobody used.
- Funding before the bot's work: if it were large it would change v8 (its short side most), not the bot.
- The bot's features before its parameters, its parameters before any paper trading: paper trading tests the bot that
  will trade, set as it will trade.
- A 2 to 3 day connectivity run instead of weeks of paper trading: weeks would test little more than days for
  connectivity, and the strategies' behaviour is tested faster and on more days by the mocked fast-forward (stage 5).

## Points to keep in mind
- **Research while live preparation runs:** the research loop (topic 60) is not restarted automatically after the final
  test; the operator restarts it. A later portfolio version would need its own final test (on the newly drawn coins)
  before it could replace the traded one; the rule for replacing a traded version was to be written before stage 6.
- **The rule for replacing a traded version** (the operator, 2026-12-21): `strategy_designer_v2/steps_cards/orchestration/combine/card.md`,
  "Which version trades". The version is chosen there; the stages below then ask only whether the bot trades it as the
  backtest does, and a failure is repaired, not a reason to reopen the choice.
- **The next version to prepare: v27** (the operator, 2026-12-21). v8 trades until the operator's go for the switch.
- **The mocked months must be unseen:** research used the 4-month windows up to the last complete one
  (`04_backtest/windows/research_2016.json`, ending 2026-08-31); the days after it were not used to choose anything.
  Stage 5 plays all of them (the operator, 2026-12-08), on Kraken's own candles fetched by the mock (the research's
  hourly files are not needed).

## Decisions
| Date | Decision | By | Why |
|---|---|---|---|
| 2026-12-21 | **v27 is to replace v8 live**, after its live preparation (the live file, the backtest check, the host's load, the rehearsal), then the operator's go for the switch | the operator ("Yes") | `strategy_designer_v2/steps_cards/runs/V8_AGAINST_V27_RUN.md` |
| 2026-12-03 | Stage 0 done: **go** for v8 (the final test on final_XLM-SOL-DASH-UNI-LINK-FET-SHIB: all five step 6 checks met; Sharpe 1.48 against holding's 0.37; Sharpe minus holding's 1.10, as on the portfolio coins; worst fall 13.9 % against 6.6 % on the portfolio coins) | the operator | "Both go!"; the report `strategy_designer_v2/steps_cards/orchestration/combine/final_tests/final_XLM-SOL-DASH-UNI-LINK-FET-SHIB/report.md` |
| 2026-12-02 | This plan and its order; futures prices not reopened; position size decided with the bot's parameters; paper trading as 2 to 3 days of connectivity plus a mocked fast-forward month; research not restarted automatically after the final test | the operator | "we close now point 1 (funding); then the bot's features; then its parameters; then hosting and a few days of paper trading for connectivity; in parallel the mock; then live, closely watched, with small money" |
