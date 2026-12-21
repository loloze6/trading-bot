# Proposal A, the final test on fresh dates: the versions and the expected outcomes (written before any run; NOT RUN)

**Status: ready, not run** (the designer, 2026-12-20: "do NOT run proposal A ... once read, the dates are no longer
fresh, and how to make the final test is the operator's choice").

**What it runs:** `runs/a1220_next_version/fresh_dates_test.py VERSION_NEW v24 --python VENV_PYTHON`: each version,
frozen as built, on the 25 portfolio coins (the common records' coins), on every complete day after 2026-08-31 (the
last day of the last research window, w32), by the forward record's own runner (`orchestration/forward_record`,
`update`, with the start day written once in each version's `frozen.json`); one folder per version under
`orchestration/combine/final_tests/fresh_dates_2026-09-01/`. `VERSION_NEW` is the version built by the new rule with the
night's runs merged (see the record); `v24` is today's rules (the set "brief_order").
**The days:** 2026-09-01 to the coins' last complete day: **2026-11-26 today (87 days)**; more after
`--update-data` (Kraken's candles to the run's day: about 110 days on 2026-12-20). The sealed holdout (2027-01-01 to
2027-06-30) is not reached.
**Cost in time:** each version's strategies (about 40 for the new version, 18 for v24, some shared) on 25 coins for one
short span with its warm-up: about 1 to 1.5 hours of engine on this machine; no model call.
**Who read these dates before (said before reading):** no portfolio rule; the per-strategy unseen-date test
(`common/unseen_dates.md`, `unseen_2026` to 2026-11-17) ran single strategies on them (its "holds" verdicts are known),
and the live bot (v8) has traded since 2026-12-09, after these dates.
**Why it is weak, and still the best available:** about 3 months, 25 coins: a Sharpe over 3 months has an error of
about 2 (one standard error), so only a large difference reads; it is the only test today with every category and many
coins that no choice of the portfolio saw. It grows: the same command each month adds the new days.

**Expected outcomes:**
| # | Outcome | Reading |
|---|---|---|
| F1 | the new version's Sharpe above v24's by more than 1, and its yearly return at a 20 % fall above | the new rule carries to new dates: with stage 4, the case for it is strong |
| F2 | within 1 of Sharpe of each other | the dates cannot tell them apart yet (expected at 3 months); read again each month |
| F3 | the new version below v24's by more than 1 of Sharpe | the 2026 weakness of the new rule continues on new dates: its equal-risk weights to be looked at again before any change of what the host runs |
| F4 | both below holding the same coins, or below 0 | a hard stretch for both; read the versions against each other only |
**My expectation:** F2 (3 months is short), with the new version's worst fall shallower (as on every reading so far).
