# The bars file's rounded prices: PEPE, SHIB
2026-12-25. The fault: `trading-bot/reporting/run_artifact.py`, `write_bars_csv`, rounds every column to 6 decimals. PEPE trades at 0.0000006 to 0.00003, SHIB at 0.000003 to 0.00009. Shared code: reported, not touched.
**In short: gains, positions and trades are right; the written close is badly wrong for these two coins; on the six records of part B that v28 holds, no answer of step 5 or 6 changes.**

## Step 5 and step 6 with the true prices put back (`truecloses.py`, `B.csv`)
The plans' own tests, on the same records made again with their bars. As written, each gives its own t back (6 of 6); every rounded price was the file's price rounded (none left aside).
| Record | bar | t, rounded | t, true | minus holding, rounded, true | answers |
|---|---|---|---|---|---|
| `016-03` volatile-evening-fall-rebound | 1h | 9.85 | 9.94 | -0.12, -0.11 | same |
| `028-04` quiet-dip-in-uptrend | 1h | 7.96 | 8.31 | -1.02, -1.01 | same |
| `022-02` 28-day-momentum | 1d | 6.04 | 6.09 | 0.13, 0.14 | same |
| `019-03` large-breakouts | 4h | 5.64 | 5.72 | 0.78, 0.79 | same |
| `030-03` heavy-low-close b2 | 1d | 4.32 | 4.17 | -0.23, -0.22 | same |
| `031-01` uptrend-thursday-weekend | 1d | 2.88 | 2.87 | 0.14, 0.15 | same |

- t moves by -0.16 to +0.35. Checker C, own code and another reading of t, 208 books: 0.2 at most, 3 cross 2 (`checkerc/STEP5_DAYS.md`).
- "Minus holding" is 0.013 too harsh on each: holding is credited with PEPE's false jumps. One record in 218 turns by it (`recost/RUN.md`).

## SHIB and PEPE from their price files (`cheap.md`)
Daily moves: written against true, in points of %.
| Year | PEPE: true move, middle; error, middle; one day in ten; worst | SHIB: the same |
|---|---|---|
| 2021 | - | 3.6; 0.9; 2.2; 2.7 |
| 2022 | - | 2.3; 1.6; 4.4; 9.7 |
| 2023 | 3.4; 3.5; 15.6; 99 | 1.8; 1.8; 7.2; 12 |
| 2024 | 4.5; 3.1; 7.6; 69 | 2.5; 1.5; 3.9; 8.7 |
| 2025 | 3.3; 2.8; 7.2; 22 | 2.2; 2.1; 5.5; 11 |
| 2026 | 2.0; 2.0; 8.9; 36 | 1.7; 1.7; 8.1; 21 |

On hours the error is as large as the move itself in every year: most written hours do not move at all. Holding alone, Sharpe true and rounded: SHIB 2025 -1.08, -0.67; 2026 -0.33, 0.15; PEPE 2023 0.30, 1.26. The other coins of the price files start at 0.001: wrong by under 0.05 %.

## Who reads that close
| Reader | For what | Touched |
|---|---|---|
| step 5, each plan's `measure.py` | the move after a bet, the coin's drift | yes, little (above) |
| step 6, `check_profitability.py` | holding | yes, 0.013 of Sharpe |
| `common/idea_size.py` | the size of an idea | yes, not measured |
| all the step 7 lines, through `07_common/helper/analyse.py` (07c, 07g and the others) | `close`, and `coin_return` by day | **yes, not measured: a search on PEPE sees jumps of -50 and +100 %** |
| `portfolio_rule_judge`, `ideas_similarities_check/book_returns.py`, `forward_record.py`, `reasoning/` (admission, decisions) | holding, or the coin's move | yes, not measured |
| final tests (`combine/final_test.py`), by step 6's own judge | holding, SHIB in v8's | holding only; not measured |
| `live_backtest.book_days`, `coin_choice/backtest.py` | share traded | PEPE, SHIB overstated, 3 to 90 of 100 on ten short-bar records |
| regimes (`common/regime.py`), `combine/update.py` | the price files | no |

This list is from reading the code (words searched: bars.csv, chart_bars, close), not from running each reader.

## Expected, and what happened
| Expected | Happened |
|---|---|
| true t higher on 5 of 6 or more, by +0.1 to +0.8 | higher on 4 of 6, by +0.05 to +0.35: weaker than I said; the three shorter bars all up |
| 0 answers turn | 0 |
| minus holding +0.01 to +0.02 | +0.013 on each |
| SHIB wrong by 2 to 10 % in 2021, 1 to 3 % since | 0.9 in 2021, 1.5 to 2.1 since: 2021 wrong, since then right |

## Limits
Six records, all far from the line of 2. The mend is one line of shared code (keep the prices' digits, as was done for the extra series on 2026-12-18); records already made keep the rounded close until made again, or read through `truecloses.py`.
**Why this can't leak:** the same bars at the same times, with the digits they had when the engine read them.

## Facts
| # | Fact | Size and error | Years, coins | Why | Where it stops | What it can serve | File |
|---|---|---|---|---|---|---|---|
| P1 | The written close of PEPE and SHIB is wrong by as much as the coin moves; gains are right | error in a middle day 0.9 to 3.5 points; worst 99 (PEPE), 21 (SHIB) | PEPE 2023-26, SHIB 2021-26 | measured: rounded to 6 decimals | the other coins: under 0.05 % | read these coins' prices from the price files, never from a record | `closes/cheap.md` |
| P2 | It hardly touches "is it real" | t -0.16 to +0.35 on six records of v28, 0 answers | 2016-26, 25 coins | measured | far from 2; on 208 books 3 cross 2 (checker C) | no record to be made again for it | `closes/B.csv` |
