# The safety stop: close everything when the account falls too far

(Mechanism 2 of stage 3, `03_bot_parameters.md`. Words: `03_operations.md` (a run, a start, a clean stop),
`02_target_per_coin.md` (the account's total).)
Status: **built** (2026-12-04, the operator's go "Please implement the changes then", on `03_operations.md`);
code `trading-bot/live/safety.py`, used by `portfolio_run.py` (`backtest`, `mock`) and `portfolio_paper.py`; its proof
below. Merged into master 2026-12-04 (`03_bot_parameters.md`, Decisions).

## Business objective, one question
**If the account loses more than the operator accepts, does the bot stop trading by itself, flat, and stay stopped
until the operator decides?**

## The words
| Word | Meaning | Example |
|---|---|---|
| **The account's highest value** | the highest total the account has had at an hourly check since the run's first start (restarts included) | starts 10,000; rises to 11,200: the highest is 11,200 |
| **The fall** | (highest − total now) ÷ highest | total 9,520 with highest 11,200: fall 15 % |
| **The stop fall** | the fall at which the bot stops; a field `stop_fall` in `portfolio.json`, a number between 0 and 1 (0.2 = 20 %); **absent: no safety stop** | `"stop_fall": 0.2`: the bot stops when the total reaches 8,960 (11,200 × 0.8) |

## The mechanism
1. **Every hour, after the account's total is read** (in `paper` and `live` the total Kraken reports, funding and
   fees included; in `backtest` and `mock` the simulated account's), the bot updates the highest value and computes
   the fall.
2. **When the fall reaches the stop fall:** a clean stop (every coin closed, one market order each,
   `02_stop_restart.md`), then the run is **marked stopped**: a file `stopped.json` in the run folder (the hour, the
   highest value, the total, the fall), and `summary.md` says "stopped by the safety stop".
3. **A run marked stopped refuses to start again.** Trading again is a deliberate act of the operator: a new run
   (`--run` a new name), possibly with a smaller size or another portfolio (`03_operations.md`, case 6).
4. **The fall is written every hour** to `fall.json` in the run folder (hour, total, highest, fall, stop fall), read by
   the host's fall alerts at 20 %, 30 % and 40 % (40 %: the safety stop acted, `06_live.md`) (topic 70, `04_hosting.md` D7; added 2026-12-07).
5. **The highest value is kept in the run folder** (`highest.json`, rewritten when it rises), so a restart after a
   crash or a manual stop does not forget it: a stop cannot be loosened by restarting.

**Why the account's total and not each strategy's record:** the operator's risk is the money on the account; the
records are the strategies' own simulated accounts, which must decide exactly as in their backtests (the risk gate
per record exists in the bot, `risk/portfolio_risk_gate.py`, and stays off for that reason).

**Why this cannot leak:** it reads only the account's total after the hour's decisions; it decides no position, it
only closes all of them.

**In `backtest` and `mock` run in parallel** (`--workers` above 1), each strategy's record is computed ahead through
the whole window: after a trip the account's files stop at the trip's hour, the records' files go on to the window's
end. Run hour by hour (one worker), both stop at the trip. The account, which is what the safety stop protects, is the
same either way.

## What it does not do
- **Money withdrawn looks like a fall.** Withdrawing 30 % with a 20 % stop fall would trip it. Rule
  (`03_operations.md`, case 10): to withdraw, stop the run, withdraw, start a new run. Money added only raises the
  highest value.
- Between two hourly checks the account is not watched: a crash inside an hour is caught at the next hour. Kraken's
  own liquidation (if positions exceeded the margin) is the last line; at size 1 v8 uses at most 70 % of the account
  (without coin scaling; `v8_24coins`, `06_live.md`'s file, has coin scaling on and the cap at 3: `06_live.md`, case 6).
- It does not choose the stop fall: a value, set by the operator.

## Built with it (from `03_operations.md`, small)
| What | Why |
|---|---|
| `SIGTERM` (a host's stop, a shutdown) handled like Ctrl+C: a clean stop | case 2: today a host's stop leaves positions open |
| A lock file in the run folder: a second process of the same run is refused | case 14: two processes would trade against each other |

## The proof (before merging)
| Test | Fixed input | Expected |
|---|---|---|
| A. Nothing changes | the size's proof run (`size_proof/`, v8 12 coins, window w30) without `stop_fall` | every file identical to the run before the change (allowed: `session.json`'s time and commit) |
| B. It triggers | the same run with a `stop_fall` below the run's measured worst fall | the stop at the first hour the fall reaches it, every coin closed that hour, `stopped.json` written; a restart refused |
| C. It does not trigger | a `stop_fall` above the run's worst fall | every file identical to A |
| D. Refusal | `stop_fall` 0, 1, −0.1, "x" | refused at start, the cause named |
| E. `SIGTERM` and the lock | a `paper` run on the simulated clock (the stage 2 test) sent `SIGTERM`; a second start of the same run while the first holds the lock | a clean stop; the second refused |

## The proof, run (2026-12-04; `safety_stop_proof/safety_stop_proof.py` runs, `compare.py` compares, `result.json`)
The size's proof run (v8, 12 coins, window w30, 180 instances, 10,000 USD); its worst fall in the window: 3.9 %.
| Test | Result | Verdict |
|---|---|---|
| A. without `stop_fall`, against the same run before this change | 199 of 201 files identical; differ: `session.json` (start time, commit), `summary.md` (run's name) | pass |
| B. `stop_fall` 0.01 | tripped at 2025-09-22 01:00, the first hour the account's fall reached 1 % (1.04 % below its highest, 10,140.37); every hour before identical to A; at that hour every coin's target 0 and every position 0 after the closing orders; `stopped.json` written; `summary.md` says so | pass |
| C. `stop_fall` 0.05 (above the worst fall) | 198 of 201 files identical to A; differ: the run's copy of `portfolio.json` (it carries `stop_fall`), `session.json`, `summary.md`; added: `highest.json` | pass |
| D. refusals | `stop_fall` 0, 1, −0.1, "x", true, null refused, the cause named (tests) | pass |
| E. `SIGTERM`, the lock, `paper` | a `paper` run sent `SIGTERM` stops cleanly and removes its lock; a lock held by a live process refuses a second one, a dead one's is taken over; a `paper` run trips at the expected cycle and its restart is refused (tests) | pass |
| Suites (2026-12-04, after the size and the safety stop) | bot: **1,733 passed, 16 skipped, 0 failed** (stage 2: 1,723 and 8; +18 new tests on the size, the safety stop, the lock and `SIGTERM`; 8 more skipped in this container: local data files absent here (Binance and Kraken caches, funding fixtures) and old commits beyond the shallow clone; none touches `live/`; the three live test files: 39 of 39 passed); the cards' suite: 338 passed | pass |

## Decisions
| Date | Decision | By | Why |
|---|---|---|---|
| 2026-12-07 | The live tool (`live/tools/portfolio_from_research.py`) writes `stop_fall` = the accepted fall (0.40 by default, `--accepted-fall`) with the sizing factors, and `max_leverage` (3, topic 70); `--no-coin-scaling`: neither | the operator ("yes", through the hosting session) | one decision: the fall the operator accepts sizes the portfolio and stops it; a file written again no longer loses them (topic 70) |
| 2026-12-04 | Built as specified, with `SIGTERM` as Ctrl+C and one process per run | the operator | "Please implement the changes then" (after `03_operations.md`) |
