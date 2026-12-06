# Step 10: a version when a candidate's record changes, proof (2026-12-05)

**Purpose** (the operator, "Go for 1"): `update.py` builds a version also when a candidate's common record changes,
so a version always matches its records. Seen before: the stable-bars rerun changed 17 records and no version was built
(v15 kept Sharpe 2.173; measured again 2.122).
**Expected:** on the committed state at `af1749841e2`, the old code builds nothing, the new one builds v16 because v15
kept no sha256 of its records, v16 = the selection measured on 2026-12-04 (`topic62_stable_bars_build/v15_select_now.json`,
Sharpe 2.125); a second call builds nothing.

## Result (a detached worktree at `af1749841e2`, nothing committed from it)
| Call | Printed |
|---|---|
| old `update.py` | the list of candidates (133) and the rules are those of v15: no new version |
| new `update.py` | v16 built, ready; `built_because`: the records (the last version kept none); 133 sha256 |
| new `update.py` again | the list of candidates (133), the rules and the records are those of v16: no new version |

v16's weights are exactly `v15_select_now.json`'s `weights_new` (047-01.b1 and 011-01…b1 turbulent out; 034-01.b2.b1 and
the second 026-04 in); Sharpe 2.125; at a 20 % worst fall x 2.86, +72.9 % a year. Tests: combine 33 passed (2 new:
a changed chart file or step 5 answer builds, the same content in a new gzip does not; a version without sha256 counts
as changed, once).

**Not done here:** v16 on the working branch. The sample rerun (`STABLE_BARS_SAMPLE_RUN.md`) and the 9 coins' hourly
records (`data-hourly-9-coins`) change records again; the version is built by `update.py` after them.
