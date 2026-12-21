# comparison: one measure of a subject, split, against a baseline, with its expected outcomes read by rule

**Status: built 2026-12-10 (topic 72, notion B); the proof's reading: `validation/reading.md`.** Function card
(`../../HOW_WE_DESIGN_A_CARD.md`, adapted as `../../orchestration/README.md` says for a code-only function: no model
call, so the AI section says why it has none). The definition it implements is `../../common/comparison.md`; the
contract (command line, JSON keys) is `helper/compare.py` (its docstring; `read_spec`, `DEFAULTS`).

## Business objective, one question
**Is a result different from what would have happened otherwise, where, and is the difference more than chance?**
(`common/comparison.md`.) One standard function answers it for any reading the operator asks: the twelve
measures made by hand on 2026-12-09 are each one specification of it. No step of today's chain runs a specification;
the facts, the why and the judge (`../check/`) import its functions (`falls_of`, `market_regime_prev`, `sources_of`).

## Input
- **A specification** (`SPEC.json`, the keys of `read_spec`): subject, portfolio, measure, split, filter, baseline,
  parts, period_split, test, seed. An `expected` key is accepted and ignored: the expected outcomes are the plan's
  (`common/comparison.md`, 2026-12-10).
- **The records it reads** (nothing else; it runs no backtest and changes nothing):
  - the portfolio file (default the live one, `trading-bot/portfolios/v8_24coins/portfolio.json`) and its research
    version's records, through `common/portfolio_book.py` (`Book`);
  - the strategies' trades: the engine's `trade_diagnostics.json.gz` of each strategy's records (loose or in the record's `periods.zip`, `common/record_files.py`), the same records and
    coins `Book` reads (first source holding the coin: common records, then the final test's);
  - the coins' price files `trading-bot/local_data/kraken_<COIN>USD_<bar>.csv` (closes, highs, lows);
  - the test windows `04_backtest/windows/research_2016.json`; each strategy's category (`analyse_portfolio.category_of`).

## Output
One file, `RESULT.json` (`--out`), the same bytes for the same specification on the same records (no clock, no
randomness without the seed). Printed: the run time (not in the file, so the file stays the same).

## How to call it
```
VENV_PYTHON reasoning/comparison/helper/compare.py SPEC.json --out RESULT.json
```
On another interpreter it refuses, or starts again under `--python VENV_PYTHON` (`common/pinned_environment.md`). An
invalid value is refused (exit code 2) with the list of allowed values, before anything is read.

## What a comparison is
(`common/comparison.md`, unchanged.) One measure of a subject, split by fixed dimensions, set against a baseline, on
stated parts of the history, with its expected outcomes written before it is read. Here, the words made exact:

| Word | How it is computed |
|---|---|
| **A strategy's part of a portfolio day** | the day's portfolio return (`Book.daily`: the mean over the day's coins of the sum over strategies, after the venue's units and measured costs) split exactly by strategy and coin: per (coin-day, strategy), weight × multiplier × (record return + the engine's cost added back on its traded share), × the coin's rounding ratio, minus its traded share × the ratio × the coin's measured cost, ÷ the day's number of coins. The parts of a day sum to `Book.daily` (checked in every result, `checks`). Ported from `runs/worst_falls/worst_falls.py` (`Book.parts`, branch measure-worst-falls) onto `common/portfolio_book.py`'s `Book` |
| **A strategy's position** | weight × its position at the previous close × multiplier ÷ the day's coins, in absolute value (the same frame as its part) |
| **subject `portfolio`** | one member, `portfolio`: its daily series in a cell = the sum of the parts in the cell, per day |
| **subject `strategies`** | one member per held strategy (its short name, `portfolio_book.short`): its daily series in a cell = its parts in the cell, per day (days on which its records have a return) |
| **subject `trades`** | one member per strategy and side (`001-01.a1.c1 long`): its trades in the cell (by entry). A trade: one engine trade of the strategy's records on the portfolio's coins, deduplicated on (coin, side, entry time). `realised` = the engine's `realized_return` (%, before fees); `best_gain` = the best close reached after the entry bar up to the exit bar, in the trade's direction, from the entry price (%), from the price file of the strategy's bar. Ported from `runs/move_kept/move_kept.py` (`excursions`, branch measure-move-kept) |
| **measure `mean`** | days: the mean daily value; trades: the mean `realised` per trade |
| **`sharpe`, `calmar`, `worst_fall`, `return`** | on the cell's daily series, its days in order (`portfolio_book.measures`; `return` = chained); days not in the cell are left out, not set to 0 |
| **The days split** | the split values that name days: `period`, `year`, `window`, `market`, `market_regime` (and its elements), `fall`. The others (`coin`, `coin_regime`, `coin_age`, `side`, `strategy`, `source_of_return`) name parts of those days |
| **`share_of_losses`** | on the days split, per row (member × the other split values): its summed part ÷ the summed losses of the rows that lost there (0 for a row that gained); beside it, `share_of_positions` = its summed position ÷ all rows'. So `fall` × `coin` gives each coin's share of the fall's losses. All coin-days count, flat at the previous close included (a 1-hour strategy's day trades) |
| **`correlation`** | days: a member's daily series with the subject's daily return on the days split (all members, every other split value), on their common days; with baseline `holding`, with the member's holding series instead (the `baseline` column is then empty); with `other_part`, from against before. None under 3 common days |
| **`best_gain`** | trades: the mean `best_gain` per trade |
| **`kept`** | trades: Σ realised ÷ Σ best_gain over the cell's trades (a best_gain under 0 counts 0) |
| **split `period`** | `before` / `from` the `period_split` date |
| **`year`, `window`** | the calendar year; the test window w1-w32 (`research_2016.json`) |
| **`market`** | the window's holding return: `up` above 0, `down` below; holding = the portfolio's coins held equal weight on its coin-days (each coin's close-to-close return, the mean over the day's coins, chained over the window): `update.holding`'s definition on the version's coin-days |
| **`market_regime`** | `regime.coin_regime` on the equal-weight index of the portfolio's coins, at the previous close (ported from `runs/market_regime_check/market_regime_check.py`, `market`); `market_regime.trend` and `market_regime.agitation` read one element |
| **`coin_regime`** | the coin's own regime (`regime.bar_states`, daily, the standard method) at the previous close; `.trend`, `.agitation` one element |
| **`strategy`, `coin`, `side`** | the strategy's short name; the coin; the side of the position at the previous close (`long`, `short`, `flat`) or the trade's direction |
| **`source_of_return`** | the strategy's category (`idea_category.md`): `trend`, `reversal`, `seasonality`, or `none named`; a strategy with two sources is in both cells (the cells then do not add up) |
| **`fall`** | the portfolio's 5 deepest falls (`portfolio_book.falls`): `fall 1` to `fall 5`, each from the day after its peak to its trough; every other day `outside`. For trades: the entry day |
| **`coin_age`** | `old`: coins whose daily price file starts before 2022-01-01; `new`: the others |
| **`bars_held`** | trades only: `1`, `2`, `3 to 5`, `6 or more` bars from entry to exit (a trade without a price bar has none) |
| **filter `coins: old`** | the `old` coins of `coin_age` |
| **filter `period`** | `all`, or only the days `before` / `from` the `period_split` date |
| **baseline `holding`** | portfolio and strategies: the same coin-days held equal weight (the mean over the member's coin-days in the cell of each coin's close-to-close return, per day), with the same measure; none for `share_of_losses` |
| **`random_entry`** | trades only: the same coin, side and bars held, entered at a random bar of the same test window, 5 draws (their mean), from the bar's close, no fees, `seed` fixed (ported from `move_kept.py`, `placebo`) |
| **`other_part`** | the measure from `period_split` on, set against the same cell and member before it |
| **parts `choose` / `judge`** | the tables are computed twice, once on each range (the falls ranked within each); the reader selects on `choose` and reads `judge` unchanged |
| **test `sign_across`** | in each cell, the members whose measure is lower than their baseline (than 0 with no baseline) against higher; two-sided binomial sign test, ties left out (ported from `runs/expiry_17/expiry_17.py`, `sign_test`, branch test-expiry-17) |
| **test `difference`** | in each cell, the mean of the observations (days, or trades) against the baseline's (the holding day, the random entry, the days before `period_split`, or with no baseline the subject's observations outside the cell); t with a standard error clustered by day (`clustered_diff`, ported from `runs/rise_breaks/rise_breaks.py`, branch measure-rise-breaks). For `kept`, the observations are `realised` |
| **days, members, episodes** | every row says on how many days, members and separate stretches of consecutive days (trades: entry days) it rests |

