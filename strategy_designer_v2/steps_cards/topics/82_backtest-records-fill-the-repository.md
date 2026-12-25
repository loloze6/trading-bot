# Topic 82: the backtest's per-window files fill the repository

Status: open  
Where: step 4 (`04_backtest/`), the rule "records stay small" (`CLAUDE.md`)  
Opened: 2026-12-18, by the clean-up session (`../runs/NIGHT_20261218_CLEAN_UP_RUN.md`, row e1; numbered 80 on 2026-12-21, `../runs/F1221_CLEAN_UP_RUN.md`), from its measure

## Question
What of a backtest must be in git so that every step and the viewer can read it, and nothing more?

## Seen (2026-12-18, the working branch at `1ba472b8d50`)
- The repository tracks 1,747,497 files; 1,672,550 of them (96 %) are under `04_backtest/` (6.8 GB on disk).
- By name: `metrics.json`, `manifest.json`, `forecast_distribution.csv` 488,303 each (one per coin and window of every
  backtest); `engine_log.txt` 98,325; `protocol_summary.json.gz` 49,524 and `trade_diagnostics.json.gz` 48,562 (although
  `04_backtest/.gitignore` says these stay local: they were committed before the rule or in folders it does not match);
  `chart_bars.csv.gz` and `chart_trades.csv.gz` 1,243 each; `run.md` 2,818.
- `git status` takes about 7 s; a clone of the working branch is the size of these files.
- 2026-12-21 (the working branch at `0463b190fbd`): 1,788,777 of 1,856,920 tracked files (96 %) under `04_backtest/`;
  116,227 more in three days.
- **It also slows every backtest (2026-12-25, the 1M study):** the engine calls `git status` once per process; in a full copy (1.87 million files, 1.79 of them under 04_backtest) that takes 10 s and 630 MB of memory each time, in a copy without them 0.5 s. The gain in time on a whole record is NOT shown (corrected the same day: 4.5 minutes a daily record either way when several are made side by side; alone, 14 to 25); what holds: no more processes killed for lack of memory, same results. What slows a daily record made alone is another thing: the engine names a window's folder after the second it ends in, and two windows ending in the same second are made again one at a time. Way around: a sparse copy (header of `runs/study_1m/fast/whole/make.py`); mend: keep the records out of the working copy, or ask git once a run.

## Why it matters
Every session pays the clone and the status; and "only the summaries of a run are committed" is not what the files say.

## Options
| Option | Gain | Risk |
|---|---|---|
| Measure first which step reads which per-window file (step 5's measures, step 6, the lines, the viewer, the common record), then commit only what is read, one file per backtest (the windows' rows in one table) | the repository a fraction of its size; one rule | every reader changed to the new file: shared code, its proof (rerun, files compared) |
| Keep as is | nothing to change | the size grows with every run (about 4,000 files a backtest on 25 coins x 32 windows x 5 files) |

Recommended: the measure first (who reads what), then the operator decides.

## Decisions
| Date | Decision | By | Why | Rejected, and why |
|---|---|---|---|---|

## Status and next
Open: the measure is a session's work after the night's branches are merged (it touches the steps' readers).

## Links
`04_backtest/card.md`, `04_backtest/.gitignore`, `../runs/night_20261218_clean_up/picture_index_root.md` ("found").
