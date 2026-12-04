# Night fix (2026-12-04): rule 2 reads the unrounded return (1); the need reads the coin's daily regime (2) (written before the measure)

**Asked by the designer (2026-12-04, overnight, unattended), for the operator's 9:00 Paris reading:** test two fixes
of defects the night test revealed (`NIGHT_TEST_ENTRY_DAY_BOX_RUN.md`, "Recommendation", topics (1) and (2)). On
branch `night-fix-rounding-regime-source` (from `night-test-entry-day-box`) only: **nothing is adopted** (merging is
the operator's go). Nothing in `trading-bot/`, no new version in `combine/portfolios/` and no file in
`portfolio_analysis/<v>/` (test outputs under `runs/night_fix_rounding_regime_source/`), never the final coins, no
backtest, no model call.

## Purpose
**Defect 1, rounding decides.** Rule 2 ("a return above 0 in each box", `combine/card.md`) reads the box's mean daily
return after it was rounded to 5 decimals for the file (`update.py:100`, `cells`): a box earning +0.037 bps reads 0.0
and fails (006-04.g1 under the night test's convention (c)). **Business rule: a decision reads the unrounded value;
rounding is for display only** (a file a person reads). Fix it so, once, everywhere a decision in `combine` reads a
stored rounded number, and measure whether any candidate's pass/fail changes **on today's convention** (no (c)).

**Defect 2, the need moves with the books.** The direction's need of a box (`common/direction.md`) places each of the
portfolio's coin-days in a box by the coin's regime at the previous close; the code takes that regime from **the first
book that has the coin-day** (`analyse_portfolio.py`, `holding_by_coin_day`, `c.drop_duplicates(["coin", "day"])`).
An hourly or 4-hour book reads the regime at its own bar size (by the regime's contract, `regime.md`, "Other bar
sizes"; item 8 of the night test: 77.5 % and 81.2 % of their coin-days agree with the daily regime), so the need moves
when books come and go (rising agitated long 200.5 -> 172.5 points in the night test, the market unchanged).
**Business rule: the need of a box is about the coin, not about a book: a coin-day's regime, for the need, is the
coin's DAILY regime at the previous close (the regime contract's daily calculation), whatever books exist.**

## The fixes (one rule each)
- **(1)** The box reader's rows stay unrounded in memory; every decision reads them so; the rounding to 5 decimals is
  applied only where the rows are written to a file (`boxes.csv`). Places, found by reading every rounding and every
  stored number read back in `combine/helper/` (listed in the results with each one's status).
- **(2)** The need's coin-day regime = the coin's regime at the previous day's close by the contract's daily
  calculation (`regime.bar_states(coin, "1d")`, the standard method, the coin's daily price file), read in one place
  (`boxes.py`); the supply is unchanged (each book's contributions, `contribution.md`). Wording proposed for
  `common/direction.md`'s "A coin-day's box" (the operator adopts it or not).

## Words
- **A candidate**: a v8 (122) or v11 (129) candidate (`portfolio.json`, `candidates`), read on its common record.
  **The latest version is v11**: the register's candidates today are v11's 129 and the rules are v11's (`update.py`
  would build no new version; checked 2026-12-04).
- **Pass/fail at rule 2**: the candidate is admitted by rule 2 (step 5 confirmed, a return above 0 in each box rule 1
  places it in).
- **The need**: `analyse_portfolio`'s need per box (12 boxes), in points; **the ranking**: `target_box.ranking` (score
  / (1 + failed tries), the tries read tonight); **the loop's first target**: the ranking's first box with a score
  above 0 (`target_box.ranked_boxes`, what `research_loop`'s conductor and `auto` take).
- **Stable**: the regime the need reads on a coin-day does not depend on the version's books; the need changes
  between two versions only through the coin-days the versions trade (their union), never through which book is first.

## Expected outcomes
| # | Outcome | Shown by | What it would mean |
|---|---|---|---|
| R1 | No candidate of v8 or v11 has a box return in (0, 0.5e-5) on today's convention: no pass/fail changes; v8 and v11 rebuilt with the fix give the same files as before it, byte for byte | rule 2's list read unrounded vs rounded; the rebuild's files compared | the fix moves only the rounding's place; adopt it as a rule (a decision must not depend on a display) |
| R2 | One or more candidates pass with the fix (a positive box under 0.05 bps) | the same list | the rounding decided today: named, and the portfolio rebuilt and compared |
| R3 | (Only fails can flip: rounding cannot make a negative mean read above 0.) No candidate goes from pass to fail | the list | a check of the reasoning |
| N1 | The need changes on the coin-days an hourly or 4-hour book is first for (daily books read the daily regime already); a few points per box | the need, box by box, before/after, v8, v11 | the fix's size |
| N2 | The ranking's first box (the loop's first target) stays **choppy agitated, long** on v8 and v11 (57.1 vs 22.2 tonight: a wide gap) | the ranking before/after | the target does not move; the fix is a correction of the reading, not of the direction |
| N3 | The target moves | the same | a change of direction for the loop: named |
| S1 | With the fix, every coin-day's need regime is the same in every version that holds it (v8, v10, v11, v8 rebuilt with (c), v11 minus each of its books in turn): 0 coin-days differ; and on the coin-days two versions share, their need per box is identical | the stability check | the need no longer depends on which books are in |
| S2 | Before the fix the same check shows coin-days whose regime differs between versions | the same, on today's code | the defect, counted |
| X1 | (To name, not to fix) With (2), on an hourly book's coin-day the need's box (daily regime) and that book's supply box (its own regime) can differ: need and supply no longer read every coin-day in the same box | the count of contributions whose group differs from the daily box | item 8's open question (should the supply also read the daily regime?), the operator's |

## Method
`runs/night_fix_rounding_regime_source/` (scripts and outputs). Code changed (shared code under `steps_cards/`, not
`trading-bot/`): `combine/helper/update.py`, `combine/helper/boxes.py`, `combine/helper/combine.py` (if a place is
found there), `portfolio_analysis/helper/analyse_portfolio.py`; tests beside each.

## Results
(to come)