## The fields of the result (three lines each)
- **`spec`**: the specification as read, defaults filled.
  - For: what was asked, beside what was found. Used by: the reader. Without it: a result without its question.
- **`tables`**: `{"all": ...}` or `{"choose": ..., "judge": ...}`; each `{"rows": [...], "tests": [...]}`. A row: the
  split's values, `member`, `measure`, `baseline`, `difference`, `days`, `episodes`, `members` (in the cell), and per
  measure `share_of_positions` (share_of_losses) or `trades`, `baseline_trades` (trades). A test: the cell's values and
  `lower`, `higher`, `ties`, `higher_share` (higher ÷ (lower + higher)), `p` (sign_across) or `difference`, `t`, `n`, `clusters` (difference).
  - For: the numbers, taken apart. Used by: the reader. Without it: a reading by impression.
- **`checks`**: the parts' sum against `Book.daily` (largest difference), trades without a price bar, coin-days
  without a regime.
  - For: visibility. Used by: the operator. Without it: a silent gap.

**The proof's expected outcomes** are kept in its specifications (written before it ran) and read by
`validation/check_expected.py` (`compare.read_expected`): `{"outcome", "when": [{"in": "rows"|"tests", "where":
{split values, "member"}, "column", "op": <|<=|>|>=|==|within, "value"}]}`; met when every condition holds.

