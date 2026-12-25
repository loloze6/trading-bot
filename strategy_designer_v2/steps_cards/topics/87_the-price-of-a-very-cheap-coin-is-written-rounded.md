# Topic 87: the price of a very cheap coin is written rounded, and its moves come out false

Status: open (a defect, measured; shared code: the operator's go)  
Where: `trading-bot/reporting/run_artifact.py`, `write_bars_csv` (every column at 6 decimals); its readers: steps 5, 6, 7, `book_days` in `live_preparation/coin_choice/helper/backtest.py`  
Opened: 2026-12-25, by the 1M study (work 19)

## Question
How do the steps read the true move of a coin that costs less than a thousandth of a cent?

## Seen
- **2026-12-25.** PEPE trades between 0.000001 and 0.00002 dollar. Its written close on 5, 6 and 7 December 2023 is 0.000001, 0.000002, 0.000001: +100 % then -50 %. The true moves are +16 %, -8 %, +3 %. SHIB (0.000006 to 0.00008) has the same fault: in a middle day of 2025 its true move is 2.2 points and the error 2.1; holding it reads a Sharpe of -0.67 for a true -1.08 in 2025, 0.15 for -0.33 in 2026.
- **Right in spite of it:** gains, positions and trades, so Sharpe, Calmar and a portfolio's returns (20,005 PEPE coin-days: at most 0.07 % off). The live bot does not read this file.
- **Wrong because of it:** step 6's "minus holding" (holding is credited with false jumps: about 0.013 of Sharpe too hard on the six records v28 holds, by 0.004 to 0.013 elsewhere, 0.006 too kind on one; one refused record would pass, `building-trend-continues-five-days_1d`); what `book_days` says was traded in PEPE; step 5's cases on PEPE (small: on six records v28 holds t moves by -0.16 to +0.35 and no answer turns; checker C, 208 books, no more than 0.2 and 3 cross the line; `fast/closes/RUN.md`); the pattern searches.
- The same rounding was mended on 2026-12-18 for the extra series only (defect D3 of `common/extra_series.md`).

## Why it matters
"Is it real" is answered on moves that did not happen, for one or two coins of 25.

## Options
| Option | Gain | Risk |
|---|---|---|
| A. Write prices with a number of significant figures, not of decimals, for every coin | one rule for all coins; true moves everywhere | shared code: files of old and new runs differ in prices' last digits; proof by a rerun on fixed inputs, only that column different |
| B. The readers take the close from the price file | nothing changes in the engine | several readers to change, one can be forgotten |

Recommended: **A**, then step 5 and "minus holding" read again on the records holding PEPE or SHIB.

## Decisions
| Date | Decision | By | Why | Rejected, and why |
|---|---|---|---|---|
| | | | | |

## Status and next
Measured on 2026-12-25: no answer known to turn but one refusal by a hair. To be mended because it is wrong, not because results hang on it. Other readers of the same close, named and not rerun: `common/idea_size.py`, every step 7 line (`07_common/helper/analyse.py`), `forward_record`, the final tests' comparison with holding (v8's holds SHIB: its strategies' gains are right). Not touched: regimes, `combine/update.py`. Waiting for the operator's go.

## Links
`runs/study_1m/fast/whole/`, `runs/study_1m/fast/recost/`, `runs/study_1m/fast/closes/`; topic 84.
