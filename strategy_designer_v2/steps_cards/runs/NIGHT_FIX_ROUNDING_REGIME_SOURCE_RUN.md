# Night fix (2026-12-04): a rule reads the unrounded number (1); the need reads the coin's daily regime (2) (purpose and expected outcomes written before the measure)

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
(2026-12-04, about 02:00 Paris.) Every number is in a file of `runs/night_fix_rounding_regime_source/` (scripts
beside). **Outcomes that happened: R1 and R3 (rounding flips no candidate today), N1 only where books leave (none of
v8, v10, v11 moves), N2 (the target does not move), S1 and S2 (stable after, not before), X1 (named).** One finding
beyond the plan: the same defect in two more places (step 11's `ready`, step 12's bar), fixed by the same rule.

### Fix (1): every place in `combine` where a decision read a rounded number
| # | Place | The decision | What it read | Fixed so |
|---|---|---|---|---|
| 1 | `update.py:100` (`cells`), read by `select` | rule 2 per box, for step 10 (`update`, `build`) and A8 (`addition.py`) | the box's return rounded to 5 decimals | `cells` returns the box reader's rows unrounded (`boxes.table`); rounded only where `build` writes `boxes.csv` (`boxes.for_file`) |
| 2 | `boxes.py:92` writes `../boxes.csv` rounded; `combine.py:163` (`main`) read that file | rule 2 for the versions built by `combine.py` (v1, v2, v2b) | the file's rounded return | `combine.main` reads `boxes.table` in memory; `boxes.py` writes the file through `for_file` (the same file) |
| 3 | `combine.choose`'s log line ("does not earn in its box ... <return>") | none (display) | - | shows the value rounded (`boxes.shown`), so `left_out` reads as before |
| 4 | `update.py:173` (`measure`) | **step 11's `ready`** (the gate of the final test) | the Sharpes rounded to 3 decimals (`combine.stats`) | `ready` compares `combine.sharpe` (unrounded); the file shows the rounded ones as before |
| 5 | `final_test.py:114` (`bar_met`) | step 12's workflow bar (information) | the stored Sharpes rounded to 3 decimals | reads step 11's unrounded verdicts (`ready`, `above_0`), taken out before the file is written, as `ready` always was |
Read and not changed: every other rounding in `combine/helper/` is a measure shown in a file (Sharpe, yearly, worst
fall, overlap, the 20 %-fall scale and return): no rule reads them. Outside `combine` (not in the brief): the
direction's ties and ranked scores are to the hundredth **by its definition** (`common/direction.md`, "ties ... to the
hundredth of a point, as recorded"; `target_box.by_money`, `ranking`): a rule written that way, not a display read
back; noted, not changed.

