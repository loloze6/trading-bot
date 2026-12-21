# The size: one number that multiplies every position

(Mechanism 1 of stage 3, `03_bot_parameters.md`. Words: `02_slice.md`, `02_target_per_coin.md`.)
Status: **built** (2026-12-04, the operator's go "Yes go, build the size"); its proof below. Merged into master 2026-12-04 (`03_bot_parameters.md`, Decisions).

## Business objective, one question
**How does the operator trade the research's portfolio bigger or smaller than the research did, with every strategy
still deciding exactly as in its backtest?**

## The words
| Word | Meaning | Example (account 10,000 USD, 20 coins, a strategy of weight 0.1) |
|---|---|---|
| **The size** | one number, the same for the whole portfolio, that multiplies the money each strategy trades. 1 = as in the research | size 1: the strategy trades 0.1 × 10,000 ÷ 20 = 50 USD on each coin; size 0.5: 25 USD; size 2: 100 USD |

Not to be confused with **a record's scale** (stage 2): the number of real coins per coin of a strategy's record,
set every day at 00:00. The size enters that scale; it is not a new step.

## Why one number is enough
In the research, a portfolio's gains and falls grow in proportion to the money put on each position: twice the money,
twice the daily return, about twice the worst fall. The research already reports a portfolio "at a 20 % worst fall"
by multiplying all its positions by one number (v8: × 3.15). The size is that number, given to the bot.

## The mechanism
- **Today:** a strategy's real money on a coin = weight × account ÷ N (`live/portfolio.py`, `scale`).
- **With the size:** = **size** × weight × account ÷ N. One multiplication, in that one function; everything after it
  (the coin's target, the order, the rounding to Kraken's step) is unchanged.
- **The strategies' records are not touched:** each strategy still decides on its own record of 1,000 USD, as in its
  backtest. Only how many real coins follow each record changes. So the decisions are identical at any size.
- **Where it is written:** a field `size` in `portfolio.json`, beside `coins` and `strategies`:
  ```json
  {"size": 1, "coins": ["BTCUSD", "..."], "strategies": ["..."]}
  ```
  **Absent means 1**, so every portfolio folder written so far runs exactly as today.
- **Refused at start:** a size that is not a number above 0 (with the other causes, `02_portfolio_config.md`).
- **To change it:** a new run (`--run` a new name). A run keeps the copy of `portfolio.json` it started with and
  refuses a different one at restart (stage 2's rule); so a run's records always have one size.
- **Recorded:** the size in the run's `summary.md` and in `scales.csv` (the scale already includes it).

## What it does not do
- It does not check that Kraken accepts the positions. At size 1 v8 uses at most 70 % of the account (measured,
  `03_bot_parameters.md`, without coin scaling; `v8_24coins`, `06_live.md`'s file, has coin scaling on and the cap at 3); above about 1.4, the positions can exceed the account and need Kraken's margin. An order
  Kraken refuses (for margin or anything else) is handled in `live` mode (mechanism 3).
- It does not choose the size by itself: since 2026-12-07 the size is **computed**, see below.

## The size computed from the accepted fall (2026-12-07)
The operator's go ("1 and 2", 2026-12-07): the size is no longer a number chosen by hand. It is the **max drawdown
factor** (`strategy_designer_v2/steps_cards/common/sizing.md`, multiplier 4):
- **size = the accepted worst fall ÷ (2 × the portfolio's worst fall over its research history, at the coin factors
  and the correlation factor, on the coins traded)**. The 2 is the planning margin: on the final coins the worst fall
  was 1.7 times the research's.
- **Who computes it:** the live tool that writes the portfolio folder, `trading-bot/live/tools/portfolio_from_research.py`.
  It calls the research's helper (`orchestration/combine/helper/sizing.py`, `for_version`) with the coins given and
  the accepted fall (`--accepted-fall`, default 0.40), and writes `size` with the `coin_scaling` block
  (`03_coin_scaling.md`) and `sizing_source` (the version, the helper's commit, the accepted fall, the worst fall).
- **`--no-coin-scaling`:** writes neither, so the file is exactly as before (size 1 by its absence).
- **v8 on v8_20coins' 20 coins** (`portfolios/v8_20coins_sized/`): worst fall at the factors 13.64 %; size = 0.40 ÷
  (2 × 13.64 %) = **1.4664** (the helper divides by the unrounded fall; 1.4663 from the rounded one).
- The bot itself is unchanged: it reads `size` as before.

## The proof (before merging)
| Test | Fixed input | Expected |
|---|---|---|
| A. Nothing changes | a `backtest` run on v8's 12-coin folder (`portfolios/v8_12coins`), window w30, before the change; the same after the change, without `size` and with `size: 1` | every file identical (the three runs) |
| B. The size works | the same run with `size: 0.5` | every strategy's record identical to A (same decisions); every scale exactly half; every target half, within one step; the account's gain about half before costs |
| C. Refusal | `size: 0`, `size: -1`, `size: "x"` | refused at start, the cause named |
| Suites | the bot's tests | all pass as before (1,723 passed, 8 skipped), plus the new tests |

## The proof, run (2026-12-04; `size_proof/size_proof.py` runs, `size_proof/compare.py` compares, `size_proof/result.json`)
One window (w30), 15 strategies × 12 coins = 180 instances, 10,000 USD, about 5 minutes per run.
| Test | Result | Verdict |
|---|---|---|
| A. without `size` | 199 of 201 files identical; differ: `session.json` (start time, commit), `summary.md` (run's name, "size 1" added) | pass |
| A. `size: 1` | 198 of 201 identical; the third: the run's copy of `portfolio.json` (it carries `"size": 1`) | pass |
| B. `size: 0.5` | 180 of 180 records identical (the same decisions); every scale per USD of the account's total exactly half (0.5 to 0.5); every target per USD of total half (largest gap 6e-17); gain after costs 49.77 against 90.41 USD | pass |
| C. refusals | `size` 0, −1, "x", true, null refused, the cause named (tests) | pass |
| Suites (2026-12-04, after the size and the safety stop) | bot: **1,733 passed, 16 skipped, 0 failed** (stage 2: 1,723 and 8; +18 new tests on the size, the safety stop, the lock and `SIGTERM`; 8 more skipped in this container: local data files absent here (Binance and Kraken caches, funding fixtures) and old commits beyond the shallow clone; none touches `live/`; the three live test files: 39 of 39 passed); the cards' suite: 338 passed | pass |
Two expectations of the card were corrected after the first comparison, not the code: the scale and the targets are
half **per USD of the account's total** (the total itself drifts: half the positions earn about half), and `size: 1`'s
copy of `portfolio.json` differs from a copy without the field.

## Decisions
| Date | Decision | By | Why |
|---|---|---|---|
| 2026-12-04 | The size as specified: a field `size` in `portfolio.json`, 1 when absent, multiplying every strategy's real money | the operator | "Yes go, build the size" |
| 2026-12-07 | The size is the max drawdown factor, computed from the accepted fall by the live tool (`portfolio_from_research.py`, `--accepted-fall`, default 0.40); `--no-coin-scaling` writes the file as before | the operator ("1 and 2"), through the designer session | the risk set from the worst fall the operator accepts, not a number chosen by hand (`common/sizing.md`) |
