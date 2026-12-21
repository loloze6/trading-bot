# Live preparation: index

The path from a portfolio that passed its final test to live trading (`00_plan.md`, read first). One card per stage
(`NN_<subject>.md`), one feature card per mechanism (`NN_<feature>.md`; `coin_choice.md`, not a stage, has no number), the files a card's
work produced beside it.
The bot's code: `trading-bot/live/` (its function card `trading-bot/live/card.md` maps each file to the card here
that specifies it; Open, below).

## The shape of a card here
`strategy_designer_v2/steps_cards/HOW_WE_DESIGN_A_CARD.md` adapted to a mechanism of the bot (no AI, no model tests): **Business objective,
one question**; **The words** (the business definition, before any field or code); **Today** (what exists, measured);
**The mechanism** (agreed, with a concrete example); **Parked** or **Open**; **What it does not do**; **Decisions**
(date, decision, by, why: the operator's words). A stage card adds the list of its features and their status; a build
record (`02_build.md`) gives each step with its proof (rerun on fixed inputs, compared file by file); a session
report (`02_report.md`) closes a session.

## The cards
| Card | What | Status (the card's own status line, 2026-12-21) |
|---|---|---|
| `00_plan.md` | the stages, their order, who decides | agreed 2026-12-02; stage 6 trades real money since 2026-12-09 (`06_live.md`) |
| `01_funding_check.md` | what perpetual futures' funding costs v8: about 1.2 points a year | done (2026-12-02); the operator's reading to come |
| `02_bot_portfolio.md` | stage 2: the bot runs a portfolio; mechanism, features, parked list, decisions, measured state | specified and built for `backtest`, `mock`, `paper` (2026-12-03); `live` moved to stage 3 |
| `02_slice.md` | the words: slice, weight, part, the account's position | written 2026-12-03 with the operator |
| `02_portfolio_config.md` | the launch file `portfolio.json` | closed 2026-12-03 |
| `02_market_data.md` | one hourly feed per coin | closed 2026-12-03 |
| `02_warm_up.md` | 2 × `required_bars` per instance; refuse to start | closed 2026-12-03 |
| `02_target_per_coin.md` | records, daily scale, one target per coin | closed 2026-12-03 |
| `02_execution.md` | one market order per coin per hour, Kraken's step | closed 2026-12-03 |
| `02_clock.md` | the hourly cycle | closed 2026-12-03 |
| `02_stop_restart.md` | close at stop, start flat | closed 2026-12-03 |
| `02_records.md` | the run folder | closed 2026-12-03 |
| `02_modes.md` | the four modes, one real piece at a time | agreed 2026-12-03 |
| `02_backtest_mode.md`, `02_mock_mode.md`, `02_paper_mode.md` | the first three modes | agreed 2026-12-03 (`backtest`, `mock`); proposed 2026-12-03 and built (`paper`) |
| `02_build.md`, `02_report.md` | stage 2's build with its proofs; the session's report | records |
| `03_bot_parameters.md` | stage 3: the mechanisms that let the bot be set (size, safety stop, `live` mode); clean-up; values measured for later | built, and merged into master 2026-12-04 |
| `03_size.md` | one number multiplying every position | built 2026-12-04, proof in the card; merged into master 2026-12-04 |
| `03_coin_scaling.md` | each coin's money at a set daily volatility, then one correlation factor; a switch back to the size alone | built 2026-12-07 (operator's go), proof in the card; on master, on in `v8_24coins` |
| `03_operations.md` | what the bot does in every operational case | agreed and built 2026-12-04 (case 12 with `live` mode; case 3 with hosting) |
| `03_safety_stop.md` | close everything at a fall from the highest value; `SIGTERM`; one process per run | built 2026-12-04, proof in the card; merged into master 2026-12-04 |
| `03_live_mode.md` | orders sent to Kraken | built 2026-12-04, tested on a fake Kraken; real orders since 2026-12-09 (`06_live.md`) |
| `04_hosting.md` | stage 4: where the bot runs (netcup, systemd, alert, `status`), then a connectivity run; the files: `deploy/trading_bot/` | done 2026-12-08: specified (D1 to D11, 2026-12-04), built, installed on netcup 2026-12-06, the connectivity run passed 2026-12-08 (report in the card) |
| `05_mock_paper_trading.md` | stage 5: the mocked fast-forward of the unseen months | done 2026-12-08 (the rehearsal counts as stage 5) |
| `06_live.md` | stage 6: live, small money, closely watched | **live since 2026-12-09** (the first real order 17:00 UTC); "closely watched" until about 2027-01-06 (which portfolio file the host trades: Open in the card) |
| `coin_choice.md` | which coins the live bot trades, and what the portfolio earns on them at the real account (unnumbered) | built 2026-12-07; the cut is the operator's decision; the live coins decided without the ranking |

## Folders
| Folder | What |
|---|---|
| `funding/` | stage 1's scripts, fetched data and outputs |
| `parameters/` | stage 3's measurements for later values (coin sets, rounding by account size, Kraken's steps on 2026-12-03) |
| `size_proof/`, `safety_stop_proof/`, `coin_scaling_proof/` | each mechanism's proof: the run and the comparison |
| `leverage_cap_proof/` | the cap's and `fall.json`'s proof, and the fall alerts' (topic 70; cited by `04_hosting.md`, D7) |
| `sizing_factors_proof/` | the live tool's sizing factors: the component values master against merged, and the tool's proof (cited by `strategy_designer_v2/steps_cards/orchestration/night_merge/card.md`) |
| `04_hosting/` | stage 4's scripts: a full-size paper run measured, rounding at small accounts, the `status` build proof |
| `06_live/` | stage 6's proofs: the fixed paper and live runs, the alerts, `stop_keep`, the replay check's fix, the minimum in `mock` (scripts and results) |
| `coin_choice/` | `coin_choice.md`'s helper and its tests (`helper/`); its `records/` are not in git |

## Open (found 2026-12-21)
- `trading-bot/live/card.md` (the code's map, not edited here) dates from 2026-12-04: it says coin scaling is not merged
  and has no row for `live/proof/daily.py` or `live/tools/run_report.py`.
