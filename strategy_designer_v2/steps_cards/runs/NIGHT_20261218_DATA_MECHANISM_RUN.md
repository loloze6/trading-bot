# Night of 2026-12-18, session C: the data mechanism (branch `night20261218-data-mechanism`)

## State (updated at each stage)
23:40 UTC. Started from `night20261217-data-map` at `4f498db764b`. Done: nothing yet. Running: stage (a), the review
card of how the bot takes extra data. Next: (b) live, (c) the list, (d) the series one by one (funding, trade count,
then the next of the list).

## The need (re-read at each stage)
**"Make the live trading (the portfolio and its coins) stronger: a higher yearly return at the accepted worst fall, on
years not used to choose."**

**This session's own need:** be sure the bot takes a new kind of data correctly, in backtest and live, before more data
is added; then take the sources one by one (history, quality, live source).

Brief: `runs/night_20261218/prompts/C_data_mechanism.md` on the working branch `ccr-6624e33e-aakrpv`; the night's
plan `runs/NIGHT_20261218_RUN.md` there. Scripts and outputs: `runs/night_20261218/data_mechanism/`. Times in UTC.

**Expected outcomes (written before the work, from the plan):** (1) the review card written with each claim tested,
the defects listed; (2) the live design for funding written so every series follows it; (3) the list of the 33 series,
ordered; (4) at least funding and the trade count taken through history, quality and live source. A defect that needs
the feed mechanism's code changed goes to B through "@parent", not built here.
