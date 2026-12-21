# Topic 70: structuring the leverage the live bot uses

Status: built and proven on `f10-leverage` (2026-12-07); the code is on the working branch (`trading-bot/live/portfolio.py`, `max_leverage`; `common/leverage.md`) and the cap runs on the host (`live_preparation/06_live.md`, 2026-12-08: the leverage cap at 3); merging into master: the operator's go (master not checkable in this clone)  
Where: live preparation, the bot's sizing and its protections (next steps F10); the sizing (`../common/sizing.md`,
topic 66); the bot's mechanisms on master (`live_preparation/03_size.md`, `03_safety_stop.md`, `04_hosting.md` D7)  
Opened: 2026-12-07, from topic 66 (the operator: "i am fine into using leverage. We just need to structure it");
discussed with the operator the same day

## Question
**How much leverage does the live bot use, how far is it from Kraken's liquidation, and which one rule keeps it where
the operator wants it, without stopping the bot in a fall it would recover from?**

## The words
| Word | Meaning | Example |
|---|---|---|
| **Leverage** | the open positions' total value (long and short alike) ÷ the account's total | 2,000 USD of positions on a 1,000 USD account: ×2 |
| **Liquidation** | Kraken closing positions by itself because the account no longer covers its reserve | |
| **Maintenance rate** | the reserve Kraken keeps per position (first tier): 0.5 % BTC, ETH; 1 % ADA, DOGE and most; 2 % LDO, SHIB; 5 % GRT | |
| **Cross margin** | the whole account backs every position (Kraken's default; the bot sets nothing else): a coin is liquidated only if the whole account is | the alternative, isolated margin: each coin its own pot |
| **Move to liquidation** | the move against every position at once that liquidates: 1 ÷ leverage − the maintenance rate | ×2: −49.5 %; ×10: −9.5 %; ×100 on BTC: −0.5 % |
| **Kraken's ceiling** | the most leverage Kraken allows on a coin: 1 ÷ the initial rate (first tier); not the leverage used | BTC 1 %: ×100; GRT 10 %: ×10 |
| **Fall** | (the account's highest value − its total now) ÷ the highest (as in `03_safety_stop.md`) | |

"Margin used" (what Kraken locks to open) was dropped as a measure (the operator, 2026-12-07): it only says how far
the ceiling is, and we stay far below it.

## Measured (2026-12-07; `../runs/f10_leverage/`)
v8, common records (research windows 2016 to 2026), hour by hour, at the live factors (coin factor × correlation factor
× max drawdown factor `size`); a coin with no record that hour counted as an average one. Price moves only: fees and
funding not included. `leverage_measured.py`, `leverage_measured.json`.

| | 20 live coins (14 with records) | 25 research coins |
|---|---|---|
| Leverage, mean | ×0.34 | ×0.29 |
| Leverage, 99th percentile of hours | ×1.25 | ×1.05 |
| Leverage, worst hour (2023-10-28) | ×2.18 | ×1.73 |
| Hours above ×1 / above ×2 | 3 % / 0.03 % | 1.4 % / 0 % |
| Move to liquidation at the worst hour | −45 % | −57 % |
| Kraken's reserve, most | 1.9 % of the account | 2.0 % |
| One coin's own money, most | ×3.8 (ETH; Kraken's ceiling ×100) | ×3.5 (ETH) |
| Worst hour of the account | −8.8 % (2017-01-05, 3 coins traded) | −8.1 % |
| Worst day | −12.3 % | −11.2 % |
| Worst fall | 28 % (2017, 3 coins); 19 % or less since 2021 | 26 % |

Falls and recoveries (`falls_and_recoveries.py`, `.json`), 20 live coins: 22 falls above 10 % in 10.7 years, all back
to their peak (the last one open at the records' end).
| Fall | Count | Back to the peak, after the bottom |
|---|---|---|
| 10 to 15 % | 12 | 1 to 185 days |
| 15 to 20 % | 8 | 6 to 73 days |
| 20 to 28 % | 2 (2016, 2017) | 54 and 128 days |
| above 28 % | none | |

Kraken's tiers (public instruments API, 2026-12-07): the second tier starts at 250,000 USD (GRT, SHIB) to 1,000,000 USD
(BTC) per position: only the first tier applies to an account of 500 to 2,000 USD.

**Reading.** The estimate "about 200 % at peaks" is the worst hour (×2.18); the bot is at about ×0.3 most of the time.
Kraken's liquidation is far (about −98 % of the account, or −45 % against every position at once at the worst hour).
The risk is the account's own fall, and a fall is normal (twice a year above 10 %) and came back every time.

## A fall, its causes and the answer to each
| Cause | Comes back? | Answer |
|---|---|---|
| A bad stretch of the market | yes, in weeks to months | keep trading |
| The strategies stopped working (the market changed) | no | stop, on the operator's judgment |
| A bug or a wrong setting (positions far too big) | no | stop at once |
| Kraken's liquidation | | far; nothing to do |

## Options
| Option | Gain | Risk |
|---|---|---|
| Email alerts on the fall | the operator decides between "a bad stretch" and "broken" | none on trading |
| Scaling down with the fall | keeps trading, smaller | slows the recoveries that always came |
| A cap on leverage | stops a bug's oversized positions | none if never reached by the market (×2.18 at most) |
| The safety stop (built) | a last line if no one acted | stops a fall that would recover, if set too low |

Recommended and decided: alerts, the cap and the stop together (below); not scaling down.

## The rule (one rule, the three pieces)
1. **The max drawdown factor** sets the risk: a planned worst fall of 20 % (the accepted 40 % ÷ 2).
2. **Email alerts at 20 % and 30 % of fall**: 20 % is the planned worst, 30 % beyond anything measured. The operator
   decides: let it run (a bad stretch) or stop (broken). Nothing is sold by an alert.
3. **The safety stop at 40 %** (`stop_fall: 0.4`): the last line; never reached in 10 years of records; the run stops
   flat and waits for the operator (a pause, not an exit: a new run trades again).
4. **A cap at ×3** (`max_leverage: 3`): never reached by the market (×2.18 at most); against a bug or a wrong setting.

## What exists, what to build (the design; built on the operator's go)
| Piece | Exists | To build |
|---|---|---|
| Safety stop | built (`trading-bot/live/safety.py`), not set | `stop_fall: 0.4` in the live portfolio file |
| Orders refused for margin | handled (sent again the next hour) | nothing |
| Cap on leverage | no | below |
| Fall alerts | the dead man's switch (healthchecks.io, D7) | below |

**The cap.**
- A field `max_leverage` in `portfolio.json`; absent: no cap (today's behaviour, unchanged).
- Every hour, after every coin's target is computed and before any order: leverage = Σ |target × price| ÷ the account's
  total. Above the cap: **every coin's target is multiplied by the same factor** (cap ÷ leverage), so the mix of coins
  stays as the strategies decided (rejected: refusing the excess, which would favour the coins ordered first).
- When it acts, a line in a new file `cap.csv` (hour, leverage before, factor); no existing file changes.
- In `portfolio.py` (one function), used by both loops (`portfolio_run.py`: backtest, mock; `portfolio_paper.py`: paper,
  live). Refused at start: a value not a number above 0.
- Why this cannot leak: it reads the hour's targets, prices and total, already decided; it only scales them down.

**The fall alerts.**
- The safety stop writes the fall it computes every hour into a new file `fall.json` (hour, total, highest, fall): one
  definition of the fall, in `safety.py`; no existing file changes.
- The host's check (`deploy/trading_bot/healthcheck.sh`, every 15 minutes) reads `fall.json` and, for each level in
  `HC_FALL_ALERTS` (`/etc/trading-bot/healthcheck.env`, e.g. `0.20=<address> 0.30=<address>`), signals its check at
  healthchecks.io: "fail" at or above the level, "success" below. healthchecks.io emails when a check goes down and when
  it comes back up. Two checks, so the 30 % alert is its own email.
- Those two checks get a long period (a day): the dead man's switch already alerts when the bot is silent.
- Delay: at most about 15 minutes after the hour the fall crosses a level.

**The proof (before merging).**
| Test | Fixed input | Expected |
|---|---|---|
| A. Nothing changes | the size's proof run (`size_proof/`, v8 12 coins, w30) without `max_leverage` and with `max_leverage: 3` (not reached) | every existing file identical to the run before the change (allowed: `session.json`'s time and commit; the new `fall.json` when `stop_fall` is set) |
| B. The cap acts | the same run with a cap below its measured peak | `cap.csv` at the hours above it; every coin's target × the same factor; the leverage after the cap at the cap |
| C. Refusal | `max_leverage` 0, −1, "x" | refused at start, the cause named |
| D. `fall.json` | the run with `stop_fall` | its fall equal to (highest − total) ÷ highest from `account.csv` at every hour |
| E. The alerts | `healthcheck.sh` against a local HTTP server, fall 0.10, 0.25, 0.35, no `fall.json`, empty `HC_FALL_ALERTS` | success/success; fail/success; fail/fail; no fall signal; no fall signal; the liveness signal unchanged in every case |
| F. The bot's tests | `pytest` in `trading-bot/` | as before, plus the new ones |

**The proof, run (2026-12-07; `live_preparation/leverage_cap_proof/`: `leverage_cap_proof.py` runs, `compare.py`
compares, `result.json`; `alerts_proof.py`, `alerts_result.json`).** Before: the reference runs with the code before
the change (`safety_stop_proof.py`), after the merge of master.
| Test | Result | Verdict |
|---|---|---|
| A. No cap, against before | 199 of 201 files identical; differ: `session.json`, `summary.md` (allowed) | pass |
| A. Cap ×3 (not reached), against no cap | 198 of 201 identical; differ: `portfolio.json`, `session.json`, `summary.md` (allowed); no `cap.csv` | pass |
| A. Stop 5 %, against before | 200 of 202 identical; differ: `session.json`, `summary.md`; new: `fall.json` (allowed); with the cap ×3 added: as above | pass |
| B. Cap ×0.3 (the run's peak ×0.37) | acts at 24 of 2,928 hours; every hour before its first act identical to no cap; at that hour every coin's target × 0.9027, the factor in `cap.csv`; factor = 0.3 ÷ leverage before (gap 3e-16) | pass |
| C. Refusal (0, −1, "x", true, null) | refused at load, `max_leverage` named (tests) | pass |
| D. `fall.json` | 0.016489 = (highest − total) ÷ highest at the last hour checked | pass |
| E. The alerts, 7 cases | fall 0.10: success, success; 0.25: fail, success; 0.35: fail, fail; exactly 0.20: fail, success; no file, a file 100 min old, an empty list: no fall signal; the liveness signal in every case | pass |
| F. The bot's tests | the new ones: 17 of 17 (a live run on a simulated Kraken: the cap acts, the leverage never above it). The whole suite run beside the proof runs (a loaded machine): 6 failures and 2 errors in `test_built_components`, `test_d146_*` and `test_live_kraken::test_target_switch`; run again alone, all pass on the branch and on master but `test_target_switch`, which fails on both (`truststore` not installed here) | pass (one test not run here, the same on master) |

## Decisions
| Date | Decision | By | Why | Rejected, and why |
|---|---|---|---|---|
| 2026-12-07 | Leverage = positions' total value ÷ account; measured with the move to liquidation; "margin used" dropped | the operator ("agree with definition") | the operator's own picture (×10: −10 %), Kraken's reserve added | margin used as a measure: only the ceiling, never near |
| 2026-12-07 | The build: the cap (every coin scaled alike, `cap.csv`), `fall.json`, the alerts through healthchecks.io, the stop and the cap in `v8_20coins_sized` | the operator ("go, build it") | the design above | refusing the excess (favours the coins ordered first) |
| 2026-12-07 | Email alerts at 20 % and 30 % of fall, the safety stop at 40 %, a cap at ×3 | the operator ("ok, go for alerts 20/30, stop 40, cap x3") | every fall in 10 years came back (the deepest 28 %); the alerts leave the judgment to the operator; the stop and the cap catch what the records never showed | no stop (a broken strategy runs until someone looks); scaling down with the fall (slows the recoveries) |

## Status and next
Built on `f10-leverage` (the operator's go "go, build it", 2026-12-07) and proven (above): `trading-bot/live/portfolio.py`
(`max_leverage`, `cap`), `portfolio_run.py` and `portfolio_paper.py` (the cap in both loops, `cap.csv`), `safety.py`
(`fall.json`), `deploy/trading_bot/healthcheck.sh` and `install.sh` (`HC_FALL_ALERTS`), `RUNBOOK.md` (1.9),
`portfolios/v8_20coins_sized/portfolio.json` (`stop_fall: 0.4`, `max_leverage: 3`); cards `03_safety_stop.md`,
`03_bot_parameters.md`, `04_hosting.md` (D7).
Next: the merge into master (the operator's go); on the host, the two checks at healthchecks.io and their line in
`healthcheck.env` (RUNBOOK 1.9, the operator), then a new run with the sized portfolio file.
Open: Kraken's default margin mode (cross) to confirm in its documentation; fees and funding not in the measure.
Done 2026-12-07 (the operator's yes, through the hosting session; branch `live-stop-cap-writer`): the tool that writes
the portfolio file (`live/tools/portfolio_from_research.py`) writes `stop_fall` (the accepted fall itself, 0.40) and
`max_leverage` (3, `--max-leverage`) with the sizing factors; `--no-coin-scaling` writes neither, the file as before.
Proof: `v8_20coins_sized` written again by the tool is identical to the committed file but for `sizing_source.commit`
(the helper's commit at writing); `--no-coin-scaling` on the same coins is identical to `v8_20coins`.

## Links
The business definitions and the rule, kept current: `../common/leverage.md`.
`../runs/f10_leverage/`; topic 66 (sizing), topic 69 (coins); `live_preparation/03_safety_stop.md`, `03_size.md`,
`04_hosting.md` (D7) on master.
