# Topic 87: the price of a very cheap coin is written rounded, and its moves come out false

Status: open (a defect, found and measured in part; shared code: the operator's go)  
Where: `trading-bot/reporting/run_artifact.py`, `write_bars_csv` (every column at 6 decimals); its readers: steps 5, 6, 7, `book_days` in `live_preparation/coin_choice/helper/backtest.py`  
Opened: 2026-12-25, by the 1M study (work 19)

## Question
How do the steps read the true move of a coin that costs less than a thousandth of a cent?

## Seen
- **2026-12-25.** PEPE trades between 0.000001 and 0.00002 dollar. Its written close on 5, 6 and 7 December 2023 is 0.000001, 0.000002, 0.000001: +100 % then -50 %. The true moves are +16 %, -8 %, +3 %. SHIB (0.000006 to 0.00008) has the same fault, smaller: being measured.
- **Right in spite of it:** gains, positions and trades, so Sharpe, Calmar and a portfolio's returns (20,005 PEPE coin-days: at most 0.07 % off). The live bot does not read this file.
- **Wrong because of it:** step 6's "minus holding" (holding is credited with false jumps: about 0.013 of Sharpe too hard; one refused record would pass, `building-trend-continues-five-days_1d`); what `book_days` says was traded in PEPE; step 5's cases on PEPE (how much t moves: being measured); the pattern searches.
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
The effect on step 5 is being measured (study branch, learning session). Then the operator's go.

## Links
`runs/study_1m/fast/whole/`, `runs/study_1m/fast/recost/`; topic 84.