## Storage and naming
```
reasoning/comparison/
  card.md                      this card
  helper/compare.py            the function; helper/test_compare.py its tests (hand-made records, seconds)
  validation/check_expected.py reads the proof's expected outcomes on its results
  validation/specs/P1..P4.json the proof's specifications; validation/proof/ their results; validation/reading.md
  <campaign>_run/H001.json     a campaign's results, one per hypothesis (written by the earlier designs' cycle; no step writes here today)
```

## The AI
None: a comparison is arithmetic on records; a model would add cost and drift, nothing it can compute better.

## Quality criteria
- It reproduces the hand-made measures of 2026-12-09 it replaces (below).
- Every number has its counts (days, members, episodes); every outcome is read by its rule.
- Same specification, same file. An invalid value is refused with the allowed list.

## Done when (written 2026-12-10 before any proof ran; specifications in `validation/specs/`)
| Proof | Specification | It must show |
|---|---|---|
| **P1** market regime | portfolio, `mean`, split `market_regime.trend` × `period` (2022-01-01), baseline `holding` | `runs/MARKET_REGIME_CHECK_RUN.md`'s table to 0.1 bps: rising +16.1 / +3.8, choppy +11.4 / +18.9, falling +9.7 / +3.9 bps a day before 2022 / from; days 1,465 / 482, 264 / 327, 445 / 881. The holding column near the market's +78.9 / -5.8, +28.3 / +15.0, +13.6 / -0.4 but not equal (holding is on the portfolio's coin-days, the market index on every coin's data) |
| **P2** worst falls | strategies, `share_of_losses`, split `fall` | fall 1 = 2025-07-23 to 2026-05-17 (299 days); 001-01.a1.c1 about 26 % of the losses on 12 % of the positions, 018-05.b1 about 24 % on 15 % (`runs/WORST_FALLS_RUN.md`, not on this branch). The positions exactly (same definition); the losses within 3 points: the run counted only coin-days held at the previous close, this function counts every coin-day (018-05 is a 1-hour strategy) |
| **P3** expiry on the live 15 | strategies, `sharpe`, split `market`, baseline `other_part` 2022-01-01, test `sign_across` | a new reading. Expected (before reading, as EXPIRY_17's E1-E3): down windows: at least 12 of 15 lower from 2022, p < 0.05; up windows: not significant (p ≥ 0.05). v21's numbers (16 of 17, p 0.0003; 11 of 17, p 0.33) are **not reproduced**: they measured each strategy alone on its own coins (weight 1); a strategy's share of the portfolio is another frame, and v21 is not a portfolio file `Book` reads. Untested, said |
| **P4** move kept | trades, `best_gain`, baseline `random_entry`, split `market` × `period`, test `sign_across`, seed 0 | a new reading on the live 15 (both sides: up to 30 strategy-sides). Expected as v21's headline: down windows before 2022, most strategy-sides above random (v21: 16 of 21); from 2022 about half (v21: 10 of 21) |
| Tests | `helper/test_compare.py` | hand-made records: each split, baseline and test gives the number computed by hand; the same specification gives the same bytes; an invalid value is refused naming the allowed values. Under 10 seconds |
| Run time | each proof | recorded; any specification over a minute is said (a specification may be run often) |

**Status (2026-12-10, `validation/reading.md`): met.** P1 reproduced exactly (12 of 12 conditions). P2: positions
exact, losses 24.5 % and 22.5 % (the run's 26 / 24 when only coin-days held at the previous close count, as
predicted); its "299 days" condition was mis-copied (299 calendar days, 296 days with a return). P3: E3 met, down
windows 13 of 15 lower (p 0.0074), up 10 of 15 (p 0.30). P4: down windows 18 of 19 strategy-sides above random
before 2022, 10 of 20 from 2022. Tests: 43 passed in 0.6 s. Run times 13 to 24 s; same bytes on rerun.
**Additions of 2026-12-10** (designer: `coin_age`, `bars_held`, filter `period`, `correlation`; `expected` ignored;
shares on the days split): 51 tests pass (2026-12-17); P1-P4's tables byte-identical after them; the diagnosis set's 12
specifications and 3 using the additions run on the records in 10.6 to 18.2 s (`validation/reading.md`, addendum).

## Open (for the operator)
- **The element of a regime split.** `common/comparison.md` lists `market_regime` and `coin_regime` but the 2026-12-09
  table split by trend only. Built: `market_regime.trend` / `.agitation` (and the same for `coin_regime`). Proposed
  wording for `comparison.md`'s split row: "`market_regime` ..., or one element of it: `market_regime.trend`,
  `market_regime.agitation`; the same for `coin_regime`".
- **A member with few trades** counts in `sign_across` like any other (no minimum: not in the definition). MOVE_KEPT
  counted strategy-sides with at least 30 trades. If the operator wants a minimum, it belongs in the definition
  (`comparison.md`, test row), not in this code.
- **`expected`**: settled by the designer (2026-12-10): the outcomes are the plan's; the tool ignores the key.
- **`correlation` with a split naming no days** (e.g. `strategy`): read against the subject's whole day, not the cell
  (with itself it would be 1). Said here; the definition says "with the subject's".

- **A day's portfolio coin-days without a trade file.** 29 strategy-coins have returns but no
  `trade_diagnostics.json.gz` (026-03 on 11 coins): the `trades` subject misses them, counted in `checks`. Rebuilding
  those diagnostics would need the engine (not done: no backtest tonight).
- **Each call reads the portfolio's records again (about 10 s).** Fine for tens of comparisons; for hundreds,
  a cache of `Book` per portfolio file is the change (not built: not asked).

## What this function does not do
It does not change what trades, choose a strategy, write an idea or judge a hypothesis.