**Rule 2 on today's convention, unrounded against rounded** (`rule2_rounding.py`, `rule2_rounding.json`; the 133
candidates of v8 and v11 together, 472 placements):
| | v8 (122 candidates) | v11 (129) |
|---|---|---|
| Pass rule 2, the rounded return (today) | 89 | 92 |
| Pass rule 2, the unrounded return (fix) | 89 | 92 |
| Flips | **0** | **0** |
The one placement inside the rounding's band (|return| < 0.05 bps): night4_volumehour 028-04.b1 (1h), falling
agitated long, **-0.0064 bps**: negative, it fails either way (R3: rounding can only fail a tiny positive box). The
closest positive boxes: 034-01 rising agitated short +0.092 bps, 020-03.b2 falling agitated long +0.183, 006-04.g1
falling agitated long +0.617: all above the band. (006-04's +0.037 was under the night test's convention (c), not
today's.)
**Step 11's `ready` and step 12's bar:** every version's Sharpe is far from holding's (v3 to v11: 1.914 to 2.161
against 1.058; v8's final test 1.479 against 0.375): no verdict can move by 0.0005. **No flip anywhere.**

### Fix (2): the need's regime, and the stability check
(`stability.py` run on the code before the fix and after it, `stability_before.json`, `stability_after.json`;
`direction_compare.py`, `direction_compare.json`.) Nineteen sets of books, all on the same 55,782 coin-days (every
set trades the same coins and days: two daily books cover nearly all of them): v8, v10, v11 (the latest: no candidate
since), v8's 13 books left by the night test's (c) (v8 without its two daily books 074-01.b1.d2 and 011-01 ...b1), and
v11 minus each of its 16 books in turn.
| | Before the fix | After |
|---|---|---|
| Distinct need tables over the 19 sets | **2** | **1** |
| Coin-days whose need regime differs from v11's, in the set that differs most | **1,961** (v11 minus 074-01.b1.d2; v8's 13) | **0** in every set |
| v8, v10, v11: coin-days whose need regime changes with the fix | - | **0** (their first book on each coin-day is a daily book: it reads the daily regime) |
| The supply, every box, every set | - | unchanged (the fix does not touch the contributions) |
The need where it moved (v8's 13 books, today's contributions; points, every window):
| Box (long; short is its opposite) | Before | After = v8 = v10 = v11 |
|---|---|---|
| rising calm | 71.17 | **105.11** |
| rising agitated | 172.46 | **200.49** |
| choppy calm | 29.90 | **50.21** |
| choppy agitated | 77.31 | **77.10** |
| falling calm | -6.26 | **-1.12** |
| falling agitated | 75.40 | **72.68** |
(The night test's 200.5 -> 172.5 is the second line: with the fix it stays 200.49. The old code also left 280 more
coin-days unknown there, 16,829 against 16,549: an hourly book's regime is unknown longer, its history counted in
hours.)

**The direction** (the ranking: score / (1 + failed tries), the tries read tonight; the loop's first target: the
ranking's first box above 0):
| Version | Before: first target, ranked score | After | Second (before -> after) | By the money alone |
|---|---|---|---|---|
| v8 | **choppy agitated, long** 57.06 | **choppy agitated, long** 57.06 | falling agitated, long 22.23 -> 22.23 | rising agitated, long (166.63) both |
| v10 | the same as v8 | the same | the same | the same |
| v11 (latest) | the same as v8 | the same | the same | the same |
| v8's 13 books | choppy agitated, long 53.65 | choppy agitated, long 53.44 | 23.24 -> 22.34 | rising agitated, long both |
| v11 minus each book (16) | choppy agitated, long in all 16 | the same in all 16 | at most 0.9 points apart | the same |
**The loop's first target does not change anywhere.** The stability, v10 -> v11 -> latest: v10 and v11 hold the same
16 books (v11 adds 3 candidates, none admitted), the latest is v11: the need is the same table before and after the
fix (on every coin-day a daily book comes first there). The defect shows when the daily books that come first on
a coin-day leave and an hourly or 4-hour book is next (v11 minus 074-01.b1.d2, and v8's 13: 1,961 coin-days); after the fix, removing any of the 16
leaves the need unchanged to the hundredth.

### X1: need and supply on different boxes for 4-hour and hourly books (named, not fixed)
(`x1_supply_box.py`, `x1_supply_box.json`, v11.) With the fix, the need reads every coin-day in the coin's daily
regime; the supply keeps each book's contributions in its own box (`contribution.md`).
| Bar | Contributions in a box | In a box whose regime differs from the coin's daily one | Their supply (points) | Supply in boxes (points) |
|---|---|---|---|---|
| 1d | 70,999 | **0** | 0.00 | 119.45 |
| 1h | 13,055 | 2,287 (17.5 %) | +4.73 | 22.96 |
| 4h | 5,149 | 740 (14.4 %) | -0.35 | 12.14 |
So 4.4 points of 154.6 of supply sit in a box whose need is counted elsewhere. Not changed here: the supply is
defined by `contribution.md` (the book's position and its record's regime), and item 8's question (should the
portfolio's boxes read the daily regime for every book, also in rules 1, 2 and 4?) is the operator's.

### The proof: the files of every version
(`proof.py`, `proof.md`.) v8, v10 and v11 rebuilt (rules 1 to 5 from their own candidates, step 11, the analysis)
with the code before both fixes and after them:
| Version | Files | Identical before/after, byte for byte |
|---|---|---|
| v8 | 8 (`boxes.csv`, `portfolio.json`, `measures.json`, the analysis's 5) | **8** |
| v10 | 8 | **8** |
| v11 | 8 | **8** |
Against the stored versions: v11 identical; v8 and v10 identical but for named differences (v8's `measures.json`
lacks the `final_test` block step 12 added later; the supply's counts of ideas tried since their analysis, 1,548 and
1,688 then, 1,715 tonight); the twelve boxes, the box and the ranking identical (`proof.md`). So **the fixes change no
file of these versions: only where the rounding happens, and where the need's regime is read.**

## Step back
- Both defects were real and **cost nothing today**: no candidate, no portfolio, no verdict and no target moves on
  v8, v10 or v11. They would have decided the next time a box sits within 0.05 bps of 0 (fix 1; the night test met
  one under (c)) or a daily book leaves the portfolio (fix 2; 28 points of need moved in the night test). A fix that
  changes no file today is the cheapest moment to make it.
- Fix (2) makes the need a fact of the market alone, as `direction.md` defines it ("a full position ... on the
  portfolio's coin-days in the box"); it leaves open X1 (the supply of 4-hour and hourly books in their own box), the
  same question as the night test's item 8, which is the operator's.

## Recommendation (one per fix)
| Fix | Adopt? | Why |
|---|---|---|
| **(1) a rule reads the unrounded number; rounding is for a file** | **yes** | a business rule (a decision must not depend on a display); 5 places, one rule (`boxes.table` / `for_file` / `shown`, `combine.sharpe`); no flip today on v8, v10, v11; the files byte for byte the same |
| **(2) the need reads the coin's daily regime** | **yes** | the need is the coin's, not a book's: it no longer moves when books change (2 tables -> 1 over 19 sets); no change on v8, v10, v11; the target unchanged everywhere. Adopting means the operator's go on the wording proposed in `common/direction.md` ("A coin-day's box"), already written on this branch |
For the operator (not built): X1 / item 8, whether the supply and rules 1, 2 and 4 should also read the daily regime
for 4-hour and hourly books (a topic card if wanted). Merging is the operator's go (shared code under `steps_cards/`,
nothing in `trading-bot/`).

**Tests** (hand-made, beside each helper): `test_boxes.py` (the rows unrounded, only the file rounded, a +0.037 bps
box shown 0.0; the daily regime is the contract's daily calculation), `test_update.py` (rule 2 admits a +0.037 bps box
and refuses a -0.037 bps one while `boxes.csv` shows both 0.0; step 11's `ready` on Sharpes 1.0004 against 1.0001,
both shown 1.0), `test_analyse_portfolio.py` (a book reading another regime, first or absent, does not move the need;
its supply stays in its own box). **Cards' tests:** `VENV_PYTHON -m pytest -q strategy_designer_v2/steps_cards` on this
branch: **350 passed** (6 min 18 s; 345 before, plus these 5). Venv `/home/user/venv` created from
`trading-bot/requirements.txt`. Nothing refused by a permission check; nothing in `trading-bot/`, `combine/portfolios/`
or `portfolio_analysis/<v>/` written; no final coin, no holdout file read. Two large tables of the stability check
(the coin-days' regimes, 0.65 MB each) were committed once by mistake and removed in the next commit (they stay in
this branch's history; a squash on merge drops them).
